# An admitted isospectral pair that distinguishes the mixed rows

The construction is pointwise on the original support, with a
positive-probability neighborhood at each late cutoff. Its conclusion
concerns deterministic inference from spectral and four-slot totals.
The neighborhood probability has no cutoff-independent lower bound
in this proof. In particular it gives no lower bound contradicting
[the integrated estimate](growing_graph.md).

## 1. A resonant commuting family in four AP directions

Take $d=1$ on the fitted periods $n=1/a=32\cdot3^{j_0+kN}$.
Use axes $0,1,2,3$ in donor order. Fix $\nu=3$ or $0$.
For $t=n^{-3/2}$ put on every directed positive edge
$$
 U_\mu=\exp\left(\frac{\mathrm i\sigma_3}2
                   (\pi/n+t\,\mathbf1_{\mu=\nu})\right).
$$
Here $\sigma_3$ is the third Pauli matrix. These are honest
periodic $SU(2)$ links with all plaquettes one. Their density
is $W_{\beta_{\rm bare}}(1)^{6V}>0$ including the collar
convolution. No center flux is applied. Let $P_\rho$ be the
orthogonal projection on the complex transverse color direction
with adjoint eigenvalue $e^{\mathrm i\rho(\pi/n+t\mathbf1_{\mu=\nu})}$,
$\rho=\pm1$. The real transverse generator $T=\sum_\rho\mathrm i\rho P_\rho$
has $T^T=-T$ and $\|T\|_{\rm HS}^2=2$. The neutral direction is left
in the full field.

In an AP trivialization with the cuts at the final edges, take
waves $e^{\mathrm i k\cdot x}$ with $k_\mu=(2j_\mu+1)\pi/n$.
The forward covariant shift has phase $e^{\mathrm i p_\mu}$,
where $p_\mu=k_\mu+\rho(\pi/n+t\mathbf1_{\mu=\nu})$ on the
transverse colors and $p=k$ on the neutral one. On these modes
[the Wilson definitions](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L37-L49)
give
$$
 b_p=-1+\sum_\mu(1-\cos p_\mu),\qquad
 B_p^2=b_p^2+\sum_\mu\sin^2p_\mu,\qquad
 D(p)=\tfrac12\big[1+(b_p+\mathrm i\gamma\cdot\sin p)/B_p\big].
$$
This follows also from the proof of
[polarity_scalar](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L27-L40)
since $H^2=B_p^2$ and the Wilson gap fixes the positive root.
The squared height is $(1+b_p/B_p)/2$. It vanishes only at
$p=0$ modulo $2\pi$ since at all other sine zeros $b_p>0$.
It is comparable with $|p|^2$ near zero and bounded below off
that ball. Thus every mode except the following two has height
at least $c_*/n$ for a fixed $c_*>0$ and late $n$.

On $k_\rho=-\rho(\pi/n)(1,1,1,1)$, transverse color $\rho$,
we have $p=\rho t\,e_\nu$, $B_p=1$ and
$$
 c=\sin(t/2),\qquad
 D(p)^{-1}-1=-\mathrm i\rho\gamma_\nu\cot(t/2).                    \tag{13}
$$
These are two quartets at a common height. A sharp cut
$0<c'\le a\delta_n$ with $\delta_n=n^{-1/2}$ selects precisely
this space. One can also keep any fixed $0<\delta<c_*$ first
and then shrink it. At $t=0$ the kernel has eight coordinates,
$(r_+,r_-)=(4,4)$. The original two- and four-slot values there
are zero. A centered eight-slot test seeing the kernel has its
full signed top coefficient. For $t>0$ the Pfaffian is positive
and equals $\sin^4(t/2)$ times the remaining quartet product.
The off-axis and on-axis families are exactly isospectral by
permuting axes $0$ and $3$ for all modes, hence have identical
$p_m$, all Taylor coefficients and all scalar height counts.

## 2. A fixed physical source with a visible pole

Let $h=n/32$, $u=ah=1/32$. Use two measured cells with roots
$X=0$ and $Y=3h e_2$. Their closures are separated. Take spin
indices $0$ and $3$, with colors left open for the moment.
Use the prescribed noisy row $u^{5/2}\chi$ at both roots.
The noise and all fine identity contacts vanish in this mixed
compression. The fine factor on a site in either cell is
$\sqrt a\, u^2h^{-2}$ times its actual signed transport to the
root. Because the links commute and the cells do not cross a cut,
the **nested** digit product on each path acts by the phase
for the total displacement. This is an evaluation of the given
paths on these links. It is not a new transport prescription.

Use the measured adjoint transporter $R_{XY}$ from $Y$ to $X$
on axis 2. The following bounded Borel choice reads the generator
without a gauge frame. At $X$ take adjoint holonomies $O_0,O_3$
around the two measured cycles. Put
$$
 L_X=-\tfrac12(O_0-O_0^T+O_3-O_3^T),\qquad
 T_X=L_X/\|L_X\|_{\rm op}\quad(L_X\ne0)
$$
and put $T_X=0$ when $L_X=0$. For the displayed links
$L_X=\sin(nt)T$, hence $T_X=T$ for both choices of $\nu$.
Contract the two open color indices against the entries of
$T_XR_{XY}$. This is a gauge singlet since that matrix and the
two-index coefficient transform by the same real endpoint
rotations. The test depends only on measured products. It is
also insensitive to center signs. If a polynomial test is
preferred on these backgrounds one may use
$(H_1-H_1^\dagger)/2$ for the fundamental cycle on axis 1,
acting by one half of its commutator on color. This gives $T$
there, but is odd under the center operation on that cycle.
The bounded adjoint test avoids that selection rule.

Let $G_h(t)=h^{-1}\sum_{l=0}^{h-1} e^{\mathrm i t l}$.
Applying the two rows to a normalized wave gives the product
$a u^4 h^4 n^{-4}|G_h(t)|^2$ times the relative root phase.
Indeed the wave normalization at each end is $n^{-2}$, each
mean sums $h^4$ sites, and the two site weights give
$a u^4 h^{-4}$. The root phase
$e^{\mathrm i k_\rho\cdot(X-Y)}$ is just the eigenvalue of
$R_{XY}$. By (13) the color matrix in **vacuum-relative**
source units on the invertible draws is
$$
 a u^8 |G_h(t)|^2\cot(t/2)\,
                 (-\gamma_\nu C^{-1})_{0,3}\ T R_{XY}.
$$
In the [actual spin matrices](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L15-L39)
the indicated spin entry is one for $\nu=3$ and zero for
$\nu=0$. The color contraction therefore gives
$$
 \frac{T^{\rm mixed}_{\rm low}(U)}{p_0(U)}
   =\begin{cases}
       2a u^8 |G_h(t)|^2\cot(t/2)\sim 4u^8 n^{1/2}, &\nu=3,\\
       0, &\nu=0 .
     \end{cases}                                                   \tag{14}
$$
Here $h t\to0$. The observable in the normalized gauge integral
uses the left numerator **undivided** and the global denominator
$Z_0$. In contrast, contracting with $R_{XY}$ alone gives zero
on this band in both examples by $\operatorname{tr}T=0$.
For the fully antisymmetric readout the trace cancellation does
not survive. No positive pointwise bound independent of the
cutoff for (14) can follow from the uniform Wilson gap.

There is a further ambiguity even in a paired physical four-row
reading. Take the sum of $P(f_i,g_j)$ from (5) of
[polarized mass](polarized_mass.md) over the three colors at
each root, using the same physical rows with their partners.
On the invertible fields this is $p_0$ times half the squared
Hilbert–Schmidt norm of the full opposite-Weyl spin and color
block, since quaternionic partner rows have equal length.
That sum is identical for the two choices of $\nu$, even
**without** a spectral cut. Indeed the compressed kernel is a sum
of $(\gamma_\mu C^{-1})_{+,-}$ times color matrices. Its
Fourier factors apart from the vector $\sin p$ are invariant
under simultaneously permuting the two axes and the momentum
coordinates. The displacement is in axis 2 and the mean factor
uses the product over all four axes. The color matrices are
therefore just permuted. The four Weyl matrices are orthogonal
in the complex Hilbert–Schmidt product, with squared norm two
each, by the displayed gamma matrices. This proves the assertion,
also on a common height partition. This example concerns a
**total** over partners. The complete opposite-line estimate
in (5)–(6) remains a valid upper bound, and the two examples
do not have identical four-slot tensors.

## 3. Size of the scalar marks

With $\beta=\beta_{\rm bare}$, $V=n^4$, denote by $Y$ the
positive low sum in (7) at $v\le1/\beta$. The two exceptional
quartets contribute $2\cot^2(t/2)/V=O(n^{-1})$. Other
momenta in shells of radius comparable with $j/n$ near zero
have $O((1+j)^3)$ multiplicity and $w\le C n^2/j^2$ for
$j\ge1$, taking a larger constant on the first shell.
Summing through $C n/\sqrt\beta$ gives
$$
 Y=O(\beta^{-1}+n^{-1}),\qquad
 \sum_{\ell}w_\ell/V=O(1).
$$
Consequently every fixed positive low elementary symmetric
moment $V^{-k}e_k(w_{\rm low})\le Y^k/k!$ vanishes. The
coefficient with at least one low mark divided by $V^j p_0$
is at most $Y(\sum w_\ell/V)^{j-1}/(j-1)!$ for $j\ge1$.
Also $0\le V^{-1}\log(p_m/p_0)\le C m^2$ for real $m$.
Even the squared degree-two centered Hilbert norm in relative
units on the low space with tag weight $V^{-1/4}$ is $2Y$,
by half the squared Hilbert–Schmidt norm of the skew matrix.
These facts coexist with (14). No conclusion about the
gauge-integrated fine-tag comparison of PR 600 is being drawn.

At every sufficiently late fixed cutoff the height cluster is
isolated from zero and the remaining spectrum, $L_X\ne0$ and
all plaquette factors are positive. Continuity gives a Haar-open
neighborhood of the $\nu=3$ field with more than half the
displayed magnitude and a positive vacuum probability. To
avoid a possible jump of the **other**, $1/\beta$ threshold,
first apply the shell bound with $2/\beta$ and then shrink the
neighborhood so the $1/\beta$ sum is bounded by twice that
upper estimate. Its probability may shrink very rapidly.
This disproves a support-wise inference and a scalar-only
argument. It does not disprove a normalized integrated low-band
estimate, which can use the fluctuations of the gauge paths.
