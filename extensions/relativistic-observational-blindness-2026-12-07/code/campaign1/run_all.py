#!/usr/bin/env python3
"""Run every checkpoint script in order and summarise. Paths resolve against THIS file's
directory, so the runner works from any working directory."""
import subprocess, sys, os, re, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PY   = os.path.join(ROOT, ".venv", "bin", "python")
if not os.path.exists(PY): PY = sys.executable
ORDER = ["cpA.py","cpB.py","cpB2.py","cpCD1.py","cpD.py","cpE.py","cpEG.py","cpFGH.py"]
missing = [s for s in ORDER if not os.path.exists(os.path.join(HERE,s))]
if missing: print("MISSING SCRIPTS:", missing); sys.exit(2)
tot_p = tot_f = 0; fails = []; t0 = time.time()
for s in ORDER:
    r = subprocess.run([PY, os.path.join(HERE,s)], capture_output=True, text=True,
                       cwd=HERE)
    out = r.stdout + r.stderr
    p = len(re.findall(r"^\s*\[PASS\]", out, re.M)); f = len(re.findall(r"^\s*\[FAIL\]", out, re.M))
    tot_p += p; tot_f += f
    print(f"{s:<12} pass {p:>3}  fail {f:>3}  exit {r.returncode}")
    if f or r.returncode != 0:
        fails.append(s)
        for line in out.splitlines():
            if line.strip().startswith("[FAIL]"): print("     ", line.strip()[:200])
print("-"*60)
print(f"TOTAL assertions: {tot_p+tot_f}   pass {tot_p}   fail {tot_f}   "
      f"({time.time()-t0:.1f}s)")
print("SUITE: " + ("ALL PASS" if tot_f == 0 and not fails else f"FAILURES in {fails}"))
sys.exit(0 if tot_f == 0 and not fails else 1)
