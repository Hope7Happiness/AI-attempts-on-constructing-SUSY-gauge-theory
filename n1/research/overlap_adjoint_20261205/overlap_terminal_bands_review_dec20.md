# Independent technical review of overlap terminal singular bands

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #305
Commit: `f4c187c5f0b53e98f926975ac0f354e361addddb`
Proof blob: `6c8acb409fdd56376c35e88647a5fb497e8b85b9`
Checker blob: `23b829ef1f4a75738f2deb145f5c868dbc49d3f5`
Date: 20 December 2026 UTC

## Exact replay

```text
git show f4c187c5f0b53e98f926975ac0f354e361addddb:n1/research/overlap_adjoint_20261205/check_overlap_terminal_bands_dec20.py | /opt/homebrew/bin/python3 -I -B
```

Output:

```text
{'hermitian lift': 3, 'two imaginary parts': 3,
 'lower left order': 3, 'partial fractions': 3,
 'spectral residual': 3, 'neumann order': 6,
 'weighted subtraction': 12, 'odd degree': 65,
 'rational polynomial': 1105, 'retained band': 85,
 'band tail': 1040, 'lowest rank': 30,
 'two scale lengths': 30, 'end change': 30,
 'loss reciprocal': 30, 'dyadic residual': 2880,
 'geometric trace': 30, 'end depth sum': 30,
 'dimension factor': 750}
PASS 6138
```

## Analytic audit

The doubled operator order is consistent: the two copies of each singular value of $b$ give the spectrum of $\mathcal B$, and the identity $\operatorname{Im}b=TT^\dagger$ yields the two-imaginary-part estimate used for the Hilbert--Schmidt bound. The checker verifies the Hermitian lift, lower-left block order, and resolvent partial fractions.

The local count $Adu^4+E(I)$ and the end localization use the cited heat/local-Wilson estimate. The polynomial

$$
p_u(x)=\left[\frac{\sin(n\arcsin(x/4))}{n x/4}\right]^4
$$

has the required retained-band lower bound and $u^{-4}$ tail. Exponential conjugation of the resolvent localizes the two end rows; choosing $l\asymp1/u$ lets the $C^{n+1}$ power cost be absorbed by $e^{-cl}$. The dyadic sum then gives $Au^4+uE(J_-)+uE(J_+)$, with no hidden factor of the full interval length. The finite checker verifies the polynomial bands, dyadic residuals, and both scale sums.

At $\tau=\beta^{-1/8}$ and $d\asymp\tau^{-5}$, the low-band rank is $A d\tau^8=O(A\tau^3)$. The residual identity

$$
x^{-1}-f_\tau(x)=\frac{\tau^4}{x(x^2+\tau^2)^2}
$$

is exact. The split into $|\lambda|\le\tau^2$, dyadic bands, and $|\lambda|>1/2$ gives the stated $O(\tau^3L_I)$ rank-plus-trace bound, conditional on the preceding count and end-energy estimates. No gap is used in the mixed configuration beyond the invertibility supplied by the full-measure finite-slice construction.

The link-dependence estimate uses weighted resolvent conjugation with $S=e^{c\tau j}$. The Neumann expansion is valid for sufficiently small fixed $c$ because the conjugated stencil perturbation is $O(c\tau)$ while $\|(\mathcal B-z)^{-1}\|\le\tau^{-1}$. The partial-fraction orders and weighted subtraction terms are correctly arranged; the checker verifies both $p=1,2$ orders.

## Scope

The proof’s uniform conclusions remain conditional on the cited thermal coordinates, doubled-sign compression, local Wilson heat bound, and full-measure finite-slice operator estimates. The checker is a small-matrix/dyadic certificate and does not prove those all-volume analytic inputs. The result supplies a terminal-band rank/trace estimate; it does not by itself establish the complete overlap physical source hierarchy, continuum normalization, or C14/C18/D01/D02 closure.

## Finding

`PASS 6138`. The singular-band count, end localization, polynomial filter, rank/trace decomposition, resolvent orders, dyadic powers, and link-dependence estimates are internally consistent. No decisive finite algebraic, sign, or exponent defect was found. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
