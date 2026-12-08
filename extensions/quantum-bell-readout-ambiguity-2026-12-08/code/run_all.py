"""Deterministic driver with STRICT checks.

Fails -- loudly and with a nonzero exit code -- on any of:
  * a missing import or any other nonzero subprocess exit;
  * a script whose assertion count differs from the expected count recorded here;
  * a missing script;
  * a total that differs from the expected total.
A reduced suite therefore cannot masquerade as a successful full pass: the expected counts
are checked per script AND in total, so dropping a script or silently losing assertions is
an error rather than a smaller "ALL PASS".
"""
import subprocess, sys, os, re, time

HERE = os.path.dirname(os.path.abspath(__file__))
# NOTE: the interpreter must be reached THROUGH the .venv symlink.  Resolving it with
# os.path.realpath() lands on a prefix whose site-packages lacks sympy, which silently
# breaks the sympy-dependent scripts.  Do not "fix" the cosmetic sys.prefix warning.
PY = os.path.join(HERE, '..', '.venv', 'bin', 'python')
OUT = os.path.join(HERE, '..', 'out')

EXPECTED = {
    'ck2.py':   (20, '2  the fourth-moment identity'),
    'ck345.py': (18, '3/4  Bell response and the exact history decoder'),
    'ck5.py':   (12, '5  the instability witness and angle robustness'),
    'ck67.py':  (18, '6  classification audit'),
    'ck7.py':   (7,  '7  precision audit'),
    'ck8.py':   (9,  '8  attribution audit'),
    'ckN.py':   (20, 'N  gates, targets, visibility, and finite-shot decoding'),
    'ckO.py':   (14, 'O  calibration constants, perturbation scope, and the Tsirelson comparison'),
    'ckP.py':   (6,  'P  the equality lattice'),
    'ckQ.py':   (20, 'Q  review claims, checked independently'),
    'ckR.py':   (11, 'R  degree law, candidate set, repaired protocol'),
    'ckS.py':   (8,  'S  final review items'),
}
EXPECTED_TOTAL = 163

def main():
    os.makedirs(OUT, exist_ok=True)
    if not os.path.exists(PY):
        print(f"FATAL: interpreter not found at {PY}"); return 2
    tot = fail = 0
    errors = []
    t0 = time.time()
    for s, (exp_n, exp_title) in EXPECTED.items():
        path = os.path.join(HERE, s)
        if not os.path.exists(path):
            errors.append(f"{s}: MISSING SCRIPT"); print(f"  {s:<10} MISSING"); continue
        r = subprocess.run([PY, path], capture_output=True, text=True)
        open(os.path.join(OUT, s.replace('.py', '.log')), 'w').write(r.stdout + r.stderr)
        m = re.search(r'(\d+) assertions, (\d+) pass, (\d+) fail', r.stdout)
        if m is None:
            errors.append(f"{s}: NO REPORT LINE (exit {r.returncode}); "
                          f"last stderr: {r.stderr.strip().splitlines()[-1] if r.stderr.strip() else '(none)'}")
            print(f"  {s:<10} NO REPORT   exit {r.returncode}")
            fail += 1
            continue
        n, p, f = (int(x) for x in m.groups())
        tot += n; fail += f
        flags = []
        if r.returncode != 0 and f == 0:
            flags.append(f"NONZERO EXIT {r.returncode} WITH NO FAILED ASSERTION")
        if n != exp_n:
            flags.append(f"COUNT MISMATCH: expected {exp_n}, got {n}")
        if exp_title not in r.stdout:
            flags.append("TITLE MISMATCH")
        if flags:
            errors.append(f"{s}: " + "; ".join(flags))
        print(f"  {s:<10} {n:>3} assertions  {p:>3} pass  {f:>3} fail   exit {r.returncode}"
              + ("   <<< " + "; ".join(flags) if flags else ""))
    print(f"\nTOTAL assertions: {tot}   pass {tot-fail}   fail {fail}   ({time.time()-t0:.1f}s)")
    if tot != EXPECTED_TOTAL:
        errors.append(f"TOTAL MISMATCH: expected {EXPECTED_TOTAL} assertions, got {tot}")
    if errors:
        print("\nSUITE: FAILED")
        for e in errors: print("  ! " + e)
        return 1
    if fail:
        print("\nSUITE: FAILED -- " + str(fail) + " assertion failures")
        return 1
    print(f"SUITE: ALL PASS ({tot}/{EXPECTED_TOTAL} expected assertions, "
          f"{len(EXPECTED)}/{len(EXPECTED)} scripts)")
    return 0

if __name__ == '__main__':
    sys.exit(main())
