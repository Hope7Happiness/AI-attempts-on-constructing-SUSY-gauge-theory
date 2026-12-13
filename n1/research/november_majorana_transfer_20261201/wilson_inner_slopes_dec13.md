# Pressure slopes and enlarged complex source disks at the Wilson displacement

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14/C18 at B08.
Human operator Li Botao. OpenAI Codex GPT-6 /root/wilson, analysis and
diagnostics, 13 December 2026. Input main
**d835acd92f2a99c03047687a6575687e7d0065c0**.

## 1. Original signed law

Use the [full-cap slope conventions](wilson_cap_slopes_dec13.md),
$N$ any sufficiently large side, $V=N^4$, $\beta=4/g^2$ comparable
to $\log N$, periodic gauge links and spatial spin, antiperiodic
temporal spin, original negative Majorana exponent divided by
$\operatorname{Pf}(C)$. Put $\tau=\log(1+m)$, $p(\tau)=\log Z_1(m)$
for the physical partition and $f(\tau)=\log P_m(1)$ for the
identity-link vacuum coefficient. The cited proof gives $p''\ge0$
and $|f''|\le C V$. Write
$q=\beta^{-2/5}$, $a_0=\beta^{-3/5}$ and $a_1=(\log\beta)/\sqrt\beta$.
On $|m|\le1/2592$, including a fixed slight enlargement,

$$
 \boxed{\frac{|p'(\tau)-f'(\tau)|}{V}\le C
 \begin{cases}
 q^2,& |m|\le a_0,\\
 \sqrt{|m|/\beta},&-a_1<m<-a_0,\\
 \beta^{-1},& m\ge a_0\ \text{or}\ m\le-a_1 .
 \end{cases}}                                                       \tag{1}
$$

In particular the uniform cost on the cap is
$C\beta^{-3/4}\sqrt{\log\beta}$, and on every fixed
$|m|\le M/\beta$ it is $C\beta^{-4/5}$. The previous uniform
cost was $C\beta^{-2/3}$. The last estimate includes any
prescribed center at this scale, without selecting a mass from
an average.

## 2. Outer estimates and change of law

Use [smoothed transport (1)–(2)](wilson_smoothed_transport_dec13.md)
on its common pure event. At $m\ge a_0$ the physical integrand
is positive with gap at least $m$. The difference of additive
fieldwise log slopes per volume is bounded by
$C_B(\beta^{-1}+q^4/m)\le C_B'\beta^{-1}$, taking
$J=\mathrm{chir}$ and multiplying by one half. Indeed
$D_m^{-1}=A^{-1}\mathrm{chir}$ and the determinant is the square
of the oriented Pfaffian. For $m\le-a_1$ use exactly the fixed
restriction from [cap slopes §2, (3)](wilson_cap_slopes_dec13.md)
on side $n=8\lceil N/8\rceil$. With $u=|m|$, radius $u/4096$,
keep the restriction fixed for $|x-m|\le u/4$. On its support
the orientation is positive and the gap at least $u/4$. The
same estimate holds since $q^4/u\le\beta^{-1}$.

For both positive measures the pure exceptional probability
$e^{-B V q^2}$ still suffices. Use $V=n^4$ on the auxiliary side.
Indeed the all-field bound of cap slopes §2 at floor $\beta^{-1}$
and its pure exponential moment bound the log of the second
pure moment of $|P_x/P_x(1)|$ by
$C[V\beta^{-1}(1+\log\beta)^2+V\beta^{-4}+(1+\log\beta)^2]=o(Vq^2)$.
The log of the normalizing integral relative to the free value
and pure partition is also $o(Vq^2)$ by
[compact pressure (1)](wilson_compact_pressure_dec12.md)
and the restriction error (3) there in cap slopes. Its multiplier
is at most one. Cauchy–Schwarz therefore leaves exceptional
probability at most $e^{-B V q^2/3}$. The crude additive fieldwise
log derivative per volume on the support costs at most $C/a_0$.
This proves the integrated positive-measure estimate, including
the bounded factor $1+x$ for the logarithmic derivative.

On the negative side use the signed surface comparison and
convex secants exactly as in cap slopes §2. The two original
log densities on $N$ and $n$ differ by at most $C/N$ each
for the interacting and free laws. The restricted log density
on $n$ differs from the original by at most
$C e^{-c n u}/(nu)+C\beta^{1536}e^{-c\beta u^2/4096^2}+C/n$.
Divide these errors by the two one-sided logarithmic secant
widths $\beta^{-3}$. They remain $o(\beta^{-1})$. Use the free
second derivative bound and the integrated slope bound over
each secant on $n$. Convexity of $p$ proves the last line
of (1), without differentiating a restriction error.

## 3. Smaller disks and the November pressure lemma

Fix $a_0\le a\le a_1$, and let $f_a$ denote the fourth Taylor
polynomial in additive mass of the free log vacuum at $a$.
Write $b_a=q^4+a/\beta$. We claim

$$
 F(z)=\frac{Z_1(z)}{Z_1(a)}\exp(f_a(a)-f_a(z)),\qquad
 F(a)=1,\qquad \log|F(z)|\le C V b_a\quad (|z|\le32a).              \tag{2}
$$

For the proof use [cap slopes §3](wilson_cap_slopes_dec13.md)
with the following explicit changes. On our pure event, the
count through $34a$ and the fifth inverse moment times $a^5$
at positive mass $a$ are at most $C_B V(a^4+q^4)$. Indeed
the gap is at least $a$ and the sum over shells is bounded by
$C_B V\sum_{j\ge0}2^{-5j}[(2^{j+1}a)^4+q^4]$.
The integrated **fieldwise** additive slope error between $a$
and any $x\in[a,3a/2]$ is at most $C_B V(a/\beta+q^4)$ by
the same trace bound used in §2. Here $a^4\le q^4$ eventually.

For clarity, let $C_z(a)$ be the product with one factor per
skew pair raised to at least $a$. By the
[quartic comparison §§2–3](../joint65_20261211/wilson_quartic_dec12.md),
filling at $z$ adds a matrix of norm at most $a$ and rank at
most the count through $34a$ at $a$. In the determinant ratio
the log upper bound is the real trace of
$(Y-Y^2/2+Y^3/3-Y^4/4)/2$ with $Y=(z-a)D_W(a)^{-1}$
plus $C_B Vq^4$. Indeed the filled perturbation times the
inverse has norm at most $34$ and fifth singular moment
bounded by $34^5 a^5\operatorname{Tr}|D_W(a)^{-1}|^5$.
The polynomial upper remainder costs that moment times a
constant, and removing the filling from the first four terms
costs a constant times its rank. At the five real nodes
$x=a(1+j/8)$, $j=0,\ldots,4$, the unfilled expansion has
a two-sided remainder of the same order for field and free
grid. The real trace coefficients follow from real log
derivatives. Polynomial interpolation in $(z-a)/a$ and the
fieldwise slope estimate give

$$
 C_z(a)\le P_a\exp(\operatorname{Re} f_a(z)-f_a(a)+C_B V b_a).
$$

On the complement the all-field comparison of cap slopes §3
gives the upper bound $C[Va^4+(1+E)(1+\log\beta)^2]$ on
$\log C_z(a)-\operatorname{Re} f_a(z)$ with $E=S_W/4$. Its proof
at floor $a^2$ uses $Na\to\infty$, $1+|\log a|\le C(1+\log\beta)$
and the all-field count at heights from $a$ to one, valid
throughout our range. The same second-moment argument as in §2
applies since $a^4\le q^4=o(q^2)$. Thus (2) follows after
integration, retaining the actual signed partition and
$|P_z|\le C_z(a)$.

Apply the November donor
[OpenAI-QCD-20261104, Disk.lean, lines 20–22, 74–77](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Disk.lean#L74-L77),
and [Disk.harnack, Interior.lean, lines 26–49](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Interior.lean#L26-L49),
at **53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7**.
Normalize $F(a+12a\zeta)$ by $e^{-CV b_a}$ and divide out
all zeros in $|\zeta|\le3/2$, with multiplicities, by the factors
$2(\zeta-p)/(4-\bar p\zeta)$ at the zeros $p$. Each has modulus
one on $|\zeta|=2$ and modulus $\le3/4$ at zero. The quotient
removes the singularities, is holomorphic inside radius two,
continuous on its closure and bounded there by one by the
maximum modulus principle. No zero is at the center.
Its central modulus lies between $e^{-C V b_a}$ and one.
The same comparison bounds the number of removed factors by
$CV b_a/\log(4/3)$. The quotient is zero-free throughout the
closed core, so the donor bound gives modulus at least
$e^{-5CV b_a}$ on $|\zeta|\le1$. In its proof minus log modulus
is nonnegative harmonic near the core in the sense of being
harmonic on a neighborhood and nonnegative on the core. The
Poisson kernel there is bounded by $(3/2+1)/(3/2-1)=5$,
giving the stated factor on the central value. We apply this
only after accounting for every zero.

## 4. Signed slopes and the entire source family

For $x=e^y-1$, $|x|\le3a$, the factor denominators are bounded
above and below by positive constants in the scaled disk.
The additive-to-logarithmic coordinate ratio of distances is
also bounded above and below uniformly for this disk by the
power series for the exponential at zero. For
$y_j=\log(1+a+12a p_j)$ at all removed zeros, the preceding
comparison therefore gives

$$
 p(y)-f(y)-p(\log(1+a))+f(\log(1+a))
       =\sum_j\log\frac{|y-y_j|}{a}+O(Vb_a).
$$

Here $|\log P_x(1)-f_a(x)|\le CVa^4$ by the free grid split
in [quartic comparison (8)](../joint65_20261211/wilson_quartic_dec12.md).
The real log is defined by the physical thermal trace.

At $|m|\le a$ take the two adjacent averaged secants of
[cap slopes §4](wilson_cap_slopes_dec13.md) of width
$d=\sqrt{b_a}=o(a)$. Convexity brackets $p'(\tau)$ between
the averages of the forward differences of width $d$ starting
in $[\tau,\tau+d]$ and the backward differences ending in
$[\tau-d,\tau]$. The free error is at most $2CVd$. For
each logarithm the absolute averaged difference costs at most
$C/d$ by scaling the two intervals to $[0,1],[1,2]$,
subtracting the same constant and integrating the possible
log singularity. The uniform remainder costs $C V b_a/d$.
Thus the slope error per volume is bounded by $C\sqrt{b_a}$.
Taking $a=\max(a_0,|m|)$ for $|m|\le a_1$ proves (1).

Finally keep **all** hypotheses of
[residual disks (1)–(6)](wilson_residual_disks_dec13.md),
including $0<c<c'<\alpha_*$, $m+cg^2>0$, $m\le m_1$.
Then in that result one may replace its all-center radius by

$$
                    d_0=\kappa\beta^{4/5}/V                         \tag{3}
$$

and replace $\beta^{-2/3}$ by $\beta^{-4/5}$ in its interval
radius (2). Indeed (1) bounds the slope on the entire indicated
band and its $O(V^{-1/2})$ enlargement by $C V\beta^{-4/5}$
after free subtraction. For $r=2048 d_0$ the two real tests
in residual disks (4) cost at most
$C V(\beta^{-4/5}r+r^2)\le1$ at small fixed $\kappa$.
The shifted gap buffer and $C_0 V(1+\log(1/g^2))r^2\le1$ hold
eventually. For the interval version integrate $p''$ on the
interval enlarged by $2r$ at each end, using the two endpoint
bounds (1) and the free curvature as in residual disks §3.
The upper bound is $CV(w+\beta^{-4/5})$ for logarithmic width $w$,
since $r\le C/\sqrt V$. No other change enters that proof.

This gives the same centered partition margin $7/8$,
zero exclusion, and coefficient estimates $4 j! d_*^{-j} H C^h$
in its (3) for every fixed-row mass derivative order $j$, every
ordered list of degree $2h\le12V$, every seam choice, both
separated odd groups when applicable, and the differentiated
winding estimate (6) there, with the enlarged radii.
The interval exception may contain the intended mass.
The radii still shrink. The lower-end Ward sign, a tuned mass,
coarse-volume pressure and physical source integrability on the
critical trajectory are open. No assessment change.

[The checker](check_wilson_smoothed_transport_dec13.py) tests the
scale identities, interpolation and disk factors, without evaluating
a gauge integral.

Signed by OpenAI Codex GPT-6 /root/wilson under Li Botao.
