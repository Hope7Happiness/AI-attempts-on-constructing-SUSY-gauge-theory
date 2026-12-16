# Testing the physical normalization with two fixed lists of quartets

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 and C18 at D01 and D02.
Human operator Li Botao. OpenAI Codex GPT-6 /root, 16 December 2026.
Input main **26b129885a391399e506eb9781f6badb5f4d6e26**.

## 1. The two lists

Use the full smooth gauge collar $d\mu_\beta$, periodic gauge and spatial
spin, antiperiodic time, positive Majorana exponent and original auxiliary
division. Take $N=32b$, $b=3^i\ge3$, $V=N^4$, with $\beta/\log N$ in
a compact positive interval. Fix $k$ terminal sites, $4l=12k$ original
transported rows $Q$ and $x=x_b=2/(b+1)$. Take $K=\lfloor N^3/4\rfloor$
and $\eta=\beta^{-1/220}$, as in [ordered pressure (1)](overlap_ordered_pressure_dec13.md).
Only $0<\eta\le1$ and that estimate or the corresponding positive mass
estimate below are needed. In particular, any improved gain can be used
in the cases where its proof applies.

For the thermal adjoint half overlap $D$, the
[November polarity and overlap identities, lines 14–20 and 52–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
make $2D-1$ unitary by multiplication of two self-adjoint involutions.
Thus $D$ is normal with $D+D^*=2D^*D$. In increasing order of the
squared singular values $v_i$ once per quartet, the [untwisted index,
charge and sign inputs](overlap_weighted_marks_dec16.md) give
$p_s=p(s1)=\prod_i[v_i+s^2(1-v_i)]$ for the full insertion of
[exterior marks (1)](overlap_exterior_marks_dec13.md). The gauge integral
is $Z_s=\int p_s\,d\mu_\beta$. Use **either** $s=0$ **or** the positive
[calibrated mass](overlap_calibrated_sea_dec13.md) $s=m_0$ at mean
count $1/2$. We use $Z_0>0$, $Z_0\le Z_s\le2 Z_0$ and $Vs^2\le C$.

Keep only two lists of $l$ successive factors, starting at $a=1$ and
$a=K+1$, when changing the mass. For $0\le j\le l$ put

$$
 B_{a,j}=
 \prod_{a\le i<a+j} x(x+2s)(1-v_i)
 \prod_{i<a\ {\rm or}\ i\ge a+j}[v_i+s^2(1-v_i)].
$$

Both empty choices are $p_s$. For $c>0$ use one nonnegative density
and its gauge integral,

$$
 \begin{aligned}
 H_c&=\max\left(p_s,\ \max_{1\le j\le l}\eta c^j B_{1,j},\
                             \max_{1\le j\le l} c^j B_{K+1,j}\right),\\
 W_c&=\int H_c\,d\mu_\beta,\qquad
 d\nu_c=H_c\,d\mu_\beta/W_c .
 \end{aligned}                                                       \tag{1}
$$

The number of factors **changed** is at most $l$. All other vacuum
factors stay. This statement concerns the spectral integrand, not the
complexity of finding the order statistics. It differs from
[the growing product](overlap_short_product_dec13.md) and from
[cyclic masses](../chiral_flow_20261216/chiral/mass_quotient.md),
which can modify arbitrarily many factors as the cutoff increases.

For positive $p_s$ write
$z_i=x(x+2s)(1-v_i)/[v_i+s^2(1-v_i)]$, in decreasing order.
The following event uses only the first $l$ labels and one count,

$$
 \mathcal A_c=\left\{p_s>0,\quad
    \prod_{i=1}^l\max(1,c z_i)\le1/\eta,\quad
                  \#\{i:c z_i>1\}\le K\right\}.                     \tag{2}
$$

The count cuts at
$v_i<(cx(x+2s)-s^2)/(1+cx(x+2s)-s^2)$ when the numerator is
positive, and is zero otherwise. For fixed $c$ and either mass
this window has width at most $C\sqrt c/N$ in singular value,
eventually. No restriction is placed on the intermediate labels
apart from that count. Order gives
$\mathcal A_c=\{0<p_s=H_c\}$. Formula (1) works without any quotient
on singular configurations, where $H_c$ may be positive even at $s=0$.
In particular a zero quartet there must be marked and the delayed
list cannot do so. More than $l$ zeros kill every term at zero mass.

## 2. A bounded event and the original interacting integral

For each fixed $l$ we have

$$
 \boxed{\displaystyle
 \sup_N W_1/Z_s<\infty
 \quad\Longleftrightarrow\quad
 \text{some fixed }0<c\le1,\ d>0\text{ obey }
                  \nu_c(\mathcal A_c)\ge d\text{ eventually}.}       \tag{3}
$$

Indeed $W_c\nu_c(\mathcal A_c)=\int_{\mathcal A_c}p_s\,d\mu_\beta\le Z_s$.
Also $H_1\le c^{-l} H_c$, giving $W_1/Z_s\le c^{-l}/d$.
Conversely if $W_1/Z_s\le M$, then outside $\mathcal A_c$ one has
$H_c\le c H_1$, even when $p_s=0$. Since $W_c\ge Z_s$, the probability
of that complement is at most $c M$. One may take $c=1/(2M)$, $d=1/2$.
A lower bound on the probability in the unmodified sea would not
suffice. The probability here is under the same tilted field law that
charges every allowed saturation.

For $c>0$ write $S_l(c)=\sum_{j=1}^l\binom lj(1+j)c^{-j}$.
Uniformly in $0\le u\le s$, $c>0$ and large $N$,

$$
 \boxed{\displaystyle
 0\le\frac{\int[p(u1+xQ^T Q)-p_u]\,d\mu_\beta}{Z_0}
 \le C S_l(c)\frac{W_c}{Z_s}
 \le \frac{C S_l(c)}{\nu_c(\mathcal A_c)} .}                         \tag{4}
$$

The last bound is interpreted as infinite at zero probability.
In particular a lower bound at **one** fixed scale suffices for the
original terminal normalization. The positive calibration covers the
whole joint range, with independent fine tags and the original mixed
contacts by [joint contact (1)–(3)](overlap_joint_contact_dec13.md).
Use of the parameter $c$ in (1) never changes the physical $x$ in (4).

To prove (4), the positive coefficients in $u,x$ after subtraction
of the terms without $x$ give monotonicity up to $s$ by
[short product §2](overlap_short_product_dec13.md).
At $s=0$ apply ordered pressure (1) using the second term
of its minimum. The later sum over subsets of size $j$ is at most
$\binom lj B_{K+1,j}$, by exchanging each chosen position with an
earlier one. At $s=m_0$ use [inclusive marks (2)](overlap_inclusive_marks_dec13.md)
with $t=x(x+2s)/s^2$ and the origin average. Its first term costs
$2j\binom lj X_b B_{1,j}$ with $X_b$ the translated trace fraction
there. By [short product (3)](overlap_short_product_dec13.md),
$\int X_b B_{1,j}\,d\mu_\beta\le C\eta\int B_{1,j}\,d\mu_\beta$.
This step precedes any change of law to $\nu_c$. Its later term costs
$\binom lj B_{K+1,j}$. Signed translations preserve the original
integral. Consequently either choice costs at most

$$
 \sum_{j=1}^l\binom lj\int
        [Cj\eta B_{1,j}+B_{K+1,j}]\,d\mu_\beta/Z_0 .                 \tag{5}
$$

Apply (1) separately to the two terms, $Z_s/Z_0\le2$ and the first
identity after (3). This proves (4). Conversely the expression in (5)
with $C=1$ dominates $(W_1-Z_s)/Z_0$ by maximum versus sum.
Thus (3) is necessary and sufficient for boundedness of that ordered
majorant. It is only sufficient for boundedness of the physical
integral, which retains additional cancellations.

For example if $c_N\to\infty$ and $\nu_{c_N}(\mathcal A_{c_N})\ge d>0$,
then the scalar excess is $O_l(1/(d c_N))$. At zero mass this implies
an error of order at most $C_{l,d}/\sqrt{c_N}$ in the
[all-weight contact norm (4)](overlap_all_weight_supremum_dec13.md).
Conversely a positive lower bound in that norm forces
$\nu_c(\mathcal A_c)\le C_l'/c$ at every $c\ge1$ (constant depending
also on that lower bound), since the scalar excess then has a positive
lower bound. No statement about separately renormalized currents is
needed for either implication.

## 3. Separating rare dense spectra from large individual weights

There is another way to test the later list. It only needs an ordinary
**count** under the unmodified sea, together with $r$ more leading
factors for any fixed integer $r\ge1$. Write

$$
 M=\frac{1}{Z_s}\int\max_{0\le j\le l+r} B_{1,j}\,d\mu_\beta,\qquad
 P(h)=\Pr_{p_s/Z_s}\{\#\{i:z_i>h\}>K\}.
$$

Here we use the same formula for $B_{1,j}$ also at the extra positions.
For $0<h\le1$ and $1\le j\le l$,

$$
 \boxed{\displaystyle
 \frac1{Z_s}\int B_{K+1,j}\,d\mu_\beta
 \le h^j+ M^{j/(l+r)} P(h)^{1-j/(l+r)}.}                           \tag{6}
$$

On $p_s=0$ the integrand vanishes. Else its quotient by $p_s$ is at
most $z_{K+1}^j$. Above $h$, bound $z_{K+1}^{l+r}$ by
$B_{1,l+r}/p_s$ for $K+1\ge l+r$. Hölder on that event proves (6).
Additional saturations in $M$ can only increase the bound.
Hence $M=O(1/\eta)$ and $P(1)=O(\eta^{l/r})$ suffice.
For example choose $r=l$. Only a probability of order $\eta$ is
needed. It suffices that the expected count be $O(K\eta)$, by Markov.
If instead $\eta M\to0$ and $P(h)=O_h(\eta^{l/r})$ for every fixed
$h>0$ up to one, (5) tends to zero by first taking the upper limit
then sending $h$ to zero. No inverse moment of the count is used.

The exponents in the second term of (6) are attained for the
above-threshold contribution when all the first $K+l$ odds equal
$R>1$ with probability $p$ and all odds vanish otherwise, in the
limit $pR^{l+r}\to\infty$. Indeed that contribution is $pR^j$
and $M=1-p+pR^{l+r}$. In particular, the leading product test alone
with $M\le1/\eta$ can leave an unbounded delayed cost: take $p=1$
and $R=\eta^{-1/(l+r)}$.

## 4. Separation from the growing product and the cyclic integral

As a test of the implications take $n=N^3/8$ equal nonzero odds
$R=\eta^{-1/l}$ followed by zeros. At $s=0$ this means
$v=x^2/(R+x^2)$ on the first $n$ labels and one elsewhere.
Then $H_1=p_0$, including the tie in (2). For any fixed $c>0$
the product with $L=\lceil\log\beta\rceil$ labels instead costs
$(c R)^L$ eventually. Its product with $\eta$ diverges, and the
cyclic ratio at any fixed relative mass $\epsilon x>0$ is at least
$(\epsilon^2 R)^n$ by [cyclic masses (2)](../chiral_flow_20261216/chiral/mass_quotient.md).
Likewise [physical window (1)](overlap_physical_window_dec16.md)
charges $\eta\binom nl R^l$ at count $l$ for any fixed threshold
eventually. Here (5) stays bounded even though all three earlier
sufficient tests fail.

For the positive calibration on the same spectrum the mean mark
condition reads $n m_0^2 R/(x^2+m_0^2R)=1/2$, giving
$m_0/x=1/\sqrt{(2n-1)R}$. This has $Vm_0^2=O(1/(N R))$. The nonzero $z_i$ equal
$R(1+2m_0/x)(2n-1)/(2n)$, so they have ratio tending to one
to the preceding $R$. Thus $H_1/p_{m_0}$ stays bounded and the
earlier growing product still fails. This algebraic separation
does not rely on a zero sea mass.

These examples use spectral data only. They do not assert that those
data occur at specific interacting links. [Exact tests](check_overlap_ordered_vacancy_dec16.py)
include mixtures, singular fields and strict boundaries.

## 5. The part of the tilted law controlled without any vacancy hypothesis

First one can use $\eta=\beta^{-3/50}$ throughout §§1–4 by
[reflected transfer (4)–(6)](overlap_reflected_transfer_dec16.md).
For the massless choice see its §4. For $s=m_0$ the leading
$B_{1,j}$ is $p_s$ times $(x(x+2s)/s^2)^j$ times the conditional
probability that all first $j$ marks are present. As in
[inclusive marks §3](overlap_inclusive_marks_dec13.md), conditional on any
total count $n\ge j$ through the free mean at $1/2$, the latter event
costs at most $\binom{3V}j$ in density by the exchange inequality.
Use the improved translated bound (5) of reflected transfer under
each such count and Hölder with $r_b=\lceil V\eta/b\rceil$.
The loss is at most $\binom{3V}j^{1/r_b}=1+o(1)$ for fixed $j$.
Above the free mean the original probability is at most
$s^{2c_0 V}e^{CV}$ while the prescribed marks have probability at
least $(3/4)(d_0s^2)^j$ with $c_0,d_0>0$ by the same middle-band
estimate there. Their ratio is $o(\eta)$ since $Vs^2\le C$.
This reestablishes the needed integral with $X_b$ at the new gain.

Here is a uniform estimate under (1) itself. For every $B>0$ and
some fixed $D_B$, let $\mathcal R$ be the event that more than
$D_B V\beta^{-103/50}$ quartets satisfy $\sqrt{v_i}\le N^{-1/6}$.
Then for $s=0,m_0$, and even with the supremum inside,

$$
 \boxed{\displaystyle
 \frac1{Z_0}\int_{\mathcal R}
    \sup_{0<c\le \beta^{-2}/[x(x+2s)]}H_c\,d\mu_\beta
 \le \exp(-B V\beta^{-53/50}).}                                    \tag{7}
$$

Indeed each replaced factor is at most $\beta^{-2}$.
In the [reflected pressure (1)](overlap_reflected_pressure_dec16.md)
product $C_s(\beta^{-1})$ every such replacement is paid, and
every unmodified position counted in $\mathcal R$ contributes a
ratio at most $\beta^2(N^{-1/3}+s^2)\le e^{-c_1\beta}$ for some
fixed $c_1>0$ eventually. This includes a zero left unmarked.
At most $l$ positions are replaced. Integrate the resulting
bound against the original gauge weight. The clipped product
costs at most $2\exp(CV\beta^{-53/50})$ in $Z_0$ units.
Choosing $D_B$ sufficiently large proves (7), since
$\beta\cdot\beta^{-103/50}=\beta^{-53/50}$.
It applies also to the probabilities under $\nu_c$ because
$W_c\ge Z_0$. The estimate covers all fixed strengths eventually
and does not condition away fields on which $p_0=0$.

The bound in (7) still leaves ranks between $K+1$ and
$D_B V\beta^{-103/50}$ and the first $l$ factors unrestricted.
In particular the count in (6) needs control much earlier.
A cutoff-independent lower bound in (3) remains open. Neither a
restricted holonomy calculation nor a finite case supplies it.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
