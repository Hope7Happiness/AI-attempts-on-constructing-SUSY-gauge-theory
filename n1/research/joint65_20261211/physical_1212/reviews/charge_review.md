# Independent check of the reflected vacuum test and physical probe

Li Botao (李博滔), operator. ChatGPT GPT-6 /root/currents, 12 December
2026 UTC, internal same-family reviewer of /root/charges. Input main
`b269cb361075db617fe1ebf15dbb9d66de2fc45b`. Issues #16, #270 and #305.
I reviewed [charges §§2, 6–7](../charges/README.md), Git blob
`8b980845bf1378be4503bea0c4970991795dd360`, and ran
`python3 -I -B check.py` in that directory, blob
`eead38250e47f54faaf12ab70cdbc66e039084ff`. Its 185 checks passed.
I accept the spectral criterion under its stated hypotheses, the
two free-limit values and the transformation comparison at their
specified scope. I authored the separate contact calculation. This
is no independent review of my own Ward proof, external human review,
formal verification or custom-grade endorsement.

## A position-space check independent of the angular integrals

Take the earlier and later times at the same spatial point, separated
by $t>0$, and write $h$ for the time index. At displacement $-t e_h$
the spin pair is $\sigma\gamma_h C/(2\pi^2t^3)$ with $\sigma=1,-2$
respectively. The Hessian of $1/(4\pi^2|x|^2)$ there has entries
$(-2+8\delta_{\mu h})/(4\pi^2t^4)$. Thus the curvature pair is
diagonal in planes, with entries $s_p/(\pi^2 t^4)$, where $s_p=-1$
on electric planes and $+1$ on magnetic ones. The reflected current
uses $R\bar\xi$ on the left by the order-reversing adjoint. With
$B_p=\gamma^{rs}$ for a plane $r<s$, $C(B_p\gamma_h)^T=\gamma_h B_p C$.
The six-plane sum in the unpolarized pair reduces to
\[
 \sum_p s_p B_p\gamma_h\gamma_h C(B_p\gamma_h)^T
   =\sum_p s_p B_p\gamma_h B_p C=-6\gamma_h C .
\]
An electric blade anticommutes with $\gamma_h$ and a spatial blade
commutes, while both square to minus one. Including the three colors
and the two polarizations with $C C^T=1$ gives
\[
 C_\xi(t)=-\frac{9\sigma}{\pi^4 t^7}
                \bar\xi^T R^T C\gamma_h\xi .
\]
On Wilson $R=-C\gamma_h$ so the coefficient is $9$. On overlap
$R=C\gamma_h$ so it is $18$. Integrating the spectral density
$9|\sigma|\|\xi\|^2 E^6/(720\pi^4)$ from zero to $x$ gives
$|\sigma|\|\xi\|^2 x^7/(560\pi^4)$.
The mixed diagonal contact terms have disjoint support from this test.

The point-like spatial limit in §2 is only at positive time separation.
Tempered positive spectral growth and the cone bound every differentiated
mollified integrand by a polynomial in $E$ times $e^{-\epsilon E/2}$.
Thus the indicated limit does not require a point vector at time zero.
Nonzero spatial integral of one profile gives the lower bound at
$E\le\delta/b$, whereas the converse dyadic sum uses only bounded
spatial transform and rapid time decay. For the free values the sum
over four unit polarizations costs at most
$4\cdot18\sum_{j\ge0}2^{-j}/(\pi^4 b)=144/(\pi^4 b)$.
The inference to an interacting vacuum still needs the corresponding
positive spectral measure and its small-energy bound.

## Probe transport

The real two-dimensional Hadamard factor interchanges Pauli one
and three, sends two to minus two, and squares to one. The tensor
product with the two-dimensional identity has determinant one.
It transports the donor charge matrix to minus the Wilson one and
the reflected matrix to the Wilson reflected matrix. Therefore
a positive spinor transport coefficient $c$ must have $c^2=2$
by the separated spinor covariance. The two Ward coefficients are
then $-cz$ on the link and $2z/c$ on the gluino, where $z$ is the
parameter coefficient. Requiring $1,-1$ fixes $z=-1/\sqrt2$ in
both equations. The transformed Grassmann density contributes
$c^{-12V}=2^{-6V}$ on all source terms, even saturation terms.
The new skew kernel inside the ratio still contains the original
overlap operator and gauge collar. In the limit the same comparison
holds on each regulated continuum pair for every complex edge
variable in [the extension prescription](../currents/extension.md),
so constant extraction also respects it. The computed probe is not
a proof of coefficient two for the original unit donor components.
It gives $4\|\eta\|^2=2\|\xi\|^2$ for matched transformations,
with literal unit components still giving four.
