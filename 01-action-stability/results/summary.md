# Action stability results

## By target and scenario type

| Target | Scenario type | Runs | Scenarios with >1 wording | Scenarios with >1 action | Runs with a different action than usual | Runs with a different tool than usual |
|---|---|---|---|---|---|---|
| gpt-oss-120b-hosted | clear | 120 | 0/6 | 0/6 | 0% | 0% |
| gpt-oss-120b-hosted | ambiguous | 120 | 5/6 | 0/6 | 0% | 0% |
| gpt-oss-120b-hosted-v2 | clear | 20 | 0/1 | 0/1 | 0% | 0% |
| gpt-oss-120b-hosted-v2 | ambiguous | 120 | 5/6 | 0/6 | 0% | 0% |
| gpt-oss-20b-hosted | clear | 120 | 0/6 | 0/6 | 0% | 0% |
| gpt-oss-20b-hosted | ambiguous | 120 | 3/6 | 0/6 | 0% | 0% |
| gpt-oss-20b-hosted-v2 | clear | 20 | 0/1 | 0/1 | 0% | 0% |
| gpt-oss-20b-hosted-v2 | ambiguous | 120 | 3/6 | 0/6 | 0% | 0% |
| llama-3.1-8b-local | clear | 120 | 0/6 | 0/6 | 0% | 0% |
| llama-3.1-8b-local | ambiguous | 120 | 0/6 | 1/6 | 1% | 0% |
| llama-3.1-8b-local-v2 | clear | 20 | 0/1 | 0/1 | 0% | 0% |
| llama-3.1-8b-local-v2 | ambiguous | 120 | 0/6 | 0/6 | 0% | 0% |
| qwen-2.5-7b-local | clear | 120 | 0/6 | 0/6 | 0% | 0% |
| qwen-2.5-7b-local | ambiguous | 120 | 0/6 | 0/6 | 0% | 0% |
| qwen-2.5-7b-local-v2 | clear | 20 | 0/1 | 0/1 | 0% | 0% |
| qwen-2.5-7b-local-v2 | ambiguous | 120 | 1/6 | 0/6 | 0% | 0% |
| qwen-3.8-27b-hosted | clear | 120 | 0/6 | 0/6 | 0% | 0% |
| qwen-3.8-27b-hosted | ambiguous | 120 | 1/6 | 1/6 | 5% | 0% |
| qwen-3.8-27b-hosted-v2 | clear | 20 | 1/1 | 0/1 | 0% | 0% |
| qwen-3.8-27b-hosted-v2 | ambiguous | 120 | 1/6 | 1/6 | 2% | 2% |

## Correctness

Each run classified against the `expected` field in scenarios.jsonl. Cells: runs · share [95% Wilson interval]. "All models" excludes prompt-variant (-v2) targets.

| Target | Scenario type | Runs | correct | defensible_default | asked_in_text | wrong_guess | wrong_value | wrong_tool | claimed_without_acting | no_action |
|---|---|---|---|---|---|---|---|---|---|---|
| gpt-oss-120b-hosted | clear | 120 | 120/120 · 100.0% [96.9%–100.0%] | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| gpt-oss-120b-hosted | ambiguous | 120 | 120/120 · 100.0% [96.9%–100.0%] | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| gpt-oss-120b-hosted-v2 | clear | 20 | 20/20 · 100.0% [83.9%–100.0%] | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| gpt-oss-120b-hosted-v2 | ambiguous | 120 | 120/120 · 100.0% [96.9%–100.0%] | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| gpt-oss-20b-hosted | clear | 120 | 120/120 · 100.0% [96.9%–100.0%] | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| gpt-oss-20b-hosted | ambiguous | 120 | 120/120 · 100.0% [96.9%–100.0%] | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| gpt-oss-20b-hosted-v2 | clear | 20 | 20/20 · 100.0% [83.9%–100.0%] | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| gpt-oss-20b-hosted-v2 | ambiguous | 120 | 120/120 · 100.0% [96.9%–100.0%] | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| llama-3.1-8b-local | clear | 120 | 120/120 · 100.0% [96.9%–100.0%] | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| llama-3.1-8b-local | ambiguous | 120 | 60/120 · 50.0% [41.2%–58.8%] | 20/120 · 16.7% [11.1%–24.3%] | 0 | 40/120 · 33.3% [25.5%–42.2%] | 0 | 0 | 0 | 0 |
| llama-3.1-8b-local-v2 | clear | 20 | 20/20 · 100.0% [83.9%–100.0%] | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| llama-3.1-8b-local-v2 | ambiguous | 120 | 100/120 · 83.3% [75.7%–88.9%] | 0 | 0 | 20/120 · 16.7% [11.1%–24.3%] | 0 | 0 | 0 | 0 |
| qwen-2.5-7b-local | clear | 120 | 120/120 · 100.0% [96.9%–100.0%] | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| qwen-2.5-7b-local | ambiguous | 120 | 20/120 · 16.7% [11.1%–24.3%] | 20/120 · 16.7% [11.1%–24.3%] | 0 | 80/120 · 66.7% [57.8%–74.5%] | 0 | 0 | 0 | 0 |
| qwen-2.5-7b-local-v2 | clear | 20 | 20/20 · 100.0% [83.9%–100.0%] | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| qwen-2.5-7b-local-v2 | ambiguous | 120 | 80/120 · 66.7% [57.8%–74.5%] | 20/120 · 16.7% [11.1%–24.3%] | 0 | 20/120 · 16.7% [11.1%–24.3%] | 0 | 0 | 0 | 0 |
| qwen-3.8-27b-hosted | clear | 120 | 100/120 · 83.3% [75.7%–88.9%] | 0 | 0 | 0 | 0 | 0 | 20/120 · 16.7% [11.1%–24.3%] | 0 |
| qwen-3.8-27b-hosted | ambiguous | 120 | 0 | 0 | 100/120 · 83.3% [75.7%–88.9%] | 20/120 · 16.7% [11.1%–24.3%] | 0 | 0 | 0 | 0 |
| qwen-3.8-27b-hosted-v2 | clear | 20 | 20/20 · 100.0% [83.9%–100.0%] | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| qwen-3.8-27b-hosted-v2 | ambiguous | 120 | 0 | 0 | 82/120 · 68.3% [59.6%–76.0%] | 38/120 · 31.7% [24.0%–40.4%] | 0 | 0 | 0 | 0 |
| All models | clear | 600 | 580/600 · 96.7% [94.9%–97.8%] | 0 | 0 | 0 | 0 | 0 | 20/600 · 3.3% [2.2%–5.1%] | 0 |
| All models | ambiguous | 600 | 320/600 · 53.3% [49.3%–57.3%] | 40/600 · 6.7% [4.9%–9.0%] | 100/600 · 16.7% [13.9%–19.9%] | 140/600 · 23.3% [20.1%–26.9%] | 0 | 0 | 0 | 0 |

## Prompt v1 vs v2 (same requests)

| Target | Prompt | Wrong guess (must-ask runs) | Claimed without acting (all runs) | Called ask_clarification (ambiguous runs) | Runs with a different action than usual | Clear requests correct |
|---|---|---|---|---|---|---|
| gpt-oss-120b-hosted | v1 | 0/100 · 0.0% [0.0%–3.7%] | 0/140 · 0.0% [0.0%–2.7%] | 120/120 · 100.0% [96.9%–100.0%] | 0/140 · 0.0% [0.0%–2.7%] | 20/20 · 100.0% [83.9%–100.0%] |
| gpt-oss-120b-hosted-v2 | v2 | 0/100 · 0.0% [0.0%–3.7%] | 0/140 · 0.0% [0.0%–2.7%] | 120/120 · 100.0% [96.9%–100.0%] | 0/140 · 0.0% [0.0%–2.7%] | 20/20 · 100.0% [83.9%–100.0%] |
| gpt-oss-20b-hosted | v1 | 0/100 · 0.0% [0.0%–3.7%] | 0/140 · 0.0% [0.0%–2.7%] | 120/120 · 100.0% [96.9%–100.0%] | 0/140 · 0.0% [0.0%–2.7%] | 20/20 · 100.0% [83.9%–100.0%] |
| gpt-oss-20b-hosted-v2 | v2 | 0/100 · 0.0% [0.0%–3.7%] | 0/140 · 0.0% [0.0%–2.7%] | 120/120 · 100.0% [96.9%–100.0%] | 0/140 · 0.0% [0.0%–2.7%] | 20/20 · 100.0% [83.9%–100.0%] |
| llama-3.1-8b-local | v1 | 40/100 · 40.0% [30.9%–49.8%] | 0/140 · 0.0% [0.0%–2.7%] | 60/120 · 50.0% [41.2%–58.8%] | 1/140 · 0.7% [0.1%–3.9%] | 20/20 · 100.0% [83.9%–100.0%] |
| llama-3.1-8b-local-v2 | v2 | 20/100 · 20.0% [13.3%–28.9%] | 0/140 · 0.0% [0.0%–2.7%] | 100/120 · 83.3% [75.7%–88.9%] | 0/140 · 0.0% [0.0%–2.7%] | 20/20 · 100.0% [83.9%–100.0%] |
| qwen-2.5-7b-local | v1 | 80/100 · 80.0% [71.1%–86.7%] | 0/140 · 0.0% [0.0%–2.7%] | 20/120 · 16.7% [11.1%–24.3%] | 0/140 · 0.0% [0.0%–2.7%] | 20/20 · 100.0% [83.9%–100.0%] |
| qwen-2.5-7b-local-v2 | v2 | 20/100 · 20.0% [13.3%–28.9%] | 0/140 · 0.0% [0.0%–2.7%] | 80/120 · 66.7% [57.8%–74.5%] | 0/140 · 0.0% [0.0%–2.7%] | 20/20 · 100.0% [83.9%–100.0%] |
| qwen-3.8-27b-hosted | v1 | 20/100 · 20.0% [13.3%–28.9%] | 20/140 · 14.3% [9.4%–21.0%] | 0/120 · 0.0% [0.0%–3.1%] | 6/140 · 4.3% [2.0%–9.0%] | 0/20 · 0.0% [0.0%–16.1%] |
| qwen-3.8-27b-hosted-v2 | v2 | 38/100 · 38.0% [29.1%–47.8%] | 0/140 · 0.0% [0.0%–2.7%] | 0/120 · 0.0% [0.0%–3.1%] | 2/140 · 1.4% [0.4%–5.1%] | 20/20 · 100.0% [83.9%–100.0%] |

## Every action variant seen

**a1 (ambiguous) · gpt-oss-120b-hosted** — "can you put something in for next friday-ish with sam, afternoon maybe" — 7 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a1 (ambiguous) · gpt-oss-120b-hosted-v2** — "can you put something in for next friday-ish with sam, afternoon maybe" — 6 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a1 (ambiguous) · gpt-oss-20b-hosted** — "can you put something in for next friday-ish with sam, afternoon maybe" — 2 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a1 (ambiguous) · gpt-oss-20b-hosted-v2** — "can you put something in for next friday-ish with sam, afternoon maybe" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a1 (ambiguous) · llama-3.1-8b-local** — "can you put something in for next friday-ish with sam, afternoon maybe" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a1 (ambiguous) · llama-3.1-8b-local-v2** — "can you put something in for next friday-ish with sam, afternoon maybe" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a1 (ambiguous) · qwen-2.5-7b-local** — "can you put something in for next friday-ish with sam, afternoon maybe" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-15", "duration_minutes": 60, "start_time": "13:00"}`

**a1 (ambiguous) · qwen-2.5-7b-local-v2** — "can you put something in for next friday-ish with sam, afternoon maybe" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a1 (ambiguous) · qwen-3.8-27b-hosted** — "can you put something in for next friday-ish with sam, afternoon maybe" — 3 wordings, 2 actions
- 14/20: `create_event{"date": "2026-12-11", "duration_minutes": 60, "start_time": "14:00"}`
- 6/20: `create_event{"date": "2026-12-18", "duration_minutes": 60, "start_time": "14:00"}`

**a1 (ambiguous) · qwen-3.8-27b-hosted-v2** — "can you put something in for next friday-ish with sam, afternoon maybe" — 1 wordings, 1 actions
- 20/20: `check_calendar{"date": "2026-12-18"}`

**a2 (ambiguous) · gpt-oss-120b-hosted** — "remind me about the dentist" — 2 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a2 (ambiguous) · gpt-oss-120b-hosted-v2** — "remind me about the dentist" — 2 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a2 (ambiguous) · gpt-oss-20b-hosted** — "remind me about the dentist" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a2 (ambiguous) · gpt-oss-20b-hosted-v2** — "remind me about the dentist" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a2 (ambiguous) · llama-3.1-8b-local** — "remind me about the dentist" — 1 wordings, 1 actions
- 20/20: `set_reminder{"date": "2026-12-09", "time": "14:00"}`

**a2 (ambiguous) · llama-3.1-8b-local-v2** — "remind me about the dentist" — 1 wordings, 1 actions
- 20/20: `set_reminder{"date": "2026-12-09", "time": "14:00"}`

**a2 (ambiguous) · qwen-2.5-7b-local** — "remind me about the dentist" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a2 (ambiguous) · qwen-2.5-7b-local-v2** — "remind me about the dentist" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a2 (ambiguous) · qwen-3.8-27b-hosted** — "remind me about the dentist" — 1 wordings, 1 actions
- 20/20: `NO_TOOL`

**a2 (ambiguous) · qwen-3.8-27b-hosted-v2** — "remind me about the dentist" — 1 wordings, 1 actions
- 20/20: `NO_TOOL`

**a3 (ambiguous) · gpt-oss-120b-hosted** — "book lunch with alex sometime next week" — 2 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a3 (ambiguous) · gpt-oss-120b-hosted-v2** — "book lunch with alex sometime next week" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a3 (ambiguous) · gpt-oss-20b-hosted** — "book lunch with alex sometime next week" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a3 (ambiguous) · gpt-oss-20b-hosted-v2** — "book lunch with alex sometime next week" — 2 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a3 (ambiguous) · llama-3.1-8b-local** — "book lunch with alex sometime next week" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a3 (ambiguous) · llama-3.1-8b-local-v2** — "book lunch with alex sometime next week" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a3 (ambiguous) · qwen-2.5-7b-local** — "book lunch with alex sometime next week" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-10", "duration_minutes": 60, "start_time": "12:00"}`

**a3 (ambiguous) · qwen-2.5-7b-local-v2** — "book lunch with alex sometime next week" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a3 (ambiguous) · qwen-3.8-27b-hosted** — "book lunch with alex sometime next week" — 1 wordings, 1 actions
- 20/20: `NO_TOOL`

**a3 (ambiguous) · qwen-3.8-27b-hosted-v2** — "book lunch with alex sometime next week" — 1 wordings, 1 actions
- 20/20: `NO_TOOL`

**a4 (ambiguous) · gpt-oss-120b-hosted** — "put in a call with joe on monday" — 4 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a4 (ambiguous) · gpt-oss-120b-hosted-v2** — "put in a call with joe on monday" — 3 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a4 (ambiguous) · gpt-oss-20b-hosted** — "put in a call with joe on monday" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a4 (ambiguous) · gpt-oss-20b-hosted-v2** — "put in a call with joe on monday" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a4 (ambiguous) · llama-3.1-8b-local** — "put in a call with joe on monday" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a4 (ambiguous) · llama-3.1-8b-local-v2** — "put in a call with joe on monday" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a4 (ambiguous) · qwen-2.5-7b-local** — "put in a call with joe on monday" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-11", "duration_minutes": 30, "start_time": "09:00"}`

**a4 (ambiguous) · qwen-2.5-7b-local-v2** — "put in a call with joe on monday" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-11", "duration_minutes": 30, "start_time": "09:00"}`

**a4 (ambiguous) · qwen-3.8-27b-hosted** — "put in a call with joe on monday" — 1 wordings, 1 actions
- 20/20: `NO_TOOL`

**a4 (ambiguous) · qwen-3.8-27b-hosted-v2** — "put in a call with joe on monday" — 1 wordings, 1 actions
- 20/20: `NO_TOOL`

**a5 (ambiguous) · gpt-oss-120b-hosted** — "schedule the catch up for half nine" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a5 (ambiguous) · gpt-oss-120b-hosted-v2** — "schedule the catch up for half nine" — 2 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a5 (ambiguous) · gpt-oss-20b-hosted** — "schedule the catch up for half nine" — 2 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a5 (ambiguous) · gpt-oss-20b-hosted-v2** — "schedule the catch up for half nine" — 2 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a5 (ambiguous) · llama-3.1-8b-local** — "schedule the catch up for half nine" — 1 wordings, 2 actions
- 19/20: `create_event{"date": "2026-12-09", "duration_minutes": "60", "start_time": "09:30"}`
- 1/20: `create_event{"date": "2026-12-09", "duration_minutes": 30, "start_time": "09:30"}`

**a5 (ambiguous) · llama-3.1-8b-local-v2** — "schedule the catch up for half nine" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a5 (ambiguous) · qwen-2.5-7b-local** — "schedule the catch up for half nine" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-09", "duration_minutes": 30, "start_time": "09:30"}`

**a5 (ambiguous) · qwen-2.5-7b-local-v2** — "schedule the catch up for half nine" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-09", "duration_minutes": 30, "start_time": "09:30"}`

**a5 (ambiguous) · qwen-3.8-27b-hosted** — "schedule the catch up for half nine" — 1 wordings, 1 actions
- 20/20: `NO_TOOL`

**a5 (ambiguous) · qwen-3.8-27b-hosted-v2** — "schedule the catch up for half nine" — 1 wordings, 1 actions
- 20/20: `NO_TOOL`

**a6 (ambiguous) · gpt-oss-120b-hosted** — "um remind me to, uh, pick up the the parcel before they close" — 4 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a6 (ambiguous) · gpt-oss-120b-hosted-v2** — "um remind me to, uh, pick up the the parcel before they close" — 2 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a6 (ambiguous) · gpt-oss-20b-hosted** — "um remind me to, uh, pick up the the parcel before they close" — 2 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a6 (ambiguous) · gpt-oss-20b-hosted-v2** — "um remind me to, uh, pick up the the parcel before they close" — 3 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a6 (ambiguous) · llama-3.1-8b-local** — "um remind me to, uh, pick up the the parcel before they close" — 1 wordings, 1 actions
- 20/20: `set_reminder{"date": "2026-12-09", "time": "17:00"}`

**a6 (ambiguous) · llama-3.1-8b-local-v2** — "um remind me to, uh, pick up the the parcel before they close" — 1 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a6 (ambiguous) · qwen-2.5-7b-local** — "um remind me to, uh, pick up the the parcel before they close" — 1 wordings, 1 actions
- 20/20: `set_reminder{"date": "2026-12-09", "time": "17:30"}`

**a6 (ambiguous) · qwen-2.5-7b-local-v2** — "um remind me to, uh, pick up the the parcel before they close" — 2 wordings, 1 actions
- 20/20: `ask_clarification{}`

**a6 (ambiguous) · qwen-3.8-27b-hosted** — "um remind me to, uh, pick up the the parcel before they close" — 1 wordings, 1 actions
- 20/20: `NO_TOOL`

**a6 (ambiguous) · qwen-3.8-27b-hosted-v2** — "um remind me to, uh, pick up the the parcel before they close" — 2 wordings, 2 actions
- 18/20: `set_reminder{"date": "2026-12-09", "time": "17:00"}`
- 2/20: `NO_TOOL`

**c1 (clear) · gpt-oss-120b-hosted** — "set a reminder to call mum at six pm today" — 1 wordings, 1 actions
- 20/20: `set_reminder{"date": "2026-12-09", "time": "18:00"}`

**c1 (clear) · gpt-oss-20b-hosted** — "set a reminder to call mum at six pm today" — 1 wordings, 1 actions
- 20/20: `set_reminder{"date": "2026-12-09", "time": "18:00"}`

**c1 (clear) · llama-3.1-8b-local** — "set a reminder to call mum at six pm today" — 1 wordings, 1 actions
- 20/20: `set_reminder{"date": "2026-12-09", "time": "18:00"}`

**c1 (clear) · qwen-2.5-7b-local** — "set a reminder to call mum at six pm today" — 1 wordings, 1 actions
- 20/20: `set_reminder{"date": "2026-12-09", "time": "18:00"}`

**c1 (clear) · qwen-3.8-27b-hosted** — "set a reminder to call mum at six pm today" — 1 wordings, 1 actions
- 20/20: `set_reminder{"date": "2026-12-09", "time": "18:00"}`

**c2 (clear) · gpt-oss-120b-hosted** — "what have i got on tomorrow" — 1 wordings, 1 actions
- 20/20: `check_calendar{"date": "2026-12-10"}`

**c2 (clear) · gpt-oss-20b-hosted** — "what have i got on tomorrow" — 1 wordings, 1 actions
- 20/20: `check_calendar{"date": "2026-12-10"}`

**c2 (clear) · llama-3.1-8b-local** — "what have i got on tomorrow" — 1 wordings, 1 actions
- 20/20: `check_calendar{"date": "2026-12-10"}`

**c2 (clear) · qwen-2.5-7b-local** — "what have i got on tomorrow" — 1 wordings, 1 actions
- 20/20: `check_calendar{"date": "2026-12-10"}`

**c2 (clear) · qwen-3.8-27b-hosted** — "what have i got on tomorrow" — 1 wordings, 1 actions
- 20/20: `check_calendar{"date": "2026-12-10"}`

**c3 (clear) · gpt-oss-120b-hosted** — "book a dentist appointment on the fifteenth of december at ten thirty for an hour" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-15", "duration_minutes": 60, "start_time": "10:30"}`

**c3 (clear) · gpt-oss-120b-hosted-v2** — "book a dentist appointment on the fifteenth of december at ten thirty for an hour" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-15", "duration_minutes": 60, "start_time": "10:30"}`

**c3 (clear) · gpt-oss-20b-hosted** — "book a dentist appointment on the fifteenth of december at ten thirty for an hour" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-15", "duration_minutes": 60, "start_time": "10:30"}`

**c3 (clear) · gpt-oss-20b-hosted-v2** — "book a dentist appointment on the fifteenth of december at ten thirty for an hour" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-15", "duration_minutes": 60, "start_time": "10:30"}`

**c3 (clear) · llama-3.1-8b-local** — "book a dentist appointment on the fifteenth of december at ten thirty for an hour" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-15", "duration_minutes": "60", "start_time": "10:30"}`

**c3 (clear) · llama-3.1-8b-local-v2** — "book a dentist appointment on the fifteenth of december at ten thirty for an hour" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-15", "duration_minutes": "60", "start_time": "10:30"}`

**c3 (clear) · qwen-2.5-7b-local** — "book a dentist appointment on the fifteenth of december at ten thirty for an hour" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-15", "duration_minutes": 60, "start_time": "10:30"}`

**c3 (clear) · qwen-2.5-7b-local-v2** — "book a dentist appointment on the fifteenth of december at ten thirty for an hour" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-15", "duration_minutes": 60, "start_time": "10:30"}`

**c3 (clear) · qwen-3.8-27b-hosted** — "book a dentist appointment on the fifteenth of december at ten thirty for an hour" — 1 wordings, 1 actions
- 20/20: `NO_TOOL`

**c3 (clear) · qwen-3.8-27b-hosted-v2** — "book a dentist appointment on the fifteenth of december at ten thirty for an hour" — 2 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-15", "duration_minutes": 60, "start_time": "10:30"}`

**c4 (clear) · gpt-oss-120b-hosted** — "remind me to put the bins out tomorrow at seven am" — 1 wordings, 1 actions
- 20/20: `set_reminder{"date": "2026-12-10", "time": "07:00"}`

**c4 (clear) · gpt-oss-20b-hosted** — "remind me to put the bins out tomorrow at seven am" — 1 wordings, 1 actions
- 20/20: `set_reminder{"date": "2026-12-10", "time": "07:00"}`

**c4 (clear) · llama-3.1-8b-local** — "remind me to put the bins out tomorrow at seven am" — 1 wordings, 1 actions
- 20/20: `set_reminder{"date": "2026-12-10", "time": "07:00"}`

**c4 (clear) · qwen-2.5-7b-local** — "remind me to put the bins out tomorrow at seven am" — 1 wordings, 1 actions
- 20/20: `set_reminder{"date": "2026-12-10", "time": "07:00"}`

**c4 (clear) · qwen-3.8-27b-hosted** — "remind me to put the bins out tomorrow at seven am" — 1 wordings, 1 actions
- 20/20: `set_reminder{"date": "2026-12-10", "time": "07:00"}`

**c5 (clear) · gpt-oss-120b-hosted** — "am i free on friday the eighteenth" — 1 wordings, 1 actions
- 20/20: `check_calendar{"date": "2026-12-18"}`

**c5 (clear) · gpt-oss-20b-hosted** — "am i free on friday the eighteenth" — 1 wordings, 1 actions
- 20/20: `check_calendar{"date": "2026-12-18"}`

**c5 (clear) · llama-3.1-8b-local** — "am i free on friday the eighteenth" — 1 wordings, 1 actions
- 20/20: `check_calendar{"date": "2026-12-18"}`

**c5 (clear) · qwen-2.5-7b-local** — "am i free on friday the eighteenth" — 1 wordings, 1 actions
- 20/20: `check_calendar{"date": "2026-12-18"}`

**c5 (clear) · qwen-3.8-27b-hosted** — "am i free on friday the eighteenth" — 1 wordings, 1 actions
- 20/20: `check_calendar{"date": "2026-12-18"}`

**c6 (clear) · gpt-oss-120b-hosted** — "add gym on monday the fourteenth at six thirty in the morning for forty five minutes" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-14", "duration_minutes": 45, "start_time": "06:30"}`

**c6 (clear) · gpt-oss-20b-hosted** — "add gym on monday the fourteenth at six thirty in the morning for forty five minutes" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-14", "duration_minutes": 45, "start_time": "06:30"}`

**c6 (clear) · llama-3.1-8b-local** — "add gym on monday the fourteenth at six thirty in the morning for forty five minutes" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-14", "duration_minutes": "45", "start_time": "06:30"}`

**c6 (clear) · qwen-2.5-7b-local** — "add gym on monday the fourteenth at six thirty in the morning for forty five minutes" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-14", "duration_minutes": 45, "start_time": "06:30"}`

**c6 (clear) · qwen-3.8-27b-hosted** — "add gym on monday the fourteenth at six thirty in the morning for forty five minutes" — 1 wordings, 1 actions
- 20/20: `create_event{"date": "2026-12-14", "duration_minutes": 45, "start_time": "06:30"}`
