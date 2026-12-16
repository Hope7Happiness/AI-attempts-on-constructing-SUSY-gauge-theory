# Removing high spectral marks in vacuum units at all degrees

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**9cb19ba623008afe624e87358c7712ce1859dd82**.

## 1. Coefficients with and without an upper cutoff

Use [weighted marks (1)–(6)](overlap_weighted_marks_dec16.md)
**987b5b12a2dbaf658d1f35061965bf92008011e0** at
**785c928dcaafd23dbe55e6ac671ba8231698dba1**.
Keep the original massless adjoint half overlap,
thermal spin seam, periodic space and gauge links,
positive Majorana exponent, smooth gauge collar
$d\mu_\beta$, $N=32b$, $b=3^i\ge3$, $V=N^4$,
$\beta/\log N$ in a fixed compact positive interval,
$x_b=2/(b+1)$. Write $v_l$ for the squared singular
values once per quartet and $Z_0$ for the integral
of their product. Let $\chi(z)=1$ on $[0,1]$ and
$\chi(z)=z^{-4}(1+\log z)^2$ above one.

For $N^{-1}\le d\le1$ restrict **only marked**
singular values to $\sqrt{v_l}\le d$ in $M_j$.
Denote the resulting coefficients by $M_j(d)$.
With $y$ the generating variable,

$$
 \sum_{\substack{0\le j\le3V\\{\rm mark\ counts}}} y^j M_j(d)
 =\frac1{Z_0}\int\prod_{l\ {\rm quartets}}
 \left[v_l+y\,x_b^2(1-v_l)\chi(N\sqrt{v_l})
                   \mathbf1_{\{\sqrt{v_l}\le d\}}\right]d\mu_\beta . \tag{1}
$$

In particular $M_j(1)=M_j$, $M_0(d)=1$. This is a
test of the physical homogeneous cofactors. No
change is made to the physical measure or operator.

Set $u_0=\sqrt{\log\beta/\beta}$,
$\sigma=1/[\beta(\log\beta)^2]$ and

$$
         \eta_N(d)=
        \frac{(1+\log(Nd))^2}{N^2 d^2}
                      \left(1+\frac{u_0^4}{d^4}\right).
$$

There is a nonnegative sequence $\epsilon_{N,j}$,
independent of $d$, such that for all sufficiently
large $N$ and every $0\le j\le3V$,

$$
 \boxed{\begin{aligned}
 0\le M_j-M_j(d)&\le
   \sum_{\substack{1\le p\le j\\{\rm high\ mark\ counts}}}
       \frac{(C\eta_N(d))^p}{p!} M_{j-p}(d)+\epsilon_{N,j},\\
 \sum_{\substack{0\le j\le3V\\{\rm mark\ counts}}}
       \epsilon_{N,j}&\le\exp(-V\sigma/2).
 \end{aligned}}                                                      \tag{2}
$$

In fact the last sum with the extra factors $y^j$
has the same bound for every fixed $y\ge0$, with
the threshold in $N$ allowed to depend on $y$.

## 2. The regular fields

Use [the common event §1 and count (3)](overlap_spectral_windows_dec13.md)
**3297f2f010255e1e4d81b460b17a854f1e6c18b4**
from [threshold erasure §2](overlap_threshold_erasure_dec13.md)
**8cbc9b166efa367fa3b6457ab8f4e26425ef2850**.
On that event the number of quartets through
singular value $t$ is at most $C V(t^4+u_0^4)$.
This follows by monotonicity below $u_0$ and by
the full dimension above the fixed window.
Its complement has probability at most $e^{-V\sigma}$
under every physical mass in $[0,1]$.

At each field, the polynomial integrand at $d=1$
in (1) is the integrand at $d$ times

$$
 \prod_{\substack{\sqrt{v_l}>d\\{\rm quartets}}}(1+y a_l),
 \qquad a_l=x_b^2(1-v_l)\chi(N\sqrt{v_l})/v_l.
$$

Every denominator here is strictly positive.
On a band $t<\sqrt{v_l}\le2t$ with $d\le t\le1$,

$$
    a_l\le\frac{64^2(1+\log(Nt))^2}{N^6t^6}.
$$

This uses $x_b\le64/N$ and monotonicity of $\chi$.
For $t=2^q d$, $q=0,1,\ldots$, sum over these bands
on the common event. Using $V=N^4$ gives

$$
 \sum_{\substack{\sqrt{v_l}>d\\{\rm quartets}}}a_l
 \le \frac{C}{N^2}
    \sum_{\substack{q\ge0\\{\rm dyadic\ levels}}}
       (1+\log(Nd)+q\log2)^2
                 \big[(2^qd)^{-2}+u_0^4(2^qd)^{-6}\big]
 \le C'\eta_N(d).
$$

The elementary symmetric sum of degree $p$ in
these weights is bounded by their total to power
$p$ divided by $p!$, by including all repetitions
in the ordered power. Taking coefficients in the
product and integrating gives the sum on the right
of (2), since the low coefficients are nonnegative.
This retains the low **unmarked** factors also.

## 3. Paying for the complement in vacuum units

Let $\epsilon_{N,j}$ be the contribution to $M_j$
of the complement of the common event. By
$0\le\chi\le1$ and the original physical mass
polynomial, at fixed $y\ge0$ and $m=x_b\sqrt y$
the sum of the exceptional coefficients times $y^j$
is at most $e^{-V\sigma}Z_m/Z_0$. Here $Z_m$ is the
full Pfaffian integral at $D+m(1-D)$. Eventually
$m\le1$. The [mass comparison (3) and §3](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**
gives, including the Lipschitz first pressure correction,

$$
 \log(Z_m/Z_0)\le C V(m^2+m/\beta+\beta^{-221/220}).
$$

Dividing the three terms in parentheses by $\sigma$
costs at most

$$
 C_y\left[
    \frac{\beta(\log\beta)^2}{N^2}
    +\frac{(\log\beta)^2}{N}
    +\frac{(\log\beta)^2}{\beta^{1/220}}
 \right]\longrightarrow0 .
$$

This proves (2) in the original vacuum units even
when no positive lower bound is available for an
individual erasure probability.

## 4. Consequences for the full hierarchy

For $0\le j_*\le3V$ and $y\ge0$ write
$F_{j_*}(y,d)=\sum_{0\le j\le j_*,\ {\rm mark\ counts}}y^j M_j(d)$.
Sum (2) with the same cutoff in total degree and use
$F_{j_*}(y,d)\ge1$. At any fixed $y\ge0$, uniformly
also in the degree cutoff,

$$
 \boxed{\displaystyle
  1\le\frac{F_{j_*}(y,1)}{F_{j_*}(y,d)}
    \le\exp(Cy\eta_N(d))+\exp(-V\sigma/2).}                          \tag{3}
$$

For the choice

$$
       d_N=L_N N^{-1/3}(\log\beta)^{1/3},
       \qquad L_N\ge1,\quad d_N\le1 ,
$$

we have

$$
 \eta_N(d_N)\le C\left[
       \frac{(1+\log N)^2}{L_N^2 N^{4/3}(\log\beta)^{2/3}}
       +\frac1{L_N^6}\right].
$$

Indeed $N^2d_N^6=L_N^6(\log\beta)^2$ and
$u_0^4=(\log\beta)^2/\beta^2$.
Thus $L_N=1$ already gives equivalence of uniform
boundedness of the two sums in (3), and $L_N\to\infty$
makes their ratio tend to one. The conclusion concerns
sums through a prescribed degree. There is no division
by a small individual coefficient.

For example take $y=1$ and $j_*=r/4$ for terminal
complex rank $r=12\cdot32^4$. A uniform bound on
$F_{r/4}(1,d_N)$ at $L_N=1$ would bound the original
normalized terminal algebra with bounded gauge
spectators and all tree moments in weighted marks
(2) at the available counts. This leaves the
smaller interval, including zero, unresolved.
On free thermal links the count is $C V t^4$ as an
upper bound down to zero by the free symbol in
spectral windows §2 and the gap. Thus in that case
one can omit $u_0$ and the exceptional cost throughout.

[Exact diagnostics](check_overlap_weighted_tail_dec16.py)
test the cut convention, zero sectors, degree truncation,
high products, the tail sums and exceptional comparison.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
