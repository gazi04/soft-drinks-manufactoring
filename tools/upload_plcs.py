"""Build the PLC programs and upload them into their Docker runtimes, then prove that they run.

    cd simulator
    uv run python ../tools/upload_plcs.py                  # all five PLCs
    uv run python ../tools/upload_plcs.py filler syrup     # some of them
    uv run python ../tools/upload_plcs.py --missing        # only PLCs without a program or with Modbus off
    uv run python ../tools/upload_plcs.py --dry-run        # build only: no login, no containers, nothing sent

When: after a container was re-created. The program survives (build volume), but plugins.conf is
reset, so the Modbus server stays off until the next upload.

How: `openplc-cli upload` is the OpenPLC Editor's own command line and does what the button "Build &
Upload" does: log in, build, upload, wait for the runtime's compile, start the PLC. This script only
adds what is around it: safety checks, the logins, one PLC after the other, and the checks D2 / D3 of
tests/demo_check.py at the end, because "uploaded" does not yet mean "running with Modbus".

Logins are typed here and handed over in the environment of the openplc-cli process only: never as an
argument (visible in the process list), never in a file, never printed.
"""

import argparse
import getpass
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

from pymodbus.client import ModbusTcpClient

from simulator import config, plant_lock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "simulator" / "tests"), str(ROOT / "tools" / "ladder")]
import demo_check  # noqa: E402 - needs the path above
from bm_ladder import editor_open  # noqa: E402

LOGS = ROOT / "simulator" / "logs"
CLI = "openplc-cli"
CLI_TIMEOUT_S = 600  # one build + upload
MODBUS_WAIT_S = 20  # from the start of the PLC to the first Modbus answer
EXIT_AUTH = 6  # openplc-cli: the runtime refused the login
LOGIN_VARIABLES = ("OPENPLC_CREDENTIALS", "OPENPLC_USER", "OPENPLC_PASSWORD")


def host_of(rt) -> str:
    """The runtime's loopback address: Editor v4 fixes the port, so every runtime has its own IP."""
    return "127.0.0.1" if rt.editor_ip == "localhost" else rt.editor_ip


def program_md5(rt) -> str | None:
    """Checksum of the program in the project's build folder (None = never built)."""
    path = ROOT / rt.project / "build" / "OpenPLC Runtime v4" / "src" / "defines.h"
    match = re.search(r'PROGRAM_MD5 "(\w+)"', path.read_text()) if path.exists() else None
    return match.group(1) if match else None


def end_group(process: subprocess.Popen) -> None:
    """End openplc-cli with all its child processes (it is the leader of its own process group)."""
    for sig in (signal.SIGTERM, signal.SIGKILL):
        try:
            os.killpg(process.pid, sig)
            process.wait(timeout=5)
            return
        except ProcessLookupError:
            return
        except subprocess.TimeoutExpired:
            continue


def run_cli(args: list[str], log: Path, login: tuple[str, str] | None = None,
            timeout: float = CLI_TIMEOUT_S) -> tuple[int, dict]:
    """Run openplc-cli once. Returns its exit code and its answer (one JSON document on stdout)."""
    env = {k: v for k, v in os.environ.items() if k not in LOGIN_VARIABLES}
    if login:
        env["OPENPLC_USER"], env["OPENPLC_PASSWORD"] = login
    log.parent.mkdir(exist_ok=True)
    with log.open("w") as progress:
        process = subprocess.Popen([CLI, *args, "--json"], cwd=ROOT, env=env, text=True, stdin=subprocess.DEVNULL,
                                   stdout=subprocess.PIPE, stderr=progress, start_new_session=True)
        try:
            out, _ = process.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            end_group(process)
            return 8, {"error": {"message": f"no answer within {timeout:g} s, stopped"}}
        except BaseException:  # Ctrl+C: do not leave a build running in the background
            end_group(process)
            raise
    try:
        return process.returncode, json.loads(out)
    except ValueError:
        return process.returncode or 70, {"error": {"message": "openplc-cli gave no readable answer"}}


def problem_text(code: int, answer: dict, log: Path) -> str:
    message = (answer.get("error") or {}).get("message", "unknown error")
    return f"{message} (openplc-cli exit {code}, log: {log})"


def modbus_answers(rt, wait_s: float) -> bool:
    """Wait until the PLC program answers a Modbus read."""
    deadline = time.monotonic() + wait_s
    while True:
        client = ModbusTcpClient(config.PLC_HOST, port=rt.port, timeout=1, retries=0)
        try:
            if client.connect() and not client.read_holding_registers(rt.amap.STATE, count=1).isError():
                return True
        except Exception:  # noqa: BLE001 - any Modbus / socket error means "not answering yet"
            pass
        finally:
            client.close()
        if time.monotonic() >= deadline:
            return False
        time.sleep(0.5)


def verify(rt) -> bool:
    """Program present, Modbus server enabled (D2) and answering (D3)."""
    if not demo_check.d2_program(rt):
        return False
    modbus_answers(rt, MODBUS_WAIT_S)
    client = demo_check.d3_plc(rt)
    if client is None:
        return False
    client.close()
    return True


def refusal(runtimes: list, dry_run: bool) -> str | None:
    """The reason not to start, or None. Changes nothing."""
    if shutil.which(CLI) is None:
        return f"{CLI} not found: start the OpenPLC Editor once, it installs the command in ~/.local/bin"
    if editor_open():
        return "the OpenPLC Editor is open: save and close it (same build folder; unsaved edits would be missed)"
    if dry_run:
        return None
    if not sys.stdin.isatty():
        return "no terminal to type the logins in: run this in a normal terminal"
    for rt in runtimes:
        holder = plant_lock.is_held(config.PLC_HOST, rt.port)
        if holder:
            return f"a simulator or test is using the {rt.label} PLC ({holder}): stop it first"
    return None


def start_containers(runtimes: list) -> bool:
    """Start what is not running. --no-recreate: re-creating a container would switch its Modbus server off."""
    print("Starting the containers and waiting until they are ready ...", flush=True)
    services = [rt.service for rt in runtimes]
    return subprocess.run(["docker", "compose", "up", "-d", "--no-recreate", "--wait", "--wait-timeout", "180",
                           *services], cwd=ROOT).returncode == 0


def ask_logins(runtimes: list) -> dict[str, tuple[str, str]]:
    """One login per PLC; Enter at the user name takes the previous PLC's login."""
    logins: dict[str, tuple[str, str]] = {}
    previous = None
    for rt in runtimes:
        hint = f" [Enter = same login as before, {previous[0]}]" if previous else ""
        user = ""
        while not user:
            user = input(f"{rt.label} ({host_of(rt)}) user name{hint}: ").strip()
            if not user and previous:
                break
        if user:
            password = ""
            while not password:
                password = getpass.getpass(f"{rt.label} password: ")
            previous = (user, password)
        logins[rt.label] = previous
    return logins


def build_all(runtimes: list) -> dict[str, str]:
    results = {}
    for rt in runtimes:
        print(f"{rt.label}: building ...", flush=True)
        before, log = program_md5(rt), LOGS / f"upload-{rt.label}.log"
        code, answer = run_cli(["compile", rt.project], log)
        if code != 0:
            results[rt.label] = "FAIL: " + problem_text(code, answer, log)
        else:
            after = program_md5(rt)
            same = "same program as the last build" if after == before else f"program CHANGED, was {before}"
            results[rt.label] = f"PASS: builds, {after} ({same})"
    return results


def upload_all(runtimes: list, logins: dict[str, tuple[str, str]]) -> dict[str, str]:
    results, refused = {}, set()
    for rt in runtimes:
        login = logins[rt.label]
        if login in refused:
            results[rt.label] = "FAIL: skipped, this login was already refused by another runtime"
            continue
        print(f"\n{rt.label}: building and uploading to {host_of(rt)} ...", flush=True)
        started, log = time.monotonic(), LOGS / f"upload-{rt.label}.log"
        code, answer = run_cli(["upload", rt.project, "--host", host_of(rt), "--yes"], log, login)
        if code != 0:
            results[rt.label] = "FAIL: " + problem_text(code, answer, log)
            if code == EXIT_AUTH:
                refused.add(login)
        elif verify(rt):
            results[rt.label] = f"PASS: uploaded and running ({time.monotonic() - started:.0f} s)"
        else:
            results[rt.label] = f"FAIL: uploaded, but the check above failed (log: {log})"
        print(f"{rt.label}: {results[rt.label]}", flush=True)
    return results


def summary(results: dict[str, str]) -> int:
    print("\nSummary")
    for label, text in results.items():
        print(f"  {label:<12} {text}")
    return 0 if all(text.startswith("PASS") for text in results.values()) else 1


def main(argv: list[str] | None = None) -> int:
    by_label = {rt.label: rt for rt in demo_check.RUNTIMES}
    parser = argparse.ArgumentParser(description="Build the PLC programs and upload them into their runtimes.")
    parser.add_argument("plc", nargs="*", help=f"{', '.join(by_label)} (default: all)")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--missing", action="store_true", help="only PLCs without a program or with Modbus off")
    mode.add_argument("--dry-run", action="store_true", help="build only: no login, no containers, nothing sent")
    args = parser.parse_args(argv)
    unknown = [name for name in args.plc if name not in by_label]
    if unknown:
        parser.error(f"unknown PLC: {', '.join(unknown)} (known: {', '.join(by_label)})")
    runtimes = [rt for rt in demo_check.RUNTIMES if not args.plc or rt.label in args.plc]

    reason = refusal(runtimes, args.dry_run)
    if reason:
        print(f"Not started: {reason}")
        return 1
    if args.dry_run:
        return summary(build_all(runtimes))

    if not start_containers(runtimes):
        print("Not started: docker compose could not start the containers (message above)")
        return 1
    if args.missing:
        runtimes = [rt for rt in runtimes if not verify(rt)]
        if not runtimes:
            print("Nothing to do: every selected PLC runs and answers on Modbus")
            return 0
    print(f"\nThis replaces the program in: {', '.join(rt.label for rt in runtimes)}. A running PLC is stopped first.")
    if input("Continue? [y/N] ").strip().lower() != "y":
        print("Nothing uploaded")
        return 1
    return summary(upload_all(runtimes, ask_logins(runtimes)))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (KeyboardInterrupt, EOFError):
        print("\nStopped. A PLC whose upload was cut off may be stopped: run the script again for it.")
        sys.exit(130)
