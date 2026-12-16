# The chiral part of the running quadratic from a connected four-gluino coefficient

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B08.5, C14–C17.
Human operator Li Botao. OpenAI Codex GPT-6 /root/chiral, 16 December 2026.
Input main `125b45d224da4b2048b0c9db72365ae645ed1376`.

At every depth we give a positive sum rule in the actual density
logarithm and a telescoping bound under successively finer conditioning.
At the first physical block with identity coarse links we obtain an
exponentially local bound and a convergent formula for the whole
same-chirality quadratic at small thermal momenta. It is fixed by the
opposite-chirality quadratic and a single contraction of the connected
quartic. The result controls the relevant scalar together with an induced
interaction, before assuming a continuum supersymmetry Ward identity.

## 1. Which density is used

Keep the smooth [collar](gauge_weight.md), zero center background,
periodic gauge and spatial variables, antiperiodic gluino time, positive
Majorana exponent, full spin and adjoint color and the original
[physical blocking](uv20_exact_blocking.md) through width $b=3^j$, $j\ge1$,
with all fine periods divisible by $b$, final spatial periods at least
two and final temporal period even and at least two. Use $\gamma=\mathrm{chir}$,
$C=\mathrm{spinJ}^{-1}\gamma$, $D=(1+\gamma\operatorname{sign}H)/2$.
In the [November donor, lines 52–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63)
the safe Hermitian sign squares to one. Expanding $2D-1$ therefore gives
$\operatorname{Re}D=D^*D$ and $D^*=\gamma D\gamma$.
Here $*$ is the Hilbert adjoint and $\operatorname{Re}$ the Hermitian
part. The [complete measure](measure_and_chiral.md) gives $D^TC=CD$.
The [native periodic calculation §3](../../physical_gluino_block.md)
is a precedent for the fixed-sector variance identity. We derive the
thermal result with this donor normalization, including mixing of indices.

Write $Q=Q_b$ for the full tree coisometry, $c_b=(1-b^{-1})/2$,
$s_b=(1+b^{-1})/2$, $\alpha=1/(b c_b)$ and
$L=D+\alpha Q^*Q$. For $n$ complex retained coordinates the blocked
density evaluated with the retained field $\chi$ has body
$T_b=c_b^{n/2}\operatorname{Pf}(CL)$. Indeed the noise second moment in field
order is $-c_b C^{-1}$, equivalently the source contact is $+c_b C^{-1}$.
The mean is $Q\lambda/\sqrt b$, and the cross-term
coefficient in the exponent is $-1/(\sqrt b c_b)$ before $\chi^T C Q\lambda$.
Completing the square gives the entire retained polynomial
$$
 T_b\exp\!\left(\frac1{2s_b}\chi^T C A\chi\right),
 \qquad A=(1+\alpha)(1-\alpha QL^{-1}Q^*).                     \tag{1}
$$
Here $1+\alpha=s_b/c_b$. We use (1) at each fixed field with $T_b>0$. The kernel of $L$ is exactly
$\ker D\cap\ker Q$ by its Hermitian part. Along $D_m=m+(1-m)D$,
$m>0$, strict accretivity and continuation from $m=1$ give positive
Pfaffian with the original orientation. At $m=0$ on a singular $L$
the common kernel reduces both terms, and $Q$ vanishes there. Thus
$Q L_m^{-1}Q^*$ has finite limit and the entire retained polynomial
is zero. Original fine tags can still saturate this kernel. Formula (1)
extracts the sector with no such tags from the full density. It gives
no license to use its body as a divisor for arbitrary fine insertions.
Singular $D$ with invertible $L$ contributes in full.

Put $X=QL^{-1}Q^*$, $R=1-\alpha X$. Since
$D L^{-1}Q^*=Q^* R$, one gets
$\operatorname{Re}X=R^*R+\alpha X^*X$, hence
$\operatorname{Re}R=(1+\alpha)R^*R$. Therefore
$$
 A^*=\gamma A\gamma,\qquad A^TC=CA,\qquad
 \operatorname{Re}A=A^*A,\qquad \|A\|\le1.                    \tag{2}
$$
Also $\ker A=Q\ker D$, with $Q$ injective there. In one direction
$Lu=\alpha Q^*Qu$ on $\ker D$. Conversely $Rv=0$ implies
$u=\alpha L^{-1}Q^*v$ satisfies $Du=0$, $Qu=v$.
Both maps preserve chirality. Since $2A-1$ is unitary,
nonreal spectral spaces of $A$ pair under $\gamma$, the eigenvalue one
drops out, and $\operatorname{Tr}\gamma(1-A)=\nu$ is the original
index $\operatorname{Tr}\gamma(1-D)$. In particular
$\operatorname{Tr}\gamma A=-\nu$.

## 2. Measurable quartic and positive budget

Normalize $T_b\,d\mu_\beta$ on any positive physical Haar fiber or
on the whole gauge integral. Here $d\mu_\beta$ includes all original
plaquette factors. Denote expectation by $E$, $M=EA$, $B=A-M$.
In the exact retained logarithm
$$
 F(\psi)=\log E\exp(\psi^T C A\psi/2),
 \qquad \chi=\sqrt{s_b}\,\psi ,
$$
the quartic equals $F_4=E(\psi^T C B\psi)^2/8$. This evaluation is
just a bookkeeping of powers of $s_b$ in the polynomial. No Berezin
measure changes. Use left derivatives and define
$\mathcal T=(\gamma C^{-1})^{ij}\partial_i\partial_j$, summed in
the original ordered coordinates. For $q=\psi^T C B\psi/2$,
$\partial_j q=(CB\psi)_j$ and $\mathcal T q=\operatorname{Tr}\gamma B$.
The two first derivatives hitting different factors in $q^2/2$ give
$-\psi^T C B\gamma B\psi$. Thus
$$
 \begin{split}
 \mathcal T F_4&=-\psi^T C\gamma V\psi
                 -\tfrac12\psi^TC\,E[(\nu-E\nu)B]\psi,\\
 V&=\operatorname{Re}M-M^*M=E B^*B,\qquad
 0\le V=\tfrac14[1-(2M-1)^*(2M-1)]\le\tfrac14.                \tag{3}
 \end{split}
$$
The skew matrix $C\gamma V=E C B\gamma B$ is uniquely recovered
from the displayed polynomial after including the index covariance.
This term is necessary in a mixture. The physical positive-exponent
quadratic kernel is $M/s_b$.

For any nested sequence of revealed gauge data, keep the same final
$b$, same $T_b$ probability and same retained frame. Denote conditional
means and defects by $M_i,V_i$, and conditional expectation by $E_i$.
Expansion around the next conditional mean gives
$$
 V_i=E_i V_k+
 \sum_{l=i+1}^k E_i[(M_l-M_{l-1})^*(M_l-M_{l-1})],\qquad k>i.      \tag{4}
$$
Each cross term vanishes by conditioning on its earlier information.
The total positive cost is bounded by $1/4$ in operator order,
independently of the number and order of revelations. This also applies
when revealing successively finer physical gauge links. It does not
compare different $T_b$ probabilities. Equations (1)–(4) retain every
induced interaction. Only the specified degrees enter the quadratic
identity.

## 3. An uncharged first fiber on the entire collar

Take $b=3$ and all prescribed coarse links equal to identity.
Use the [original frame and path swaps §2](../joint65_20261211/overlap_joint_covariance_20261212.md).
The 80 site frames per cell remain Haar integrated. In tree coordinates
they disappear from (1), and $Q$ is constant. The hard link in
direction $\mu=0,1,2,3$ differs from identity by at most
$(6+4\mu)/120$ in fundamental operator norm. Indeed inside a cell the
number of swaps is $\sum_{\nu>\mu}r_\nu$, with an additional
$3\sum_{\nu<\mu}r_\nu$ for a crossing edge, $0\le r_\nu\le2$,
and each plaquette chord is at most $1/120$. The adjoint chord costs
at most twice the fundamental one.

In the [donor Wilson frame, lines 20–45](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L45)
the forward and backward hopping factors in each direction have
orthogonal spin ranges and act on orthogonal spin inputs. The squared
norm of their sum on a vector is bounded by the squared maximal adjoint
chord times the squared vector norm. Thus
$$
 \|H(U)-H(1)\|\le (6+10+14+18)/60=4/5.
$$
The free squared eigenvalues are
$1+2\sum_{\mu<\nu}(1-\cos p_\mu)(1-\cos p_\nu)\ge1$
including the thermal shift. The straight Hermitian interpolation
has gap at least $1/5$, so the sign trace is constant. At the free
endpoint the sign trace vanishes by the spin trace of $\gamma$ and
$\gamma\gamma_\mu$. This proves $\nu=0$ pointwise. No smallness
in probability or extrapolation from smooth continuum fields is used.

## 4. Exponential locality and a bound of order one inverse coupling parameter

Let $a_\beta=7680000/\beta$, $\beta\ge960^2$. For a matrix $Y$ let
$\|Y\|_\tau$ be the supremum of $\|e^{\tau f}Ye^{-\tau f}\|$ over
all real functions $f$ of coarse cells with neighboring differences
at most one, extended constantly to their fine sites. Use $\tau=2^{-22}$.
This submultiplicative norm respects adjoints and directly bounds the
block at cell distance $d$ by $e^{-\tau d}\|Y\|_\tau$ via the distance
function. Write subscript $0$ for the free endpoint, retaining the seam.
We obtain
$$
 \boxed{\|M-A_0\|_\tau\le 2^{40}a_\beta,\qquad
        \|V\|_\tau\le 2^{50}a_\beta.}                            \tag{5}
$$
These crude constants specify a sufficient regime.

Here are the bounds in detail. A superscript $f$ denotes the above
similarity. The [flat coarse theorem (1), (13)](../joint65_20261211/overlap_flat_fiber_finite_beta_20261212.md)
uses exactly the probability of (1) at $b=3$. It gives
$E\|U_e-1\|^2\le a_\beta$ for each hard edge. Simultaneous color
conjugation fixes the fiber and leaves its probability invariant.
Thus $E\operatorname{Ad}U_e$ is scalar. Its distance from identity
is at most $2a_\beta$ by taking the Hermitian part and using
$2- W-W^*=(W-1)^*(W-1)$ for a unitary $W$.
For $J=H-H_0$ where here $H_0=H(1)$, the eight shifts cost at most
two each under similarity. On each deterministic vector $v$ this gives
$$
 \|E J^f\|\le32a_\beta,\qquad
 (E\|J^f v\|^2)^{1/2}\le32\sqrt{a_\beta}\|v\|.                   \tag{6}
$$
The same bounds hold for adjoints by changing $f$ to $-f$.

For either sign write $R_t=(H\pm it)^{-1}$ and
$r(t)=(1/2+t^2)^{-1/2}$. The admitted donor gap gives
$\|R_t\|\le r(t)$. Since $\|H^f-H\|\le8(e^\tau-1)\le16\tau$,
$\|R_t^f\|\le2r(t)$. Use
$D=1/2+\gamma(2\pi)^{-1}\int_0^\infty[(H+it)^{-1}+(H-it)^{-1}]\,dt$.
The resolvent difference first gives $\|D^f-D\|\le32\tau$
using $\int_0^\infty r^2=\pi/\sqrt2$.
For $Y=D-D_0$, apply
$R_t-R_{t,0}=-R_t J R_{t,0}$ and (6). Next write the same difference
as $-R_{t,0}J R_{t,0}+R_{t,0}J R_t J R_{t,0}$.
The two outer resolvents are deterministic. Test between two vectors
and use Cauchy–Schwarz on the two occurrences of $J$ around the
uniform middle resolvent. With $\int_0^\infty r^3=2$ this proves
$$
 \begin{split}
 (E\|Y^f v\|^2)^{1/2}&\le(4\cdot32/\sqrt2)\sqrt{a_\beta}\|v\|
 \le128\sqrt{a_\beta}\|v\|,\\
 \|E Y^f\|&\le (4\cdot32/\sqrt2+16\cdot32^2/\pi)a_\beta
 \le8192 a_\beta .
 \end{split}
$$
The [first-lift bound](donor334-first-lift-review.md) gives
$\|G\|\le156$ for $G=(D+Q^*Q)^{-1}$. Since $Q$ intertwines the
weights, $\|G^f\|\le312$. Use
$G-G_0=-GYG_0=-G_0YG_0+G_0YGYG_0$ and
$A=2(1-QGQ^*)$. The same two-vector argument yields
$$
 \begin{split}
 \|E(A-A_0)^f\|&\le
 2\cdot312^2(8192+312\cdot128^2)a_\beta,\\
 (E\|(A-A_0)^f v\|^2)^{1/2}&\le
 2\cdot312^2\cdot128\sqrt{a_\beta}\|v\|.
 \end{split}
$$
The first constant is below $2^{40}$, the second below $2^{25}$.
Centering in the second bound only decreases the second moment.
In $V^f=E(B^{-f})^*B^f$ use both signs of $f$ and Cauchy–Schwarz.
This proves (5) without taking a supremum inside an expectation.

## 5. The scalar from the quartic at low thermal momenta

Translation by a cell preserves this fiber, with the usual seam signs
restoring antiperiodicity. Consequently $M,V,A_0$ act separately at
every coarse thermal momentum $p$, with time momentum an odd multiple
of $\pi$ divided by the retained time period. Use
$\delta(p)=\sum_\mu|e^{ip_\mu}-1|$.
The free coarse estimate is $\|A_0(p)\|\le312\delta(p)$.
Indeed $A_0=2QG_0D_0Q^*$ and on each fine free momentum the
eigenvalue $z$ of the normal Wilson operator $\gamma H(1)$ has
$|z|\ge1$. Thus $|1+z/|z||/2\le |1+z|$ by the triangle inequality.
On a coarse wave lifted by $Q^*$, each difference of translates
has norm $|e^{ip_\mu}-1|/\sqrt3$ times the original norm, since
only the boundary layer changes. The two spin directions in each
Wilson increment have orthogonal ranges as in §3. Summation proves
the stated estimate.

Write $J_p=\operatorname{Re}M(p)$ and $K_p=(M(p)-M(p)^*)/2$.
The first commutes with $\gamma$, the second anticommutes. In the
full unaltered operator equation (3) let
$V_{\rm e}=(V+\gamma V\gamma)/2$. Then
$$
 J_p-J_p^2=V_{\rm e}(p)-K_p^2=:W_p,\qquad
 [J_p,K_p]=V_{\rm e}(p)-V(p).
$$
In particular $J_p$ contains the entire scalar bilinear. Set
$u_p=312\delta(p)+2^{40}a_\beta$. Whenever $u_p\le1/4$,
$0\le J_p\le u_p$ by (2), (5). Hence $0\le W_p\le3/16$ and
$$
 \boxed{\displaystyle
 J_p=\frac{1-\sqrt{1-4W_p}}2=
 \sum_{n=1}^{\infty}\frac1n\binom{2n-2}{n-1}W_p^n.}                \tag{7}
$$
The square root is the positive one since $1-2J_p\ge1/2$.
The binomial series gives the coefficients, and truncation after
$n=k\ge1$ costs at most
$\|W_p\|(4\|W_p\|)^k/(1-4\|W_p\|)$ in operator norm.
By (3) and §3 the input $V$ is given entirely by the contracted
quartic. No independent same-chirality datum enters (7). In particular,
$$
 0\le J_p-V_{\rm e}(p)=J_p^2-K_p^2\le u_p^2\,1.                  \tag{8}
$$
The upper bound follows also by averaging $M^*M$ with its
$\gamma$ conjugate. On $\delta(p)\le1/\beta$ the exact error
after the quartic subtraction is at most
$(312+2^{40}\cdot7680000)^2/\beta^2$, with factor $1/s_3=3/2$
in the original quadratic kernel. For $\beta=4/g^2$ this is a
fourth-power bound in $g$. It does not require a loop expansion
or a Taylor remainder at the singular fine inverse. The finite
thermal momentum set need only obey the displayed inequalities.
For instance its lowest frequency obeys $\delta(p)\le1/\beta$
if the coarse time period is at least $\pi\beta$ and spatial
momenta vanish.

The identity coarse configuration specifies a genuine density
evaluation, not a positive-probability event in the coarse link law.
Equations (5)–(8) do not bound nonflat coarse means or prove their
next-step admission. The quartic in (8) has not been removed from
the action. Its contraction is exponentially local by (3), (5), which
does not imply locality of the uncontracted quartic. At lattice spacing
$a$, converting the original first-block remainder to inverse physical
length would cost $1/(3a)$ in addition to $1/s_3$. An inverse logarithm
squared alone does not pay that factor. Extending the chiral relation
with its index term and a uniform small branch through changing
physical widths is the missing running estimate. B08.5, C14–C17 and
the score are unchanged.

Run `python3 -I -B check_overlap_quartic_chiral_flow_dec16.py` from this
directory for exact finite tests of the contraction, index term,
conditional increments, the series and constants. These algebraic
fixtures do not integrate the physical gauge law.
