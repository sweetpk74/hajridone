# HajriDone — the agent that finishes payday

Future AGI Hacks (Geek Room × Future AGI) · Team Gridline Builders
Track 01: **Best agent for a real job** ($500) + overall ($1,500 / $1,000)
Problem: Real business problems. Submit by 7 Jan 2027, 11:59 PM IST.

## One line
A contractor taps attendance; the agent finishes the whole payday job —
verify rates, compute pay, deduct advances, run guardrail evals, write the
payment sheet — and if you stop it halfway, it resumes from its checkpoint
without double-counting a single rupee.

## Why this wins the track test
Track test: "Judges give it a new task live, then stop it halfway. You win
if it still finishes the job." HajriDone is built exactly for that:
- Every step checkpoints to local storage with an idempotency key
  (`runId:workerId`), so a resumed run can never pay twice.
- Close the page mid-job, reopen: it offers Resume, repeats no step.
- Guardrails: a missing rate stops the job and asks — the agent never
  invents a number. Absent = Rs 0, always.

## Future AGI integration
- Every run emits a step trace + guardrail evals (totals_match,
  no_double_count, absent_zero, no_invented_rate), shown in-app.
- `evals.py` runs the same eval suite headlessly and, when
  `FI_API_KEY`/`FI_SECRET_KEY` are set (free Future AGI Cloud account),
  exports the run to Future AGI for tracing/evaluation. Without keys it
  runs fully locally — $0 either way.
- Omega: the job loop (plan → step → checkpoint → resume) follows the
  Omega long-running agent pattern; the demo runs dependency-free so
  judges can try it on a phone with no signup and no key.

## Run it
Open `index.html` in any browser. Demo crew is preloaded; add your own
workers, change attendance/advances, press **Run agent**, then
**Stop it halfway**, then **Resume**.

## Evals
```
python3 evals.py
```
Runs 6 scenarios (normal day, half day, absent, advance > earned,
stop-and-resume, missing rate) and prints pass/fail per eval.

## Built during the hackathon
Built from 29 Dec 2026 for Future AGI Hacks. Nothing reused from before
15 Dec except the team's general experience with contractor workflows.
