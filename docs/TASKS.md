# Build tasks

Each subtask is one small change to review and commit. Work stops after each one until it is approved.

**Status on 13 Dec, 13:48 IST:** 39 of 41 done. The reported deadline is 13 Dec, 18:00 IST (confirm it on the challenge page).

`[x]` done · `[ ]` to do · **(you)** needs your input · **($)** calls OpenAI

Run the tests at any time with `python -m unittest discover -s code/tests`.

## 1. Setup

- [x] **1.1 Protect the API key** · `.gitignore`
- [x] **1.2 Start the transcript** · `log.txt`
- [x] **1.3 Architecture diagram** · `docs/ARCHITECTURE.md`

## 2. Evidence tools and solver

|     | Subtask                                     | Where                                       | What to check in review                                                                                                                                                  |
| --- | ------------------------------------------- | ------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [x] | **2.1** Load tables and apply the cutoff    | `tools.py`: `_index`, `_visible`            | Files open read-only; nothing dated after `as_of` gets through                                                                                                           |
| [x] | **2.2** Requests, briefs, scopes and ads    | `tools.py`: `load_requests` to `get_ad`     | Each brief is found by its campaign ID                                                                                                                                   |
| [x] | **2.3** Results and spend limits            | `tools.py`: `get_performance`, `get_limits` | A limit must be both published and in effect                                                                                                                             |
| [x] | **2.4** A/B tests, video segments and peers | `tools.py`: last three functions            | Peer ads are kept apart from client ads                                                                                                                                  |
| [x] | **2.5** Metrics and the secondary limit     | `solver.py`: `_latest` to `measure`         | Blank means pending, not zero; signed reports beat dashboards                                                                                                            |
| [x] | **2.6** Why an ad cannot run                | `solver.py`: `_blocked_by`                  | Every blocked ad gets one clear reason                                                                                                                                   |
| [x] | **2.7** Split the budget                    | `solver.py`: `solve`                        | Never exceeds an ad cap, placement cap or the budget                                                                                                                     |
| [x] | **2.8** Tests                               | `tests/test_solver.py`                      | All 37 samples match. **Written but not committed yet**                                                                                                                  |
| [x] | **2.9** Fix missing outcome values          | `solver.py`, `test_solver.py`               | 16 net-value requests have no value in the CSV. The solver treated it as $0 and ranked them wrongly. It now leaves them unfunded until 5.5 reads the value from the text |

## 3. First valid output (no AI)

- [x] **3.1 Build one row** · `main.py` · turn a solved plan into the 8 output columns, with metric statuses and source IDs
- [x] **3.2 Check a row** · `main.py` · reject a wrong column, total, status or source ID
- [x] **3.3 Run all 500** · `main.py` · write `output.csv` and one trace per request; add `--case` and `--limit`

**Done when:** a valid 500-row file exists. This is the safety net.

## 4. Media notes

- [x] **4.1 OpenAI call with cache and spend limit** · `model.py` · stops before $4.75 in total and never logs the key
- [x] **4.2 Video frames** · `model.py` · timestamped frames from ffmpeg
- [x] **4.3 ($) Describe 3 files, then all 88** · `media_notes.json` · check the Nashik address used by case_639

## 5. Special rules

Code reads repeated wording. Each rule keeps the exact sentence it came from.

- [x] **5.1 Rule format and quote check** · `rules.py` · reject a rule whose quote, number or ID is not in the source
- [x] **5.2 Minimum outcomes** · 40 requests · must not fire on the 10 audited-rate requests
- [x] **5.3 Shared caps** · for example case_82
- [x] **5.4 Fixed bookings and whole blocks** · `solver.py` · try every valid combination (case_293, case_442, case_54)
- [x] **5.5 Value per outcome from text** · the 16 requests from 2.9: 6 give it in the question (case_36), 10 in signed finance notes (case_59). Subtract any incentive, and follow requests that say to fund nothing without a positive return
- [x] **5.6 Test costs and dates** · budget and deadline fit for proposed tests (case_50, case_153)
- [x] **5.7 Router** · decide which requests need the stronger model; unknown limit notes always go there. Result: 304 ordinary, 130 handled by code, 66 need the model
- [x] **5.8 Draft 12 hand-solved cases** · `tests/hand_cases.json` · 442, 323, 642, 639, 107, 391, 61, 54, 59, 36, 82, 382
- [ ] **5.9 (you) Review the 12 cases** · about 30 minutes

## 6. AI reads the unusual rules

- [x] **6.1 Prompt and answer format** · `model.py` · strict fields, each with a quote
- [x] **6.2 ($) Run on the 12 cases** · all 12 match the drafted answers, which still need your review (5.9). Then run on all 66 creative requests; a second reading of all 500 found no missed rule
- [x] **6.3 Compare near-identical pairs** · 293/442, 638/639, 642/643, 36/532, 82/165. The 66 creative requests form 33 pairs. 32 come out as expected; case_75 is open for you to decide

## 7. AI writes the advice

- [x] **7.1 Facts for the writer** · `writer.py` · why each tempting ad lost, test results and media notes
- [x] **7.2 ($) Creative advice, comparisons and rationale** · the AI never sets an amount. Tried on 40 requests at about $0.001 each; all 500 run in 9.2
- [x] **7.3 Check the AI's answer** · reject unknown sources; keep the solver's plan if the call fails twice

## 8. Evaluator

- [x] **8.1 Independent checks** · `evaluation/main.py` · own queries, no code shared with the solver · all 500 pass
- [x] **8.2 ($) Judge creative and test claims** · one call per request · run on all 500
- [x] **8.3 Reports** · `evaluation.md` with a verdict and reason per request, and `usage_report.md` · cover the final run

## 9. Full run and submission

- [x] **9.1 ($) Run 20 mixed requests** · measure the real cost before going further
- [x] **9.2 ($) Run all 500, fix and rerun** · rows are never edited by hand · 437 PASS, 63 REVIEW, 0 FAIL
- [x] **9.3 README and dependencies** · `code/README.md`, `requirements.txt`, `.env.example`
- [x] **9.4 Package and test in a clean folder** · three upload files, scanned for the key and your email · before uploading, close the coding session and run `python package.py transcript` once more
- [ ] **9.5 (you) Submit and take the interview**

## If time runs short

Finish 2.9 and section 3 first. After that, cut in this order:

1. 8.2, the AI judge, for ordinary requests
2. The stronger model wherever code and the cheap model already agree
