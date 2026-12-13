# Where a terminal overlap word can differ from the contact at positive physical mass

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root,
proof and exact diagnostics. 13 December 2026, Los Angeles.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.

## 1. One observable and the complete ordered algebra

Use [the absolute terminal count (1)–(3)](overlap_absolute_counts_dec13.md)
**2814d09204ee2e969a8bedd9978b0345f462bcb8**,
[the calibrated sea (4)–(6)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**,
[the ordered covariance in §3](overlap_positive_parity_dec13.md)
**f5797f932f97a270f5c3004fd7a3e1e85243bf88**
and [the pressure and quartet law (1)–(3)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**.

Take $N=32b$, $b=3^i$, $V=N^4$, $\beta/\log N$ in a
fixed compact positive interval and $\eta=\beta^{-1/220}$.
Keep the complete adjoint half overlap $D$ with the
positive Majorana exponent, original collar $d\mu_\beta$,
periodic gauge and spatial spin and antiperiodic time spin.
Let $Q_b$ be the prescribed terminal rows at one origin,
$P=Q_b^T Q_b$, $r=12\cdot32^4$, $R=r/2$,
$s_b=(1+b^{-1})/2$ and $x_b=2/(b+1)$. Take any mass
in a fixed positive physical interval

$$
                     0<c_1\le Nm\le c_2<\infty.
$$

Use the physical gauge law $\mathbb P_m$ with density
$p_m/Z_m$ against $d\mu_\beta$, $p_m=\operatorname{Pf}(C D_m)$,
$C$ the original charge, $D_m=D+m(1-D)$ and
$Z_m=\int p_m\,d\mu_\beta$. For $t=m/x_b$ write $\mathbb P_{t,t}$
for the joint law of the gauge field and the mass monomials
with degree $A$ on $P$ and $B$ on $1-P$. Thus $A\le R$,
$S=A+B$ is even, and $\mathbb P_m$ is its gauge marginal.
Put $a=\mathbb E_{t,t} A$.

At fixed links let $F_m(U)$ be the undivided ordered
coefficient on a list $F$ of complex unit terminal rows,
including the original noise. Let $T_b(m;U)$ be its
oriented coordinate top. For the contact take the
ordered Pfaffian with covariance $-s_b C^{-1}$ on
terminal coordinates. Define the full error

$$
   E_m=\frac1{Z_m}\int
     \sup_F\left| F_m(U)
            -p_m\operatorname{Pf}(-s_b F C^{-1}F^T)\right|d\mu_\beta .
$$

Use all even lists of length at most $r$. Odd and longer
words vanish and the empty word agrees exactly.
Uniformly on this interval there are strictly positive
constants independent of $N,m$ such that

$$
 \boxed{\displaystyle
       c\,a\ \le\
        \frac1{Z_m}\int T_b(m;U)\,d\mu_\beta-s_b^R
                    \ \le\ E_m\ \le\ C'\sqrt a .}                   \tag{1}
$$

The constants here and below can depend on $r,c_1,c_2$
and the fixed coupling interval. We locate the part of
the physical probability contributing to $a$ below.

To prove (1), the top formula at the actual mass is
$s_b^R H_U(1+(1-x_b)t,t)$, with the two arguments in
units of $x_b$ on $P$ and $1-P$. The ratio of its
integral to $s_b^R Z_m$ is $\mathbb E_{t,t}y^A$ where
$y=1+(1-m)x_b/m$. Here $y-1$ is bounded above and
away from zero. The excess is between $(y-1)a$
and $(y^R-1)a/R$ by the binomial theorem and the
chord on $[0,R]$. The contact on the oriented top
has Pfaffian $s_b^R$, since $\operatorname{Pf} C=1$
there by the even terminal temporal period. This
proves both lower inequalities.

For the upper bound use the two fine matrices

$$
       L_m=(1-D)D_m^{-1},\qquad
       R_m=m^2 L_m^\dagger L_m
             =\frac{m^2(1-D^\dagger D)}
                    {D^\dagger D+m^2(1-D^\dagger D)} .
$$

The second identity uses the half-overlap circle and
normality. Thus $0\le R_m\le1$. The mark derivative
at fixed links and the ordered covariance are exactly

$$
       a_U=\mathbb E_{t,t}[A\mid U]=\tfrac12\operatorname{Tr}(P R_m),
       \qquad
       \Sigma_m=-s_b[1+(1-m)x_b Q_b L_m Q_b^T]C^{-1}.
$$

In particular
$m^2\|Q_b L_m Q_b^T\|_{\rm HS}^2\le2a_U$ by the
contraction of the rows. The norm of the covariance
difference is at most $C'\sqrt{a_U}$ and both covariance
norms are uniformly bounded. For $2j$ rows telescope
the $j$ factors in each of the $(2j-1)!!$ pairings,
where the double factorial counts pairings of $2j$
distinct slots. The bound holds for the supremum
before gauge integration. Jensen gives (1).

## 2. A common upper cutoff for the counts and spectral multiplicity

For $1\le H\le\eta^{-1/2}$ let
$\Pi_H=\mathbf1_{[0,Hm]}(|D|)$, where
$|D|=(D^\dagger D)^{1/2}$, and let $d_H$ be its complex
rank with all degeneracies. There is a constant $C_0$
such that, with $M=V\beta^{-221/220}$ and
$D_* = C_0 V\beta^{-441/220}$,

$$
         \mathbb P_{t,t}\big(S>D_*\ \text{or}\ d_H>D_*\big)
                                  \le 2 e^{-M} .                     \tag{2}
$$

For this step use the positive comparison mass
$m'=\beta^{-1}$. By the pressure estimate (3) of the
coefficient law at $m'$ and zero, the Lipschitz first
correction and the $O(V)$ free inverse-square sum,

$$
     0\le\log(Z_{m'}/Z_m)\le \log(Z_{m'}/Z_0)
          \le C'[V(m')^2+Vm'/\beta+M]\le C''M .
$$

The free log difference uses $\log(1+v)\le v$ on
the free quartet odds times $(m')^2$. The first
ratio is the moment of $(m'/m)^S$ under the actual
joint law. Also at fixed links each quartet of squared
singular value $v\le H^2m^2$ has positive ratio

$$
      \frac{v+(m')^2(1-v)}{v+m^2(1-v)}
                      \ge \frac{(m')^2}{2(1+H^2)m^2}.
$$

Every other ratio is at least one. As $N$ grows
the logarithms of both $m'/m$ and the last lower
bound exceed $c\beta$ uniformly in the stated ranges.
Therefore the same partition ratio bounds the
exponential moments of $c\beta S$ and $c\beta d_H/4$
separately. Apply exponential Markov with $C_0$ large,
using $D_*=C_0 M/\beta$. No derivative of a pressure
error has been used.

## 3. Simultaneous lower cutoffs and the visibility after deleting modes

Fix $0<\epsilon<4$, $K=\lfloor N^{4-\epsilon}/2\rfloor$.
Choose **any** orthogonal subprojection $J\le\Pi_H$
covariant under signed translations, of rank at most
$N^{4-\epsilon}$. This includes zero. Define the
remaining visibility in the actual terminal rows by

$$
               W_H=\operatorname{Tr}(P(\Pi_H-J)).
$$

For $\gamma>0$ take the common event of the joint law

$$
       \mathcal E=
        \{K<S\le D_*,\quad K<d_H\le D_*,\quad W_H>\gamma\}.
$$

Then uniformly in these choices,

$$
 \boxed{\displaystyle
   0\le a-\mathbb E_{t,t}[A\mathbf1_{\mathcal E}]
       \le C_\epsilon\eta+\tfrac12\gamma+
                          \frac{r}{2H^2}+2R e^{-M}.}                 \tag{3}
$$

First the cost of $S\le K$ follows by summing
absolute count (1) against the physical count law.
Use (2) for the two upper tails. On a gauge event,
the exact conditional weight $a_U$ can be used.
For singular values above $Hm$ the multiplier in
$R_m$ is at most $1/H^2$, while inside it is at most one.
Consequently on the union of $d_H\le K$ and
$W_H\le\gamma$,

$$
    2a_U\le
    \operatorname{Tr}\big(P\Pi_H\mathbf1_{\{d_H\le K\}}\big)
                +\operatorname{Tr}(P J)+\gamma+r/H^2 .
$$

Both displayed projected matrices paired with $P$
come from covariant projections of rank at most
$N^{4-\epsilon}$. Their expectations are bounded by
absolute count (3). This proves (3) here, including
at exactly singular $D$.

For $H=\eta^{-1/2}$ and $\gamma=\eta$, (3) leaves
only $C_\epsilon\eta$ in the mean outside the event.
For any sequence along which $E_m$ has a positive
lower bound, (1) gives $a\ge a_0>0$. One may then
take **fixed** $H$ sufficiently large and **fixed**
$\gamma>0$ sufficiently small to conclude
$\mathbb P_{t,t}(\mathcal E,\ A>0)\ge a_0/(2R)$
eventually, for every fixed $\epsilon$ and any one
of the covariant choices of $J$. The maximizing
projection may not be chosen with knowledge of the
test origin at the expense of covariance.

Conversely if for a fixed $\epsilon$ the upper tail
of either $S$ or $d_{\eta^{-1/2}}$ above $K$ tends
to zero, the complete error tends to zero by (1)–(3).
The bulk lower bound in calibrated sea §2 already
forces $\mathbb E_{t,t}S\ge3Vm^2/128$.
The result here does not prove the requisite smaller
upper tails. It identifies the simultaneous contribution
on the physical law. The constants of (1) require the
positive physical mass interval. No massless source
ratio follows by taking its lower end to zero.

[Exact checks](check_overlap_physical_counts_dec13.py)
test the ordered contact, quartet and count inequalities,
deletion, upper tails and simultaneous event.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
