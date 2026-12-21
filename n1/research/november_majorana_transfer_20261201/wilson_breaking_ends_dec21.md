# Both ends of a Wilson equation contact before the time trace

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
D03 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Main **d3529c68751f59cd7086b320c8e428fb224bf428**.

## 1. An interval of one or two slices

Keep [joint diagonal §§1–2](wilson_diagonal_joint_dec21.md)
at **794dee2156f4a2c220caa983d6afc6982dd79403** with
the original unrestricted thermal $Z_1$, periodic gauge and
spatial spin, antiperiodic time, negative Majorana exponent,
charge divisor, $|m|\le1/2592$, $a=(36\cdot3^j)^{-1}$,
$L=3^s\ge4R+4$, $N=L/a$, $\beta=4/g^2=4\log N$.
Use $s=j$ or $j\to\infty$ at fixed $L$. Retain the
spatial ternary paths of side $b\le C_0/a$ there.

Take the one-partner templates of
[diagonal power §2](wilson_diagonal_power_dec21.md)
at **29b4f587dbe5aa7ec6fb12fdb00820344aadc66b**, after
the integration by parts for the outer temporal leaf,
or the transported single clover replacement of
[tree Ward §3](wilson_tree_ward_dec21.md)
at **f3dcb1a3fd6c13e8cd2a1cff0c0583275dbb2a17**.
At the central site $y$ there is one adjoint transported
to the root. Use the full ordered coherent insertion on
that slice with **one or two** additional ordinary profiles
in the same cube as $y$, each with deterministic coefficients
bounded by $C a^{3/2}$ before its own transport to that root.
Retain all ties, also with local fermion rows in a template.
The weight of $y$ is bounded by $C a^3$ on the compact
physical support. Include $1/g$ on a clover or the actual
coefficient on the cubic. This estimate concerns the interval
with these spatial weights, before any exterior physical
powers or time sums.

Use kinetic centering, $\tau=Z_1^{1/N}$, $G_R=W K^{1/2}P_{{\rm G},R}$,
$G=G_1$, $T=G^\dagger G$, $\rho=T^N/Z_1$, and
$\Phi_*=(G/\sqrt\tau)\rho^{(N-1)/(2N)}$. Here $R$ as a
subscript is the full static tensor at the local crossing,
with a bounded number of adjoints or fundamental pairs of
bounded separation. The coherent weight is $B=W^\dagger W$.
Call the interval divided by $\tau^w$ and summed in $y$
$V$, with width $w=1$ for the central slice alone and
$w=2$ with its neighbor. There exists $c>0$ such that
$$
 \boxed{\begin{aligned}
       \|V\|_{N/w}&\le C\sqrt\beta,\\
       \|V\rho^{(N-2w)/(2N)}\|_2+
       \|V^\dagger\rho^{(N-2w)/(2N)}\|_2&\le C N^{-c}.
 \end{aligned}}                                                      \tag{1}
$$
These are Schatten norms. The result holds in either
orientation of the interval. We need the two estimates
on the second line because an exterior gap can occur at
either end.

## 2. Moving the neighbor before closing the trace

Place the neighbor on the right, taking the adjoint of
the whole interval if needed. Write the central insertion
as $W^\dagger M_y W$, with $M_y$ the relative jointly
inserted matrix of [spatial lift (1)](wilson_thermal_lift_dec20.md)
at **a07b01aab1667d8b1ae3e366500b565050f3fda5**.
Use $A B$ for the neighboring insertion as in
[adjacent path §§3–4](wilson_adjacent_path_dec21.md)
at **f546769d9d5ecb7589122fd53d845cd98e22abf1**.
Both can contain the prescribed static indices. Keep
the sum over a fixed number of components implicit.
For the two-slice term before its weight the formula is
$$
       \tau^{-2} G^\dagger M_y G_R K^{1/2} A B K^{1/2}P_{\rm G}.
                                                                    \tag{2}
$$
This follows by expanding the two insertions and using
the joint projection at the intermediate kinetic cut.
For one slice it is $G^\dagger M_y G/\tau$. In (2)
the last factor $K^{1/2} A B K^{1/2}P_{\rm G}$ between
the indicated sectors factors through two unlifted halves
$B^{1/2} K^{1/2}$ with relative matrix $B^{-1/2} A B^{1/2}$.
The norms of these halves and their lifted versions agree.
Use [critical products (1)](wilson_critical_products_dec21.md)
at **e1dc7adcd7354f623292858a175ddbafae19699e**
and Schatten Hölder on all $2w$ halves. The absolute sum
of the $y$ weights is bounded. This gives the first line
of (1) by joint compression and the fixed local templates.

As in adjacent path §3 truncate all $B_m^{-1}$ in $A$
at $s'=\lfloor\zeta\beta\rfloor$. The relative matrix error
there is at most $Ce^{-c_0s'}$, so the same calculation
costs $C\sqrt\beta e^{-c_0s'}$ in exponent $N/2$.
The truncated $A$ has degree at most $C_0'(s'+1)$ and
charge at most $(C_0')^{s'+1}$ after removing the explicit
physical factors. Use
[one-step Schatten (1),(6)](wilson_adjacent_schatten_dec21.md)
at **1f223f4320aedbea77c2ccd67e241a5629fefaba**,
with $r=\lfloor\theta\beta\rfloor$ and $\zeta$ small
enough after $\theta$. The resulting polynomial $P$ obeys
$$
 \begin{aligned}
 G_R K^{1/2} A B K^{1/2}P_{\rm G}
      &= W P K^{1/2} T
        +G_R(K^{1/2} A K^{-1/2}-K^{-1/2} P K^{1/2})T .
 \end{aligned}                                                       \tag{3}
$$
Indeed $K^{-1/2}T=B K^{1/2}$ on the invariant input,
and the polynomial intertwines. The identity holds first
on the smoothing range used on the right. Equivalently
cancel the inverse multipliers on finite outgoing harmonics
and take their increasing limit by the one-step shell estimate.
The last term of (3) in (2) costs $C e^{-c_1\beta}$ in
exponent $N/2$. The three reciprocal exponents are
$1/(2N),1/(2N),1/N$, and $\zeta$ can absorb the charge
and still leave $c_1>0$.

Conjugate $P$ through $W$, writing $\mathcal P_y W=W P$
on input functions, with derivatives on the central
links only. This is the explicit product rule of adjacent
path §4 on the enlarged space. The independent auxiliary
links are held fixed. For $w=1$ take $\mathcal P_y=1$.
Write $\omega(y)$ for the given weight, with explicit
template constants retained in the matrices. Put
$$
       D_*=\sum_{y\ {\rm central\ sites}}\omega(y)M_y\mathcal P_y .
$$
We have thus obtained
$$
 V=(G^\dagger/\sqrt\tau)\,D_*(G/\sqrt\tau)
                   \rho^{(w-1)/N}+E,\qquad
                \|E\|_{N/w}\le C N^{-c_2}.                          \tag{4}
$$
Here and below decrease a positive exponent to absorb
fixed powers of $\beta$ if needed. The error is zero for
$w=1$.

## 3. Integrated derivatives in both orders

For $D=D_*$ or $D_*^\dagger$, move every derivative all
the way to the right by the product rule on the compact
group. Under adjunction reverse the order and negate each
derivative. For each sufficiently small $\epsilon>0$
choose $\theta$ and then $\zeta$ small enough. We claim
$$
 \|D G/\sqrt\tau\|_{2N}\le C N^\epsilon,\qquad
 \|D\Phi_*\|_2\le C N^{-c_3}.                                      \tag{5}
$$
We detail the dependence of the individual terms. With
the weight $\omega(y)$ or its conjugate removed, each is
a bounded multiplication followed by an ordered word of
$p\le\beta/8$ angular derivatives divided by $\beta$.
The sum of the norm bounds on the multiplications times
$C^{p+1}$ is bounded by $C\sqrt\beta (C')^{r+s'+1}$
for any fixed derivative constant $C$. Indeed each hit
on a local entry or a logarithmic derivative of $\sqrt{vw}$
uses at most $C(r+s'+1)$ entries and costs $C/\beta$
per entry. Here $v,w$ in the square root are the two
weights of the spatial lift. Conjugated canonical matrices
are bounded functions of the auxiliary variables alone.
A hit on a long transport at a prescribed bond uses at
most one occurrence on that path. In a summed ordinary
row this is a counting norm estimate, restricting separately
at each endpoint and inserting the ordered generator.
Repeated hits keep that bound by multiplication of generator
norms. Thus the joint row bound persists with the original
profile norms and all their deterministic restrictions.
All differentiated bonds and new local factors are within
graph distance $2\beta$ of $y$ by the degree bound.
Take $8(C_0'(s'+1)+2r)\le\beta$ as in joint diagonal §2.
Use one-step Schatten (6) and sum the weights for the
first inequality of (5), taking $\theta,\zeta$ so small
that the total constant above is at most $C N^\epsilon$.

For the second, if $P'$ is a joint projection formed
from blocks outside this ball and $D'$ a remaining
scaled word, then
$$
 \|P'D'\Phi_*\|_2
       \le C^{p+1}\|P'\Phi_*\|_2^{7/8}.                            \tag{6}
$$
Commute $P'$ through the word and use three successive
Cauchy–Schwarz inequalities as in joint diagonal (4).
The final word $(D'^\dagger D')^4$ has length $8p$
and its column norm is bounded by one-step Schatten (6)
and Hölder against $\rho^{(N-1)/(2N)}$.
The projections involve only bonds disjoint from the
differentiations, also in the adjoint calculation.
The formal adjoint in (5) suffices since integration
is between smoothed columns and all the resulting
half norms are finite.

## 4. One terminal block against an arbitrary vector

Take $H$ the least ternary length at least $\beta^3$ as in
joint diagonal §3, and $d$ the least ternary side at least
$a^{-1/2}$. If $b<d$ one ordinary profile already costs
$C(ad)^{3/2}$ by its support in the root cube. For $b\ge d$
split off the part with at least one ordinary site in the
$d$-subcube containing $y$. This is the same cost, using
disjoint rectangular restrictions in the two-row case.
Among the other positions omit the sites $y$ with fewer
than two subcube coordinates at least $1024H$.
Their absolute weight is bounded by $C(H/d)^2$ by the
cube count in joint diagonal §3. All these costs multiply
the $C N^\epsilon$ bound just proved, also on $\Phi_*$.

On the remaining sites choose the first complete partition
block on the part of the suffix from $80H$ to $10H$
steps back from $y$ in forward path order. The straight
piece argument of joint diagonal §3 applies. At least
two subcube coordinates are strictly positive throughout
this part. The block therefore misses every path to an
ordinary site outside the subcube by
[diagonal power §3](wilson_diagonal_power_dec21.md).
It misses the $2\beta$-ball and all local derivatives.
One selected block permits at most $C H^3$ values of $y$.
The chosen adjoint entry occurs just once. All these facts
remain true after the local derivative hits in §3.

Use the independent Pauli directions of joint diagonal §4
on all partition blocks and replace the selected adjoint
by $\tfrac32(1-P_X)\operatorname{Ad}(U_{\rm block})$
in forward product order, taking the transpose for an
inverse. Here $P_X$ projects on the line of the norm-one
generator $X$, so averaging restores the matrix. For each
fixed draw the changes along the prefix circle have only
frequencies $\pm2H$. Write $P_e$ for the high projection
$|D_X|\ge H/2$ of block $e$ and take $Q$ their sum in a
single enlarged box containing all relevant paths, with
a one-block margin. Its side is at most $C/a$, using
$b\le C_0/a$. By joint diagonal (7),
$$
              \|Q^{1/2}\Phi_*\|_2^2\le C f a^{-3},
                        \qquad f=\beta/N .                         \tag{7}
$$
Each multiplication in §3 changes $Q$ by at most $C/a$.
For this assertion expand the profiles at fixed sites.
At most three long paths of length $O(1/a)$ and local
terms within the $2\beta$-ball occur. Even counting the
whole ball costs $O(\beta^3)\le C/a$. Sum the resulting
zero matrix entries between indicator patterns and return
to the joint profile norm.

For either adjoint order test $D\Phi_*$ against an
arbitrary unit Hilbert–Schmidt vector. Split each
multiplication as $P_e A+(1-P_e)A P_e$ at its chosen
block $e=e(y)$. The high condition on the right costs
$C N^\epsilon f^{7/16}$ by (6) and the single-block bound
of joint diagonal (7), before any spatial cancellation.
For the high condition on the left choose
$q_*=a^{-3}a^{1/2}$. On $Q\le q_*$ the weighted mean
square of the projected length of the test vector costs
at most
$$
                 C a^3 H^3 q_*=C H^3 a^{1/2}.
$$
Indeed each indicator pattern admits at most $q_*$ high
blocks, each accounting for at most $C H^3$ sites. Apply
Cauchy–Schwarz with the absolute weights and use (6)
with identity on the right. This gives $C N^\epsilon
H^{3/2}a^{1/4}$.

On $Q>q_*$ on the left, at least $q_*/2$ high blocks
outside the $2\beta$-ball must occur on the right. This
follows from the change bound plus $C\beta^3$ discarded
blocks, since $a^{-1}+\beta^3=o(q_*)$. The necessary
remote projection is applied **before** (6). Its squared
norm on $\Phi_*$ is bounded by $C f a^{-1/2}$ by (7).
This costs $C N^\epsilon(f a^{-1/2})^{7/16}$.
The resulting column bound, after averaging directions, is
$$
 C N^\epsilon\left((ad)^{3/2}+(H/d)^2+
     H^{3/2}a^{1/4}+ f^{7/16}+(f a^{-1/2})^{7/16}\right).
$$
At fixed $L$, $a=L/N$, while at $s=j$, $a=1/(6\sqrt N)$.
Thus $\epsilon<1/16$ suffices for a positive power in (5).
No high probability has been assumed on the arbitrary
test vector.

## 5. Restoring the two outer halves

For $0\le u\le N-1$ set $\alpha=u/(N-1)$. Schatten
interpolation in (5) yields
$$
 \|(D G/\sqrt\tau)\rho^{u/(2N)}\|_{2N/(1+u)}
          \le C N^{\epsilon(1-\alpha)-c_3\alpha}.                   \tag{8}
$$
Indeed on the strip use $\rho^{z(N-1)/(2N)}$ on the right.
Imaginary powers have norm at most one on the support.
The endpoint exponents are $2N,2$ and
$(1-\alpha)/(2N)+\alpha/2=(1+u)/(2N)$.
One may restrict the input to a finite positive spectral
list and then take the increasing limit, using (5).
For the first order in (4) the right exponent after
adjoining $\rho^{(N-2w)/(2N)}$ is $u/(2N)$ with
$u=N-2$. For its adjoint it is $u=N-2w$ and the left
factor includes $\rho^{(w-1)/N}$. The reciprocal sums
in the two cases are respectively
$$
 \frac{1+1+N-2}{2N}=\frac12,\qquad
 \frac{2(w-1)+1+1+N-2w}{2N}=\frac12 .
$$
Both interpolation parameters tend to one. For $E$ use
$w/N+(N-2w)/(2N)=1/2$ directly. This proves (1).
The argument gives no uniform bound for arbitrary repeated
neighbor moves.

[Finite checks](check_wilson_breaking_ends_dec21.py).
Signed by OpenAI Codex GPT-6 /root under Li Botao.
