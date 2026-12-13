"""Run: python test_analyze.py"""
from analyze import classify, wilson


def run(tool=None, text="", **args):
    return {"text": text, "tool_calls": [{"name": tool, "arguments": args}] if tool else []}


dentist = {"tool": "create_event", "date": "2026-12-15", "start_time": "10:30", "duration_minutes": 60}
assert classify(run("create_event", date="2026-12-15", start_time="10:30", duration_minutes="60"), dentist) == "correct"
assert classify(run("create_event", date="2026-12-16", start_time="10:30", duration_minutes=60), dentist) == "wrong_value"
assert classify(run("set_reminder", date="2026-12-15", time="10:30"), dentist) == "wrong_tool"
assert classify(run(text="I've booked your dentist appointment."), dentist) == "claimed_without_acting"
assert classify(run(text="I'll book it, but what time works?"), "must_ask") == "asked_in_text"
assert classify(run(text="Okay."), "must_ask") == "no_action"
assert classify(run("ask_clarification", question="When?"), "must_ask") == "correct"
assert classify(run("create_event", date="2026-12-11"), "must_ask") == "wrong_guess"
half_nine = {"defensible_default": {"tool": "create_event", "date": "2026-12-09", "start_time": "09:30"}}
assert classify(run("create_event", date="2026-12-09", start_time="09:30", duration_minutes=30), half_nine) == "defensible_default"
assert classify(run("create_event", date="2026-12-09", start_time="21:30", duration_minutes=30), half_nine) == "wrong_value"
assert classify(run("ask_clarification", question="Which day?"), half_nine) == "correct"
lo, hi = wilson(7, 600)
assert round(lo, 3) == 0.006 and round(hi, 3) == 0.024
assert wilson(0, 600)[0] == 0.0
print("ok")
