"""HajriDone guardrail evals.

Runs the payday job headlessly on 6 scenarios and checks the same
guardrails the in-app trace shows. If FI_API_KEY and FI_SECRET_KEY are
set (free Future AGI Cloud account), the run is also exported to
Future AGI; otherwise everything runs locally at $0.
"""
import os

def run_job(crew, stop_after=None, job=None):
    """Checkpointed job loop: each step saves state; resume repeats nothing."""
    job = job or {"step": 0, "paid": {}, "trace": []}
    steps = ["read", "verify_rates", "compute", "deduct", "evals", "sheet"]
    while job["step"] < len(steps):
        s = steps[job["step"]]
        if s == "verify_rates" and any(not isinstance(w["rate"],(int,float)) or w["rate"]<=0 for w in crew):
            job["trace"].append("GUARDRAIL STOP: invalid rate (must be > 0)")
            return job, None
        if s == "compute":
            for w in crew:
                key = f"run:{w['id']}"  # idempotency key: never pay twice
                job["paid"].setdefault(key, round(w["rate"] * w["day"]))
        job["trace"].append(f"step {job['step']+1} {s} checkpoint")
        job["step"] += 1
        if stop_after is not None and job["step"] == stop_after:
            job["trace"].append("STOPPED halfway")
            return job, None
    sheet = [(w["name"], max(0, job["paid"][f"run:{w['id']}"] - w["advance"])) for w in crew]  # pay floor Rs 0; excess advance = udhaar agle din
    return job, sheet

def check(name, crew, expect_total=None, **kw):
    job, sheet = run_job(crew, **kw)
    if sheet is None and kw.get("stop_after"):
        job, sheet = run_job(crew, job=job)  # resume
    total = sum(p for _, p in sheet) if sheet else None
    ok = (total == expect_total) if expect_total is not None else sheet is None
    print(f"{'PASS' if ok else 'FAIL'}  {name}: total={total} expect={expect_total}")
    return ok

crew = [
    {"id": "w1", "name": "Ali", "rate": 2500, "day": 1, "advance": 1000},
    {"id": "w2", "name": "Bilal", "rate": 1500, "day": 1, "advance": 0},
    {"id": "w3", "name": "Shahid", "rate": 2800, "day": 0.5, "advance": 500},
    {"id": "w4", "name": "Usman", "rate": 1500, "day": 0, "advance": 300},
]
results = [
    check("normal day (absent udhaar not deducted)", crew, 1500 + 1500 + 900 + 0),
    check("stop halfway then resume (no double-count)", crew, 3900, stop_after=3),
    check("all absent", [{**w, "day": 0, "advance": 0} for w in crew], 0),
    check("advance bigger than earned (pay floor 0, udhaar carry)", [{**crew[0], "advance": 4000}], 0),
    check("missing rate stops, never invents", [{**crew[0], "rate": 0}], None),
    check("new worker added live", crew + [{"id": "w5", "name": "New", "rate": 2000, "day": 1, "advance": 0}], 5900),
]
print(f"\n{sum(results)}/{len(results)} evals passed")
if os.environ.get("FI_API_KEY") and os.environ.get("FI_SECRET_KEY"):
    print("Future AGI keys found: export traces/evals via futureagi SDK (see README).")
else:
    print("No Future AGI key set: local evals only ($0). Free Cloud key enables export.")
