# AgentWorkReviewer for GenLayer

AgentWorkReviewer is an original GenLayer Intelligent Contract that acts as a quality gate for agent work. Validators score an agent's output against stated criteria, agree on PASS or REVISE, and store the result on-chain.

- Website: https://kimmi99.github.io/agentwork-reviewer-genlayer/
- Contract: `agentwork_reviewer.py`
- Builder video: https://x.com/kimmi_id/status/2132372701876809782
- Portal agent: 3376

## How it works

1. `review_work(task, output, criteria)` rejects any field shorter than 10 characters.
2. `gl.nondet.exec_prompt(...)` scores the output from 0 to 100 against the criteria and returns PASS or REVISE with feedback.
3. `gl.eq_principle.prompt_comparative(...)` requires validators to agree on the grade, keep scores within 15 points, and identify the same main strength or gap.
4. Contract state stores the latest task, score, grade and feedback, plus total/pass/revise counters.

## Methods

- Constructor: `__init__(name: str)`
- Write: `review_work(task: str, output: str, criteria: str) -> str`
- View: `get_summary() -> str`
- View: `get_last_review() -> str`

## Try it

Open the website to prepare the arguments (the example reviews my real agent 3376 setup against its criteria), deploy `agentwork_reviewer.py` in GenLayer Studio with a name such as `AgentWorkReviewer`, call `review_work`, then read `get_summary` and `get_last_review`.
