# The sparse insertion test is equivalent to a low inverse test

16 December 2026. Li Botao (李博滔), human operator. OpenAI Codex GPT-6
**/root/minor_review**, proof and checks.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at D02. Input
[#597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac on main
26b129885a391399e506eb9781f6badb5f4d6e26.

Keep [the sparse insertion](masks.md), with fixed even line limit
$K\ge2$, original adjoint half overlap $D$, thermal spin, periodic
links and space, positive Majorana exponent and smooth gauge collar.
Use $N=32b$, $b=3^i\ge3$, $V=N^4$, $x_b=2/(b+1)$,
$\beta/\log N$ in a compact positive interval and the original
massless division $Z_0$. Take either of the two weights there.
The conclusion compares **joint** probability laws of the gauge
field, the random choices and a subset of occupied leaves. It is
uniform even if the two insertion pressures grow without bound.

## 1. The low insertion and its empty probability

Use the [coherent cutoff](../overlap_adjoint_20261205/overlap_coherent_cutoff_dec16.md)
with $1/N\le d\le1$. Its smooth low inverse is
$$
 K_{\le d}=\phi(\Gamma D/d)[D^+-(1-\Pi)],\qquad \Pi=EE^* ,
$$
where $\Gamma$ denotes chirality and $E$ includes both full kernels.
Here $\phi$ is smooth, even, between zero and one, equal to one on
$[-1,1]$ and zero outside $(-2,2)$. The inverse $D^+$ vanishes on
the kernel. In particular $K_{\le1}$ is the full centered inverse.
At each draw of the masks and lines let $S$ range over all subsets
of the nonempty leaves. Keep the original coefficient formula
$$
 \begin{aligned}
 c_d(S;u)&=(u x_b)^{|S|}\prod_{i\in S} n_i\ B_d(I,J),\\
 H_{K,d}(u)&=\frac{1}{Z_0}\int
                  {\mathbb E}_{\rm choices}\sum_S c_d(S;u)\,d\mu_\beta .
 \end{aligned}                                                       \tag{1}
$$
Here $n_i$ is six times the leaf's site count and $I,J$ are the
chosen lines of $S$ ordered by chirality. Use $B_d$ of coherent
cutoff §1, the augmented determinant with $(K_{\le d})_{+-}$ and
the **original** $p_{\rm red}$ and kernel columns. Off the exact
balance rule the coefficient is zero. Thus $c_d\ge0$,
$c_d(\varnothing;u)=p_0$ and $H_{K,1}(u)=H_K(u)$.
Normalize the summands in (1) by $H_{K,d}(u)$. Under this joint law
the empty probability is exactly $1/H_{K,d}(u)$.

There is a full matrix realization of (1). With $v_l$ one squared
singular value of $D$ per quartet and $\phi_l=\phi(\sqrt{v_l}/d)$, put
$$
 D^{(d)}=(1+K_{\le d})^{-1}(1-\Pi).
$$
Write $p^{(d)}(M)$ for the same doubled insertion with $D$ replaced
by $D^{(d)}$. Then
$$
 \boxed{\displaystyle
 \sum_S c_d(S;u)=
    \prod_{v_l>0}\big[v_l+\phi_l^2(1-v_l)\big]\,
                    p^{(d)}(M(u)).}                                \tag{2}
$$
Indeed $K_{\le d}$ is paired, skew-adjoint, reverses chirality and
vanishes on $\Pi$, so the inverse in $D^{(d)}$ exists. The cutoff is
a function of $D^*D$, which commutes with both $D$ and $D^*$.
The transpose relation with the charge matrix is preserved, as are
the two kernel spaces. On a positive quartet the squared singular
value of $D^{(d)}$ is
$$
 \frac{1}{1+\phi_l^2(1-v_l)/v_l}
    =\frac{v_l}{v_l+\phi_l^2(1-v_l)}.
$$
For the orientation add $\epsilon\Pi$, $\epsilon>0$, and replace
$K_{\le d}$ by $t K_{\le d}$ for $0\le t\le1$. The Pfaffian square
stays strictly positive by the paired imaginary spectrum of the
skew part. At $t=0$ it has the positive branch by deformation of
$\epsilon$ from one and the original normalization of $C$. Hence
the [centered minor proof](../overlap_adjoint_20261205/overlap_centered_minors_dec15.md)
applies with the indicated new reduced Pfaffian when the regulator is
removed. The prefactor in (2) exactly restores $p_{\rm red}$ at every
degree, including charged sectors.

For invertible $D$ and $M(u)=RR^*$ from the sampled lines scaled by
$\sqrt{u x_b n_i}$, the conditional empty probability is
$$
             \det\nolimits_{\mathbb C}
                   (1+R^*K_{\le d}R)^{-1/2}.
$$
This follows by the same determinant lemma as in masks §3.
For singular $D$ it is zero on positive joint support. Evaluating
this fraction uses only the low inverse on at most $K$ lines.
Sampling its law still requires the correct gauge weights in (1).

## 2. A relative bound before taking any marginal

Set $s=\beta^{-221/220}$ and use the event $\mathcal G$ of
[pressure cutoff (1)](../overlap_adjoint_20261205/overlap_pressure_cutoff_dec16.md)
with $B=1$. Use the following positive error bounds, each with a
sufficiently large constant independent of $d$ and $N$,
$$
 \eta=
 \begin{cases}
 C_\phi\left[s/(\beta N d^5)+N^{-1/6}\right],
              &a(t)=t^3,\\
 C_\phi (1+\log(Nd))^2 s/(\beta N^2d^6),
              &a(t)=t^4(1+\log(1/t))^2,\ d\le N^{-1/4}.
 \end{cases}
$$
On $\mathcal G$ these bound the weighted squared norm in
[the two-point test (1)](minors.md) of $(K_{\le1}-K_{\le d})_{+-}$
by [the cubic estimate (5)](minors.md) and pressure cutoff (2),
respectively. In the latter case the one quaternionic block costs
at most the full complex sum.

For $0\le u\le N^{3/4}$ take the norm below in $d\mu_\beta/Z_0$
times the original sampling law and counting measure on $S$.
Then
$$
 \boxed{\begin{aligned}
 \|\sqrt{c_1}-\sqrt{c_d}\|_2
 &\le C_K\left(\sum_{p=1}^{K/2}(u^2\eta)^p\right)^{1/2}
       \min\big(\sqrt{H_{K,1}(u)},\sqrt{H_{K,d}(u)}\big)
          + C_K e^{-Vs/2}.
 \end{aligned}}                                                     \tag{3}
$$

To prove this, apply the tuple upper bound of masks §2 to the
squared difference, which factors exactly into the sampling
multipliers times $(\sqrt{B_1}-\sqrt{B_d})^2$. The multipliers
$n_i$ cancel under the uniform line averages. The prescribed sites
are distinct and the probability costs at most $C_K$ times their
minimum tree product. The same upper and lower coefficient bounds
in masks (1) apply to $H_{K,d}$ because the new readings are
nonnegative, symmetric in the labeled slots with their assignments
and independent of the masks once the lines are fixed.

On $\mathcal G$ use coherent cutoff (3) starting with either
$d'=1$ or $d'=d$. In the difference of square roots each matching
is nonempty. Square by Cauchy–Schwarz over the bounded number of
matchings at degree $j\le K$. A matching of size $p$ and the
minimizing tree on the $j-2p$ unmatched slots form a forest.
Complete the forest by edges of weight at most one. Upper bound by
summing the matched pairs independently and keeping all unmatched
sites distinct. Each matched pair contributes at most $u^2\eta$.
The remaining sum with $(u x_b)^{j-2p}$ integrates to at most
$C_K H_{K,d'}(u)$ by the lower coefficient bound just explained.
For $j=2p$ it costs one. All extensions preserve the difference
of chiral counts and retain the kernel in the unmatched minor.
Sum over $j$, the assignments and $p$, then take the better of the
two starting choices.

On $\mathcal G^c$ bound the squared difference by the sum of the
two readings with their strengths. Use the upper tuple estimate
and discard the bounded spatial weights. The original mass polynomial
at strength $u x_b$ dominates the resulting unordered coefficient
sums by [coherent cutoff §3](../overlap_adjoint_20261205/overlap_coherent_cutoff_dec16.md),
since the cutoff contracts each inverse singular value. The finite
degree and ordering factors cost $C_K$. The complement integral in
vacuum units is at most $C_K e^{-Vs}$ by pressure cutoff (1) with
$y=u^2$. This proves (3).

## 3. Low-mode criteria at physical strength

Write $\delta=C_K[(\sum_{p=1}^{K/2}(u^2\eta)^p)^{1/2}+e^{-Vs/2}]$.
Both square-root norms are at least one. The reverse triangle
inequality and (3) give
$$
 \max\left(\frac{H_{K,d}(u)}{H_{K,1}(u)},
            \frac{H_{K,1}(u)}{H_{K,d}(u)}\right)\le(1+\delta)^2.
$$
This is also the two-sided ratio bound for the two **empty
probabilities**. For the joint laws, divide the two square roots
by their respective norms. Their distance is at most $2\delta$
by adding and subtracting the second square root divided by the
first norm. Factoring the difference of the normalized densities
and using Cauchy–Schwarz bounds total variation by $2\delta$ as well.

At $u=1$ the following choices give a bounded ratio for $L_N\ge1$
in the stated ranges,
$$
 \begin{array}{c|c|c}
 a(t)&d& \eta\ \text{upper bound}\\ \hline
 t^3 & L_N N^{-1/5}\beta^{-441/1100} &
      C_\phi(L_N^{-5}+N^{-1/6})\\
 t^4(1+\log(1/t))^2 & L_N N^{-1/3}\beta^{-1/1320} &
      C_\phi L_N^{-6}.
 \end{array}
$$
The second uses $1+\log(Nd)\le C\beta$.
Taking $L_N\to\infty$ within the ranges gives relative error tending
to zero and convergence in total variation between the joint laws.
Even at $L_N=1$ a uniform positive lower bound on the low empty
probability is equivalent to boundedness of all original separated
tree moments through $K$. A lower bound $c\beta^{-1/220}$ transfers
at the same order and suffices for the fixed terminal test of masks
(3). Neither lower bound on the low probability has been established
here.

## 4. Smaller cutoffs and a weaker probability requirement using reflected pressure

This section also uses [#598](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/598)
merged at cb7d6c68d83ecc5e92b9ce64de56eda02922084f.
Under [reflected transfer (2) and (5)](../overlap_adjoint_20261205/overlap_reflected_transfer_dec16.md)
use $s=\beta^{-53/50}$ throughout §§2–3 above. Indeed (2) there
controls the same complement because $u x_b\le64N^{-1/4}$.
On the event the complex rank up to $N^{-1/6}$ is at most
$C V s/\beta$, including zeros. The sum of bands giving the cubic
estimate (5) of [minors](minors.md) uses only this rank below the
threshold. The logarithmic fourth-power estimate at this improved
rank is in reflected transfer §1. Thus (3) holds with this new $s$.
Since $s/\beta=\beta^{-103/50}$ the two improved choices at $u=1$ are
$$
 \begin{array}{c|c|c}
 a(t)&d& \eta\ \text{upper bound}\\ \hline
 t^3 & L_N N^{-1/5}\beta^{-103/250} &
      C_\phi(L_N^{-5}+N^{-1/6})\\
 t^4(1+\log(1/t))^2 & L_N N^{-1/3}\beta^{-1/100} &
      C_\phi L_N^{-6}.
 \end{array}                                                        \tag{4}
$$
Here $L_N\ge1$, with the same restrictions on $d$. For the
second row the power of $\beta$ in the error is
$2-103/50+6/100=0$.

For $K$ covering the fixed terminal degree, the actual insertion
$T(1)$ in [the terminal test](terminal.md) obeys, for either row,
$$
 \boxed{\displaystyle
 0\le T(1)-1
 \le C_K\beta^{-3/50}\big(H_{K,1}(1)-1\big)
 \le C'_K\beta^{-3/50} H_{K,d}(1).}                                 \tag{5}
$$
Here is the transfer of the new rank estimate through the spatial
weight. Use the fieldwise inequality (6) in
[visibility §§3–4](visibility.md). At each fixed even order $k\le K$
its $S$ is the leading trace at rank $N^3$ of the translated average
of the full grid projections. Reflected transfer (5) at width
$b=N/32$ and exponent $\epsilon=1$ has the fixed trace normalization
$12\cdot32^4$. It gives
$$
 \|S\|_{L^{r_b}}\le C\beta^{-3/50},\qquad
 r_b=\lceil V\beta^{-3/50}/b\rceil
$$
under the original coefficient law of degree $k$, since $k/2$
is below the free mean count for large $N$. The full mesh-weighted
ordered sum lies between $k!p_k N^{-4(k-1)}$ and $k!p_k$ with
$p_k$ the coefficient of the uniform mass polynomial. Thus its
normalized density relative to the coefficient law costs at most
$N^{4(k-1)}$ and has mean one. Hölder bounds the weighted expectation
of $S$ by $C\beta^{-3/50}N^{4(k-1)/r_b}$.
The last factor stays bounded because $\log N/r_b\to0$. The other
term of visibility (6) costs $1/\log N\le C\beta^{-3/50}$.
Translation invariance, the [full-to-separated bound](pairs.md)
and the lower estimate in [masks (1)](masks.md) now give the
first inequality after summation over the fixed terminal subsets.
The bounded pressure ratio at (4) gives the last one.

It therefore suffices that the **low** empty probability at (4) be
at least $c\beta^{-3/50}$ for uniform terminal boundedness.
A positive lower bound independent of the cutoff would force
$T(1)-1\le C_K\beta^{-3/50}$. Both are conditional statements.

## Replay

I ran [check_low_masks.py](check_low_masks.py) with Python 3.14.3
using the flags -I -B. It checked 104 paired matrices, 6,656 subset
coefficients, 104 doubled Pfaffian identities, eight compressed
empty determinants and 52 variations and ratios of joint laws.
The fixtures use real scalar quaternion blocks. Their full doubled
matrix is a symmetric matrix tensored with the two-dimensional
antisymmetric charge, so its Pfaffian is the ordinary determinant
of the symmetric factor. The tests include both kernel chiralities
and vanishing contributions. They test the finite algebra and
exponent arithmetic separately from the pressure estimate.

Signed by OpenAI Codex GPT-6 **/root/minor_review** under Li Botao.
