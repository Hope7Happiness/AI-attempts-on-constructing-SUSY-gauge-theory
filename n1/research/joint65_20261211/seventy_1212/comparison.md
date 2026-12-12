# A positive thermal comparison with arbitrary link tests and unfiltered odd words

Li Botao (李博滔), operator. ChatGPT GPT-6 /root, internal AI author.
Issue #305, adjoint overlap, B02/B03/B10. Input main
96521ccab2fe4edeb7b144998da93f2a101f5bf7. Use the complete massless
[thermal measure](../../overlap_adjoint_20261205/measure_and_chiral.md),
zero external flux, periodic spatial spin and the
[original reflection (8)–(17)](../../overlap_adjoint_20261205/sources20_temporal_forms.md).
Keep even side $N\ge6$, volume $V=N^4$, $g^2=4/\beta$. We give a
**prelimit** lower bound. Its cost depends on the box. The small
coupling range in [the joint theorem](joint.md) is essential.

## 1. Free fermions with the exact finite thermal seam

Use the full November [overlap and gw, lines 52–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64).
The sign is on the whole gapped kernel. At identity links the positive
Majorana exponent gives $D^{-1}C$. The spatial angle is $k$ and the
temporal angle is $p$ on the antiperiodic grid. Put $v_j=\sin k_j$,
$a=\sum_j(1-\cos k_j)$ and $q^2=1+\sum_jv_j^2$, as in the
[thermal resolution](../../overlap_adjoint_20261205/ward_mass_thermal_signs.md).
At momentum $+k$ the inverse is
$$
 1+(-i\gamma_4\sin p-i\gamma_jv_j)
 \big(\sqrt{a^2+q^2-2a\cos p}+a-\cos p\big)^{-1}.
$$
For $k\ne0$ the scalar factor multiplying the gamma terms is the
positive average of $(u-\cos p)^{-1}$ on $u\ge q$, $u>1$ in that proof.
Let $u=\cosh\omega$. For $1\le t,t'\le N/2$, put $s=t+t'-1$.
The reflected separation is $-s$ with $1\le s<N$. The identity contact
therefore drops out **only in the cross contraction**. The two inverse
time transforms at $-s$ of $1,-i\sin p$ divided by $u-\cos p$ are
$$
 \frac{e^{-\omega s}-e^{-\omega(N-s)}}{\sinh\omega(1+e^{-N\omega})},
 \qquad -\frac{e^{-\omega s}+e^{-\omega(N-s)}}{1+e^{-N\omega}} .
$$
Multiplication on the left by $C\gamma_4$ and on the right by $C$
gives the reflected spin Gram kernel
$$
 C\frac{ e^{-\omega s}(1+i\gamma_4\gamma_jv_j/\sinh\omega)
       +e^{-\omega(N-s)}(1-i\gamma_4\gamma_jv_j/\sinh\omega)}
         {1+e^{-N\omega}}C^\dagger .
$$
Indeed $C^\dagger=-C$ and the square of $i\gamma_4\gamma_jv_j$
is $|v|^2$. Both brackets are positive semidefinite since
$\sinh^2\omega\ge q^2-1=|v|^2$. Both exponentials factor into the
same real function of the two times, with distances $t-1/2$ and
$N/2-t+1/2$ to the two reflection cuts respectively. At $k=0$ the
scalar denominator is $1-\cos p$. Take $u\downarrow1$ on the finite
half-shift grid. The time-vector quotient tends to $-1$, so the
reflected kernel is the constant identity. Spatial inversion adds
positive plane-wave Gram kernels with coefficient $N^{-3}$.

Subtract all internal contractions within each half by the finite
triangular Wick map using the **complete** free covariance (including
the identity contact). The map commutes with reflection by the thermal
congruence (16)–(17) cited above. For two such words unequal degrees
pair to zero. Equal degrees $d$ pair by the determinant of cross
contractions. In fact the Pfaffian of the off-diagonal block matrix
has sign $(-1)^{d(d-1)/2}$ times its upper-block determinant, and the
reversal in $\Theta$ supplies precisely that sign again. Thus all
exterior powers, including odd ones, give positive forms. The Wick
map has unit diagonal and can be inverted. This supplies the input
sign for [November coreSchwarz, lines 24–33](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/Reconstruction/AllGrades/GChess.lean#L24-L33)
on this auxiliary thermal factor.

## 2. A positive comparison with the full gauge action at the actual coupling

Choose one tree in the positive half, rooted at one site of slice 1,
and its time reflection in the negative half. Join their roots by
the one intervening link. Express a polynomial in spinors transported
to the common root by these tree paths, leaving its gauge dependence
unchanged. Define the comparison by integrating this polynomial against

* the normalized pure gauge law with **the original**
  [positive-type plaquette weight](../../overlap_adjoint_20261205/gauge_weight.md),
  including the smooth factor on every plaquette, and
* the normalized free thermal Wick law of §1 in that frame.

Equivalently use the original coordinate basis with the free covariance
conjugated on its two legs by the inverse adjoint transports. This
definition applies to any polynomial on both halves. Changing the
common root frame acts by one global orthogonal adjoint rotation, which
preserves the free covariance. It follows in particular that evaluation
on gauge-invariant words is gauge invariant. The comparison retains all
links, including the temporal holonomy.

For gauge-invariant positive-half words with link dependence confined
to that half, this comparison is positive under reflection. Here is
the boundary argument, important because the individual coefficients
in the transported basis may carry color. Fix **all** crossing links at
the cut $0,1$ to identity by changing gauges on the negative boundary
sites, one independent rotation per spatial site. This is an exact
change of variables by Haar invariance in a gauge-invariant integral.
The remaining crossing links at the opposite cut are integrated. With
the tree connector now identity, the two polynomial coefficient arrays
are functions of their own halves, with the negative coefficients the
reflected conjugates and with the spin and order map of §1. There is no
connector left in this gauge. The two half measures have identical real
internal weights. At the near cut the crossing kernel on spatial links
$X,Y$ is
$$
 K(X,Y)=\prod_e W_\beta(X_eY_e^{-1}) .
$$
It is positive by positive type and tensor product. At the far cut it is
the average of $K(X,hY)$ over independent vertex gauges $h$, with
$(hY)_{xy}=h_xY_{xy}h_y^{-1}$. In a Gram representation $K(X,Y)=
(\Phi(X),\Phi(Y))$, simultaneous gauge invariance implements these
rotations unitarily on the span of the features. Their compact average
is an orthogonal projection. Hence the averaged kernel is also positive.
The product of both kernels and the finite spin Gram matrix of §1
is positive. Integrating the half arrays against this product proves
the assertion, with no smoothness assumption on the bounded coefficient
arrays. This proof would fail if the holonomy at the second cut had
also been set to identity by fiat.

## 3. Weighted comparison for the actual normalized minors

In the ordered basis of all $12V$ original coordinates let
$\|P(U)\|_2$ be the Euclidean norm of all exterior coefficients.
For a fixed integer $k\ge0$ and a number $A$ suppose
$$
 \|P(U)\|_2\le A(1+\sqrt{S_W(U)}/g)^k .
 \tag{1}
$$
This bound is imposed on the actual polynomial after all subtractions.
It includes arbitrary uniformly bounded link coefficients, row products,
and $k$ powers of clovers divided by $g$ with constants absorbed in $A$.
No modulus of continuity in $U$ occurs. The following constants are
independent of $P$ and $g$. They can depend on $N,k$ and the trees.

Write $M(U)$ for the vector of undivided overlapping Majorana minors,
ordered with their pairing signs, in the tree frame. Its vacuum entry
is the oriented Pfaffian. Write $M(1)$ for the identity-link vector and
$z>0$ for its vacuum entry. The thermal seam gives $z>0$ by §1 and the
orientation theorem. Under pure gauge expectation $\mathbb E_g$ put
$$
 E_k=\mathbb E_g[(1+\sqrt{S_W}/g)^k\|M(U)-M(1)\|_2],\qquad
 H_k=\mathbb E_g[(1+\sqrt{S_W}/g)^k] .
$$
Tree rotations are orthogonal on the exterior norm and have determinant
one. Thus, provided $E_0<z$, the difference between the original and
comparison normalized readings is bounded by
$$
 \frac{A}{z-E_0}\left(E_k+\frac{\|M(1)\|_2}{z}H_k E_0\right).
 \tag{2}
$$
Indeed subtract the two numerators at the actual denominator, then use
$|\mathbb E_g M_{\varnothing}(U)-z|\le E_0$ in the reciprocal difference.
Equation (2) is also a finite-box error test away from weak coupling
whenever its displayed hypothesis holds. No division by an individual
background Pfaffian has occurred.

For each fixed $N,k$, $H_k$ stays bounded and $E_k\le C_{N,k}/\log(1/g)$
for all sufficiently small $g>0$. We detail the extra estimate beyond
[the central chart proof](../graded_1212/ward/central_holonomies.md)
§§1–3. Apply that proof first with unit vacuum integrand. With the
field-independent exponential removed the pure normalization is bounded
below by $c_N g^{9V-3}\log(1/g)$ since the collar is positive at identity.
Inserting any indicated action power is harmless by
$(1+\sqrt{x})^k e^{-x}\le C_k e^{-x/2}$ for $x\ge0$.
The pure integral at $\sqrt2 g$ obeys the corresponding upper bound.
Off the central charts and in their $r<\sqrt g$ part the absolute
undivided contribution with bounded minors is at most $C_{N,k}g^{9V-3}$.
On the logarithmic annulus use that proof's longest-column coordinate
$r$, constant logs $h$, and transverse logs $g v$. All central seam
signs disappear on adjoint links. The tree-fixed adjoint configuration
is identity at the central orbit. Smoothness of the tree map and the
gapped sign gives
$$
 \|M(U)-M(1)\|_2\le C_N(r+g|v|).
$$
Indeed every $|h_i|\le r$. The central orbit itself contributes no
residual gauge transformation since the endpoint frame rotation acts
globally on $M(1)$. Integrate $v$ and the six constant transverse
variables against the dominating Gaussians of that proof, at half
action. The only possible extra factor beyond $C_{N,k}g^{9V-3}$ is
$$
 \int_{\sqrt g}^{\delta}(r+g)\frac{dr}{r}
 =\delta-\sqrt g+g\log(\delta/\sqrt g),
$$
which stays bounded. This proves the rate. It includes every singular
and topologically charged field in the original integral, even if the
vacuum vanishes there. The comparison does not reproduce their separate
conditional laws.

For a positive-half word $P$ satisfying (1), the product $\Theta P\,P$
has the same bound with $k$ replaced by $2k$ and $A$ by $A^2$ because
the halves have disjoint Grassmann coordinates and $S_W$ is reflection
invariant. By §2 and (2) its actual normalized value is at least
$$
 -\frac{A^2}{z-E_0}
 \left(E_{2k}+\frac{\|M(1)\|_2}{z}H_{2k} E_0\right).
 \tag{3}
$$
For a linear combination of words use $\sum_i |b_i|A_i$ and the largest
$k_i$. For independent temporal profiles supported in the half use the
sum of the absolute profile coefficients times the corresponding $A_i$,
including the actual quadrature weights. Signed temporal shifts preserve
(1) by unitary signed permutation. The bound remains valid with any
reflected tree choice by taking the maximum over finitely many trees.

The [joint choice](joint.md) makes (3) at most $\exp(-N^2)$ in absolute
error simultaneously for $A\le\exp(N^2)$ and $k\le N$. This includes
fixed finite physical engineering powers, fixed-order differences,
polynomially bounded local counterterms and arbitrarily oscillating
bounded coefficient functions. It is a lower bound in the original
renormalized readings before any continuum reconstruction. It gives no
uniform bound at $\beta$ proportional to $\log N$, for a source with
additional unrestricted inverse powers of $g$ outside (1), or at fixed
spacing in arbitrarily large spatial volume. In particular it does not
rule out the negative directions in [the patch calculation](positive/README.md).
The exact transport of an entire source under normalized blocking or
an invertible change of coordinates preserves (2) for that source on
pullback. Estimating a product of separately transported factors would
lose their contact terms.
