"""Serial, outcome-independent remainder of the frozen development contract.

No numerical work occurs here. Every scientific subprocess is admitted and
charged by run.py; any failure stops the queue. Preparation/supervisor overhead
is covered by the ledger's conservative 60-second allowance.
"""
import subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
jobs=[
    ('cadence-r25-G',220,False,'worker.py','episode','--context','D0','--mode','G'),
    ('cadence-r5-full',900,False,'worker.py','episode','--context','D0','--prefix','5','--budget-mode','query'),
    ('cadence-r5-capped',260,False,'worker.py','episode','--context','D0','--prefix','5','--budget-mode','episode'),
    ('privileged-P',250,False,'worker.py','episode','--context','D2'),
    ('privileged-E',300,False,'worker.py','episode','--context','D2','--selector','E'),
    ('privileged-J',300,False,'worker.py','episode','--context','D2','--selector','J'),
    ('guided-source-audit',60,True,'guided_audit.py'),
    ('prefix-alignment-audit',60,True,'prefix_alignment_audit.py'),
    ('independent-audit',150,True,'audit.py'),
    ('diagnostics',100,True,'diagnostics.py'),
    ('summary',30,True,'summarize.py'),
    ('prospective-cost-design',30,True,'proposal.py'),
    ('figures',30,True,'plot.py'),
]
for label,cpu,audit,worker,*args in jobs:
    print('NEXT PRESPECIFIED JOB',label,flush=True)
    cmd=[sys.executable,str(ROOT/'scripts/integrated/run.py'),'--label',label,'--cpu',str(cpu)]
    if audit:cmd.append('--audit')
    cmd.extend([worker,*args])
    result=subprocess.run(cmd,cwd=ROOT)
    if result.returncode:
        print('QUEUE STOPPED; preserve records and inspect correctness/resources',label,result.returncode,flush=True)
        raise SystemExit(result.returncode)
print('PRESPECIFIED DEVELOPMENT QUEUE COMPLETE; NO CAMPAIGN EXECUTION',flush=True)
