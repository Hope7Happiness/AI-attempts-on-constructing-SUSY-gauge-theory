# Sharp diagonal and mixed interval tests for both physical Wilson signs

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727**.

This proves and strengthens [the common interval proposal
by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7672261956),
with its [fraction correction](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7672275792).
The negative contribution of a whole range of upper cuts
allows the exact diagonal threshold, including equality.

## 1. The signed physical forms

Use [endpoint reversal (1)–(7)](wilson_endpoint_reversal_dec13.md)
**a863c2667f8f8a18aac9e63a5c8532ca2d284e87**,
[Ward secants (2)–(4)](wilson_ward_secants_dec13.md)
**4d4076ae3516b42ea1f5d877a5e11deb2d3a573e**,
[polarized energy order (7) and §4](wilson_polarized_energy_order_dec13.md)
**eaca3e91bcdb394c9e9b0bf098184c691442c1f7**
and [the physical threshold (2)–(4)](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**.
Keep $3\mid N$, $N\ge36$, $t=N/3$, $\beta=4/g^2=4\log N$,
$m=-1/2592$, $a=-\log(1+m)>0$. Use periodic links,
periodic spatial and antiperiodic temporal spin, the
original signed law, both independent histories, full
spatial sink, point probe, all clover leaves, colors and
outputs, and the centered unit difference. All assertions
using limits hold for sufficiently large required $N$.

For signed transfer energy $E$ set
$f_t(E)=e^{-tE}/(1+e^{-NE})$, $w(E)=\sinh E\,f_t(E)$
and $A(\nu)=\int_{\mathbb R}w\,d\nu$. In output half
$\gamma_0=s$ sum both positions of the adjoint two-weight
matrix measure of the two rows with profile $N^{-3/2}/g$.
The first diagonal $\lambda_s$ is electric for $+$ and
magnetic for $-$. The second $\eta_s$ has the opposite
assignment. Write $\nu_s$ for its real off-diagonal measure.
On each Borel set $I$ positivity gives

$$
 |\nu_s(I)|^2\le\lambda_s(I)\eta_s(I),\qquad
 2\,d|\nu_s|\le d\lambda_s+d\eta_s .                                  \tag{1}
$$

The variation bound follows by summing over partitions.
At $t$ put $L_s=A(\lambda_s)$, $S_s=A(\eta_s)$,
$J_s=A(\nu_s)$, $R_s=L_s+2J_s+S_s$, and let $F_s$ be
the same full sum with multiplier $f_t$. Write
$d_s=R_s/F_s$. The physical threshold gives $d_s\to\sinh a$
and strict positivity of the entire derivative Gram
matrix, since the normalized negative derivative tends
to $\sinh a>0$ uniformly in polarization. Thus
$\rho_s=\sqrt{S_s/L_s}>0$, $q_s=J_s/\sqrt{L_s S_s}\in(-1,1)$.
The electric fractions and original determinant products
with thermal partition $Z_N$ obey

$$
 \begin{aligned}
 p_+&=\frac{1+q_+\rho_+}{1+2q_+\rho_++\rho_+^2},&
 p_-&=\frac{\rho_-^2+q_-\rho_-}{1+2q_-\rho_-+\rho_-^2},\\
 \frac{P}{2Z_N^2g^4R_+R_-}&=p_--p_+,&
 \frac{\widehat\delta}{2Z_N^2g^4F_+F_-}&=d_+p_++d_-p_- .
 \end{aligned}                                                       \tag{2}
$$

## 2. A threshold with the actual two slopes

Let $r$ be the unique positive solution of
$d_+(1-r)=d_- r(1+r)$. The sides cross once in $(0,1)$,
and $r\to\sqrt2-1$. The two fractions in (2), as functions
of their own $q_s$, have derivatives with numerators
$\rho_+(\rho_+^2-1)$ and $\rho_-(1-\rho_-^2)$ respectively,
over the corresponding squared denominators. If
$\max_s\rho_s\le r$, strict Gram gives

$$
 p_+>\frac1{1+r},\qquad
       -\frac r{1-r}<p_-<\frac r{1+r}.
$$

Thus both strict signs follow even at equality of the bound.
For either failure some $S_s>r^2L_s$. This threshold cannot
be increased using only strict real Gram positivity and
the two slopes. With both ratios $\rho_s$ equal to any
larger value below one, take $q_+$ close to one and $q_-$
close to minus one to make the second expression negative.
This is an algebraic sharpness assertion.

In particular $r>41/100$ eventually, since $d_+/d_->99/100$
and
$(99/100)(59/100)-(41/100)(141/100)=6/1000$.
As $(41/100)^2>1/6$, the proposed fixed $1/6$ criterion
gives both signs with uniform positive margins in the
normalized expressions for $-P$ and $\widehat\delta$.

## 3. From a weighted inequality to a strict excess at a smaller cut

Use exactly $h,l,\epsilon$ of endpoint reversal (1).
Here $\epsilon$ is the maximum cumulative discrepancy,
$h\to0$, $l\to0$, $th/\log N\to\infty$, $h^{-1}\le N$ and
$2\epsilon\le c_0 h^4/32$ for $c_0=3/(4\pi^2)$.
Set $J=[a-l,a+2h]$, $I_z=[a-l,z]$ for $z\in J$.
The fourth and sixth powers of endpoint reversal (3)
give, for both assignments,

$$
 \begin{aligned}
 \lambda_s(I_{a+h})&\ge(61/64)c_0h^4,&
 \eta_s(J)&\le(3/64)c_0h^4,\\
 \lambda_s(I_{a+4h/5})&\ge(386/1024)c_0h^4,&
 \eta_s(J)&\le(33/1024)c_0h^4 .
 \end{aligned}                                                       \tag{3}
$$

Indeed the leading strong coefficient is $c_0/(1+m)>c_0$.
Bound the strong reference errors and the entire weak
reference mass on $J$ each by $c_0h^4/1024$ eventually,
then charge $2\epsilon$ for each interval.
Use $1024(4/5)^4>419$. In particular
$\eta_s(I_z)/\lambda_s(I_z)<9/100$ for $z\ge a+4h/5$.

Take any uniformly bounded real linear combination
$\sigma$ of the six measures in (1). Suppose
$A(\sigma)\ge0$ and, with $c>0$ independent of $N$,

$$
 \sigma(I_z)\le-c h^4\quad (a+4h/5\le z\le a+2h).
$$

Then for a fixed $c'>0$,

$$
 \boxed{\displaystyle
 \exists\,a-l\le z<a+4h/5,\qquad
           \sigma(I_z)\ge c' h^4 e^{-t(l+4h/5)} .}                   \tag{4}
$$

In fact endpoint reversal (5)–(6) and (1) bound the
absolute weighted tails outside $J$ by
$C(e^{-ta-4th}+e^{-t(a+2h)})=o(h^4 e^{-t(a+4h/5)})$.
On $J$, $w$ is positive decreasing and lies between
fixed positive multiples of $e^{-tE}$. Fubini gives

$$
 \int_J w\,d\sigma
  =w(a+2h)\sigma(J)+\int_{a-l}^{a+2h}[-w'(z)]\sigma(I_z)\,dz .
$$

The terms starting at $a+4h/5$, including the boundary
term, are at most $-c h^4 w(a+4h/5)$. The earlier part
is bounded above by $w(a-l)$ times the positive part
of the supremum of the earlier cumulative masses. Taking
half the resulting strictly positive lower bound for the
supremum proves (4), even in the presence of atoms.

Apply (4) first with $\sigma=\eta_s-r^2\lambda_s$,
using §2 and (3). For $P\ge0$ some $\rho_s\ge1$, since
otherwise $p_-<1/2<p_+$ by (2). We may then use
$\sigma=\eta_s-\lambda_s$. Thus at some $s$ and some
$a-l\le z<a+4h/5$, writing $c$ for a fixed positive constant,

$$
 \boxed{\begin{aligned}
 P\ge0\ \text{or}\ \widehat\delta\le0
   &\ \Longrightarrow\
      \eta_s(I_z)-r^2\lambda_s(I_z)\ge c h^4 e^{-t(l+4h/5)},\\
 P\ge0
   &\ \Longrightarrow\
      \eta_s(I_z)-\lambda_s(I_z)\ge c h^4 e^{-t(l+4h/5)} .
 \end{aligned}}                                                       \tag{5}
$$

The logarithm of the bound divided by $N$ tends to zero.
This implies the submitted $1/8$ result. The correction
concerning fractions above $1/16$ applies to the original
upper-cut argument with (3)'s first line. The second line
of (5) gives every smaller fixed fraction by monotonicity
on the **already located** interval.

## 4. Failure caused by the mixed entry

If both signs fail, $p_+\le p_-$ and (2) force $p_+\le0$,
so $\rho_+>1$. If only the determinant sign fails,
$p_-<p_+$ forces $p_-<0$, $J_-<-S_-$ and $\rho_-<1$.

More precisely suppose $\widehat\delta\le0$ and
$\rho_+<1$. Put $K=d_+/[d_-(1+\rho_+)]$, so
$49/100\le K\le2$ eventually. By strict Gram,
$p_+>1/(1+\rho_+)$ and $p_-<-K$. Hence

$$
 \sigma=-K\lambda_--(1+K)\eta_--(1+2K)\nu_-
 \quad\text{satisfies}\quad A(\sigma)>0 .
$$

For $z\ge a+4h/5$ set $x=\sqrt{\eta_-(I_z)/\lambda_-(I_z)}$.
By (1) and (3), $0\le x\le3/10$ and

$$
 \frac{\sigma(I_z)}{\lambda_-(I_z)}
 \le -(1-x)[K-(1+K)x]\le-\frac7{10}\frac{43}{1000}.
$$

Thus (4) applies to this specific mixed measure. At its
cut both diagonal masses are strictly positive by (1).
The same factorization now forces $K/(1+K)<x<1$ there,
and arithmetic–geometric mean gives

$$
 \boxed{\displaystyle
 -\frac{\nu_-(I_z)}{\sqrt{\lambda_-(I_z)\eta_-(I_z)}}
   >\frac{2\sqrt{K(1+K)}}{1+2K}\ge\frac{\sqrt3}{2}-o(1).}           \tag{6}
$$

The last bound uses $K\ge d_+/(2d_-)$ and the squared
fraction $1-(1+2K)^{-2}$. If instead $\rho_+\ge1$,
(4) applies to $\eta_+-\lambda_+$. Together (5)–(6)
separate a strict diagonal reversal from a negative
mixed correlation on one and the same initial interval
for the two entries in (6).

[Exact checks](check_wilson_common_reversal_dec13.py)
test the two products, the sharp threshold, the mixed
polynomial and the signed initial-interval argument.
The actual exclusion of these events, the finite prefix,
regular tuning and a physical trajectory remain open.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
