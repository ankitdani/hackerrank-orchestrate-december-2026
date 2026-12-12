# Campaign budget agent: architecture

Status: approved design, not built yet.

The agent reads 500 marketing requests and writes one funding plan for each. **Code sets every dollar amount. The model reads unusual rules and writes the advice.**

## System diagram

```mermaid
flowchart TD
  subgraph IN["Inputs (read-only)"]
    REQ["marketing_requests.csv<br/>500 requests"]
    DB["8 SQLite files<br/>and campaign briefs"]
    MEDIA["88 images and videos"]
  end

  subgraph AGENT["Agent: the same steps for every request"]
    TOOLS["tools.py<br/>Fetch evidence, hide anything after as_of"]
    ROUTE{"rules.py<br/>Which kind of request?"}
    A["A. Ordinary<br/>304 requests"]
    B["B. Repeated wording<br/>130 requests, parsed by code"]
    C["C. Creative or unusual<br/>66 requests, read by gpt-6.2-sol"]
    LUNA["gpt-6-luna<br/>Second reading of all 500"]
    CHECK["rules.py<br/>Check quotes, numbers and IDs"]
    SOLVE["solver.py<br/>Choose ads and set amounts"]
    WRITE["gpt-6-luna<br/>Creative advice, tests, rationale"]
    VALID["main.py<br/>Build and validate the row"]
  end

  NOTES["media_notes.json<br/>One description per file, made once"]

  subgraph OUT["Outputs"]
    CSV["output.csv"]
    TRACE["traces/<br/>One per request"]
  end

  subgraph EVAL["Evaluator: separate code and SQL"]
    RECHECK["Recompute metrics, caps,<br/>budgets, dates and citations"]
    JUDGE["gpt-6-luna<br/>Judge creative and test claims"]
    REPORT["evaluation.md<br/>usage_report.md"]
  end

  REQ --> TOOLS
  DB --> TOOLS
  MEDIA -->|gpt-6-luna| NOTES
  TOOLS --> ROUTE
  ROUTE --> A
  ROUTE --> B
  ROUTE --> C
  TOOLS --> LUNA
  NOTES --> C
  A --> CHECK
  B --> CHECK
  C --> CHECK
  LUNA -->|flags missed rules| CHECK
  CHECK --> SOLVE
  SOLVE --> WRITE
  NOTES --> WRITE
  WRITE --> VALID
  VALID --> CSV
  VALID --> TRACE
  CSV --> RECHECK
  TRACE --> RECHECK
  DB --> RECHECK
  RECHECK --> JUDGE
  JUDGE --> REPORT

  classDef model fill:#fde68a,stroke:#b45309,color:#111827
  classDef code fill:#bfdbfe,stroke:#1d4ed8,color:#111827
  class C,LUNA,WRITE,JUDGE model
  class TOOLS,ROUTE,A,B,CHECK,SOLVE,VALID,RECHECK code
```

Yellow steps use an OpenAI model. Blue steps are plain code. The request counts are estimates until the router is built.

## How the solver sets amounts

```mermaid
flowchart TD
  S1["Keep eligible placements only"] --> S2["Take the latest usable report by as_of<br/>Signed beats dashboard, blank means pending"]
  S2 --> S3["Drop ads that are pending, have no outcomes<br/>or fail the secondary limit"]
  S3 --> S4{"Fixed bookings?"}
  S4 -->|No| S5["Rank by the client's objective<br/>Fund from the top, up to each cap"]
  S4 -->|Yes| S6["Try every valid combination<br/>Keep the best"]
  S5 --> S7["Leave the rest unallocated"]
  S6 --> S7
```

The ordinary path matched all 37 sample allocations in a read-only test. The fixed-booking path has no worked samples, so it will be checked against hand-solved cases.

## Who decides what

| Code | Model |
|---|---|
| Cutoff dates, eligibility and caps | What an unusual rule or limit note means |
| Metrics and their status | Whether a creative shows a required detail |
| Which ads are funded, and how much | What to keep, edit or test next |
| Test cost, budget fit and timing | Wording of findings and rationale |

## When something goes wrong

| Problem | What happens |
|---|---|
| A rule's quote, number or ID does not check out | Rejected and retried once, then flagged for review |
| The model's advice call fails twice | The solver's amounts are kept with template text, and the case is marked failed |
| Total OpenAI spend reaches $4.75 | The run stops; saved responses are reused next time |
| A row fails validation | The code or prompt is fixed and rerun; rows are never edited by hand |
