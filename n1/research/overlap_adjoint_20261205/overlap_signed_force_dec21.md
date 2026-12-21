# The signed collar force and the differentiated minor on every link

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap E07 at C14 and C18.
Li Botao, operator. OpenAI Codex GPT-6 /root, 21 December 2026 UTC.
Input main **dfc756a0486892f97da2446a001cd213e541db0a**.

## 1. Signed estimates in original units

Use the [gauge product](gauge_weight.md) and
[the actual force (2)–(4), (14)–(17)](ward20_current_and_defect.md)
at **e15e7ad13ed0742d07ce68b7cd1c07cabbcfda36**. Keep the
[November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64),
positive single Majorana exponent, periodic links and spatial spin,
antiperiodic time, $N=32\cdot3^j$, $V=N^4$, $\beta=4/g^2$ with
$\beta/\log N$ in a compact positive interval. As in
[corner pressure (1)–(3)](overlap_corner_pressure_dec19.md)
at **2308b625ea94d9812a908e29ab7cac40c6e59246**, use
$\ell=1+\log\beta$, $s=\ell^{33}\beta^{-3/2}$ and the pure gauge
probability $\mathbb P_{\rm g}=d\mu_\beta/Z_{\rm g}$. Write
$E_f=1-\operatorname{Tr}U_f/2$ on a positive face, so
$S_W/g^2=\beta\sum_{f\ {\rm faces}} E_f$.

Take a smooth undivided scalar $I$ on a neighborhood of the
closed gauge support and a deterministic divisor $Z>0$.
The hypothesis on its size is
$$
 \mathbb E_{\rm g}\left|Z_{\rm g}I/Z\right|^2\le e^{C_0 V s},
 \qquad M_I=\frac1Z\int |I|\,d\mu_\beta .                            \tag{1}
$$
For $D_m=m+(1-m)D$ with $D$ the half overlap,
$M_I=1$ for $I=p_m=|\det D_m|^{1/2}$ and
$Z=Z_m=\int p_m\,d\mu_\beta$, $0\le m\le1$. Further applications are in §4.
On positive link $e$ let $X_{e,i}$ act by left multiplication
by $\exp(tT_i)$ with $T_i=-\mathrm i\sigma_i/2$ in the original
Pauli basis. The three components have the Euclidean color
metric. Denote their vector by $X_e$. On the open support put
$$
 A_e=X_e\log\prod_{f\ni e\ {\rm incident\ faces}}w(U_f).
$$
Here $A_e$ is the vector **before** the magnitude in
[the earlier absolute estimate](overlap_real_force_dec20.md)
at **4ea339061d6ffe7433eb716a144ed2f36d299e36**.
Products with $A_e$ in an integral always use the smooth
weighted derivative, including at the boundary.

For each link take a three-component $C^1$ test $H_e$ on the
product group, real or complex, $\sup_e |H_e|\le1$. Take the
operator norm of its full matrix of first derivatives in the
counting link metric and the Euclidean color metric at most one.
The output is the **whole** list $H$, the input consists of all
link tangents. Fixed larger constants multiply the estimates
by homogeneity. Use $\sigma=1$ for these hypotheses. One can
use $\sigma=0$ if also, on the gauge support,
$$
       \sum_{e\ {\rm links}}|H_e|^2\le C_1
                         \sum_{f\ {\rm faces}} E_f .                \tag{2}
$$

Let $s_*=1-\cos(4\arcsin(1/480))$. Choose a smooth $[0,1]$
function equal to one at deficits $\le s_*/4$ and zero at
deficits $\ge s_*/2$. Let $\chi_e$ be its product over the
six faces incident on $e$. For every sufficiently large $N$,
with $C$ independent of the tests, site lists, mass and $N$,
$$
 \boxed{\begin{aligned}
 \frac1V\sum_{e\ {\rm links}}
 \left|\frac1Z\int (1-\chi_e)H_e\cdot(X_e I+I A_e)\,d\mu_\beta\right|
     &\le C s M_I+e^{-V s},\\
 \frac1V\sum_{e\ {\rm links}}
 \left|\frac1Z\int \chi_e H_e\cdot X_e I\,d\mu_\beta\right|
     &\le C(\beta^\sigma s)^{1/2}M_I+e^{-V s},\\
 \frac1{VZ}\int |I|\sum_{e\ {\rm links}}\chi_e |H_e|\,|A_e|
                                      \,d\mu_\beta
     &\le C\beta^{-1+\sigma/2}M_I+e^{-V s}.
 \end{aligned}}                                                      \tag{3}
$$
The dot uses the color metric bilinearly. The first line keeps
the two derivatives together through the Haar integral on
every extreme link. In particular the sum of absolute **integrated**
pairings with the full combination, without a cutoff, is at most
$C(\beta^\sigma s)^{1/2} M_I+3e^{-Vs}$ after division by $V$.
The proof allows unrelated phases on every link. It gives
no absolute integrand bound on the two extreme terms separately.

## 2. A change on all links simultaneously

Write $\operatorname{div} H$ for the sum of the diagonal
derivatives $X_{e,i}H_e^i$ in the invariant frames, with the
site sum over links. Work first with real tests. Put
$Y_e=\chi_e H_e$ and, on the support,
$$
 F=\operatorname{div}Y+
      \sum_{e\ {\rm links}}Y_e\cdot(A_e-X_e S_W/g^2).
$$
The product $Y_e\cdot A_e$ extends by zero wherever an
incident deficit reaches $s_*/2$. The derivative matrix of
$Y$ has bounded operator norm. In fact the extra term from
the cutoff has bounded entries, and bounded row and column
counts by the six-face incidence.

At the input $U$ change every link to
$$
                   U_e(t)=\exp(tY_e^i(U)T_i)U_e .
$$
Freeze $Y(U)$ along this curve. For a variation with components
$h$ in the same frames the output tangent, pulled back by
right translation, is
$$
 \operatorname{Ad}(\exp(tY))h+
       t\int_0^1\operatorname{Ad}(\exp(utY))\,du\,(dY)h ,
$$
using the generator basis on every link. This follows by
differentiating the exponential series in its ordered slots.
After factoring out the block rotations the derivative is
$1+t\,dY+O(t^2)$ in operator norm with absolute constants.
At fixed sufficiently small $|t|$ it is invertible throughout.
The map is a local diffeomorphism of the compact connected
product group onto itself. It has one sheet since its
Jacobian is positive and the homotopy through these maps
has degree one. Its Haar Jacobian $J(t)$ satisfies
$$
           |\log J(t)-t\operatorname{div}Y|\le C t^2 V ,
$$
by the trace series in $12V$ real dimensions.

Every changed face has initial deficit at most $s_*/2$ and
keeps deficit below $3s_*/4$ for such $t$, decreasing the
absolute range once. On this cap $\log w$ has bounded
first and second derivatives. Along each of the four link
occurrences the velocity has norm at most $|Y_e|$, also
for inverse links. Differentiating a face twice and using
the squared sum of the four speeds gives
$$
 \left|\log\frac{J(t)\prod_f W_\beta(U_f(t))}
                         {\prod_f W_\beta(U_f)}-tF\right|
   \le Ct^2\left(V+\beta\sum_{e\ {\rm links}}|Y_e|^2\right).         \tag{4}
$$
Unchanged faces, even arbitrarily close to the collar, cost zero.
The expectation of the ratio is at most one by change of variables
on the open support. Use Cauchy–Schwarz on its square root and
the exponential of half the remainder. The pure estimate
[rough faces (3)](../joint65_20261211/overlap_physical_tails_dec12.md)
at **2ae75ebcecaca8d8c61a55db03d07fb877f14cd3** gives
$\log\mathbb E_{\rm g}\exp(\beta\sum_f E_f/4)\le(9/2)V\log2$.
For $\sigma=0$ use (2) and concavity at the power $4CC_1t^2\le1$.
For $\sigma=1$ use the uniform bound on $Y$ directly. Hence
$$
            \log\mathbb E_{\rm g} e^{tF/2}
                        \le C' t^2 V\beta^\sigma .                  \tag{5}
$$
This calculation uses the gauge-only transfer estimate.
The change of variables keeps the full determinant out of
the exponential moment.

## 3. Transposing both derivatives

Take $t=\pm c\sqrt{s/\beta^\sigma}$ in (5).
For any fixed $B>0$ there is $C_B$ with
$$
          \mathbb P_{\rm g}\{|F|>C_B V\sqrt{\beta^\sigma s}\}
                                                     \le e^{-BV s}.
$$
Also, except with this same probability after enlarging constants,
$$
 \sum_{f\ {\rm faces}} E_f\le C_B V/\beta,\qquad
 \#\{f:E_f\ge s_*/4\}\le C_B V s/\beta .
$$
For the second bound use [rough faces (4)](../joint65_20261211/overlap_physical_tails_dec12.md)
at $h=\beta s_*/4$. Its log cost at tilt $1/8$ of the
restricted sum of $\beta E_f$ is at most
$6V\,2^{3/4}e^{-\beta s_*/32}=o(Vs)$. The first bound follows
from the full tilt above. By (1) the integral of $|I|/Z$ on
the union of these exceptions against $d\mu_\beta$ is at most
$e^{-3Vs}$ on taking $B$ sufficiently large after $C_0$.

For any $C^1$ list $Y$, Haar transposition on the entire product gives
$$
 \frac1Z\int\sum_{e\ {\rm links}} Y_e\cdot(X_e I+I A_e)\,d\mu_\beta
  =-\frac1Z\int I\left(\operatorname{div}Y-
                  \sum_{e\ {\rm links}} Y_e\cdot X_e S_W/g^2\right)d\mu_\beta .
                                                                    \tag{6}
$$
Indeed the derivatives act on $I\prod_f w(U_f)$ before
integration and $X_e e^{-S_W/g^2}=-(X_e S_W/g^2)e^{-S_W/g^2}$.
The zero extension is smooth in the gauge weight. No inverse
or density derivative at a divided zero is used.

For $Y_e=(1-\chi_e)H_e$ the right integrand in parentheses
has modulus at most $C(1+\beta)$ per active link and every
such link touches a face of deficit at least $s_*/4$. Each
face is counted at most four times. This proves the first
line of (3). For $Y_e=\chi_eH_e$ subtract the term with $A_e$
from (6), giving exactly $-\int IF\,d\mu_\beta/Z$.
On the exceptional set $|F|\le CV(1+\beta)$. This proves
the second line. For each line one can first multiply $H_e$
by the deterministic unit complex number aligning that link
integral, and treat the real and imaginary fields separately.
The operator and size bounds persist. No simultaneous typical
set for all fields is needed.

On the central cap, smoothness and vanishing first derivative
of $\log w$ at identity give
$\chi_e |A_e|\le C\sum_{f\ni e\ {\rm faces}}\sqrt{E_f}$.
Apply Cauchy–Schwarz in the link sum, using (2) for $\sigma=0$
and $4V$ for the test square sum otherwise. The energy bound
and the fixed cap bound on the exception give the last line
of (3). In every case $C(1+\beta)e^{-3Vs}\le e^{-Vs}$ eventually.

## 4. Source range

The [Wilson gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L128-L216)
on the gauge support permits a smooth continuation of the
matrix and its minors to a neighborhood. Use the same positive
orientation as in corner pressure. Its (1) proves (1) here
for $p_m$ and also for the following cases.

* For a complementary minor on $k$ ordinary unit rows,
  $|I|\le p_m^{[k]}\le\beta^{k/2}C_m(\beta^{-1})$ by exterior
  powers as in [translated tails §2](overlap_path_law_dec20.md)
  at **fb04ebcbbf71d2727bc9e987a0263b2f9fd2ff46**. The deletion
  removes the $k$ least complex singular slots in the half
  product. Thus $Z=Z_m$ works for $k\ell\le C V s$, also for
  linear combinations with total absolute coefficient at most
  $e^{C V s}$ on the support. Keep $M_I$ in (3).
* In particular use every ordered terminal coefficient at
  $m=0$, $b=N/32$, $r=12\cdot32^4$ including its transported
  rows and the Gaussian contacts of
  [the exact terminal criterion](terminal_normalization_equivalence.md).
  The bound by $C_r p_0^{[r]}$ suffices. In the original units
  $Z_0$ its $M_I$ is still present. For the actual nonnegative
  top $T_b=c_b^{r/2}\operatorname{Pf}(C[D+(bc_b)^{-1}Q_b^TQ_b])$,
  $c_b=(1-b^{-1})/2$, its own integral is at least $2^{-r/2}Z_0$
  by [local action §3](overlap_local_action_dec20.md).
  In those units (1) holds and $M_I=1$.
* Under the quartet hypotheses of corner pressure (3) take
  $I=p_{2j}$ there, $Z=P_{2j}$, $0\le j\le j_{\rm f}(1/2)$,
  using its second moment at zero imaginary shift. Here also
  $M_I=1$.

All derivatives on $I$ include its row and gauge dependence.
A separate estimate below for the physical defect specifies which
row derivatives belong to the insertion. In particular (3) does
not bound the total mass of the general minor in vacuum units.

[Exact checks](check_overlap_signed_force_dec21.py) test the left
variation, its Jacobian, the support counts, tilts and signs.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
