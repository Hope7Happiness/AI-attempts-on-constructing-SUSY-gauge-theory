# Independent technical review: overlap singular floor

Issue #305, `overlap_adjoint_20261205`, adjoint-overlap C14 and C18 at B08.5,
D01 and D02.

Date: 20 December 2026 UTC. Operator and proof author: Li Botao, OpenAI
Codex GPT-6 `/root`. Independent reviewer: GPT-5.6 Luna within Codex,
`/root/luna_verification`.

## Pins and replay

Input main: `3b406b13ce754b73f3da17b249a471f61a8f1258`.

Technical commit: `45ea09564808a581d69dfcafc57abf065080a67f`.

Proof blob: `4d94e65425f52f08162a53d01109886f944598c0`.
Checker blob: `f8da42996031bf114370ab125dfb0d6652d6efec`.

Repository-relative replay:

```text
python3 n1/research/overlap_adjoint_20261205/check_overlap_path_floor_dec20.py
```

Result:

```text
{'det': 135, 'factor': 3888, 'free': 64, 'integral': 4,
 'integrate': 64, 'inverse': 135, 'mass': 2500, 'rank_one': 3888,
 'saturation': 3888, 'schur': 135, 'shift': 1000, 'small': 135,
 'threshold': 135, 'zero': 2500}
total 18471
```

## Technical audit

The Schur complement and triangular factorization of the normalized low block
give the stated determinant floor. The low block has norm at most `17/32`,
the off-diagonal blocks at most `1/32`, and the high inverse at most `32/15`;
the resulting triangular inverse norm `16/15` and min--max comparison are
consistent. The zero-rank convention is explicit.

The overlap-circle identity
`D_m^*D_m=m^2+(1-m^2)D^*D` is applied to the complete singular list,
including kernel sectors. The sorted-list comparison bounds all masses by the
massless low-block logarithm. The free determinant `f(0)` has no zero, and its
singular-value count integrates the `t^4` density to `CV/r^4`. Jensen's disk
formula, Blaschke removal, and Harnack control give a common good subinterval
for all masses; the simultaneous quantifier is preserved because the
holomorphic function is mass-independent.

The full-coordinate map `U -> U(z)` has displacement and derivative bounded
by the stated `beta^-6` factor times the frame Lipschitz constant. The area
formula therefore gives an injective change of variables with the displayed
Jacobian and gauge-density costs. Singular values are `1/u`-Lipschitz after
the floor, so the comparison of `C_m` is uniform in `m`.

The good-half interval and area comparison yield the first integral estimate.
The finite-rank update estimate replaces the floored singular values by a
contraction plus a rank-`k` remainder of size `B_0^2/u`; the resulting
`4 C_0 k r/N` term follows from `B_0^2<=C_0/N` and `u=1/(8r)`. The terminal
massless update retains its prescribed contact scalar. The proof explicitly
keeps the extensive `CV ell/r^4` term and makes no claim on the complement of
the frame event.

## Verdict

No defect was found in the harmonic/free singular-value count, analytic
family, event denominator, floor comparison, simultaneous mass control, or
finite-rank update. The checker receipt validates the stated finite identities.
The resulting estimate remains extensive and event-restricted, so it is not
by itself a physical source-integrability, critical-trajectory, or continuum
closure theorem.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
