"""Regression for PR #381's frozen-alias certificate repair.

Run from a checkout:
  python3 -I along_certified_constants/regression_fixed_alias.py ROUTE_DIR
Optional --historical-certifier PATH reproduces the original defect against
the exact old Git blob; obtain it from commit 0ae32e7b874cee486488de96dfae989af05de275.
This finite regression is not a complete momentum-cover certificate.
"""
import argparse
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import sys
import types

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[variable] = "1"
import numpy as np
import mpmath as mp

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("route", nargs="?", default=str(HERE.parent))
parser.add_argument("--historical-certifier")
parser.add_argument("--output", default=str(HERE / "fixed_alias_regression.json"))
args = parser.parse_args()
ROUTE = Path(args.route).resolve()
sys.argv = [str(HERE / "w39_cert.py"), str(ROUTE)]


def load(path, name, text=None):
    module = types.ModuleType(name)
    module.__file__ = str(path)
    exec(compile(path.read_text() if text is None else text, str(path), "exec"), module.__dict__)
    return module


fixed = load(HERE / "w39_cert.py", "fixed_alias_certifier")
audit = json.loads((HERE / "alias_accepted_audit.json").read_text())
lo = np.array([record["lo"] for record in audit["records"]])
hi = np.array([record["hi"] for record in audit["records"]])
assert len(lo) == 26
historical_reproduced = False
if args.historical_certifier:
    path = Path(args.historical_certifier).resolve()
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == "63dc7611848195ef9304c0438efef435c2781e5da99953d763ad822dcfeb28b5"
    old_text = raw.decode()
    marker = "    inS = np.zeros(cen.shape, bool);"
    assert old_text.count(marker) == 1
    old_text = old_text.replace(marker, "    lev.review_aliases = Sidx.copy()\n" + marker)
    old = load(path, "historical_alias_certifier", old_text)
    lev = old.Level(1)
    lev.NS = 4
    old.kprime(lev, .15, old.coarse_A(lo, hi))
    box_aliases = lev.review_aliases.copy()
    point = (lo + hi) / 2
    old.kprime(lev, .15, old.coarse_A(point, point))
    point_aliases = lev.review_aliases.copy()
    mismatches = np.any(np.sort(box_aliases, axis=1) != np.sort(point_aliases, axis=1), axis=1)
    assert mismatches.all()
    old_passed, old_info = old.box_test(lev, .15, lo, hi)
    assert old_passed.all()
    assert int((old_info["mv"] & ~old_info["direct"]).sum()) == 18
    historical_reproduced = True

mp.mp.dps = 80
trig_samples = 0
cases = [(-8., 8.), (-1., 2.), (0., 0.), (float(np.pi), float(np.pi)), (-8.1, 8.1)]
cases += [(float(x), float(x + .0001)) for x in np.linspace(-7.9, 7.9, 101)]
for lower, upper in cases:
    for function, reference in ((fixed.rsin, mp.sin), (fixed.rcos, mp.cos)):
        result = function(fixed.R(lower, upper))
        for point in (lower, (lower + upper) / 2, upper):
            value = reference(mp.mpf(float(point)))
            assert mp.mpf(float(result.l)) <= value <= mp.mpf(float(result.u))
            trig_samples += 1

lev = fixed.Level(1)
lev.NS = 4
calls = []
original = fixed.kprime


def logged(*positional, **keywords):
    result = original(*positional, **keywords)
    if keywords.get("return_aliases"):
        calls.append(result[3].copy())
    elif keywords.get("aliases") is not None:
        calls.append(keywords["aliases"].copy())
    return result


fixed.kprime = logged
mu = float(fixed.rational_interval(Fraction(3, 20)).u)
assert Fraction.from_float(mu) >= Fraction(3, 20)
accepted, info = fixed.box_test(lev, mu, lo, hi)
assert len(calls) == 2 and np.array_equal(calls[0], calls[1])
assert accepted.all()
point = (lo + hi) / 2
_, _, _, aliases = original(lev, mu, fixed.coarse_A(lo, hi), return_aliases=True)
one, _, _ = original(lev, mu, fixed.coarse_A(point, point), aliases=aliases)
two, _, _ = original(lev, mu, fixed.coarse_A(point, point), aliases=aliases.copy())
assert np.array_equal(one.re.l, two.re.l) and np.array_equal(one.im.u, two.im.u)

receipt = {
    "original_input_commit": "0ae32e7b874cee486488de96dfae989af05de275",
    "original_certifier_git_blob": "c2471778594ba4b186cefc31793b552ff4c1b295",
    "original_certifier_sha256": "63dc7611848195ef9304c0438efef435c2781e5da99953d763ad822dcfeb28b5",
    "original_meanvalue_alias_mismatches": 26,
    "original_meanvalue_only_mismatches": 18,
    "historical_defect_reproduced_in_this_run": historical_reproduced,
    "fixed_boxes_passed": int(accepted.sum()),
    "frozen_alias_calls_identical": True,
    "point_frozen_replay_identical": True,
    "requested_mu_exact": "3/20",
    "threshold_rounded_up": True,
    "high_precision_diagnostic_samples": trig_samples,
    "high_precision_diagnostics_are_not_the_trigonometric_proof": True,
    "complete_cover_certified": False,
    "proof_basis": "Rational Taylor and rounding envelope; exact double-angle identities; rational Machin pi; frozen Schur-complement aliases; separately reviewed endpoint-dot error bound.",
    "sha256": {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in (
        HERE / "w39_cert.py", HERE / "rigorous_trig.py", HERE / "interval_congruence_fast.py",
        HERE / "alias_accepted_audit.json", Path(__file__).resolve())},
    "imported_interval_source_sha256": hashlib.sha256((ROUTE / "blocked_art_uniform_safe/w26_ivl_w11.py").read_bytes()).hexdigest(),
}
Path(args.output).write_text(json.dumps(receipt, indent=2) + "\n")
print(json.dumps(receipt), flush=True)
