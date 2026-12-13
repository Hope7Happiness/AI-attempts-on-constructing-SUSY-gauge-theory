# Physical Wilson Ward zeros down to radius $\beta^{-1/5}$

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, derivation and finite diagnostics.
12 December 2026, Los Angeles.
Input main **36ce74a7a737778b05084f694b233a6ea264ac56**.

## 1. The physical search region

Keep the four polynomials $Q$ and vacuum powers $b$
of [the hopping estimate (1)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/eb2eca08d77fabf9535edcddf6f995d310f5ecef/n1/research/november_majorana_transfer_20261201/wilson_hopping_arc_dec13.md)
**d1dcefa1c7fd8e76c784ec2fb97879cf683d0250**.
Thus $3\mid N$, $V=N^4$, $t=N/3$, $\beta=4\log N$.
This is the original signed thermal Wilson–Majorana
integral at the prescribed physical clock. In particular
the physical numerator $P$ and mixed determinant
$\widehat\delta$ still contain both independent signed
integrations, and $P'\widehat\delta-P\widehat\delta'$
uses the original additive mass derivative.

Take any $\beta^{-1/5}\le s\le s_0$ for sufficiently
small absolute $s_0>0$, all sufficiently large $N$.
Let $M=Vs^4$. For **each** polynomial,

$$
 \boxed{\displaystyle
        \#\{m\in\mathbb C: |m|\le s,\ Q(m)=0\}\le C M .}              \tag{1}
$$

The count includes multiplicity. At the lower endpoint
the bound is $C V\beta^{-4/5}$. The result is useful even
for further mass intervals within this disk.

Take any real interval $I\subset[-s,s]$ of length $w>0$,
$0<\alpha<1$. Except for a subset of length at most
$\alpha w$, at every center of $I$ all four quantities

$$
  Y=\frac{P}{Z_N^2},\qquad \frac{\widehat\delta}{Z_N^2},
     \qquad\frac{P}{\widehat\delta},\qquad
                    \left(\frac{P}{\widehat\delta}\right)'
$$

are nonzero and on the same complex disk satisfy

$$
 \boxed{\begin{aligned}
  |\log |Y(m)||&\le C M(1+\log(2s/(\alpha w))),\\
  \left|\frac{Y(m+z)}{Y(m)}-1\right|
           &\le\tfrac12,\qquad |z|\le c\alpha w/M .
 \end{aligned}}                                                       \tag{2}
$$

For example, on the entire interval at $s=\beta^{-1/5}$
with fixed $\alpha$ the guaranteed radius is
$c_\alpha\beta^{3/5}/V$. We first prove a fieldwise estimate
for **every source degree**, with a logarithm on the
energy cost only. This removes a loss on the leading
$V s^4$ term.

## 2. Energy bound for the complete complex polynomial

Use $E=S_W/4$ for the total fundamental half-trace
deficit and $\ell=1+\log(1/s)$. Write $P_a$ for
the vacuum Pfaffian at a field, $p_{\rm f}(a)$ for
its free value at identity links with the thermal seam,
and $f_s(m)$ for the degree-four Taylor polynomial
of $\log p_{\rm f}$ at positive mass $s$.
For complex $m$, denote by $C_m(s)$ the product of
singular values of $D_W(m)$ once per skew pair floored
at $s$. Then for every gauge field,

$$
 \boxed{\displaystyle
  \sup_{|m|\le32s}\left(\log C_m(s)-\operatorname{Re} f_s(m)\right)
                \le C[Vs^4+(1+E)\ell^2].}                          \tag{3}
$$

Use the [transported determinant (2), (10)](../joint65_20261211/transported_resolvent_dec12.md)
**29b4b06c515540e9473371e487e814a2859debd6**.
For completeness its Wilson bounds apply to both
period parities. The free lower estimate on the shifted
grid uses $|p_0|\ge\pi/N$ for the temporal momentum in
the principal cube, and only counts $C V h^4$ waves
through radius $h$. Its centered path comparisons up
to $N/3$ and scalar cutoff at $N/5$ do not depend on
a displacement tie. The four-point difference in (10)
is an identity for each singular value. This extension
for all integer periods is also used in
[the signed comparison §2](../joint65_20261211/wilson_signed_comparison_dec12.md)
**1b60d1049d5084f067b900aaf554094ca3f539dd**.

Apply (10) at real mass $s$ and height $h\in[s,1]$.
Every singular value of size at most $h$ contributes
at least $1/8$ to that trace. Thus the full count
$K_h$ obeys
$K_h\le C[Vh^4+(1+E)\ell^2]$. Extend this through
larger heights by dimension. Put $G=D_W(s)^{-1}$.
Accretivity gives $\|G\|\le1/s$. On the dyadic
band from $2^j s$ to $2^{j+1}s$ the fifth inverse
moment times $s^5$ costs at most $2^{-5j} K_{2^{j+1}s}$.
Summing gives

$$
            K_{34s}+s^5\operatorname{Tr}|G|^5
                          \le C[Vs^4+(1+E)\ell^2].                 \tag{4}
$$

At identity links, the free grid count alone gives
$C V s^4$ on the right.

For $s\le a\le3s/2$, take the floor $s^2$ in (2)
of the transported determinant. The interacting gap
is at least $a$ and the real orientation is positive.
Consequently

$$
        |\log P_a-\log p_{\rm f}(a)|
                           \le C[(1+E)\ell^2+Vs^8].                 \tag{5}
$$

The smaller floor here is essential for comparing
real values without using a complex mass lower bound.

Use the skew filling of
[the fourth-order comparison (5)–(7)](../joint65_20261211/wilson_quartic_dec12.md)
**db2ced49704d3ae138cdd3ca7130e460e9a13f06**.
In a unitary skew congruence of $C D_W(m)$ fill only
the deficient skew pairs to $s$, then remove the
unitary charge matrix. The added matrix $E_m$ has
norm at most $s$ and rank at most $K_{34s}$ by
$|m-s|\le33s$. Put $\Delta=m-s$, $Y=(\Delta+E_m)G$.
By (4),

$$
 \begin{aligned}
 \log(C_m(s)/P_s)&=\tfrac12\log|\det(1+Y)|,\\
 \|Y\|&\le34,\qquad
 \operatorname{Tr}|Y|^5\le34^5s^5\operatorname{Tr}|G|^5.
 \end{aligned}
$$

For $T(z)=z-z^2/2+z^3/3-z^4/4$ the scalar upper bound
$\log|1+z|\le\operatorname{Re} T(z)+C|z|^5$ holds
on $|z|\le34$ by the convergent local series and
boundedness from above off a ball about zero.
Schur triangularization and diagonal averaging show
that the sum of the fifth powers of the eigenvalue
moduli is bounded by the fifth singular moment.
Telescoping powers through four in the trace costs
$C K_{34s}$ to remove $E_m G$, by its rank and
norm at most one. We obtain

$$
  \log(C_m(s)/P_s)\le
     \tfrac12\operatorname{ReTr}T(\Delta G)
                                +C[Vs^4+(1+E)\ell^2].
$$

For $\Delta/s=0,1/8,2/8,3/8,4/8$, no filling is
needed. The two-sided log expansion on $|\Delta|\le s/2$
with (4) bounds the absolute remainder by the same
cost. The polynomial trace is real at the five nodes
by Wilson chirality Hermiticity at $s$. At identity
links it equals $2(f_s(s+\Delta)-f_s(s))$.
Subtract the real expansions using (5) at both ends.
The degree-four interpolation in $\Delta/s$ now gives

$$
 \left|\tfrac12\operatorname{Tr}T(\Delta G)
                      - f_s(m)+ f_s(s)\right|
        \le C[Vs^4+(1+E)\ell^2],\qquad |\Delta|\le33s ,
$$

since the five Lagrange basis polynomials are bounded
on this fixed scaled disk. This and (5) prove (3).
The same free series gives

$$
   \left|\log |p_{\rm f}(m)|-\operatorname{Re} f_s(m)\right|
           \le C V s^4,\qquad |m-s|\le s/2 ,                        \tag{6}
$$

using the free fifth moment. It requires no lower
estimate at a free pole on the larger disk.

For any list of $2k$ unit rows at a field, including
link-dependent rows, the absolute undivided coefficient
is at most $s^{-k} C_m(s)$ by the complementary singular
product. This is valid through $k=6V$ and at exact
kernels. For general rows multiply by their Euclidean
norms. Every mass derivative hereafter is applied to
the physical polynomials with their prescribed rows.

## 3. Integration, witness and zero count

By the original pure estimate
$\log\mathbb E_{\rm g}\exp(\beta E/2)\le9 V\log2$
used in the hopping proof, for every fixed $p\ge1$,

$$
 \log\mathbb E_{\rm g}\!
     \left[\sup_{|m|\le32s}
        \big(C_m(s)e^{-\operatorname{Re} f_s(m)}\big)^p\right]
                \le C_p V s^4 .                                    \tag{7}
$$

Indeed the energy term costs $C_p V\ell^2/\beta$
by concavity, and $\ell^2/\beta\le C s^4$ in the
stated range. The compact supremum is measurable.
The original current rows cost fixed norms and at
most a spatial sum with $N^3$ terms. An additive
mass derivative inserts one further pair from the
exponent with total absolute coefficient $C V$.
The fixed powers of $s^{-1}$ and $N$ have log cost
bounded by $C M$. Thus for the entire function

$$
              \frac{Q(m)}{Z_{\rm g}^b \exp(b f_s(m))}
$$

the log modulus is at most $C M$ on $|m|\le32s$
by (7). At the witness $m_0$ of the hopping estimate,
(6) bounds it **below** by $-C M$.

Apply Jensen on a radius between $24s$ and $25s$
about $m_0$ avoiding zeros on the boundary.
The disk of radius $12s$ about $m_0$ contains at
most $C M$ zeros, since each costs at least $\log 2$.
This proves (1). Choose a radius between $10s$ and
$12s$ about the same center avoiding boundary zeros.
As in [the local factorization (8)](../joint65_20261211/wilson_ward_zero_count_dec12.md)
**989b89e4a3f325ea80894641fa856504b4780cf9**,
divide by the disk Blaschke factors for its zeros $m_j$.
The resulting log modulus is harmonic, bounded above
by $C M$ on the circle and below by $-C M$ at its center.
Harnack on the difference from the upper bound and the
interior gradient estimate give, for $|m|\le4s$,

$$
 \begin{aligned}
     \frac{Q(m)}{Z_{\rm g}^b e^{b f_s(m)}}
       &=e^{G_Q(m)}
         \prod_{j\ {\rm listed\ zeros}}\frac{m-m_j}{32s},\\
     |\operatorname{Re}G_Q(m)|+s|G_Q'(m)|&\le C M .
 \end{aligned}                                                       \tag{8}
$$

Replacing the Blaschke denominators costs bounded
log modulus and log derivative $C/s$ per factor there,
since $|m-m_0|\le 11s/2$.

## 4. Common disks and exclusion of rare fields

Apply [the simultaneous product covering §1](../joint65_20261211/wilson_ward_relative_dec12.md)
**471ae69af8c7103c2615ce8fb776175bc32868a7**
to the combined lists of (8). For $0<h<1/8$,
outside disks of total radius at most $hs$, each
log modulus in (8) on $|m|\le2s$ is at least
$-CM(1+\log(1/h))$. Indeed the $j$th distance
in the combined list of length $n$ is at least
$jhs/(3n)$ after the covering. The product bound
uses $n!\ge(n/e)^n$, with no loss for an empty list.

Take $h=\alpha w/(32s)$. The excluded real length
is at most $\alpha w/16$. Apply
[the real-line estimate (2)–(3)](../joint65_20261211/wilson_ward_response_dec12.md)
**23fa2f9c68f09924072175fad3be96b027509e95**
to the four lists, using only their length bounds.
It costs at most another $3\alpha w/4$ in length.
For each list the sum of squared reciprocal distances
is at most $C(M/(\alpha w))^2$ and the absolute value
of the sum of the complex reciprocal differences is at
most $C M/(\alpha w)$. For $|z|\le c\alpha w/M$
expand the log of each linear factor ratio at the
selected center. The linear sum costs $C c$ and the
higher terms $C c^2$. The analytic log change in (8)
costs $C |z| M/s$. The common exponential and gauge
factors cancel from all four ratios, including the
fourth polynomial divided by $\widehat\delta^2$.
Choosing $c$ small proves (2).

Finally take a gauge multiplier $0\le\Phi\le1$
independent of mass, with pure probability of
$\Phi\ne1$ at most $e^{-D}$. Use it in each original
integration, writing $Q_\Phi$ for the resulting
polynomial. By (7) at power two, Cauchy–Schwarz on
a changed integral and telescoping the independent
products give, for $|m|\le 4s$,

$$
 \frac{|Q_\Phi-Q|}{Z_{\rm g}^b e^{b\operatorname{Re} f_s(m)}}
           \le e^{-D/2+C M}.
$$

This estimate includes a derivative of a changed
integral by the additional pair above. No translation
invariance of $\Phi$ is needed. If
$D\ge C_0 M(1+\log(1/h))$ with $C_0$ large enough,
then $|Q_\Phi/Q-1|\le e^{-D/4}$ off the same disks
on $|m|\le2s$. In particular the four original real
signs are preserved there. The exceptional disks may
contain every real root. No sign bracket, separation
of common zeros or physical residual follows.

[Exact checks](check_wilson_physical_zeros_dec13.py)
test the third difference, fifth moment cost, skew
filling, polynomial interpolation and the ratio estimates.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
