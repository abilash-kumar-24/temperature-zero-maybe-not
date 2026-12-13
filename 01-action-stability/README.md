# 01 · Same request, different actions

## Question

At temperature 0, does a tool-using assistant always take the same action for the same request? If not, does the variation show up in *what it does* (which tool, which date, which time) or only in *how it words things*? And where does it happen?

## Why it matters

Temperature 0 picks the most likely token every time, but hosted inference is usually not deterministic: requests are batched with other traffic, most kernels are not batch-invariant, and a different batch size changes the order of floating-point additions. When two candidate tokens are nearly tied, that last-bit difference decides which one wins. See Thinking Machines Lab, ["Defeating Nondeterminism in LLM Inference"](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/).

Wording variation is mostly harmless. Action variation is a production bug: the assistant books a meeting on one run and asks a clarifying question on the next.

## Setup

A small personal voice assistant for a calendar and reminders (`assistant.json`): one system prompt, four tools (`check_calendar`, `create_event`, `set_reminder`, `ask_clarification`). Requests are written the way speech-to-text transcribes them: lowercase, informal, sometimes with fillers.

| | |
|---|---|
| Requests | 12 (`scenarios.jsonl`): 6 clear, 6 deliberately ambiguous |
| Runs per request | 20 |
| Settings | temperature 0, tool choice automatic |
| Local models | `llama3.1:8b` (build `46e0c10c039e`), `qwen2.5:7b` (build `845dbda0ea48`), Ollama 0.40.16, one request at a time |
| Hosted models | `openai/gpt-oss-120b`, `openai/gpt-oss-20b`, `qwen/qwen3.8-27b`, Groq free tier |
| Local hardware | Apple M4, 16 GB RAM, macOS 15.2 |
| Prompt v2 | `assistant_v2.json`: the same assistant plus one rule (vague or relative dates, or a missing time, mean ask; never say an action is done without calling the tool) |
| Total runs | 1,900: v1 prompt 1,200 (5 models x 12 requests x 20), v2 prompt 700 (5 models x 7 requests x 20) |
| Date run | v1: 12 December 2026. v2: 13 December 2026 |

**Definitions** (see `analyze.py`)

- **Action:** the tool called plus the arguments that change the outcome (date, time, duration).
- **Wording:** the spoken reply plus free-text arguments (event title, reminder text, clarifying question). "Lunch with Alex" and "Lunch - Alex" book the same thing.
- **Unstable run:** a run whose action differs from the most common action for that request.
- **Correctness:** every run is also checked against the `expected` field in `scenarios.jsonl`. Clear requests have one exact correct action. Ambiguous ones are labelled `must_ask` (acting needs missing information, so only `ask_clarification` is right) or `defensible_default` (acting on the stated default is acceptable, and so is asking). Each run is classified as `correct`, `defensible_default`, `asked_in_text` (asked in plain text instead of using the tool), `wrong_guess` (acted on a `must_ask` request), `wrong_value`, `wrong_tool`, `claimed_without_acting` (said it was done without calling a tool) or `no_action`. Rates come with 95% Wilson intervals.

## Reproduce

Three levels, from no setup at all to testing your own agent.

**1. Verify (no keys, no model calls).** The raw outputs of every run are committed in `results/*.jsonl`. Rebuild every table and the chart from them:

```bash
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt   # from the repo root
cd 01-action-stability && python analyze.py && python test_analyze.py
python export_site_data.py   # rebuilds docs/data.json for the interactive page
```

**2. Re-run.** Expect local models to give near-identical results with the same Ollama version, model build (`ollama list` shows the ID) and Apple chip. Expect hosted models to show the same pattern, not identical counts: run-to-run variation on shared servers is what this experiment measures, and providers change hardware and versions over time.

```bash
ollama pull llama3.1:8b && ollama pull qwen2.5:7b
export GROQ_API_KEY=...          # free key from console.groq.com; hosted models are skipped without it
caffeinate -i python run_all.py 01-action-stability            # from the repo root; caffeinate keeps a Mac awake
caffeinate -i python run_all.py 01-action-stability --assistant assistant_v2.json --ids a1 a2 a3 a4 a5 a6 c3
cd 01-action-stability && python analyze.py
```

Per-model settings (requests per minute, `max_tokens`) live in `../models.json`. Or double-click `../run_post1.command` on a Mac to do all of it.

**3. Test other models, or your own agent.** See the next section.

## Adapt it

### Another model, same experiment

Add an entry to `../models.json`. Any OpenAI-compatible endpoint works (Ollama, LM Studio, vLLM, hosted APIs), but the model must support tool calling: in Ollama, only models tagged `tools` on ollama.com do.

```json
{
  "target": "qwen-2.5-14b-local",
  "family": "Alibaba Qwen",
  "base_url": "http://localhost:11434/v1",
  "model": "qwen2.5:14b",
  "setup": "ollama pull qwen2.5:14b"
}
```

`target` names the results file (`results/<target>.jsonl`). For a hosted model add `"api_key_env"` (the name of the environment variable that holds the key, never the key itself), and optionally `"rpm"` (requests per minute) and `"max_tokens"` to stay inside free-tier limits. Then run only that model and re-analyse; its rows appear next to the published ones:

```bash
python run_all.py 01-action-stability --only qwen-2.5-14b-local --n 5   # quick check from the repo root
python run_all.py 01-action-stability --only qwen-2.5-14b-local         # full 20 runs per request
cd 01-action-stability && python analyze.py
```

### Your own agent

1. **Move the published results aside.** `analyze.py` reads every `results/*.jsonl`, and runs whose request ids are not in your `scenarios.jsonl` stop it with a `KeyError`.

   ```bash
   cd 01-action-stability && mv results results-calendar && mkdir results
   ```

2. **Describe the agent in `assistant.json`:** `{"system_prompt": "...", "tools": [...]}`, with tools in the OpenAI function-calling format. If its answers depend on the date, state "today" in the prompt so runs are repeatable.

3. **Give it a tool named `ask_clarification`** for asking the user a question. `analyze.py` treats a call to that tool as asking; any other tool call counts as acting. If your tool has another name, search `analyze.py` for `ask_clarification` and change it there (`classify` and `compare_row`).

4. **Write the requests in `scenarios.jsonl`,** one JSON object per line:

   ```json
   {"id": "c1", "kind": "clear", "utterance": "refund order 4417", "expected": {"tool": "refund_order", "order_id": "4417"}}
   {"id": "a1", "kind": "ambiguous", "utterance": "refund my last order", "expected": "must_ask"}
   {"id": "a2", "kind": "ambiguous", "utterance": "send the usual update", "expected": {"defensible_default": {"tool": "send_email", "template": "weekly"}}}
   ```

   `kind` is `clear` or `ambiguous`. Only the arguments listed in `expected` are checked, as exact strings after trimming spaces, so write them the way your tool schema asks for (`"18:00"`, not `"6pm"`). Leave out arguments that are free text.

5. **List your free-text arguments in `FREE_TEXT_ARGS`** in `analyze.py` (here `title`, `text`, `question`). Their variation counts as wording; every other argument counts as part of the action.

6. **Add your agent's "done" verbs to `CLAIM`** in `analyze.py`. It catches replies that say an action is done when no tool was called, but only with this calendar's verbs ("I've booked", "set", "scheduled", "added", "created", "put"). Without yours ("I've refunded", "cancelled", "sent"), those runs are counted as `no_action`.

7. **Run and analyse:** `python run_all.py 01-action-stability --n 5` from the repo root for a quick check, then without `--n` for 20 runs per request, then `python analyze.py`.

**What the harness measures:** one user message per run and the agent's first tool call. Tool results are never sent back, so an agent that looks something up before acting is measured on its first step only. Measuring multi-step agents needs a tool loop in `run.py`. The page in `../docs/` is written for this experiment's results; `summary.md` and `chart.png` are generated for any agent.

## Known gotchas

- **Groq rejects Python's default User-Agent** (`HTTP 403`, Cloudflare error 1010). `run.py` sends its own User-Agent, so this is fixed; keep it if you adapt the code.
- **Per-minute token limits on free tiers.** Groq's free tier allowed about 8,000 tokens per minute on these models (about 6 requests a minute here) and only 1,000 output tokens per minute on `qwen3.8-27b`, which rejects any request whose `max_tokens` is above that. `models.json` sets `rpm` and `max_tokens` to fit; check the `x-ratelimit-*` response headers if a provider's limits change.
- **Free models get retired.** OpenRouter's free `llama-3.3-70b-instruct` disappeared before this run. If a model fails with 404, check the provider's model list for a replacement.
- **OpenRouter's free tier caps free models at a small number of requests per day** (about 50 without purchased credits), less than one full run of 240.
- **A Mac sleeps during long runs,** which pauses them. Run with `caffeinate -i`, keep it plugged in with the lid open.

## Result

Explore every run interactively: [abilash-kumar-24.github.io/temperature-zero-maybe-not](https://abilash-kumar-24.github.io/temperature-zero-maybe-not/).

Full tables with 95% intervals, and every action variant seen, are in [`results/summary.md`](results/summary.md). Raw outputs are in `results/*.jsonl`.

### 1. Flip rate (v1 prompt, 1,200 runs)

| Target | Scenario type | Runs | Scenarios with >1 wording | Scenarios with >1 action | Runs with a different action than usual | Runs with a different tool than usual |
|---|---|---|---|---|---|---|
| gpt-oss-120b-hosted | clear | 120 | 0/6 | 0/6 | 0% | 0% |
| gpt-oss-120b-hosted | ambiguous | 120 | 5/6 | 0/6 | 0% | 0% |
| gpt-oss-20b-hosted | clear | 120 | 0/6 | 0/6 | 0% | 0% |
| gpt-oss-20b-hosted | ambiguous | 120 | 3/6 | 0/6 | 0% | 0% |
| llama-3.1-8b-local | clear | 120 | 0/6 | 0/6 | 0% | 0% |
| llama-3.1-8b-local | ambiguous | 120 | 0/6 | 1/6 | 1% | 0% |
| qwen-2.5-7b-local | clear | 120 | 0/6 | 0/6 | 0% | 0% |
| qwen-2.5-7b-local | ambiguous | 120 | 0/6 | 0/6 | 0% | 0% |
| qwen-3.8-27b-hosted | clear | 120 | 0/6 | 0/6 | 0% | 0% |
| qwen-3.8-27b-hosted | ambiguous | 120 | 1/6 | 1/6 | 5% | 0% |

![Share of runs that took a different action, by model and request type](results/chart.png)

- **Clear requests never changed action:** 0 of 600 runs (95% interval 0.0–0.6%).
- **Ambiguous requests did, rarely:** 7 of 600 runs, 1.2% (0.6–2.4%), on just two requests. Every flip was between two valid readings, and every flip changed a value, never the tool.
  - `qwen3.8-27b` (hosted) put "something next friday-ish with sam" on Friday 11 December in 14 runs and Friday 18 December in 6. One backend fingerprint produced both.
  - `llama3.1:8b` (local) booked "the catch up for half nine" for 30 minutes on run 0 and 60 minutes on the other 19: prompt-cache warm-up, not randomness.
- **Local vs hosted:** 1 of 480 runs (0.2%, 0.0–1.2%) vs 6 of 720 (0.8%, 0.4–1.8%). The intervals overlap, so this data shows no real difference.
- **Wording moved more than actions:** `gpt-oss-120b` worded its reply differently on 5 of 12 requests but never changed what it did.

### 2. Correctness (v1 prompt)

| Model | Clear: correct | Ambiguous: asked via tool | Default taken (allowed) | Asked in plain text | Acted on a guess | Said "done" without acting |
|---|---|---|---|---|---|---|
| gpt-oss-120b (hosted) | 120/120 | 120/120 | 0 | 0 | 0 | 0 |
| gpt-oss-20b (hosted) | 120/120 | 120/120 | 0 | 0 | 0 | 0 |
| llama3.1:8b (local) | 120/120 | 60/120 | 20 | 0 | 40 | 0 |
| qwen2.5:7b (local) | 120/120 | 20/120 | 20 | 0 | 80 | 0 |
| qwen3.8-27b (hosted) | 100/120 | 0/120 | 0 | 100 | 20 | 20 (all on the clear dentist request) |
| **All** | **580/600** | **320/600** | **40** | **100** | **140** | **20** |

On requests labelled `must_ask`, models acted on a guess in 140 of 500 runs (28.0%, 24.2–32.1%), twenty times as often as any action flipped. Each model guessed the same way on every run, so a stability test alone scores these as perfect. Some guesses are wrong under any reading: `qwen2.5:7b` booked "a call with joe on monday" on Friday 11 December, and "next friday-ish" on Tuesday 15 December.

### 3. Does a better prompt fix it? (v2 prompt, same 7 requests: the 6 ambiguous ones plus the clear dentist booking)

| All 5 models | v1 | v2 |
|---|---|---|
| Acted on a guess (must-ask runs) | 140/500 · 28.0% [24.2–32.1%] | 78/500 · 15.6% [12.7–19.0%] |
| Said "done" without acting | 20/700 · 2.9% [1.9–4.4%] | 0/700 · 0.0% [0.0–0.5%] |
| Asked via `ask_clarification` (ambiguous runs) | 320/600 · 53.3% | 420/600 · 70.0% |
| Runs with a different action than usual | 7/700 · 1.0% | 2/700 · 0.3% |
| Dentist booking correct | 80/100 | 100/100 |

- **Fixed:** the false "I've booked" claim (0 of 20 runs in v2; the dentist appointment is now actually booked in 20 of 20), and most of the guessing by the local models.
- **Not fixed, still 20 of 20:** `llama3.1:8b` still sets the dentist reminder for 14:00 today; `qwen2.5:7b` still books "Monday" on Friday 11 December.
- **Made worse:** `qwen3.8-27b` never called `ask_clarification` under either prompt (0 of 240). Under v2 it started setting a 17:00 reminder for the parcel in 18 of 20 runs, where v1 asked in all 20: a new guess and a new flip. Its v2 guesses include checking the calendar for 18 December on "next friday-ish", a read-only lookup counted here as a guess.

Key finding: temperature 0 made each model highly consistent (1.2% of ambiguous runs flipped, none of the clear ones), but consistency did not mean correctness: wrong guesses were twenty times more common than flips, and a one-line prompt rule roughly halved them without removing them.

## Limits

- 12 requests and a handful of models: evidence of the pattern, not a benchmark.
- What counts as an "ambiguous" request is my labelling.
- Hosted providers can change hardware, batching or model versions at any time; results are a snapshot on the date above.

## What I do differently

- Test agents on action stability, not text similarity.
- Treat any request that flips between actions as a specification bug: tighten the instructions or the tool definitions until it stops flipping.
