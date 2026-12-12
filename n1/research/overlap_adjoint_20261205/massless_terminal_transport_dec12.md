# Terminal gauge products at zero mass in the full overlap integral

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap C14, C15 and C18.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **86ea1af8b6b3bb87bd4ff701d84d06848e14303d**.
[Directional concentration](directional_haar_concentration_dec12.md)
**ae0339fd33e568e5265b5793afbb495a1001e06b**.
[Original clipped pressure (2)](../joint65_20261211/joint_pressure_integral_dec12.md)
**d60c961bd7e1dedecddad16c665f0a551599f147**.

## 1. One direction conditional on all transverse fine links

Use the [November full operator](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64)
$D=(1+\mathrm{chir}\,\mathrm{polarity}(H))/2$ on the
[actual adjoint field](measure_and_chiral.md). Take $N=32\cdot3^j$,
$V=N^4$, periodic gauge and spatial spin, antiperiodic spin
in time, $\beta/\log N$ in a compact positive interval and
**any** $0\le m\le1$. With $D_m=m+(1-m)D$ retain the positive
Majorana exponent and $\operatorname{Pf}(C)=1$. Write
$p_m=\operatorname{Pf}(CD_m)\ge0$,
$Z_m=\int p_m\,d\mu_\beta$ with the original [collar](gauge_weight.md),
and $\mathbb P_m=p_m\,d\mu_\beta/Z_m$.

At any spacing $b$ dividing $N$ with $n=N/b\ge2$, take the
list of straight positive $\mu$-edges, endpoints $v$, full
transverse fine links $U_{\ne\mu}$ and independent vertex
rotations $A_\mu$ of the [concentration estimate (1)](directional_haar_concentration_dec12.md).
The list can be any nonempty subset. For origin $x$ let
$\rho_x$ be the joint distribution of $W_x,U_{\ne\mu}$ under
$\mathbb P_m$. Supremum over Borel events defines
$d_{\rm TV}$. Write $A_\mu^*\rho_x$ for the law after the
rotations. With $d=\min(v^2,n^4)$, $b\ge C\beta\log(2v)$,
put

$$
  \eta=\frac v\beta+\exp\left[-\frac{c b}{\beta\log(2v)}\right]
              +\sqrt{d\log(2v)}\,\beta^{-1/440}.
$$

Then for every origin, uniformly in the mass,

$$
 \boxed{\displaystyle d_{\rm TV}(\rho_x,A_\mu^*\rho_x)
                         \le C\eta .}                                \tag{1}
$$

The right side is $C\beta^{-1/440}$ for the complete terminal
list in one direction at $b=N/32$. Below, if any estimate for
probabilities exceeds one it can be replaced by one.

This includes conditioning on all three transverse fine
directions. It even allows retaining the conjugacy classes
of the ordered products around **all complete straight cycles
of the list**. Denote these classes together with the transverse
links by $Y$. For each such $Y$ write $\mathcal H_Y$ for
the following probability on the tested edges.

* On every path component use independent Haar edges.
* On each full coordinate circle of $n$ edges use independent
  Haar on the first $n-1$ links. Draw the full product independently
  by uniform conjugation in the given class. Solve for the last
  link by left division, preserving the cyclic order.
* Use independent choices on distinct components.

Then

$$
 \boxed{\displaystyle
 \mathbb E_m\,d_{\rm TV}\bigl(\mathcal L_m(W_x\mid Y),\mathcal H_Y\bigr)
                    =d_{\rm TV}(\rho_x,A_\mu^*\rho_x)\le C\eta .}      \tag{2}
$$

Indeed, for any **fixed** input list on a path, choose its
initial vertex rotation first. Given that rotation, reveal
the remaining rotations successively along the path. Each
next transformed link is independent Haar by left translation.
For a circle the same proof leaves the product conjugated
by the first rotation. The other $n-1$ rotated links have
conditional law independent of this first rotation. This
also treats $n=2$ with its two distinct positive edges.
The kernel therefore preserves $Y$ and draws exactly
$\mathcal H_Y$. The two joint laws have identical $Y$ marginal.
The variation disintegrates over this marginal. For example,
dominate both conditional probabilities by their sum, take
the positive part of the density difference and integrate.
A jointly measurable choice follows also by taking the
density on the joint space and disintegrating its defining
integrals on a countable generating algebra.

## 2. Transfer in the original vacuum units

Set $u=\beta^{-1}$ and $s=\beta^{-221/220}$. The full clipped
product $C_m(u)$ uses each singular value once per skew pair,
replacing it by its maximum with $u$. It bounds $p_m$.
The cited [second moment](../joint65_20261211/joint_pressure_integral_dec12.md)
gives for every event $B$,

$$
 \frac1{Z_m}\int_B C_m(u)\,d\mu_\beta
 \le \left[\mathbb E_{\rm g}\left(\frac{Z_{\rm g} C_m(u)}{Z_m}\right)^2
     \mathbb P_{\rm g}(B)\right]^{1/2}
 \le e^{C V s}\mathbb P_{\rm g}(B)^{1/2}.                            \tag{3}
$$

Here the pure probability uses $Z_{\rm g}=\int d\mu_\beta$.
For **any** family $f_x$ as in the concentration proof and
any fixed $K>0$, take $B$ to be the event

$$
 \left|\frac1V\sum_{x\ \mathrm{fine\ origins}}
                    (f_x-A_\mu f_x)(W_x,U_{\ne\mu})\right|> C_K\eta .
$$

In (1) there take the excess above the first two terms to be
$C'_K\sqrt{d\log(2v)}\,\beta^{-1/440}$. When this exceeds
two use the empty event instead, increasing $C_K$ so the
displayed event is empty as well. The pure exponent is
at least $c(C'_K)^2 V s$. Thus, uniformly over the test family,

$$
          \frac1{Z_m}\int_B C_m(u)\,d\mu_\beta\le e^{-K V s}.         \tag{4}
$$

For the vacuum (4) bounds the expectation of the absolute
average by $C_K\eta+2e^{-KVs}$. At each $x$ choose an
indicator whose expectation difference is the positive total
variation there. These are choices made from the laws before
sampling any field. This proves (1) first **averaged over
origins**. The vacuum is translation invariant. Indeed the
spin seam moves back by scalar site signs and translations
permute complete spin-color blocks of even size, preserving
the Pfaffian. The transverse variable is just relabeled.
Consequently all the distances agree and (1) follows.

## 3. Signed sources and the complete top word

For any single real or complex weight $J(U)$ write
$\nu=J\,d\mu_\beta/Z_m$ and $\|\nu\|$ for its total
variation mass. Let $\nu_x$ denote its pushforward to the
variables of (1). Suppose $|J|\le L C_m(u)$, $L>0$. For
fixed $K>0$ we have

$$
 \boxed{\displaystyle
  \frac1V\sum_{x\ \mathrm{fine\ origins}}\|\nu_x-A_\mu^*\nu_x\|
                   \le C_K\eta\|\nu\|+4L e^{-KVs}.}                  \tag{5}
$$

For a real weight choose at each $x$ the sign attaining
the real variation mass of the difference. Bound the
integral of the resulting average on $B^c$ by $C_K\eta\|\nu\|$
and use (4) on $B$. Split a complex weight into its real
and imaginary parts. This proves (5). The source may depend
on the whole microscopic field, but is held fixed as the
**test grid** is translated.

For $2a$ arbitrary unit fermion rows even depending on the
field, the [undivided coefficient maximum](../joint65_20261211/overlap_physical_tails_dec12.md)
is the product of all singular pairs after the first $a$.
Thus $L=\beta^a$ suffices. There is no division by a
fieldwise Pfaffian. In particular the exponential remainder
is negligible uniformly for $a\log\beta\le KVs/2$.

For the full physical terminal word fix **its own** origin
and $b=N/32$. With $r=12\cdot32^4$ and $c_b=(1-b^{-1})/2$
take the [actual coisometry](uv20_exact_blocking.md) $Q_b$
and set

$$
 T_b=c_b^{r/2}\operatorname{Pf}
       \left(C[D+(bc_b)^{-1}Q_b^*Q_b]\right).
$$

At $m=0$ the [undivided top expansion (2)](../joint65_20261211/overlap_physical_tails_dec12.md)
and the [nonnegative coefficients](terminal_normalization_equivalence.md)
give for $b\ge3$

$$
  c_b^{r/2}p_0\le T_b
     \le c_b^{r/2}\left(1+\frac{\beta}{bc_b}\right)^{r/2} C_0(u)
     \le C_r C_0(u).
$$

This includes the [detected exact zero modes](fixed_resolution_saturation.md).
The bound with another $C_r$ covers every physical terminal
coordinate coefficient with its original contacts. After
normalizing $T_b$ by its **own** integral, (1)–(2) therefore
hold in mean over the test origin by (5), since
$\int T_b\,d\mu_\beta/Z_0\ge3^{-r/2}$. No upper bound on
this last ratio was used. The averaged estimate alone does
not select the test origin aligned with the top.

## 4. All directions and the remaining winding variables

Test a graph consisting of arbitrary subsets of the positive
edges in each direction, reading reversed edges by inversion.
For each nonempty direction use its own $\eta_\mu$ from (1).
Write $\rho$ for the vacuum distribution of this graph
at a fixed origin. The four vertex averages act independently
on the four lists, even at a common vertex. Since every
other list uses only transverse links for that direction,
(1), variation contraction and telescoping give

$$
 \boxed{\displaystyle
 d_{\rm TV}\left(\rho,\prod_{\mu\ \mathrm{tested\ axes}}
                    A_\mu^*\rho\right)
                 \le C\sum_{\mu\ \mathrm{tested\ axes}}\eta_\mu .}   \tag{6}
$$

Here the product denotes composition on the **same** law.
The comparison law first retains the joint distribution of
the conjugacy classes of all complete straight windings.
Conditional on these it uses the independent constructions
of §1 in every direction. No independence of the classes is
assumed. The same telescoping applies to (5) with the average
over test origins outside the distance.

Let $\pi$ record the ordered list of these winding classes,
represented in $SU(2)$ by their fundamental traces. Write
$dW$ for product Haar probability on the graph and $\pi_*$ for
pushforward. Since $dW$ is invariant under every rotation and
has the same conditional construction, we have

$$
 \boxed{\displaystyle
 0\le d_{\rm TV}(\rho,dW)
       -d_{\rm TV}(\pi_*\rho,\pi_*dW)
       \le C\sum_{\mu\ \mathrm{tested\ axes}}\eta_\mu .}             \tag{7}
$$

The lower inequality is contraction. For the upper one,
reconstruction from classes is itself a probability kernel,
so (6) and the triangle inequality suffice. Under $\pi_*dW$
the traces are independent, each with density
$\sqrt{4-t^2}/(2\pi)$ on $-2<t<2$ from $t=2\cos\theta$.

Consequently all edges in any graph omitting at least one
positive edge from each straight coordinate circle are
jointly product Haar up to (6). This allows many closed
loops using several directions. For the full period-$n$
graph the right side of (6) is bounded by

$$
 C\left(\frac{n^4}{\beta}
   +e^{-c b/(\beta\log(2n))}
   +n^2\sqrt{\log(2n)}\,\beta^{-1/440}\right).
$$

It tends to zero, for instance, through any sequence of
allowed spacings with $n^4\log(2n)=o(\beta^{1/220})$.
For any fixed number of vertices it suffices that
$b/\beta\to\infty$.

For a single elementary terminal face $W_f$ at $b=N/32$,
the path construction already implies for every $0\le a\le2$
and $\varphi=2\arcsin(a/2)$,

$$
 \left|\mathbb P_m\{\|1-W_f\|_{\rm op}\le a\}
       -\frac{\varphi-\frac12\sin(2\varphi)}{\pi}\right|
                  \le C\beta^{-1/440}.                               \tag{8}
$$

Indeed each of the four edges is distinct and the Haar
radial density is $2\sin^2\theta/\pi$. A rectangular
product of nonwrapping sides has the same estimate.
For a bounded character divided by the dimension in any
nontrivial irreducible representation the absolute expectation
on either product is at most $2C\beta^{-1/440}$ by the
zero Haar integral. This is uniform in the representation.

[Finite checks](check_massless_terminal_transport_dec12.py)
cover the conditional orbit law, the winding reduction,
the normalization cost and the exponents. The complete
massless winding-class law in (7), the physical top ratio
and reentry of the full blocked interaction remain open.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
