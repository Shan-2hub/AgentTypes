# Topic 7 — Agent Types

A deterministic Python grid-world comparison of four agent architectures: reactive, goal-based, autonomous, and multi-agent.

## Architectures
- **Reactive:** selects actions from the current percept without a full plan.
- **Goal-based:** computes and executes a plan for an explicit goal.
- **Autonomous:** monitors execution, critiques state changes, and replans within a bounded retry budget.
- **Multi-agent:** separates Scout, Planner, and Actor roles with explicit message passing.

## Environment
Shared grid-world with keys, locked doors, limited energy, parcel delivery, and deterministic sensor/tool faults. Three seeded scenarios are used.

## Setup
Python 3.11+; pytest 8.3.5 is the only third-party dependency.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run
```powershell
python a1_reactive.py
python a2_goal.py
python a3_autonomous.py
python a4_multi.py
python changed_goal_demo.py
python compare.py
python -m pytest -v
python -m compileall -q .
```

## Recorded validation
Local Windows run: 6/6 automated tests passed. Benchmark: 120 runs (4 agents × 3 seeds × 10 repetitions). Reactive success was 0%; goal-based, autonomous, and multi-agent success was 100% in the supplied scenarios. Multi-agent recovered from all injected faults in seeds 2 and 3. Changed-goal demo completed successfully in 19 steps with one replan.

## Limitations
These are deterministic local Python policies and role-based components, not LLM/API-powered agents. USD 0/task means no external model API calls were made; it is not a production cost estimate. Results apply to this small deterministic benchmark only.

See `REPORT.md` and `Topic7_Agent_Types_Report.pdf` for the report. `outputs/` and `traces/` contain benchmark outputs and structured JSON traces.