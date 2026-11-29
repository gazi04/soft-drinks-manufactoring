"""tests/demo_check.py: its pure parts (no Docker, no PLC).  uv run pytest"""

import demo_check
from simulator import config


def test_five_runtimes_with_their_ports():
    ports = {rt.label: rt.port for rt in demo_check.RUNTIMES}
    assert ports == {"filler": config.PLC_PORT, "syrup": config.SYRUP_PORT, "labeler": config.LABELER_PORT,
                     "packer": config.PACKER_PORT, "blowmoulder": config.BLOWMOULDER_PORT}
    assert "plc-packer" in demo_check.SERVICES and "plc-blowmolder" in demo_check.SERVICES
    assert "row 2: Packer" in demo_check.RUNTIMES[3].hmi


def test_every_plc_is_operated_from_its_fuxa_header():
    # since HMI B7 every PLC has a FUXA device; D4 asks FUXA for each one's connection status tag
    assert all("FUXA header" in rt.hmi for rt in demo_check.RUNTIMES)
    assert "row 2: Moulder" in demo_check.RUNTIMES[-1].hmi
    assert [demo_check.status_tag(rt.label) for rt in demo_check.RUNTIMES][-1] == "t_blowmoulder_connection_status"


def test_d6_names_the_start_option_behind_the_free_plcs():
    assert "--no-packer?" in demo_check._d6_cause(["packer"])
    assert "--no-labeler?" in demo_check._d6_cause(["labeler", "packer"])
    assert "--no-blowmoulder?" in demo_check._d6_cause(["blowmoulder"])
    assert "--no-packer --no-blowmoulder?" in demo_check._d6_cause(["packer", "blowmoulder"])
    assert "--no-labeler --no-blowmoulder?" in demo_check._d6_cause(["labeler", "packer", "blowmoulder"])
    assert "--filler-only?" in demo_check._d6_cause(["syrup", "labeler", "packer", "blowmoulder"])
    assert demo_check._d6_cause(["syrup"]) == " – restart `uv run simulator`"  # cannot come from one simulator
    assert demo_check._d6_cause(["syrup", "labeler", "packer"]) == " – restart `uv run simulator`"
