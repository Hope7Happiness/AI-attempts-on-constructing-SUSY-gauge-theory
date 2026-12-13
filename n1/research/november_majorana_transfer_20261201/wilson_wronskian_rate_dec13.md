# Sharp rate of the physical Wilson Wronskian at all separated clocks

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, derivation. 12 December 2026, Los Angeles.
Input main **df4358f92cf7496665304329d514e5154c3539c1**.
[Full threshold (1)–(8)](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**.
[Original Wronskian (11)–(19)](../cliff40_20261126/15/b08_actual_admissibility_20261128/relative/sources/physical_current_discrete_wronskian.md)
**fea56c07aefea11f69174a4652f3d9c40f340e37**.

[Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7664499964)
proposed using separated positive intervals in the difference-energy
term. Their estimate at $t=N/3$ has exponent $-N(E_*+\epsilon)$.
Here opposite $\gamma_0$ sectors allow the same interval twice.
The sum-energy term gives the sharp exponent even at the last
integer clock strictly before the midpoint.

## 1. Original sheets at all clocks

Use the complete signed thermal law, fields, charge matrix and
coherent order of the full threshold. In particular space and
gauge are periodic, time is antiperiodic for the gluino,
$\beta=4/g^2$ with $\beta/\log N$ in a fixed compact positive
interval, $|m|\le1/2592$, and $E_*=|\log(1+m)|$.
Take every sufficiently large integer $N$ and $4\le t<N/2$
integer. The two readouts $c_1,c_2$ have the complete spatial
sink and original point probe. The time difference $\partial_0^c$
is centered at unit spacing. Put
$W=c_1\partial_0^c c_1-c_2\partial_0^c c_2$. For every $\epsilon>0$
there are positive constants independent of $m,N,t$ with

$$
 \boxed{\displaystyle
 c_\epsilon e^{-2t(E_*+\epsilon)}
 \le W/g^4\le C_\epsilon e^{-2t(E_*-\epsilon)}.}                    \tag{1}
$$

In particular as $t\to\infty$ anywhere in this range,

$$
 \frac1t\log(W/g^4)+2E_*\longrightarrow0,\qquad
 \frac1t\log(W/c_2^2)\longrightarrow0 .                              \tag{2}
$$

We first extend the full threshold estimate for a unit list $z$
of the eight electric and magnetic sheet outputs. Let $M(t)$
denote the original positive transfer form (2) there with each
profile $N^{-3/2}$ and fields divided by $g$. Its measure is the
two-weight measure of the adjoint row. Use signed energy
$E=-\log r$, where $r$ is the transfer eigenvalue ratio.
Each summand has time dependence

$$
                  f_t(E)=\frac{e^{-tE}}{1+e^{-NE}}.
$$

The total masses are uniformly bounded. Thus the same spectral
formula defines a form up to the endpoints $0,N$, without any
identification of those extrapolations with coincident insertions.
Hölder applied to this measure gives, for $T=\lfloor N/2\rfloor$
and $0\le t\le T$,

$$
 z^*M(t)z\le (z^*M(0)z)^{1-t/T}(z^*M(T)z)^{t/T}
            \le C_\epsilon e^{-t(E_*-\epsilon)}.                    \tag{3}
$$

The last bound uses threshold (3) only at $T$. Its proof of (6)
also gives, for some $a_\epsilon>0$, uniform positive mass in

$$
                         a_\epsilon\le E\le E_*+\epsilon.             \tag{4}
$$

Indeed the reference integral of the continuous test
$E(E_*+\epsilon-E)$ on $(0,E_*+\epsilon)$, zero elsewhere,
has a strictly positive minimum over the cap and the unit sphere.
The finite-net argument gives at least half this minimum for
all large $N$. Below $a_\epsilon$ the cost is at most
$C a_\epsilon(\sup E_*+\epsilon)$. Choose it small enough,
then divide by a common upper bound for the test. The adjoint
permutation preserves list length. On (4), $f_t(E)$ is at
least $e^{-t(E_*+\epsilon)}/2$, giving the matching lower
bound in (3) with $E_*+\epsilon$.

## 2. The paired spectral identity

Let $F_s$ be the sum of the two full diagonal forms for
$\gamma_0=s$, $s=\pm1$, exactly as in threshold (8). Each
list uses both plane types and has squared length two.
Specifically, for each output $\alpha$ in the chosen half
take the unit list with coefficient $1/\sqrt2$ on the electric
and magnetic slots of $\alpha$ and zero on all other slots.
Apply (4) separately to these two lists for each $s$, double
each measure to restore the original list and sum within
that half. This gives the positive interval mass for each
sector independently of the weight in the opposite sector.
Write $\mu_s$ for the corresponding sum of the two measures
in signed energy. The complete adjoint $-C\gamma_0$ is
unitary and exchanges these halves. Swapping the two transfer
states keeps their weight sum and reverses energy, hence
$d\mu_{-}(E)$ is the image of $d\mu_{+}(E)$ under reflection.
This includes equal transfer eigenvalues.

With $R_s=-\partial_0^c F_s$ one has

$$
 \begin{aligned}
 F_s&=\int f_t(E)\,d\mu_s(E),&
 R_s&=\int\sinh E\, f_t(E)\,d\mu_s(E),\\
 c_1/g^2&=F_+-F_-,& c_2/g^2&=F_++F_-,\\
 W/g^4&=2(F_+R_-+F_-R_+).
 \end{aligned}                                                       \tag{5}
$$

Use $h=N/2-t$, $u=E+E'$. Reflect and exchange the two energies
in this product of independent integrations. The measure
$d\mu_+(E)d\mu_-(E')$ is invariant and
$f_t(-E)=e^{-2hE}f_t(E)$. Consequently

$$
 \boxed{\displaystyle
 \frac{W}{g^4}=
 \iint(\sinh E+\sinh E')(1-e^{-2hu}) f_t(E)f_t(E')
                         \,d\mu_+(E)d\mu_-(E').}                     \tag{6}
$$

The integrand is nonnegative since
$\sinh E+\sinh E'=2\sinh(u/2)\cosh((E-E')/2)$.
All products are absolutely integrable by (3) at neighboring
clocks and reflection. On (4) in both variables the first
two factors in (6) have product at least
$2\sinh(a_\epsilon)(1-e^{-2a_\epsilon})$ since $h\ge1/2$.
This proves the lower estimate in (1), counting equal positive
energies as well. For the upper estimate use
$2|R_s|\le F_s(t-1)+F_s(t+1)$ in (5) and (3). If $N$ is odd
and $t=T$, $F_s(T+1)=F_{-s}(T)$. This proves (1) and (2).
At an even midpoint $W$ vanishes by (6), explaining the
strict endpoint.

## 3. A relative finite-difference law

Take $t\to\infty$, $t\le(1/2-\rho)N$ for fixed $0<\rho<1/2$.
For each fixed integer $j\ge0$,

$$
 \boxed{\begin{aligned}
 \frac{(\partial_0^c)^j W}{W}-(-\sinh(2E_*))^j&\longrightarrow0,\\
 \frac{W}{-2g^4\partial_0^c(F_+ F_-)}
                       -\frac{1}{\cosh E_*}&\longrightarrow0 .
 \end{aligned}}                                                      \tag{7}
$$

The derivative in the second line acts on the product at
one common time. It cannot be distributed by the continuous
Leibniz rule.

Under $f_t(E)d\mu_s(E)/F_s(t)$ put $X=E-E_*$. For
$v=\lfloor\rho t/2\rfloor$ the clocks $t\pm v$ still lie
between $0$ and $T$. The two bounds around (3) give

$$
 \mathbb E e^{\pm v X}=
           e^{\mp v E_*}\frac{F_s(t\mp v)}{F_s(t)}
            =\exp(o(t)).
$$

Thus for every fixed $k$ and $\eta>0$ the integral of
$e^{k|E|}$ on $|X|>\eta$ is bounded by
$2\exp(k\sup E_*+o(t)-(v-k)\eta)$. Its full integral
is bounded. In each two-variable product, the region where
either energy differs from $E_*$ by more than $\eta$ therefore
has exponentially small integral even with any fixed powers
of $\sinh E,\sinh E'$ and $\sinh u$. This remains true relative
to $W/g^4$ by (1) and (3), since
$g^4 F_+ F_-/W=\exp(o(t))$.

For the first line of (7) the two-variable integral in (5)
acquires the multiplier $(-\sinh u)^j$. For the second,
$-2\partial_0^c(F_+ F_-)$ has the identical integral with
$\sinh E+\sinh E'$ replaced by $\sinh u$. To control cancellation
for odd $j$ one must keep the thermal image. The next argument
uses the positive-energy side of the reflected product.

On $u>0$ the expression for $W/g^4$ is twice (6) on that
half-plane and the $u=0$ term vanishes identically.
Divide by $W/g^4$ to obtain a probability. The exact
multipliers for $(\partial_0^c)^jW/W$ in this probability are

$$
 \begin{cases}
 (-\sinh u)^j,& j\ \mathrm{even},\\
 (-\sinh u)^j\coth(hu),& j\ \mathrm{odd}.
 \end{cases}
$$

The reflected exponential is at most one on this half-plane.
Thus the tail estimate just proved applies to the integrals
with these multipliers, since the odd case replaces
$1-e^{-2hu}$ by $1+e^{-2hu}$. On the remaining compact
energy interval the odd extra term has modulus at most
$C_j/h$, using $0\le\coth(hu)-1\le 1/(hu)$. Letting
$\eta$ decrease proves the first line. For
$-2g^4\partial_0^c(F_+ F_-)/W$ the exact multiplier is

$$
             \frac{\sinh u}{\sinh E+\sinh E'}
                  =\frac{\cosh(u/2)}{\cosh((E-E')/2)}.
$$

Its integral tends uniformly to $\cosh E_*$ by the
same estimate. It is positive, so inversion proves the
second line of (7), including every sequence $m\to0$.

The results concern the full-current transformation.
The mixed electric responses still enter the two
original determinants. Their nonvanishing and the sign
of the original lower-side Ward numerator remain open.

[Exact checks](check_wilson_wronskian_rate_dec13.py) use both
spin sectors, degenerate transitions and the two thermal images.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
