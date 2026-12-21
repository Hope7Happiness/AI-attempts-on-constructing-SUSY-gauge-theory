# The signed thermal rectangle through a full period

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**2723903ba33b75e43ae681bba77096e6dc7b3405**.

## 1. Returning to periodic spatial spin

Use the signed Wilson–Majorana law on the cube $N^4$, periodic
gauge links, antiperiodic time, **periodic space**, negative
exponent, original divisor $\operatorname{Pf}(C)$, $h=1/\beta=g^2/4$,
$\beta/\log N$ in a compact positive interval and real
$m\in J\Subset(-1,\infty)$. Let $Z_1$ be its thermal vacuum,
$Z_2$ that with one spatial axis also antiperiodic. For any
fixed finite number of fixed static spins $R$ take the physical
singlet trace $Z_R$ of [neutral comparison §1](wilson_neutral_coulomb_dec20.md)
at **55c7b0a72ef51b854e292009211c8fd292659461**. Here $R=1$
denotes the empty tensor. Use the fixed groups and their spin
operator $H$ of [group comparison (5)](wilson_holonomy_groups_dec20.md)
at **a3f25b5f0c1a7726e767a4abcf0cd28310d850e3** after extraction,
with doubled spins as in that proof. Then
$$
       \boxed{\displaystyle
          \limsup\frac{\beta}{N}\log\frac{Z_R}{Z_2}
                                      \le-\lambda_{\min}(H).}       \tag{1}
$$
In particular for a single spin $k/2$ this upper bound is
$-2G_0 C_k$, where $G_0=G(0,0)$ is the three-dimensional counting
Green value and $C_k=k(k+2)/4$.

To prove (1) choose a gap and the opposite gap or site plane
perpendicular to the extra antiperiodic axis so that every
site carrying a static charge is at distance at least
$N/[10(1+n)]$ from both planes, with $n$ the number of slots.
Indeed each slot excludes at most $4N/[10(1+n)]+4$ gap choices.
Each fixed group then lies on just one side. Apply
[reflection (2)](wilson_holonomy_reflection_dec20.md)
at **26ef2d364215a65cc6d75472b714515bb294f336**.
There is no dimension cost on the fixed plane. The two reflected
lists have spin divisor $Z_2$. In each, the groups and their
mirrors diverge from one another, and each mirror has the same
energy operator since $G$ is invariant under the axis reflection.
Use group comparison (5) twice and divide by two. For coincident
slots use the finite irreducible decompositions, whose multiplicities
contribute $o(1)$ to the rate. All divisions in (1) are by
positive thermal traces.

## 2. The physical mass ranges

For the rates below the precise boundary condition needed is
$$
                      \frac{\beta}{N}\log(Z_2/Z_1)\longrightarrow0. \tag{2}
$$
Here are unconditional ranges for (2) at the original
$|m|\le1/2592$. Write $\alpha_*$ for the coefficient of
[one-loop exclusion §1](wilson_one_loop_exclusion_dec13.md),
using its **four-dimensional** momentum integral, independent
of the spatial Green function in §1. For every fixed $\epsilon>0$,
(2) holds uniformly when
$$
                    |m/g^2+\alpha_*|\ge\epsilon.                  \tag{3}
$$
Indeed for $m\ge0$ use [shifted winding (1)](wilson_shifted_winding_dec13.md)
with $c=1/640$. For $0>m\ge(-\alpha_*+\epsilon)g^2$ choose
$0<c<c'<\alpha_*$ with $c>\alpha_*-\epsilon/2$. The bound
$b=m+cg^2\ge\epsilon g^2/2$ gives
$N^3(1+b)^{-N}\le e^{-c_\epsilon Nh}$. Use
[residual winding (1)](wilson_residual_winding_dec13.md) and
[the lower bound (2)](wilson_defect_cost_dec13.md) at
**be701412769ae0cdfe982778ccf561abfa936d68**. In both cases
the two real signs being compared can be spatial signs.
For $u=-m\ge(\alpha_*+\epsilon)g^2$ through $\beta^{-9/10}$
use [spatial endpoint (1)](wilson_spatial_endpoint_dec19.md)
at **bb0351b87101ed09cb0ba32e5af37dd872f14be3**. Above that
use [plane endpoint (2)](wilson_plane_endpoint_dec19.md)
at **757e48320f429a86f78d464f5b98f412cf040666**, including its
larger-mass interval, since $\beta^{1/10}/(1+\log\beta)^6\to\infty$.
Both $Z_1$ and $Z_2$ then have ratio to $Z_4$ between
$1-e^{-c_\epsilon Nh}$ and one. This proves (2) in all cases.
We retain (1) with its displayed divisor even inside the
remaining window.

## 3. Saturation at large duration

Fix a group of slots at fixed displacements in a lift and let
$v$ be a unit simultaneous singlet. Let $P$ append $v$ transported
along the prescribed fixed spatial paths to the slots. Write
$T'_1,T'_R$ for the physical spatially centered positive transfers
with empty and added slots respectively. With integer $0\le d\le N$
the exact thermal reading is
$$
    W_P(d)=\frac1{Z_1}
         \operatorname{Tr}\big((T'_1)^{N-d}P^\dagger(T'_R)^d P\big).
$$
Use the positive eigenvalues on the transfer supports as in
[singlet insertion §3](wilson_neutral_coulomb_dec20.md).
In the eigenbases write $r=\lambda_i/\lambda_j$ for the ratio
of output to input eigenvalue and $w_j=\lambda_j^N/Z_1$ for
the input weight. Then $W_P(d)$ is the $d$-th moment of $r$
in the probability $w_j|P_{ij}|^2$ on pairs of states, since
$P$ is isometric. In particular $W_P(0)=1$ and
$$
 W_P(N)=Z_1^{-1}\operatorname{Tr}((T'_R)^N PP^\dagger)
                           \le Z_R/Z_1,\qquad
           W_P(d)\le (Z_R/Z_1)^{d/N}.                              \tag{4}
$$
The second bound is concavity at exponent $d/N$. At $d=N$ the
end factors give the projection $PP^\dagger$ even though the
two spatial cuts coincide. The trace generally differs from $Z_R$.

Let $\lambda=\lambda_{\min}(H)$ be the least eigenvalue on
the entire spin tensor. If (2) holds, for every $d\to\infty$,
$d\le N$, [neutral comparison (4)](wilson_neutral_coulomb_dec20.md),
(1) and (4) give
$$
 -\langle v,Hv\rangle\le
       \liminf\frac{\beta}{d}\log W_P(d)
 \le  \limsup\frac{\beta}{d}\log W_P(d)
 \le -\lambda .                                                     \tag{5}
$$
Consequently for every singlet $v$ at energy $\lambda$ the
thermal rectangle and the entire static trace have the **same**
rate, including at $d=N/3$ on $3\mid N$ and at $d=N$,
$$
       \boxed{\displaystyle
      \frac{\beta}{d}\log W_P(d)\longrightarrow-\lambda,\qquad
      \frac{\beta}{N}\log(Z_R/Z_1)\longrightarrow-\lambda .}        \tag{6}
$$
The trace limit uses (4) in the lower direction as well.

In particular take two equal spins $s/2$ at $x,y$.
The physical path reading is the character divided by $s+1$.
In doubled total spin $j$ the energy is
$$
  2 C_s R(x,y)+2G(x,y)C_j,\qquad
                 R(x,y)=2[G_0-G(x,y)] .
$$
Since $G(x,y)>0$ the singlet minimizes it. For adjacent
endpoints $R=1/3$. Thus at the **original** lower endpoint
$m=-1/2592$, $\beta=4\log N$, $d=N/3$,
$$
 \boxed{\displaystyle
   \lim_{\substack{N\to\infty\\3\mid N}}\frac{12\log N}{N}
                         \log W_P(N/3)=-\frac{s(s+2)}6 .}           \tag{7}
$$
This is $-1/2$ for the fundamental and $-4/3$ for the adjoint.
The two independent clover–gluino readings in the Ward numerator
are different operators. Equation (7) supplies no sign for that
numerator.

[Finite checks](check_wilson_holonomy_rectangles_dec20.py) test
plane placement, full-period projection, power interpolation
and the energy and normalization factors.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
