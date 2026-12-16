# A reflected local pressure estimate in the unrestricted overlap vacuum

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at D01, D02 and E11.
Human operator Li Botao. OpenAI Codex GPT-6 /root/gauge, analysis
and exact checks. OpenAI Codex GPT-6 /root/pressure_review contributed
the simultaneous mass bound and shifted mass cancellation in §6.
16 December 2026. Relative inputs use
main **26b129885a391399e506eb9781f6badb5f4d6e26**.

## 1. Unrestricted moment and pressure increments

Keep $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a fixed positive
compact interval, periodic gauge and spatial spin, antiperiodic time
spin and the [original smooth gauge collar](gauge_weight.md).
Use the original adjoint half overlap $D$, $D_m=D+m(1-D)$, charge
$C$, positive exponent, $p_m=\operatorname{Pf}(CD_m)$,
$Z_m=\int p_m\,d\mu_\beta$, $Z_{\rm g}=\int d\mu_\beta$ and
$\mathbb E_{\rm g}$ for normalized pure gauge expectation. A subscript
$\mathrm f$ denotes identity links on the same thermal grid.
The [November sign identities and half normalization, lines 14–20 and 52–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
give unitarity of $2D-1$ on the admitted support. With the
[original orientation](measure_and_chiral.md) and the
[untwisted quartet input](../chiral_flow_20261216/chiral/mass_quotient.md)
including $4\mid\dim_{\mathbb C}\ker D$, take one squared singular
value $v_i$ of $D$ per quartet. For $0\le m\le1$ put

$$
 u=\beta^{-1},\quad \ell=1+\log\beta,\quad
 s=\beta^{-53/50},\qquad
 p_m=\prod_{i=1}^{3V}[v_i+m^2(1-v_i)],\quad
 C_m(u)=\prod_{i=1}^{3V}\max\{v_i+m^2(1-v_i),u^2\}.
$$

For fixed $p\ge1$ and sufficiently large $N$,

$$
 \boxed{\displaystyle
 0\le\log\mathbb E_{\rm g}\sup_{0\le m\le1}
       \left(\frac{Z_{\rm g} C_m(u)}{Z_m}\right)^p
      \le C_p V s .}                                                \tag{1}
$$

For $0\le m,m'\le9/10$,

$$
 \boxed{\displaystyle
 \left|\log\frac{Z_{m'}p_{m,\mathrm f}}{Z_m p_{m',\mathrm f}}\right|
      \le CV\left(\frac{|m'-m|}{\beta}+s\right).}                    \tag{2}
$$

These estimates include $m=0$. The improvement over
[joint pressure (1)–(2)](../joint65_20261211/joint_pressure_integral_dec12.md)
is in the error budget for the original normalization. We keep one
common quadratic center for each mass and estimate its increments.
We do not identify that center to the new accuracy with the infinite
momentum integral.

## 2. An interior sum controlled by the energy in one cube

Write $A=\mathrm{chir}\,D_m$, $F_m(t)=\tfrac14\operatorname{Tr}\log(A^2+t^2)$
and $f_y$ for the contribution of its full diagonal block at $y$.
Use the scales

$$
 t=\beta^{-1/16},\qquad H=3^{\lfloor(\log_3\beta)/8\rfloor}.
$$

In particular $2H\mid N$ eventually and $Ht\ge\beta^{1/16}/3$.
For a cube of $H$ sites per side use its internal links and faces
only. Let $E$ be the sum of the internal fundamental deficits
$1-\operatorname{tr}_{\mathbf 2}U_f/2$.
Extend the links to period $2H$ in each direction by alternately
reflecting the cubes. Reverse links by inversion, and put identity
on all crossing links. This is the pullback by the coordinate fold
of period $2H$ with consecutive values
$0,1,\ldots,H-1,H-1,\ldots,1,0$.
Every internal face is copied, possibly with changed orientation or
base vertex. Every crossing face is trivial. The extension is
gauge covariant since both endpoints of each crossing link fold
to the same vertex. Tile the full $N$ grid this way, **keeping the
thermal spin seam**. Let $I$ consist of the sites in the first cube
at distance at least $\lfloor H/4\rfloor$ from its boundary. Define

$$
              W=\sum_{y\in I}(f_y(t;U_{\rm ext})-f_y(t;1)).
$$

The trace at one site is invariant on shifting the spin seam by
site signs. Thus $W$ is independent of placement, including boxes
meeting the seam. On a physical field, the original interior sum
and $W$ differ by at most $CH^4 t^{-C}e^{-ctH}$ by
[locality (2)](../joint65_20261211/overlap_quadratic_pressure_dec12.md).
Both fields have the uniform Wilson kernel gap, and coincidence on
the inner neighborhoods suffices by the two contour resolvents in
that proof.

On all admitted interiors,

$$
                |W|\le C\ell^2(E+(2H/N)^4).                         \tag{3}
$$

In fact [transported resolvent (1), (5), (9)](../joint65_20261211/transported_resolvent_dec12.md)
also bounds the trace difference restricted to **any subset of
diagonal sites** by $C(1+E_{\rm full})(1+\log(1/t))^2$.
For the resolvent at height $a$ insert its diagonal indicator
$J$ in $\operatorname{Tr}J(-KL+G L^2)$ there. The bound on
$\operatorname{Tr}KL$ in §3 of that proof sums absolute bounds
over the base sites after the color trace. Dropping sites preserves
it. The second term costs at most $a^{-1}\|L\|_{\rm HS}^2$.
Integrate from $t$ to infinity. Apply this to all copies of $I$
in the **same** orientation at displacements divisible by $2H$.
The left side is $(N/(2H))^4|W|$ by translation, and
$E_{\rm full}=(N/H)^4 E$. This proves (3). The argument does not
reflect a fermionic probability.

## 3. Quadratic estimate without a growing neighborhood factor

Use tree link logarithms $X$ in the fundamental Lie algebra norm,
zero on the tree, $d=\max_e|X_e|$, linear curl $B$ and
$Q=\|BX\|_2^2/2$. Use the increasing-axis trees of
[tree roots §2](../november_majorana_transfer_20261201/wilson_tree_roots_dec16.md).
Let $W^{(2)}(X)=[z^2]W(\exp(zX))$. We claim

$$
 \begin{aligned}
 |W^{(2)}(X)|&\le C\ell^2 Q &&\text{on every tree, all real }X,\\
 |W-W^{(2)}(X)|&\le C_A\ell^2 H d E
      &&\text{on the charts specified below}.                       \tag{4}
 \end{aligned}
$$

For the second bound take $\beta E\le A_0 H^4$ for fixed large
$A_0$ and any root satisfying the two bounds of tree roots (2).
Here and below the subscript $A$ on a constant allows dependence
on $A_0$. At least one such root exists. Then
$d^2\le C H E$, $\|X\|_2^2\le C H^2 E$ and
$Hd\le C_A H^{7/2}/\sqrt\beta=o(1)$.
By the bounded face incidence Taylor estimate
$\left|\sqrt{2E}-\|BX\|_2\right|\le C d\|X\|_2$,
so $|Q-E|\le C H d E$. These estimates depend only on
internal plaquettes.

Here is a real polynomial argument for both lines. If $d=0$
the claims follow directly. For the first line take
$R=1/(H^3 d)$, $P=Q$. For the second take $R=1/(H d)$, $P=E$.
For real $|z|\le R$ the folded field is near identity and its
internal energy satisfies

$$
       E(z)\le C(z^2 Q+ z^4 d^2\|X\|_2^2)\le C z^2 P .
$$

For the first line use the linear tree paths of at most $3H$
signed curls to get $d^2\le CH Q$ and $\|X\|_2^2\le CH^5 Q$.
For the second use the selected root. Respectively
$R^2 P\ge cH^{-7}$ and $R^2 P\ge c H^{-3}$.

The analytic continuation uses inverse reverse hops and the fixed
Wilson contour, with the two heights $\pm ia$ for $a\ge t$ as in
[locality §2](../joint65_20261211/overlap_quadratic_pressure_dec12.md).
For complex $|z|d\le c t$ the change of $A$ from free has norm
$\le C|z|d$. The resolvent difference has norm at most
$C|z|d/a^2$ by the Neumann series, so integration bounds the
continued $W$ by $C H^4$. On $|z|\le R$, the Taylor remainder
after degree 20 is at most $C H^4(Rd/(ct))^{21}$ by Cauchy,
with $Rd/(ct)\to0$. This is $o(R^2P)$ in both cases since

$$
 H^{11}(H^3t)^{-21}\longrightarrow0,\qquad
 H^7(Ht)^{-21}\longrightarrow0 .
$$

On the real interval $[-R,R]$, (3) now bounds that Taylor
polynomial by $C\ell^2 R^2P$, since $(2H/N)^4=o(H^{-7})$.
Rescale to $[-1,1]$ and interpolate at 21 fixed distinct points.
Each coefficient of $z^a$ for $0\le a\le20$ is bounded by
$C\ell^2 R^{2-a}P$. The constant and linear terms vanish by
subtraction and simultaneous color invariance, respectively.
Taking $a=2$ proves the first bound. For the second, $R\to\infty$,
so terms from 3 to 20 at $z=1$ cost $C\ell^2 P/R$. The analytic
tail at 1 costs at most the above tail estimate times $R^{-21}$.
This proves (4).

## 4. Concentration at the center of the same quadratic form

Use the Gaussian mass $G=\int e^{-\beta Q}\prod_e d^3 X_e/(2\pi^2)$
over off-tree coordinates, normalized expectation $\mathbb E_Q$,
and put $a_m=\beta\mathbb E_Q W^{(2)}/|I|$.
This is independent of the root. Indeed the linear tree change
preserves curl and Gaussian mass by the integer inverse in tree
roots §2. The quadratic form is unchanged by adding a vertex
gradient. To see this, gauge rotate $\exp(zX)$ at the vertices by
$\exp(zY_x)$, extending rotations by the same fold. Its logarithms
to first order are $z(X_e+Y_x-Y_y)$ on links from $x$ to $y$.
The linear term of $W$ vanishes and gauge invariance gives equality
at order two. In particular $|a_m|\le C\ell^2$ by (4).

For this section remove the gauge weight constant at identity per
face. Let $Z_H(b)$ be the open internal gauge integral tilted by
$\exp(b\beta W)$. Set $\theta=\beta^{-1/16}$ and
$\rho=|I|/H^4\ge c>0$. Uniformly for $|b|\le\theta/\rho$,

$$
 \log(Z_H(b)/G)
 \le b |I|a_m+C H^4(H^{-1}+\theta^2\ell^4),\qquad
 \log Z_{\rm g}\ge (V/H^4)\log G-C V\ell/H .                         \tag{5}
$$

We detail the use of the pure Gaussian bounds of
[tree shell §2](../november_majorana_transfer_20261201/wilson_tree_shell_dec16.md)
here since the gauge collar, size and insertion differ.

* Each collar quotient is at most one and is bounded below by
  $\exp(-C E_f)$ near identity for face deficit $E_f$ by
  [open charts §2](../joint65_20261211/creutz_response_dec12.md).
  By (3) the tilt spends at most a quarter of the action eventually,
  plus $o(1)$ in log. Thus the high energy open integral with
  $\beta E>A_0 H^4$ costs at most $G e^{-c_A H^4}$ by open charts
  (2), using its independent internal faces. The tilt is evaluated
  only on the support.
* Else sum over the $H^4$ roots satisfying §3 on their respective
  subsets. The Haar density is at most its value at zero. In any
  one such chart the exponent is at most
  $-\beta(Q-bW^{(2)})+C_A H^5 d$ by (4) and $|Q-E|\le C H d E$.
  Keep the actual maximum $d$. For the Gaussian with this new
  quadratic precision, each real link coordinate has variance at
  most $6H/\beta$ by the linear paths and $|bW^{(2)}|\le Q/2$.
  Extend the upper integral to the whole chart. Bounding the
  exponential of the maximum by a sum of signed coordinate
  exponentials costs $C_A(\log H+H^{11}/\beta)\le C_A' H^3$
  in log, including the roots. In standard Gaussian coordinates
  $\beta W^{(2)}$ has dimension $\le12 H^4$ and eigenvalue moduli
  $\le C\ell^2$ by (4). The log Gaussian mass ratio differs from
  $b |I|a_m$ by at most $C H^4 b^2\ell^4$ by the quadratic
  remainder of $-\log(1-x)$. This proves the first estimate, since
  $|b|\,|I|\,|a_m|=o(H^4)$.
* For the second estimate partition into whole cubes. Use the
  fixed corner tree and the boundary Gaussian multiplier of
  [tree roots §4](../november_majorana_transfer_20261201/wilson_tree_roots_dec16.md)
  at precision $\beta(1+1/H)$. As in tree shell §2 impose
  $\|X\|_2^2\le C H^6/\beta$, $d^2\le C H^4/\beta$ and boundary
  maximum $\le\beta^{-1}$. These retain at least half the
  normalized Gaussian probability and the log mass loss per cube
  is at most $C H^3\ell$. The face error squared times $\beta$
  costs $CH^{10}/\beta\le C H^2$, so Young's inequality with
  loss $1/H$ costs $C H^3$ in log. The Haar log loss is bounded
  by $C\|X\|_2^2$. Internal collar log loss is at most $CE$,
  bounded here by $C\|X\|_2^2$ by bounded incidence. Crossing
  links are integrated in their $\beta^{-1}$ balls in these frames,
  costing at most $C H^3\ell$ in log with all crossing faces.
  These arguments require whole cubes and $H^8\le\beta$, without
  any dyadic decomposition.

Average over all translates of the tiling. Each site is retained
with fraction $\rho$. Jensen, the locality error of §2 and deletion
of the remaining gauge factors in the numerator give, by (5) with
$b=\pm\theta/\rho$,

$$
 \log\mathbb E_{\rm g}
  \exp\!\left(\pm\theta[\beta(F_m(t)-F_{m,\mathrm f}(t))-Va_m]\right)
      \le C V(\ell/H+\theta^2\ell^4).
$$

The locality contribution is smaller than $V$ times any inverse
power of $\beta$. The displayed bound is $o(V\theta\beta^{-3/50})$,
since $1/16+3/50<1/8$. Exponential Markov, then
[joint pressure (8)](../joint65_20261211/joint_pressure_integral_dec12.md)
with our $t$, give for each mass

$$
 \boxed{\displaystyle
 \left|\log(C_m(u)/p_{m,\mathrm f})-Va_m/\beta\right|\le C V s}
 \quad\text{outside pure probability at most }e^{-cV\beta^{-2/3}}.     \tag{6}
$$

Indeed that subtraction uses only the
[common count (1)](../joint65_20261211/joint_projected_residual_dec12.md)
and [opposite shifts (2)](../joint65_20261211/joint_two_sided_trace_dec12.md).
The errors per site are $O(u^2+t/\beta+\beta^{-4/3}\ell)=o(s)$.
We retain the comparison at height $t$ as well.

## 5. A real lower bound through the last singular value

We need the following strengthened
[uncapping event (1)](../joint65_20261211/overlap_large_frames_dec12.md),

$$
 \mathbb P_{\rm g}(\mathcal A)\ge e^{-C V s},\qquad
 0\le\log(C_m(u)/p_m)\le C V s
                 \quad\text{on }\mathcal A,\quad 0\le m\le1 .         \tag{7}
$$

Here are the complete changes to the powers in that argument.
In [transverse transport §§1–5](../joint65_20261211/overlap_transverse_transport_dec12.md)
take $L=\lfloor\beta^{133/125}\rfloor$,
$d=\lfloor\beta^{1/5}\rfloor$, $r=\lfloor\beta^{133/500}\rfloor$
in the notation there. Keep all other periods as prescribed
there in terms of $L$. The second-difference estimate (1) there
uses only the transverse volume bound $8LB^2$ and
$B=2L\lceil1+\log\beta\rceil$. The endpoint derivatives, one-step
restrictions and kernel norm (6) are unchanged since $d$ is
unchanged. In the last two sections use tilt $\beta^{67/1000}$
and threshold $\beta^{-133/2000}$ in place of $\beta^{2/25}$
and $\beta^{-3/40}$.

* The tilt decreases. Hence (10)–(11) still hold.
  For the exponential moment (12) the power of $\beta$ in the
  length times the squared tilt times $\beta^{-6/5}\ell$ is
  $133/125+134/1000-6/5=-1/500$. The cell factor remains bounded.
  The cell distance error $O(L\beta^{-3})$ is below the threshold.
  The product of tilt and threshold is $\beta^{1/2000}$,
  sufficient for every polynomial union used there.
* Splitting the short side into at most $1+r/d$ pieces now costs
  $C(1+r/d)(\beta^{-133/2000}+d\sqrt{d\ell/\beta})
   \le C'\beta^{-1/2000}$.
  Thus the second line of transverse transport (3) holds with
  this last power. Its first line is unchanged.
* In uncapping §§2–3 use the largest ternary $q\le L$.
  The small-frame error (2) there tends to zero since also
  $r\sqrt{d\ell/\beta}\to0$. The final link bound is
  $C(r^{-1}+\sqrt{r\ell/\beta})\le C'\beta^{-133/500}$
  since $3\cdot133/500<1$. The matched boundary log cost per
  site is $C\ell/q=o(s)$.
* In uncapping §4 the real interval length $\beta^{-6}$ still
  gives displacement Lipschitz constant $C\beta^{-6}qd=o(\beta^{-4})$,
  so its gauge and Jacobian estimate (5) is unchanged.
  Use the new operator perturbation $D_0=C_*\beta^{-133/500}$.
  The same three trace subtractions and free fourth moment in
  (6) there give mean log cost per site
  $C(D_0^4\ell^2+\beta^{-2}/D_0)=o(s)$ for the shift $\beta^{-2}$.
  The remaining clipped slots add at most
  $C(u+D_0)^4\ell=o(s)$ by the free count and the operator bound.
  Here $4\cdot133/500=133/125>53/50$.

The same Markov step and monotonicity in $m$ yield (7). This
construction supplies only a lower integral. No part of (1)
conditions the numerator on $\mathcal A$.

## 6. Integration and cancellation of the center

The pure log moment of order $2p$ of $C_m(u)/p_{m,\mathrm f}$
is at most $C_p V\ell^2/\beta$ by
[joint pressure §4](../joint65_20261211/joint_pressure_integral_dec12.md).
Cauchy–Schwarz therefore bounds the exceptional part of its
$p$ moment in (6) by $e^{-c'V\beta^{-2/3}}$.
Since $|a_m|\le C\ell^2$, the full $p$ moment has log at most
$p V a_m/\beta+C_p V s$. Intersect (6) and (7), retaining at
least half the probability in (7). Integration there gives

$$
 \left|\log\frac{Z_m}{Z_{\rm g}p_{m,\mathrm f}}-Va_m/\beta\right|
       \le CVs .                                                     \tag{8}
$$

For the upper side use $p_m\le C_m(u)$. This proves (1) at each
fixed mass, including the lower side by Jensen. For the simultaneous
version partition the interval by the continuous increasing function
$\log Z_m$ with gaps at most one in that function. Only $O(V)$
endpoints are needed since $Z_1=Z_{\rm g}$ and
$\log(Z_{\rm g}/Z_0)\le CV$ by (8) and the free log bound.
Both $C_m(u)$ and $Z_m$ are nondecreasing. Thus their quotient
on each interval is at most $e$ times its value at the right
endpoint. Sum the $p$th moments over the endpoints, using
$\log V=o(Vs)$, to obtain (1).

For any pair $m,m'$ in (2), intersect the two good sets for
the comparison at height $t$ with the common event in
[two-sided trace (1)](../joint65_20261211/joint_two_sided_trace_dec12.md).
This has positive pure probability. On any one field in the
intersection write $A_m=\mathrm{chir}\,D_m$ with the mass displayed.
Use $A_m^2=D^\dagger D+m^2(1-D^\dagger D)$ to obtain

$$
 \partial_m(F_m(t)-F_{m,\mathrm f}(t))
 =\frac{m(1+t^2)}{2(1-m^2)}\operatorname{Tr}
        [(A_m^2+t^2)^{-1}-(A_{m,\mathrm f}^2+t^2)^{-1}].
$$

Indeed $(1-m^2)(1-D^\dagger D)=(1+t^2)-(A_m^2+t^2)$ and the
identity terms cancel. To use the opposite shifts **without** a
loss $m/t$ put

$$
 \lambda=(2-m^2)/2,\qquad
 a=m/\sqrt{2-m^2},\qquad z=\sqrt{(m^2+2t^2)/(2-m^2)} .
$$

Then $A_m^2+t^2=\lambda(A_a^2+z^2)$, $0\le a\le1$,
$t\le z\le1$ eventually and $m/z\le\sqrt 2$. The inverse of
$A_a^2+z^2$ equals the difference of the two resolvents at
$iz,-iz$ divided by $2iz$. Thus the second line of two-sided
trace (1) bounds the derivative throughout the interval by
$CV(m/z)(1/\beta+\beta^{-4/3}/t)\le C'V/\beta$ in modulus. Integrating
and using §4 at the two endpoints gives
$|a_{m'}-a_m|/\beta\le C(|m'-m|/\beta+s)$.
Substitute in (8) to obtain (2).

The [transfer](overlap_reflected_transfer_dec16.md) gives consequences
for the unrestricted coefficient laws, transported sources and
small spectral window. The extensive allowance $Vs$ remains.
[Exact checks](check_overlap_reflected_pressure_dec16.py) test the
fold, interpolation and scale inequalities and the finite identities
used in the transfer.

Signed by OpenAI Codex GPT-6 /root/gauge under Li Botao.
