# Campaign budget agent

Writes one funding plan per request in `dataset/marketing_requests.csv` to `output.csv`. Code finds the evidence, checks the limits and sets every dollar amount. OpenAI models read unusual rules, judge creatives and write the advice.

## Setup

You need Python 3.12, an OpenAI API key, and ffmpeg with ffprobe. ffmpeg is used when a placement decision depends on what a video shows.

1. Put these files in a folder called `code/` beside the supplied `dataset/` folder. The paths depend on it.
2. Run the commands below from the folder that holds both.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r code/requirements.txt
cp code/.env.example .env          # then put your key in .env
```

If ffmpeg is not on your PATH, set `FFMPEG_DIR` in your shell to the folder that holds it.

## Reproduce output.csv

```bash
python code/main.py
```

This plans all 500 requests and writes `output.csv`, plus one trace per request in `code/traces/`. The file is replaced only when every row passes its checks. If a request fails, run the command again: finished answers come from the cache in `code/.cache/` and are not paid for twice.

| Command | What it does |
| --- | --- |
| `python code/main.py --case case_107` | Plans one request and prints its row |
| `python code/main.py --limit 5` | Plans the first five requests and prints their rows |
| `python code/evaluation/main.py` | Evaluates `output.csv` and the traces, and writes both reports in `code/evaluation/` |
| `python code/evaluation/main.py --no-judge` | Runs only the code checks, with no model calls |
| `python -m unittest discover code/tests` | Runs the tests, with no model calls |
| `python code/model.py` | Rebuilds `media_notes.json`, which is already included |

## How it works

1. **Evidence** (`tools.py`): reads the brief, placements, deliveries, reports, limits, comparisons and peer ads. Anything dated after the request's `as_of` is left out.
2. **Rules** (`rules.py`): finds special terms in the question and limit notes, such as a minimum count, a shared cap or a fixed booking. `gpt-6-luna` reads the same text separately and raises a flag if it sees a rule the code missed.
3. **Creatives** (`model.py`): when a placement depends on what an ad shows, `gpt-6.2-sol` judges it from the caption, button and media notes. If no ad passes, it looks again at the real images or video frames. An ad nobody could judge is never funded.
4. **Amounts** (`solver.py`): removes ads that are ineligible, pending, capped at $0 or outside the secondary limit. It ranks the rest on the client's goal and fills them up to their caps. Fixed bookings are compared as whole combinations.
5. **Advice** (`writer.py`): `gpt-6-luna` writes the creative advice, test findings and rationale from figures the code has already calculated. Code rejects unknown sources, numbers that are not in the evidence, and tests the request rules out.

The prompts are in `model.py`, `writer.py` and `evaluation/main.py`, beside the code that uses them.

### How comparisons are used

- Code calculates the results of every finished test. Deliveries in one arm are added together only when they ran in the same placement.
- A test result explains the plan and suggests what to try next. It does not override eligibility, caps or the secondary limit, so a winning arm that misses the limit is not funded.
- A single element gets credit only if it was the only change and the assignment had no problem.
- Proposed tests change one thing. When the request prices a test, code works out its cost and whether it fits the budget and the deadline.

### How the evaluator reviews decisions

`evaluation/main.py` has its own database queries and imports nothing from the agent's tools, rules, solver or writer. For each request it:

1. checks that the right evidence was retrieved and cited, and that nothing is dated after the cutoff;
2. recalculates every metric and finished test;
3. checks eligibility, caps, budget and the secondary limit, and whether any dollar would do better on another ad that passes;
4. asks `gpt-6-luna` to check the written claims. Each objection must quote the plan.

A problem in steps 1 to 3 is a **FAIL**. An objection in step 4 alone is a **REVIEW**. `evaluation.md` lists a verdict and reason for every request, and the known limits of the evaluation.

## Cost and repeatability

- `evaluation/usage_report.md` has the calls, tokens and cost of the submitted run. `gpt-6-luna` runs on the cheaper Flex tier, which can be slow: full runs took about 10 minutes, plus 5 to 7 for the evaluator, but allow an hour.
- The agent stops making paid calls once `code/.cache/spend.jsonl` records $4.75. Change `SPEND_LIMIT_USD` in `model.py` to move the limit.
- Retrieval, metrics and amounts are the same on every run. Model answers are not: without the cache, the wording of the advice will differ.
- Creative judgements also come from a model. They decide which ad is funded in 66 requests, so a new run could change an amount there.
- If the advice for a request fails twice, its plan is kept with a plain rationale and the log shows `advice_failed`.
