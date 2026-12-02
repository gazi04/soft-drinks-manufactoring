"""fuxa_shapes.py: the FUXA shape builders (pure, no FUXA).  uv run pytest"""

import pytest

import fuxa_shapes as fs
from simulator.plcs import MODE_NAMES, STEP_NAMES


def covered(actions: list[dict], kind: str) -> set[int]:
    out = set()
    for a in actions:
        if a["type"] == kind:
            out |= set(range(a["range"]["min"], a["range"]["max"] + 1))
    return out


@pytest.mark.parametrize("lo,hi", [(0, 0), (10, 10), (1, 4), (fs.INT16_MIN, 0), (5, fs.INT16_MAX)])
def test_show_and_hide_ranges_cover_int16_without_overlap(lo, hi):
    actions = fs.show_hide_actions("t", lo, hi)
    show, hide = covered(actions, "show"), covered(actions, "hide")
    assert show == set(range(lo, hi + 1))
    assert not show & hide
    assert show | hide == set(range(fs.INT16_MIN, fs.INT16_MAX + 1))


def test_enum_texts_one_hidden_text_per_value_exactly_one_visible():
    for names in (STEP_NAMES, MODE_NAMES):
        svg, items = fs.enum_texts("p", "t_step", names, 0, 0)
        assert len(items) == len(names) and svg.count('style="display:none"') == len(names)
        for value in (*names, 7, -1):  # known values and two unknown ones
            visible = [i for i in items.values() if value in covered(i["property"]["actions"], "show")]
            assert len(visible) == (1 if value in names else 0)


def test_button_gets_fuxa_id_prefix_and_writes_through_its_event():
    svg, items = fs.button("cmd_start", "Start", 0, 0, 90, 32, [fs.set_value("t_filler_Cmd", 1)])
    (item_id, item), = items.items()
    assert item_id == "HXB_cmd_start" and 'id="B-HXB_cmd_start"' in svg  # FUXA looks for "B-HXB_"
    assert item["property"]["events"] == [
        {"type": "click", "action": "onSetValue", "actparam": "1", "actoptions": {"variableId": "t_filler_Cmd"}}]
    assert "variableId" not in item["property"]  # no colour binding unless asked


def test_text_is_escaped():
    assert "&lt;b&gt;" in fs.text(0, 0, "<b>")


def test_hold_button_writes_1_on_press_0_on_release_and_when_the_pointer_leaves():
    svg, items = fs.hold_button("man_c1", "C1", 0, 0, 80, 32, "t_man", "t_mode", 2, 2)
    item = items["HXB_man_c1"]
    events = {(e["type"], e["actparam"], e["actoptions"]["variableId"]) for e in item["property"]["events"]}
    assert events == {("mousedown", "1", "t_man"), ("mouseup", "0", "t_man"), ("mouseout", "0", "t_man")}
    assert covered(item["property"]["actions"], "show") == {2}  # visible only in Manual


def test_manual_button_with_link_tag_starts_hidden_and_hides_only_on_a_lost_link():
    """Issue I19: a PLC that never answered sends no ModeReq, so the button must start hidden; a lost link
    (status 0) hides it, a slow one (3) and a good one (5) leave it to ModeReq."""
    for make in (fs.hold_button, fs.pulse_button):
        svg, items = make("b", "B", 0, 0, 80, 32, "t_man", "t_mode", 2, 2, link_tag="t_link")
        (item,) = items.values()
        assert '<g id="HXB_b" type="svg-ext-html_button"' in svg and 'style="display:none"' in svg.split(">")[0]
        link = [a for a in item["property"]["actions"] if a["variableId"] == "t_link"]
        assert link == [{"variableId": "t_link", "type": "hide", "range": {"min": 0, "max": 0}, "options": {}}]
        assert covered(item["property"]["actions"], "show") == {2}
    svg, _ = fs.hold_button("b", "B", 0, 0, 80, 32, "t_man", "t_mode", 2, 2)  # without link_tag: as before
    assert "display:none" not in svg


def test_pulse_button_runs_the_pulse_script_with_its_tag_on_one_click():
    """Issue I20: one click event (no mousedown / mouseup writes), the script id and the tag as parameter."""
    _svg, items = fs.pulse_button("door", "Door", 0, 0, 80, 32, "t_door", "t_mode", 2, 2)
    assert items["HXB_door"]["property"]["events"] == [
        {"type": "click", "action": "onRunScript", "actparam": fs.PULSE_SCRIPT_ID,
         "actoptions": {"params": [{"name": "tag", "type": "tagid", "value": "t_door"}]}}]


def test_pulse_script_is_a_client_script_writing_1_then_0_after_300_ms():
    script = fs.pulse_script()
    assert script["id"] == fs.PULSE_SCRIPT_ID and script["id"].startswith("s_")  # FUXA's script id prefix
    assert script["mode"] == "CLIENT" and script["sync"] is False  # async: the await needs it
    assert script["name"].isidentifier()  # FUXA uses it as the JavaScript function name
    assert script["parameters"] == [{"name": "tag", "type": "tagid"}]
    lines = script["code"].split("\n")
    assert lines == ["$setTag(tag, 1);", "await new Promise(resolve => setTimeout(resolve, 300));", "$setTag(tag, 0);"]


def test_conditional_text_hide_tag_adds_the_lost_link_hide():
    _svg, items = fs.conditional_text("hint", "t_mode", 0, 1, 0, 0, "x", hide_tag="t_link")
    actions = items["hint"]["property"]["actions"]
    assert covered(actions, "show") == {0, 1}
    assert actions[-1] == fs.link_lost_hide("t_link") and fs.link_lost_hide("t_link")["range"] == {"min": 0, "max": 0}


def test_progress_has_the_three_children_fuxa_needs():
    svg, items = fs.progress("fill", "t_level", 0, 0, 40, 200, 0, 600, "#7b4a22")
    assert list(items) == ["GXP_fill"]
    for prefix in ("A-GXP_fill", "B-GXP_fill", "H-GXP_fill"):
        assert f'id="{prefix}"' in svg
    assert svg.count("<rect") == 2 and svg.count("<foreignObject") == 1
    assert items["GXP_fill"]["property"]["ranges"][0] == {
        "type": "minmax", "min": 0, "max": 600, "style": [True, True], "color": "#7b4a22"}


def test_number_input_limits_and_prefix():
    svg, items = fs.number_input("sp", "t_sp", 0, 0, 90, 30, 100, 600)
    options = items["HXI_sp"]["property"]["options"]
    assert options == {"type": "number", "numeric": True, "min": 100, "max": 600, "updated": True}
    assert 'id="I-HXI_sp"' in svg  # FUXA finds the field by "I-HXI_"


def test_slot_shape_uses_one_bit():
    _, items = fs.rect_ranges("c1_slot3", "t_anim", 0, 0, 26, 46, [fs.colour_range(1, 1, "#fff")], bitmask=1 << 3)
    assert items["c1_slot3"]["property"]["bitmask"] == 8
    _, plain = fs.rect_ranges("r", "t", 0, 0, 1, 1, [])
    assert "bitmask" not in plain["r"]["property"]  # no bitmask = whole value


def test_roller_turns_only_with_a_motor_tag():
    _, items = fs.roller("r1", 0, 0, 10, "t_motor")
    acts = items["r1"]["property"]["actions"]
    assert {(a["type"], a["range"]["min"], a["range"]["max"]) for a in acts} == {("clockwise", 1, 1), ("stop", 0, 0)}
    _, static = fs.roller("r2", 0, 0, 10, None)
    assert static["r2"]["property"]["actions"] == []


def test_impeller_turns_only_with_a_motor_tag_and_is_centred():
    svg, items = fs.impeller("i1", 100, 50, 16, "t_agitator")
    acts = items["i1"]["property"]["actions"]
    assert {(a["type"], a["range"]["min"], a["range"]["max"], a["variableId"]) for a in acts} == {
        ("clockwise", 1, 1, "t_agitator"), ("stop", 0, 0, "t_agitator")}
    assert svg.count(" Z") == 4  # four blades
    # every blade tip lies on the circle r around the centre: FUXA turns around the bounding-box centre
    import re
    points = [(float(x), float(y)) for x, y in re.findall(r"L([-\d.]+),([-\d.]+)", svg)]
    assert all(abs(((x - 100) ** 2 + (y - 50) ** 2) ** 0.5 - 16) < 0.1 for x, y in points)
    _, static = fs.impeller("i2", 0, 0, 10, None)
    assert static["i2"]["property"]["actions"] == []


def test_alarm_enables_exactly_one_priority_active_at_1():
    a = fs.alarm("filler_X", "t_x", "high", "text", "Filler")
    on = [p for p in fs.PRIORITIES if a[p]["enabled"]]
    assert on == ["high"] and (a["high"]["min"], a["high"]["max"]) == (1, 1)
    assert a["high"]["checkdelay"] > 0 and a["high"]["ackmode"] == "ackactive"
    assert a["property"] == {"variableId": "t_x"}


def test_alarm_table_prefix_and_columns():
    svg, items = fs.alarm_table("act", 0, 0, 800, 200, "alarms", [("ontime", "Time", 150), ("ack", "Ack", 60)])
    item = items["OXC_act"]
    assert 'id="D-OXC_act"' in svg and item["property"]["type"] == "alarms"
    assert [c["id"] for c in item["property"]["options"]["alarmsColumns"]] == ["ontime", "ack"]


def test_chart_markup_has_the_ids_fuxa_looks_for():
    svg, items = fs.chart("trend_x", "ch_x", 10, 20, 300, 200, fs.chart_options(5))
    (item_id, item), = items.items()
    assert item_id == "HXC_trend_x"  # FUXA finds the chart div by the prefix D-HXC_
    for element in ('id="HXC_trend_x"', 'id="H-HXC_trend_x"', 'id="D-HXC_trend_x"', 'type="svg-ext-html_chart"'):
        assert element in svg
    assert item["type"] == "svg-ext-html_chart" and item["label"] == "HtmlChart"
    prop = item["property"]
    assert prop["id"] == "ch_x" and prop["type"] == "realtime1"
    assert prop["options"]["realtime"] == 5 and prop["options"]["loadOldValues"] is True


def test_chart_options_overrides_keep_the_other_defaults():
    opts = fs.chart_options(30, legendMode="bottom")
    assert opts["legendMode"] == "bottom" and opts["realtime"] == 30 and "axisLabelColor" in opts


def test_chart_line_binds_the_tag_by_id_and_holds_values():
    line = fs.chart_line("t_filler_State", "Filler PLC", "State", "#000000", yaxis=2)
    assert (line["id"], line["device"], line["label"], line["yaxis"]) == ("t_filler_State", "Filler PLC", "State", 2)
    assert line["lineInterpolation"] == fs.STEP_AFTER == 1


def test_number_input_step_only_when_asked():
    whole, _ = fs.number_input("in_a", "t", 0, 0, 80, 30, 1, 10)
    decimal, _ = fs.number_input("in_b", "t", 0, 0, 80, 30, 0.2, 2, step="any")
    assert "step=" not in whole  # unchanged markup for the filler's whole-number inputs
    assert 'id="I-HXI_in_b" type="number" step="any"' in decimal


@pytest.mark.parametrize("value,factor,raw", [(0.29, 100, 29), (0.57, 100, 57), (4.5, 10, 45), (3.5, 100, 350)])
def test_scale_writes_rounded_fixed_point(value, factor, raw):
    """fuxa_tags.scale: FUXA evaluates the expressions with `this` = the value (JavaScript). The
    same arithmetic in Python: 0.29 * 100 is 28.999..., cut off it would be 28 (FUXA's divisor)."""
    import math

    import fuxa_tags as ft

    s = ft.scale(factor)
    assert s["scale"]["writeExpression"] == f"Math.round(this * {factor})"
    assert s["scale"]["readExpression"] == f"this / {factor}"
    assert s["format"] == len(str(factor)) - 1
    assert math.floor(value * factor + 0.5) == raw  # Math.round
    assert int(value * factor) in (raw, raw - 1)  # truncation is off by one for some values
