# Topic 7 — Final Project Report

## Objective
Implement and compare reactive, goal-based, autonomous, and multi-agent architectures in one shared grid-world environment.

## Environment and method
The environment includes keys, locked doors, parcel delivery, limited energy, and deterministic sensor/tool faults. Three seeded scenarios are evaluated with 10 repetitions per agent per seed, for 120 benchmark runs total.

## Implementations
- Reactive: chooses actions from current percepts without a persistent full plan.
- Goal-based: plans for an explicit goal and executes the plan.
- Autonomous: critiques execution and replans after changes within a bounded retry budget.
- Multi-agent: Scout, Planner, and Actor exchange explicit messages.

## Results
Recorded local benchmark: reactive 0% success; goal-based 100%; autonomous 100%; multi-agent 100%. Multi-agent recovered from all injected faults in seeds 2 and 3. Fault-recovery values are null when no faults were encountered. The changed-goal demonstration completed delivery successfully in 19 steps with one replan. All six automated tests passed in the user's Python 3.11.6 Windows environment.

## Interpretation
The results illustrate the limitations of a purely reactive policy for a task requiring a key-before-door sequence and demonstrate successful planning, replanning, and role separation in the supplied deterministic scenarios.

## Limitations
The agents are deterministic Python policies, not LLM/API-powered systems. USD 0/task reflects no external model API usage, not an estimate of production infrastructure cost. The benchmark is small and deterministic; results should not be generalized beyond this environment.
