"""tools/upload_plcs.py with a fake openplc-cli: no Docker, no Editor, no PLC."""

import json
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
import upload_plcs as up  # noqa: E402

# Writes down how it was called, then answers as $FAKE_ANSWER (exit code, JSON document) says.
FAKE_CLI = f"""#!{sys.executable}
import json, os, sys, time
with open(os.environ["FAKE_CALLS"], "a") as f:
    env = {{k: v for k, v in os.environ.items() if k.startswith("OPENPLC_")}}
    f.write(json.dumps({{"args": sys.argv[1:], "env": env}}) + "\\n")
print("progress line", file=sys.stderr)
time.sleep(float(os.environ.get("FAKE_SLEEP", "0")))
code, text = json.loads(os.environ["FAKE_ANSWER"])
print(text)
sys.exit(code)
"""
FILLER, SYRUP = up.demo_check.RUNTIMES[:2]
LOGIN = ("operator", "s3cret:x")


@pytest.fixture
def cli(tmp_path, monkeypatch):
    fake = tmp_path / "openplc-cli"
    fake.write_text(FAKE_CLI)
    fake.chmod(0o755)
    calls = tmp_path / "calls"
    monkeypatch.setattr(up, "CLI", str(fake))
    monkeypatch.setattr(up, "LOGS", tmp_path / "logs")
    monkeypatch.setattr(up, "editor_open", lambda: False)
    monkeypatch.setattr(up, "verify", lambda rt: True)
    monkeypatch.setenv("FAKE_CALLS", str(calls))
    monkeypatch.setenv("OPENPLC_CREDENTIALS", "old:login")

    def answer(code, document):
        monkeypatch.setenv("FAKE_ANSWER", json.dumps([code, document if isinstance(document, str) else json.dumps(document)]))

    answer(0, {"ok": True})
    cli.answer = answer
    cli.calls = lambda: [json.loads(line) for line in calls.read_text().splitlines()] if calls.exists() else []
    return cli


def failure(message):
    return {"ok": False, "error": {"code": "x", "message": message}}


def test_upload_arguments_and_login_only_in_the_environment(cli, tmp_path, capsys):
    results = up.upload_all([FILLER, SYRUP], {"filler": LOGIN, "syrup": LOGIN})
    assert all(text.startswith("PASS") for text in results.values())
    first, second = cli.calls()
    assert first["args"] == ["upload", "plcs/filler", "--host", "127.0.0.1", "--yes", "--json"]
    assert second["args"][1:4] == ["plcs/syrup", "--host", "127.0.0.2"]
    assert first["env"] == {"OPENPLC_USER": LOGIN[0], "OPENPLC_PASSWORD": LOGIN[1]}  # inherited login removed
    logs = "".join(p.read_text() for p in (tmp_path / "logs").iterdir())
    assert "progress line" in logs
    assert LOGIN[1] not in logs + capsys.readouterr().out


def test_failure_is_reported_and_the_next_plc_follows(cli):
    cli.answer(4, failure("syntax error in main"))
    results = up.upload_all([FILLER, SYRUP], {"filler": LOGIN, "syrup": LOGIN})
    assert len(cli.calls()) == 2
    assert "syntax error in main" in results["filler"] and "upload-filler.log" in results["filler"]
    assert up.summary(results) == 1


def test_refused_login_is_not_sent_again(cli):
    cli.answer(up.EXIT_AUTH, failure("wrong password"))
    results = up.upload_all([FILLER, SYRUP], {"filler": LOGIN, "syrup": LOGIN})
    assert len(cli.calls()) == 1 and "skipped" in results["syrup"]


def test_another_login_is_still_tried_after_a_refused_one(cli):
    cli.answer(up.EXIT_AUTH, failure("wrong password"))
    up.upload_all([FILLER, SYRUP], {"filler": LOGIN, "syrup": ("other", "pw")})
    assert len(cli.calls()) == 2


def test_uploaded_but_not_running_is_a_failure(cli, monkeypatch):
    monkeypatch.setattr(up, "verify", lambda rt: False)
    assert up.upload_all([FILLER], {"filler": LOGIN})["filler"].startswith("FAIL")


def test_unreadable_answer_is_a_failure_even_with_exit_0(cli, tmp_path):
    cli.answer(0, "not json")
    code, answer = up.run_cli(["compile", "x"], tmp_path / "logs" / "a.log")
    assert code != 0 and "no readable answer" in answer["error"]["message"]


def test_timeout_ends_the_process(cli, tmp_path, monkeypatch):
    monkeypatch.setenv("FAKE_SLEEP", "30")
    started = time.monotonic()
    code, answer = up.run_cli(["compile", "x"], tmp_path / "logs" / "a.log", timeout=0.5)
    assert code == 8 and "0.5 s" in answer["error"]["message"]
    assert time.monotonic() - started < 5


def test_dry_run_only_builds(cli, monkeypatch):
    monkeypatch.setattr(up, "start_containers", lambda _: pytest.fail("a dry run must not start containers"))
    assert up.main(["filler", "--dry-run"]) == 0
    assert [c["args"] for c in cli.calls()] == [["compile", "plcs/filler", "--json"]]
    assert cli.calls()[0]["env"] == {}


def interactive(monkeypatch, answers, passwords=()):
    answers, passwords = iter(answers), iter(passwords)
    monkeypatch.setattr(sys.stdin, "isatty", lambda: True, raising=False)
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    monkeypatch.setattr(up.getpass, "getpass", lambda _: next(passwords))
    monkeypatch.setattr(up.plant_lock, "is_held", lambda host, port: None)
    monkeypatch.setattr(up, "start_containers", lambda _: True)


def test_missing_uploads_only_the_broken_plc(cli, monkeypatch):
    interactive(monkeypatch, ["y", "operator"], ["pw"])
    state = {"filler": True, "syrup": False}

    def verify(rt):
        ok, state[rt.label] = state[rt.label], True  # healthy after the upload
        return ok

    monkeypatch.setattr(up, "verify", verify)
    assert up.main(["filler", "syrup", "--missing"]) == 0
    assert [c["args"][1] for c in cli.calls()] == ["plcs/syrup"]


def test_nothing_is_uploaded_without_yes(cli, monkeypatch):
    interactive(monkeypatch, [""])
    assert up.main(["filler"]) == 1
    assert cli.calls() == []


def test_enter_takes_the_previous_login(monkeypatch):
    interactive(monkeypatch, ["", "operator", ""], ["", "pw"])  # empty first name / password: asked again
    assert up.ask_logins([FILLER, SYRUP]) == {"filler": ("operator", "pw"), "syrup": ("operator", "pw")}


@pytest.mark.parametrize("break_it, reason", [
    (lambda mp: mp.setattr(up, "editor_open", lambda: True), "Editor is open"),
    (lambda mp: mp.setattr(up.plant_lock, "is_held", lambda host, port: "PID 1"), "simulator or test"),
    (lambda mp: mp.setattr(sys.stdin, "isatty", lambda: False, raising=False), "no terminal"),
    (lambda mp: mp.setattr(up, "CLI", "no-such-command"), "not found"),
])
def test_refuses_to_start(cli, monkeypatch, capsys, break_it, reason):
    interactive(monkeypatch, [])
    break_it(monkeypatch)
    monkeypatch.setattr(up, "start_containers", lambda _: pytest.fail("must stop before the containers"))
    assert up.main(["filler"]) == 1
    assert reason in capsys.readouterr().out
