"""Прогон ECOM1 на Claude-backend. Usage: uv run python claude_run.py t01 [t02 ...]
Без аргументов — все trials. Сабмитит run, печатает score + per-trial detail."""
import os, sys, textwrap
from bitgn.harness_connect import HarnessServiceClientSync
from bitgn.harness_pb2 import (GetBenchmarkRequest, StartRunRequest, StartTrialRequest,
                               EndTrialRequest, StatusRequest, SubmitRunRequest, TRIAL_STATE_DONE)
from claude_agent import run_agent_claude

URL=os.getenv("BITGN_HOST","https://api.bitgn.com"); KEY=os.environ["BITGN_API_KEY"]; BENCH=os.getenv("BENCH_ID","bitgn/ecom1-dev")
flt=set(sys.argv[1:])
c=HarnessServiceClientSync(URL)
print("status:",c.status(StatusRequest()))
RUN_NAME=os.getenv("RUN_NAME") or ("ClaudiaKerman-Enox " + (os.getenv("CLAUDE_MODEL","sonnet")) + ("+defeater" if os.getenv("SCHEMA_CRYST")=="1" else "+grounding" if os.getenv("POLICY_AUGMENT")=="1" else " baseline"))
run=c.start_run(StartRunRequest(name=RUN_NAME,benchmark_id=BENCH,api_key=KEY))
print("run name:",RUN_NAME)
print(f"run {run.run_id}, {len(run.trial_ids)} trials; filter={flt or 'ALL'}")
for tid in run.trial_ids:
    t=c.start_trial(StartTrialRequest(trial_id=tid))
    if flt and t.task_id not in flt:
        continue
    print(f"\n{'='*25} {t.task_id} {'='*25}\n{t.instruction[:300]}")
    try:
        r=run_agent_claude(t.harness_url,t.instruction); print("  ->",r)
    except Exception as e:
        print("  AGENT ERROR:",e)
    c.end_trial(EndTrialRequest(trial_id=t.trial_id))
print(f"\n>>> submitting run <<<")
res=c.submit_run(SubmitRunRequest(run_id=run.run_id,force=True))
if res.score_available:
    print(f"FINAL SCORE: {res.score:.2f}")
    for t in res.trials:
        if t.state!=TRIAL_STATE_DONE: continue
        det="\n"+textwrap.indent("\n".join(t.score_detail),"   ")
        print(f"- {t.task_id}: {t.score:.2f}{det}")
else:
    print("score sealed (not available)")
