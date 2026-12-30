# HajriDone — the agent that finishes payday

Future AGI Hacks (Geek Room × Future AGI) · Team Gridline Builders
Track 01: **Best agent for a real job** ($500) + overall ($1,500 / $1,000)
Problem: Real business problems. Submit by 7 Jan 2027, 11:59 PM IST
(23:29 PKT).

**Live demo (v10, no signup, phone-first):**
https://sweetpk74.github.io/hajridone/?v=10

## One line
A contractor taps attendance; the agent finishes the whole payday job —
verify rates, compute pay, deduct advances, carry leftover udhaar
forward, run guardrail evals, write the payment sheet — and if you stop
it halfway, it resumes from its checkpoint without double-counting a
single rupee.

## Why this wins the track test
Track test: "Judges give it a new task live, then stop it halfway. You win
if it still finishes the job." HajriDone is built exactly for that:
- Every step checkpoints to local storage with an idempotency key
  (`runId:workerId`), so a resumed run can never pay twice.
- Close the page mid-job, reopen: it offers Resume, repeats no step.
- Guardrails: a missing/invalid rate stops the job and asks — the agent
  never invents a number. Absent = Rs 0, always. Pay never goes below
  Rs 0; leftover advance carries forward as udhaar and never reduces
  another worker's money.

## What the app does (v10)
Four tabs — Dashboard, Crew, Payday, Sheet — in English and Roman Urdu
(two-button toggle, choice remembered, on-screen messages re-translate
when you switch):
- Present / Half / Absent taps update pay instantly; add/edit/delete
  workers, search, duplicate-name warning, optional phone (tap to call),
  overtime hours at their own rate.
- Date history: each day saved separately, weekly/monthly totals count
  only days actually marked (unmarked days show Rs 0 and are excluded).
- Advance ledger (udhaar khata) per worker: taken, deducted, remaining.
- Paid marking with a confirmation dialog (date, workers, total), PAID
  badge and lock, double-pay protection, one-tap unlock from Crew.
- Payment sheet: Copy, WhatsApp share, print/PDF-friendly view.
- Backup export/import file. Data is saved only on the user's phone;
  nothing is sent anywhere. No signup, no payment.

## Future AGI integration
- Every run emits a step trace + guardrail evals (totals_match,
  no_double_count, absent_zero, no_invented_rate).
- `evals.py` runs the same eval suite headlessly — **6/6 scenarios pass**
  (normal day, half day/absent udhaar, all absent, advance > earned,
  stop-and-resume, missing rate) — and, when `FI_API_KEY`/`FI_SECRET_KEY`
  are set (free Future AGI Cloud account), exports the run to Future AGI
  for tracing/evaluation (evaluate / guard / observe). Without keys it
  runs fully locally — $0 either way. Cloud workspace key is awaited;
  local evals are the current proof.
- Omega: the job loop (plan → step → checkpoint → resume) follows the
  Omega long-running agent pattern; the demo runs dependency-free so
  judges can try it on a phone with no signup and no key.

## Run it
Open the live demo above, or `index.html` in any browser. Demo crew is
preloaded; add your own workers, change attendance/advances, press
**Run agent**, then **Stop it halfway**, then **Resume**.

## Evals
```
python3 evals.py
```
Runs 6 scenarios and prints pass/fail per eval. Latest run 31 Dec 2026:
6/6 passed.

## Built during the hackathon
Built from 29 Dec 2026 for Future AGI Hacks. Nothing reused from before
15 Dec except the team's general experience with contractor workflows.
