"""Independent exact-rational enclosure tests for accelerated congruences.

Run: python3 -I -B check_interval_congruence_fast.py [ROUTE_DIR]
Every finite expected endpoint is calculated with Fraction.from_float.
This is a finite control of the separately written floating-point proof.
"""
from collections import Counter
from fractions import Fraction
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import random
import sys
import time

import numpy as np

HERE = Path(__file__).resolve().parent
ROUTE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parent
saved_argv = sys.argv[:]
sys.argv = [str(HERE / "w39_cert.py"), str(ROUTE)]
spec = importlib.util.spec_from_file_location("review_w39_cert", HERE / "w39_cert.py")
cert = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cert)
sys.argv = saved_argv
R, CM, dn, up = cert.R, cert.CM, cert.dn, cert.up
spec = importlib.util.spec_from_file_location("review_fast", HERE / "interval_congruence_fast.py")
fast = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fast)
right, left = fast.install(R, CM, dn, up)
counts = Counter()
rng = random.Random(20261212)


def check(group, condition):
    if not condition:
        raise AssertionError(group)
    counts[group] += 1


def rat(x):
    return Fraction.from_float(float(x))


def interval_term(lo, hi, coefficient):
    lo, hi = rat(lo)*coefficient, rat(hi)*coefficient
    return min(lo, hi), max(lo, hi)


def endpoint(out_lo, out_hi, exact_lo, exact_hi, group):
    check(group + " no NaN", not math.isnan(float(out_lo)) and not math.isnan(float(out_hi)))
    check(group + " lower", (float(out_lo) == -math.inf) or rat(out_lo) <= exact_lo)
    check(group + " upper", (float(out_hi) == math.inf) or rat(out_hi) >= exact_hi)


def expect_product(a, v, mode, result, group):
    # Three-dimensional arrays; all endpoints and fixed coefficients
    # remain exact binary64 input values throughout the rational oracle.
    batch = a.re.l.shape[0]
    rows, cols = result.re.l.shape[-2:]
    n = a.re.l.shape[-1] if mode == "right" else a.re.l.shape[-2]
    for h in range(batch):
        for i in range(rows):
            for j in range(cols):
                rl = ru = il = iu = Fraction(0)
                for k in range(n):
                    pos = (h, i, k) if mode == "right" else (h, k, j)
                    z = v[h, k, j] if mode == "right" else v[h, i, k]
                    br, bi = rat(z.real), rat(z.imag)
                    x, y = interval_term(a.re.l[pos], a.re.u[pos], br)
                    z0, z1 = interval_term(a.im.l[pos], a.im.u[pos], -bi)
                    rl += x+z0; ru += y+z1
                    x, y = interval_term(a.re.l[pos], a.re.u[pos], bi)
                    z0, z1 = interval_term(a.im.l[pos], a.im.u[pos], br)
                    il += x+z0; iu += y+z1
                endpoint(result.re.l[h, i, j], result.re.u[h, i, j], rl, ru, group + " real")
                endpoint(result.im.l[h, i, j], result.im.u[h, i, j], il, iu, group + " imaginary")


def dyadic(shape, broad=False):
    values = []
    for _ in range(math.prod(shape)):
        exponent = rng.randint(-500, 500) if broad else rng.randint(-20, 15)
        values.append(math.ldexp(rng.randint(-31, 31), exponent))
    return np.array(values, dtype=np.float64).reshape(shape)


def random_box(shape, broad=False, real_only=False):
    ar = dyadic(shape, broad); br = dyadic(shape, broad)
    ai = np.zeros(shape) if real_only else dyadic(shape, broad)
    bi = np.zeros(shape) if real_only else dyadic(shape, broad)
    return CM(R(np.minimum(ar, br), np.maximum(ar, br)),
              R(np.minimum(ai, bi), np.maximum(ai, bi)))


def product_cases():
    for n in (1, 2, 3, 4, 7, 8, 12, 24, 25, 64, 128):
        for real_only in (False, True):
            for broad in (False, True):
                a = random_box((2, 3, n), broad, real_only)
                v = dyadic((2, n, 4), broad).astype(np.complex128)
                if not real_only:
                    v += 1j*dyadic((2, n, 4), broad)
                expect_product(a, v, "right", right(a, v), "random right")
                a = random_box((2, n, 3), broad, real_only)
                v = dyadic((2, 4, n), broad).astype(np.complex128)
                if not real_only:
                    v += 1j*dyadic((2, 4, n), broad)
                expect_product(a, v, "left", left(v, a), "random left")
    for n in (24, 4096):
        a = random_box((1, 1, n))
        v = dyadic((1, n, 1)).astype(np.complex128) + 1j*dyadic((1, n, 1))
        expect_product(a, v, "right", right(a, v), "maximum length right")
        at = CM(R(np.swapaxes(a.re.l, -1, -2), np.swapaxes(a.re.u, -1, -2)),
                R(np.swapaxes(a.im.l, -1, -2), np.swapaxes(a.im.u, -1, -2)))
        vt = np.swapaxes(v, -1, -2)
        expect_product(at, vt, "left", left(vt, at), "maximum length left")


def cancellation_cases():
    patterns = [
        [2.**53, 1., -2.**53],
        [2.**900, 2.**-20, -2.**900, -2.**-21],
        [2.**-1074, -2.**-1074, 2.**-1022, -2.**-1022],
        [2.**-1000, -2.**-1000, 2.**-999, -2.**-999],
        [0., -0., 1., -1., 2.**-1074],
    ]
    for vals in patterns:
        n = len(vals)
        ar = np.array(vals, dtype=np.float64).reshape(1, 1, n)
        ai = ar[:, :, ::-1].copy()
        for point in (True, False):
            a = CM(R(ar, ar if point else np.nextafter(ar, np.inf)),
                   R(ai, ai if point else np.nextafter(ai, np.inf)))
            for scalar in (1., .5, 2.**500, 2.**-500):
                v = np.full((1, n, 1), complex(scalar, -scalar), dtype=np.complex128)
                expect_product(a, v, "right", right(a, v), "cancellation right")
                at = CM(R(np.swapaxes(a.re.l, -1, -2), np.swapaxes(a.re.u, -1, -2)),
                        R(np.swapaxes(a.im.l, -1, -2), np.swapaxes(a.im.u, -1, -2)))
                vt = np.swapaxes(v, -1, -2)
                expect_product(at, vt, "left", left(vt, at), "cancellation left")


def congruence_cases():
    for n in (4, 24):
        a = random_box((1, n, n))
        v = dyadic((1, n, n)).astype(np.complex128) + 1j*dyadic((1, n, n))
        vh = np.conj(np.swapaxes(v, -1, -2))
        result = left(vh, right(a, v))
        positions = [(i, j) for i in range(n) for j in range(n)] if n == 4 else [(0, 0), (0, 23), (23, 0), (23, 23), (5, 17), (17, 5)]
        for i, j in positions:
            rl = ru = il = iu = Fraction(0)
            for p in range(n):
                for q in range(n):
                    x, y = v[0, p, i], v[0, q, j]
                    # conj(x)*y, evaluated as exact pairs of rationals.
                    br = rat(x.real)*rat(y.real)+rat(x.imag)*rat(y.imag)
                    bi = rat(x.real)*rat(y.imag)-rat(x.imag)*rat(y.real)
                    u, w = interval_term(a.re.l[0, p, q], a.re.u[0, p, q], br)
                    u1, w1 = interval_term(a.im.l[0, p, q], a.im.u[0, p, q], -bi)
                    rl += u+u1; ru += w+w1
                    u, w = interval_term(a.re.l[0, p, q], a.re.u[0, p, q], bi)
                    u1, w1 = interval_term(a.im.l[0, p, q], a.im.u[0, p, q], br)
                    il += u+u1; iu += w+w1
            endpoint(result.re.l[0, i, j], result.re.u[0, i, j], rl, ru, "congruence real")
            endpoint(result.im.l[0, i, j], result.im.u[0, i, j], il, iu, "congruence imaginary")


def constants_and_fail_closed():
    unit = Fraction(1, 2**53)
    for n in range(1, 4097):
        gamma_n = n*unit/(1-n*unit)
        gamma_endpoint = (2*n+1)*unit/(1-(2*n+1)*unit)
        check("rational gamma bound", gamma_endpoint/(1-gamma_n) < 16*n*unit)
        check("exact stored coefficient", rat(16*n*2.**-53) == 16*n*unit)
    check("underflow allowance", rat(1e-300) > 2**20*Fraction(1, 2**1074))
    check("gradual underflow input", np.nextafter(0., 1.)*2.**500 == 2.**-574)
    for bad in (np.inf, -np.inf, np.nan, 1e308):
        a = CM(R(np.array([[[bad]]])), R(np.zeros((1, 1, 1))))
        v = np.array([[[complex(1e308, 0.)]]])
        for result in (right(a, v), left(v, a)):
            check("nonfinite whole line", np.isneginf(result.re.l).all() and np.isposinf(result.re.u).all())
    for n in (0, 4097):
        a = CM(R(np.zeros((1, 1, n))), R(np.zeros((1, 1, n))))
        try:
            right(a, np.zeros((1, n, 1), dtype=np.complex128))
        except ValueError:
            check("unsupported length rejected", True)
        else:
            raise AssertionError("unsupported length not rejected")


def performance_sample():
    # Timing is descriptive only; it is not an enclosure test.
    a = random_box((16, 24, 24))
    v = dyadic((16, 24, 24)).astype(np.complex128) + 1j*dyadic((16, 24, 24))
    vh = np.conj(np.swapaxes(v, -1, -2))
    start = time.perf_counter(); left(vh, right(a, v)); accelerated = time.perf_counter()-start
    start = time.perf_counter(); cert.cmul_left(vh, cert.cmul_right(a, v)); original = time.perf_counter()-start
    return {"batch": 16, "dimension": 24, "accelerated_seconds": accelerated,
            "reference_seconds": original, "reference_over_accelerated": original/accelerated}


if __name__ == "__main__":
    with np.errstate(all="ignore"):
        constants_and_fail_closed()
        product_cases()
        cancellation_cases()
        congruence_cases()
        timing = performance_sample()
    result = {"reviewer": "ChatGPT GPT-6 Astra Pro /root/gate_audit",
              "seed": 20261212, "numpy_version": np.__version__,
              "checks": dict(sorted(counts.items())), "total": sum(counts.values()),
              "module_sha256": hashlib.sha256((HERE/"interval_congruence_fast.py").read_bytes()).hexdigest(),
              "test_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "performance_sample": timing,
              "scope": "Exact Fraction endpoint enclosures and rounding constants. No full momentum cover or analytic spectral theorem is inferred."}
    print(json.dumps(result, indent=2))
