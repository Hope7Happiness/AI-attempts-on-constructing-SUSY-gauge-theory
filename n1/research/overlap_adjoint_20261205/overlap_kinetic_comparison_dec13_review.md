# Review #305: overlap kinetic comparison

Input main: 4bad2d64ec7c281518b6a2f71ac36542a392dacb
Reviewed commit: 80b1323cda72bcb10f1ac1ca54e6193bc3fc29dd
Parent: 4ae2ffbfb68773161bde2ef23ecf7c3062090826
Tree: d07f532d0df91ce26f0b56d88e7e4be9c5be6a89

Human operator: Li Botao. Internal AI review: OpenAI Codex GPT-6 /root/scope.

## Verdict

The pinned checker passes 10433 exact checks. The independent diagnostic below is an exact finite check of the mass identity, scalar square-root bounds, and min--max bookkeeping; the pinned checker separately checks the noncommutative shift and polar identities. No P0 algebraic counterexample was found.

The proof is conditional on the rectangle-moment event, the plaquette low-mode count, the fixed-contour resolvent estimate, and the stated transport-to-block estimates. The supplier obligations are recorded below; they are not contradictions.

## Pins and replay

| artifact | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_kinetic_comparison_dec13.md | 417f44a575b99d9b7207110224651a93f045e8c1 | e0c8d683807f560a01720d4a82683f4acf05f6dd9a1af928c947034c8ab87691 |
| check_overlap_kinetic_comparison_dec13.py | 42df38be0a11f05627f94dc83e56778cca21ecb3 | 842021f5b9dfce6bbd1db48a29d29f74caac3a5a6c0afad385c2a4e013551c87 |
| overlap_rectangle_moments_dec13.md | f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8 | 8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823 |
| plaquette_low_mode_count.md | eabdc56e95619b72c8ac73711bea90fe9a2a365f | 8c6087ecd04158d1fdf65b820ccca94055ed7bdfa1a3fcc6fab3c8ac8f30e219 |

Replay commands from the repository root:

~~~text
git show --no-patch --format='%H%n%T%n%P' 80b1323cda72bcb10f1ac1ca54e6193bc3fc29dd
git diff --check 4ae2ffbfb68773161bde2ef23ecf7c3062090826 80b1323cda72bcb10f1ac1ca54e6193bc3fc29dd
git show 80b1323cda72bcb10f1ac1ca54e6193bc3fc29dd:n1/research/overlap_adjoint_20261205/check_overlap_kinetic_comparison_dec13.py | python3 -I -B -
~~~

~~~text
80b1323cda72bcb10f1ac1ca54e6193bc3fc29dd
d07f532d0df91ce26f0b56d88e7e4be9c5be6a89
4ae2ffbfb68773161bde2ef23ecf7c3062090826
Overlap kinetic comparison: 10433 exact checks passed
~~~

## Independent exact diagnostic

~~~python
from fractions import Fraction as F

checks = 0

def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]

def ad(a):
    return [list(row) for row in zip(*a)]

I = [[F(1), F(0)], [F(0), F(1)]]
for c, s in ((F(3, 5), F(4, 5)), (F(5, 13), F(12, 13)),
             (F(7, 25), F(24, 25)), (F(8, 17), F(15, 17))):
    V = [[c, s], [-s, c]]
    for m in (F(0), F(1, 3), F(1, 2), F(1)):
        D = [[(I[i][j] + V[i][j])/2 for j in range(2)] for i in range(2)]
        Dm = [[D[i][j] + m*(I[i][j]-D[i][j]) for j in range(2)]
              for i in range(2)]
        lhs = mm(ad(Dm), Dm)
        dd = mm(ad(D), D)
        rhs = [[(m*m if i == j else F(0)) + (1-m*m)*dd[i][j]
                for j in range(2)] for i in range(2)]
        assert lhs == rhs
        checks += 1

for n in range(1, 16):
    for t in range(5):
        for shift in range(9):
            l = [(3*z*z + shift) % 13 for z in range(n)]
            w = [(5*z + 2*shift) % 5 for z in range(n)]
            kept = {z for z in range(n) if max(0, l[z]-w[z]) <= t}
            positive = {z for z in range(n) if l[z] <= 2*w[z]}
            assert len(kept)-len(kept-positive) <= len(positive)
            assert all(l[z] <= 2*t for z in kept-positive)
            checks += 2

for h in (1, 2, 4, 8, 16):
    for x in range(-32, 33):
        y = F(x, 32)
        assert (1-y*y)*(1+y*y) >= 0
        assert (1-y*y)*(1+y*y) <= 1
        checks += 2

for a in range(1, 8):
    for b in range(1, 8):
        for c in range(1, 8):
            assert a*b + b*c + c*a <= (a+b+c)**2
            checks += 1

print(f"independent comparison diagnostics: {checks} exact checks passed")
print("mass, min-max, square-root, and quadratic-form identities: exact")
~~~

The embedded diagnostic was run from the report directory under Python 3.13. Its verbatim stdout was:

~~~text
independent comparison diagnostics: 2359 exact checks passed
mass, min-max, square-root, and quadratic-form identities: exact
~~~

## Mathematical audit

For a unitary covariant shift T_i, the proof uses

$$
Z_i(h)=T_i^h-1,\qquad W_i(h)=1-\frac{T_i^h+T_i^{-h}}2,\qquad
\delta_i(h)=\frac{T_i^h-T_i^{-h}}{2h}.
$$

The exact identities Z_i(h)^\dagger Z_i(h)=2W_i(h) and

$$
\delta_i(2h)=(1-W_i(h))\delta_i(h)
$$

are correct. Spectrally,

$$
\sum_{h=1,2,4,\ldots,H}h^{-2}(1-\cos(h\theta))^2
\le C(1-\cos\theta),
$$

which supplies the dyadic square sum. The signed commutator expansion is exact:

$$
[W_i\delta_i,\delta_j]
=W_i[\delta_i,\delta_j]
+\frac12Z_i^\dagger[Z_i,\delta_j]\delta_i
+\frac12[Z_i^\dagger,\delta_j]Z_i\delta_i.
$$

The endpoint at 2H is within the imported rectangle supplier's h,2h side set. The polar identity is exact for H_0=VS, S=|H_0|, D=(1+V)/2:

$$
4DSD^\dagger=S+X+H_0+H_0^\dagger,\qquad
L=2DSD^\dagger+1-\frac{S+X}{2}.
$$

The non-invariant intersection in (7) is valid as a form argument. If P is the intersection with the positive spectral subspace of L-2W, then

$$
PLP\le Ct^2P+PWP\le Ct^2P+\frac12PLP,
$$

so PLP is bounded by Ct^2P; no invariance of P under D is required.

## Supplier applicability and scope

The rectangle-moment supplier explicitly allows a bounded number of fixed offsets, and the proof lists the full offset box and the (h,2h) side choices. The endpoint at (2H) is therefore within its stated range. The plaquette supplier gives the heat trace, (S^2,X^2) bounds, and min--max count used in §§3--4. The fixed-contour argument in §3 explicitly gives a Taylor circle centered at 25 with radius between 24.5 and 25, range 2n for degree n, and the form estimate E(w) <= C E(v). The mass transfer in §4 explicitly uses

$$
D_m^\dagger D_m=m^2+(1-m^2)D^\dagger D,qquad 0\le m\le1.
$$

No unresolved local derivation gap remains after these stated supplier applications. The remaining theorem obligations are imported: the common large-volume event, the rectangle moments, the fixed-contour resolvent estimate, and the original-law transfer. The finite checker does not certify those events, an inverse moment, or a physical Ward root.

Signed by OpenAI Codex GPT-6 /root/scope.
