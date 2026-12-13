# The Wilson inverse and the signed two-row coefficient in Schatten norms

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51**.

We prove and strengthen the [Wilson inverse proposal by Li
Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7676701308).
In particular the first-power cost loses no logarithm.
We also compare the signed two-row coefficient to the same
transport on the negative side of zero.

## 1. The two assertions

Use the [geometric estimate (1), (3)–(8) and §4](wilson_geometric_transport_dec13.md)
**fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497**.
Thus $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a
compact positive interval, gauge and spatial spin periodic,
time spin antiperiodic. Use the full Wilson–Majorana
matrix $D_W(m)$, the spin chirality matrix $\mathrm{chir}$,
$A=\mathrm{chir}\,D_W(m)$, and the entire transported
thermal free kernel $K$ with $L=AK-1$ from geometric §3.
In this calculation $K$ always denotes this parametrix.
Set $q=(\log\beta)/\sqrt\beta$ and $T=\sqrt\beta$.

Use the [ordered coefficients §1](wilson_exterior_edge_dec13.md)
**f3d78af4382a42ef9dcbe48d0dbc83b989024a2d**,
with negative exponent, division by $\operatorname{Pf}(C)$,
vacuum $P_m$, $d\mu_\beta=e^{-S_W/g^2}dU$ and
$Z_m=\int P_m\,d\mu_\beta$. Let $J_2$ be the full matrix
of undivided coefficients for ordered pairs of original
coordinate rows. On invertible fields
$J_2=P_m D_W(m)^{-1} C^{-1}$ by
[the ordered Wick convention §1](../joint65_20261211/wilson_patch_limit_dec12.md)
**626607a1cbf3dc60934ca61aba658e8ec6a4ce16**.
On every field compare the following difference.

$$
                   J_2 C\,\mathrm{chir}-P_m K .
$$

For $1\le p<2$ fixed, $\|X\|_p^p$ sums the $p$-th
powers of all singular values. At $0\le m\le1/2592$,
expectation under $P_m\,d\mu_\beta/Z_m$ satisfies

$$
 \boxed{\displaystyle
 \frac1V\mathbb E_m\|A^{-1}-K\|_p^p
              \le C_p(\beta^{-p/2}+q^{4-2p}).}                     \tag{1}
$$

Use $\alpha_*=2G_0+4I_W$ as in the
[one-loop exclusion (1)](wilson_one_loop_exclusion_dec13.md)
**8356333b95a52ba2c8135ff5ea0c855ca514ebca**.
For fixed $0<c<\alpha_*$ and **all**
$-c g^2<m\le1/2592$, the original divisor gives

$$
 \boxed{\begin{aligned}
 \frac{\int\|J_2 C\,\mathrm{chir}-P_m K\|_p\,d\mu_\beta}
                 {Z_m V^{1/p}}
 &\le C_{p,c}(\beta^{-1/2}+q^{4/p-2}),\\
 \frac{\int\sup_J|\operatorname{Tr}
                   J(J_2 C\,\mathrm{chir}-P_m K)|\,d\mu_\beta}
                 {Z_m V}
 &\le C_c q^2 .
 \end{aligned}}                                                       \tag{2}
$$

In the second line $J$ is any site-diagonal spin contraction
tensored with the color identity, allowed to depend on
every link. The same line holds with the free $A_{\rm f}^{-1}$
instead of $K$ since their diagonal blocks agree.
For arbitrary full contractions use the first line at
$p=1$, giving $C_c/\sqrt\beta$. The signed assertion
integrates the **first** power of an undivided norm.

## 2. Counting through the kinetic range

Write $\mathcal A$ for the good event in the geometric
estimate with sufficiently large fixed exponent parameter.
Its complement under each positive sea in (1) costs at most
$e^{-c_1 Vq^2}$ by geometric §4, also at zero by continuity.
For negative masses in (2) use the event $G$ of
[residual inverse (1)](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**
with $c<c'<\alpha_*$ and empty covering. On $G$
the smallest singular value is at least $(c'-c)g^2/2$.
For positive masses no such event is needed.

Use an orthonormal eigenbasis $u_i$ of $A$ with real
eigenvalues $\lambda_i$. Let $n(t)$ count the absolute
eigenvalues through $t$. On $\mathcal A$,

$$
 n(t)\le C V(t^4+q^4),\qquad
 n(t)\le C[1+V(t+\max(0,-m))^2]\qquad (0<t\le1).                    \tag{3}
$$

For the second bound use the returning-walk
[heat trace (3)](wilson_typical_disks_dec13.md)
**a12a594219b1012da0853143f69559edc1854712**
for $\operatorname{Re}D_W(0)$ at reciprocal time
$1/(t+\max(0,-m))$. The walk proof uses unitarity on
all fields. On the singular span through $t$ the
zero-mass Hermitian part has form at most
$t+\max(0,-m)$ by Cauchy–Schwarz. This proves (3)
by the variational principle and multiplication by $e$.

Let $u$ be the least absolute eigenvalue. On $G$ for
negative mass the second count is at most $C_c V t^2$
above $u$, and vanishes below $u$. For nonnegative mass
use $C(1+Vt^2)$ above $u$. Integrate (3) on $(0,q]$:

$$
 \begin{aligned}
 \frac1V\sum_{\substack{|\lambda_i|\le q\\{\rm eigenstates}}}
         |\lambda_i|^{-p}
 &=\frac{n(q)}{Vq^p}+\frac pV\int_0^q n(t)t^{-p-1}dt\\
 &\le C_{p,c}\left(q^{4-p}
   +\int_0^{q^2}t^{1-p}dt+q^4\int_{q^2}^q t^{-p-1}dt
   +\mathbf1_{\{m\ge0\}}u^{-p}/V\right)\\
 &\le C'_{p,c}(q^{4-2p}+\mathbf1_{\{m\ge0\}}u^{-p}/V).
 \end{aligned}                                                        \tag{4}
$$

For $m\ge0$ the expectation of $u^{-p}$ costs at most
$C_p\beta^p$ by [kinetic tails (2)](wilson_kinetic_tail_dec13.md)
**7805887369a9c3aa8cce1a53365c825073241d02**, also at $2p$ in place of $p$
for large $N$. On this side work off a Haar null set,
as established there.

## 3. Keeping the shell logarithm

For orthonormal lists of length at most $Vv^4$ use
$S(X)^2=\sum_{i\ {\rm list}}\|X^\dagger u_i\|^2$.
On $\mathcal A$ the following estimates hold for
$q\le v\le4$:

$$
     S(K)\le C\sqrt V v,\qquad
     S(L)\le C\sqrt{V/\beta}\,v\log(2+1/v).                          \tag{5}
$$

The first is geometric (8). For the second use only the
path and shell calculation of [ordered inverse (3)–(4)](../overlap_adjoint_20261205/overlap_ordered_inverse_dec13.md)
**c13de080bd9a1a0f36ef8389fa83779c8ed72e21**.
Here are the Wilson hypotheses. The same tents and
rectangle estimate give the first hop bound
$C\sqrt{h/\beta}\log(2r)$ and root mean square remainder
$C[\log(2r)e^{-c_2h}+r q]/\sqrt\beta$ for $h\ge1$,
$r=1+\operatorname{dist}(x,y)\le3T$, because the active
widths below $r$ double, with last ratio bounded by
$3\log\beta$ only when $r>1/q$. The Wilson stencil
has just eight neighboring shifts. Each defect multiplies
a free block bounded by $C r^{-3}$, and the cutoff costs
$C\sqrt V/T^2$ in Hilbert–Schmidt norm. On a dyadic
shell $R\le r<2R$ use the row and column sums times
$v^2$ for the first part when $vR<1$ and Hilbert–Schmidt
otherwise, dividing the list bound by $\sqrt V$.
Taking $h=1+C_0\max(0,\log(1/(vR)))$ with $c_2 C_0\ge2$
gives in total

$$
 \frac{S(L)}{\sqrt V}\le
 \frac C\beta+\frac C{\sqrt\beta}
 \sum_{\substack{1\le R\le4T\\{\rm dyadic\ shells}}}
    \left[\frac{\log(2R)}R\min(1,(vR)^{3/2})+q\right]
 \le C'\left[\frac{v\log(2+1/v)}{\sqrt\beta}+q^2\right].
$$

The two sides of $R=1/v$ sum geometrically with at most
a linear factor in the shell number. The last $q^2$
is absorbed at $v=q$ and hence throughout by monotonicity.
No overlap regulator estimate is applied to the Wilson law.

For $X=A^{-1}-K=-A^{-1}L$, concavity of $t^{p/2}$ on
the eigenvalue averages of $XX^\dagger$ in the basis
$u_i$ gives

$$
 \|X\|_p^p\le
    \sum_{i\ {\rm eigenstates}}
          |\lambda_i|^{-p}\|L^\dagger u_i\|^p .
$$

For $|\lambda_i|\le q$ use
$L^\dagger u_i=\lambda_i K^\dagger u_i-u_i$.
By (3) and (5) with enlarged parameter, Hölder bounds
the $K$ part by $C_p V q^{4-p}$. Use (4) for the rest.
For a dyadic band $v<|\lambda_i|\le2v$ starting at $q$,
apply Hölder with (3), (5) at parameter $\min(4,C v)$
and $12V$ total slots. The contribution divided by $V$
is at most

$$
       C_p\beta^{-p/2} v^{4-2p}\log^p(2+1/v).
$$

Since the stencil norm is bounded and $4-2p>0$,
the sum costs $C_p\beta^{-p/2}$.

For the diagonal assertion use
$X=-K^\dagger L+L^\dagger A^{-1} L$.
Geometric (7) controls the first trace by $CVq^2$.
In the second, sum $\|L^\dagger u_i\|^2/|\lambda_i|$.
Above $q$ each band costs $CVq^2 v$ by geometric (8).
Below $q$ use twice (4) at $p=1$ times $V$ plus
$2q$ times the squared $K$ list bound at $Cq$.
This proves the two required estimates on the good
events.

## 4. Removing every exception

For $m\ge0$ use $\|K\|\le C T$ on all fields by the
cutoff and the free $r^{-3}$ bound summed on both axes
of the block matrix. Cauchy–Schwarz with the $2p$
moment in §2 absorbs $\mathcal A^c$ with error at most
$C_p\beta^p e^{-c_1Vq^2/2}$ per volume. The first line
of (2) follows here by Hölder under the probability.

For $-cg^2<m<0$ take the original positive anchor at
$a'=M/\beta$ for fixed $M>4c$. Geometric §4 applies to
[signed insertion (1) and §3](wilson_signed_shift_cost_dec13.md)
**6bbad4b0b3cc9d10d52c91b081ecd91097bc5a7a**
with clipping height $a'$, spin test zero and moment two.
In particular, relative to this probability, the density
of the measure

$$
    (|P_m|+a'\|J_2\|)\,d\mu_\beta/Z_m
$$

has second moment at most $C e^{C V a' q^2}$. Indeed
the supremum of the absolute two-row coefficient on unit
rows equals $\|J_2\|$ and each row costs at most
$(a')^{-1/2}$. The anchor probability of $\mathcal A^c$
is at most $e^{-c_1 Vq^2}$, so Cauchy–Schwarz absorbs
that event including factors $T$ and $1/a'$.

On $G^c$ the integrals of $|P_m|$ and $\|J_2\|$ divided
by $Z_m$ cost respectively $C V e^{-\kappa/g^4}$ and
$C\beta V e^{-\kappa/g^4}$ by [restoration (1)](wilson_defect_exterior_dec13.md)
**0c714bb29691da2bb622e73988fe60d271efcd0e**
and [the signed divisor (2)](wilson_defect_cost_dec13.md)
**ddf655349c3d4c094d74a606e9473ce096e3d07a**.
Also $\int_G P_m\,d\mu_\beta/Z_m\le2$ with $P_m>0$
there. The exceptional costs again absorb $T$ since
$\log V=O(\beta)$. We used
$\|Y\|_p\le(12V)^{1/p}\|Y\|$ on exceptions. This proves
(2) without taking powers of a divided negative-mass
propagator. No physical test rescaling or critical
trajectory follows from these cell bounds.

[Exact checks](check_wilson_inverse_moments_dec13.py)
test the row estimate, completed identity, integrated
counts and shell powers.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
