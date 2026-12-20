# Independent technical review: overlap actual-law path transfer

Issue #305, `overlap_adjoint_20261205`, adjoint-overlap C14 and C18 at B08.5,
D01 and D02.

Date: 20 December 2026 UTC. Operator and proof author: Li Botao, OpenAI
Codex GPT-6 `/root`. Independent reviewer: GPT-5.6 Luna within Codex,
`/root/luna_verification`.

## Pins and replay

Input main: `3b406b13ce754b73f3da17b249a471f61a8f1258`.

Technical commit: `fb04ebcbbf71d2727bc9e987a0263b2f9fd2ff46`.

Proof blob: `698dcb137b2e6f448a3fdbe443518aade689e764`.
Checker blob: `ffdb6402b4d41901f6b60a6792061376e026c427`.

Repository-relative replay:

```text
python3 n1/research/overlap_adjoint_20261205/check_overlap_path_law_dec20.py
```

Result:

```text
{'colors': 2, 'cubic': 101, 'delete': 1000, 'difference': 101,
 'disjoint': 2, 'fourth': 81, 'gap': 21008, 'jensen': 8640,
 'update': 6000}
total 36935
```

## Technical audit

For a fixed translated rectangle, the perimeter reduction supplies path-test
boxes with side counts `CL, CL, C sqrt(L), C sqrt(L)`, hence a difference set
of size `C L^3`. Greedy coloring and the two omitted-gap classes produce the
declared `O(L^3)` classes. Within a class, common-gap supports are disjoint,
so the path-tilt joint tail applies with the same translated test term. The
Hölder exponent equal to the number of classes produces the surface term
`C N^3 ell` and the `V/L^3` tail term without assuming independent lattice
sites.

The threshold comparison and Jensen step retain the convex average over path
terms. The checker covers support multiplicity, both gap choices, threshold
arithmetic, and the cubic-coloring count.

For the overlap law, the event is common to all masses, deleted ranks, and
marked coefficients. The exponential Markov budget `A V s` dominates the
surface term because `N^3 ell=o(Vs)` for
`s=ell^33/beta^(3/2)` in the stated coupling range. The finite union over
orientations, integer side lengths, and thresholds has logarithmic size
`O(ell)`. Rounding thresholds downward preserves the event estimate.

The floor comparison uses `p_m^[k] <= u^(-k/2) C_m(u)` at the original
floor `u=beta^(-1)`, followed by the stated second-moment/Cauchy--Schwarz
bound. The `k log beta/2` cost is retained before choosing the Markov budget.
The argument also covers the coefficient integrals at zero imaginary shift
and does not assume that the ordinary massless density is nonzero.

The rank-update extension uses min--max: only the largest `k` singular values
receive the `(1+b)^(k/2)` factor, while the remaining singular values are
bounded by the shifted original list. The fixed-resolution top-word values of
`k`, `b`, and the contact factor are kept explicit, and the lower contact
bound is used in the corresponding probability rather than silently replacing
the saturated sector.

## Verdict

No defect was found in the `L^3` geometry, common-term accounting, class
coloring, Markov scale, floor deletion, simultaneous mass/rank quantifiers,
or source-transfer treatment of the stated saturation/contact factor. The
checker receipt validates the finite combinatorial and algebraic tests. The
result remains a source-law estimate with an extensive surface budget and
declared fixed-resolution rank scope; it is not by itself complete physical
source integrability, critical tuning, or continuum closure.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
