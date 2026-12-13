# A two-ended estimate for transported physical rows at decreasing mass

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, derivation
and diagnostics. 12 December 2026, Los Angeles.
Input main **8df77dd2545b8dd2a37a0cc63685adc439a09f75**.

## 1. The complete compressed inverse

Use the original thermal half overlap and
[composed map](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**,
$N=32b$, $b=3^i$, $V=N^4$, $r=12\cdot32^4$,
$D_m=m+(1-m)D$. The spin seam is antiperiodic in time,
space and the gauge field are periodic. For the sum $E$
of the original fundamental half-trace deficits, on every
admitted field and at $0<m\le1$,

$$
 \boxed{\displaystyle
 \|m Q_b D_m^{-1}Q_b^T-1\|
      \le C_r\min\{1,(b^{-1}+(E/V)^{1/5})/m\}.}                     \tag{1}
$$

The deterministic result is sharp in its threshold power
of $E/V$ as shown in §5. For $\beta/\log N$ in a compact
positive interval take any probability in
[the conditional energy estimate §2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/970937313f7d0401520e0fe964faa7b081dba314/n1/research/overlap_adjoint_20261205/overlap_conditional_increments_dec13.md)
**a1c7d9dfc1d88bc553c9f32d2aa44aa825510781**,
including its exact terminal fibers. At all sufficiently
large $N$ one has

$$
 \boxed{\displaystyle
 \mathbb E\|m Q_bD_m^{-1}Q_b^T-1\|
   \le C_r\min\{1,(b^{-1}+\beta^{-1/5})/m\}.}                        \tag{2}
$$

For a microscopically translation-invariant law with
$\mathbb E E\le C V/\beta$, the right side improves to
$C_r\min\{1,(b^{-1}+\beta^{-1/4})/m\}$. In particular this
holds under the actual positive-mass law at the **same**
$m$, uniformly through the indicated interval.
The comparison scalar is fixed by the original mass term.
For a law at a different mass the inverse in (1) is a probe.

## 2. Summing the first power of the transported differences

Use the [November covariant shifts](plaquette_low_mode_count.md)
**eabdc56e95619b72c8ac73711bea90fe9a2a365f**
$T_i$ with the spin seam. On vectors write $\|\cdot\|_p$
for the sequence norm of site Euclidean lengths and
$\nabla_i=T_i-1$. Fix a unit terminal column $u$ and
let $v=Q_b^T u$. Thus $\|v\|_2=1$,
$\|v\|_\infty\le b^{-2}$. Use

$$
   \epsilon=b^{-1}+(E/V)^{1/4}+
    b^{-2}\sup_{\|u\|_2=1}
         \sum_{i\ {\rm axes}}\|\nabla_i Q_b^T u\|_1 .
$$

We claim

$$
 \begin{aligned}
 \epsilon&\le C_r(b^{-1}+(E/V)^{1/5}),\\
 \mathbb E\epsilon&\le C_r(b^{-1}+(\mathbb E E/V)^{1/4})
                      &&\text{under translation invariance}.
 \end{aligned}                                                       \tag{3}
$$

On edges between terminal cells use $2b^{-2}$ for
the site difference. Otherwise take the smallest common
ternary parent of the two sites, of side $\ell$. After
their shared path cancels, the difference is bounded by
$2 b^{-2}$ times the fundamental chord of the remaining
loop. At this scale there are $8V/\ell$ edges, $8\ell^3$
per parent. By [the four-dimensional filling (2)](carry_loop_filling.md)
**5135c564f4680b6cb7ca59ad900b9872663da345**,
the squared chord at each is at most $C\ell$ times the
sum of face deficits in the enlarged parent. The overlap
multiplicity of these enlargements is bounded. Thus the
sum of squared chords at the scale is at most $C\ell^4 E$.
Cauchy–Schwarz and unitarity bound the contribution to
$\epsilon$ by

$$
             C_r\min\{\ell^{-1},\ell^{3/2}\sqrt{E/V}\}.
$$

Under microscopic translation invariance each face has
mean deficit at most $\mathbb E E/V$. A direct sorting of
the two monotone paths uses at most $C\ell^2$ swaps.
The triangle inequality and Jensen give the alternative
bound $C_r\min\{\ell^{-1},\ell\sqrt{\mathbb E E/V}\}$
on the mean contribution, with the same supremum over
columns. The flat spin seam does not change a loop chord.
Summing the two respective geometric bounds at their
crossovers proves (3), also at zero energy by the direct
edge count. Here $E/V$ is bounded by the number of faces
per site times two.

## 3. Averages at the inverse mass scale

If $\epsilon\ge m$ the estimate $2$ suffices by
$D_m^\dagger D_m=m^2+(1-m^2)D^\dagger D$. Otherwise
take $L=\lceil1/m\rceil\le 2/\epsilon$ and the ordered
product of the four contractions

$$
   A_i=\frac1L\sum_{\substack{0\le j<L\\{\rm forward\ shifts}}}
                   T_i^j,\qquad w=A_1 A_2 A_3 A_4 v .
$$

These are auxiliary vectors in a norm inequality.
Every occurrence of $v$ is restored. By unitarity
at each translated site the $A_i$ contract every site
sequence norm. Telescoping the product in the given
order and then telescoping powers of one shift gives

$$
 \|w\|_\infty\le b^{-2},\qquad
 \|v-w\|_1\le C L b^2\epsilon,\qquad
 \|v-w\|_2^2\le C L\epsilon.                                        \tag{4}
$$

In $\nabla_i w$ move $\nabla_i$ to the far right.
For the term with all four averages on its left, the
first norm is at most $b^2\epsilon$. For its supremum
bound one needs the telescoping identity
$A_i\nabla_i=(T_i^L-1)/L$. It can be used without moving
the averages past one another as follows. Move
$\nabla_i$ only to just before $A_i$. The term there
has supremum at most $2b^{-2}/L$. Move it the rest of
the way for the first-norm bound, keeping the additional
commutators as well.

Indeed each interchange through a power $T_j^k$ produces
$k$ ordered terms with a single commutator
$[T_i,T_j]$. The vectors to its right have supremum at
most $b^{-2}$. The commutator is the difference of two
paths around the same face. The adjoint chord inequality
gives a second norm at most $C b^{-2}\sqrt E$ per term.
All factors on the left are contractions. There are
at most $4L$ terms after averaging their multiplicities.
Thus each of the two commutator remainders has second
norm at most $C_r L\sqrt{E/V}\le C_r L\epsilon^2$
and first norm at most $C_r b^2 L\epsilon^2$ by
Cauchy–Schwarz on $V$ sites.

The term stopped at $A_i$ therefore has first norm
at most $C_r b^2\epsilon$ and supremum at most
$2b^{-2}/L$. Its squared second norm is at most
$C_r\epsilon/L$. The earlier commutators have squared
second norm at most $C_r L^2\epsilon^4\le C'_r\epsilon/L$.
Together these estimates give

$$
      \|\nabla_i w\|_1\le C_r b^2\epsilon,\qquad
      \|\nabla_i w\|_2^2\le C_r\epsilon/L .                           \tag{5}
$$

## 4. Passing through the Wilson polar factor and the inverse

Use $H_0=V_{\rm pol}S$, $2D=1+V_{\rm pol}$ as in
[the polar comparison (2)](two_sided_low_mode_count.md)
**d99972aa42c991a3c4990bc64b7ed5df99848bba**.
Both $H_0+1$ and its adjoint are sums of fixed spin
projections times forward or backward differences.
Thus (5) bounds their first and squared second norms
on $w$ by $C_r b^2\epsilon$ and $C_r\epsilon/L$.
By the same comparison and normality of $D$,

$$
 \|(1-S)w\|_2^2+\|Dw\|_2^2+\|D^\dagger w\|_2^2
                                  \le C_r\epsilon/L .
$$

Moreover $\left|\langle w,(H_0+1)w\rangle\right|
\le C_r\epsilon$ by the first norm and the supremum.
Using
$1-S^2=(H_0+1)+(H_0+1)^\dagger-(H_0+1)^\dagger(H_0+1)$
and $2(1-S)=1-S^2+(1-S)^2$ gives the same scalar
bound for $1-S$. Hence

$$
  2D=1+H_0+(2D-1)(1-S),\qquad
                  |\langle w,Dw\rangle|\le C_r\epsilon.             \tag{6}
$$

For $R=m D_m^{-1}-1$, use
$R=-(1-m)D_m^{-1}D$, $\|D_m^{-1}\|\le m^{-1}$
and normality. Thus
$\|Rw\|_2+\|R^\dagger w\|_2\le C_r m^{-1}\sqrt{\epsilon/L}$.
In $\langle v,Rv\rangle$ substitute $w+(v-w)$ on
both sides. By (4), both cross terms and the twice
differenced term cost at most $C_r\epsilon/m$ together.
For the remaining term the exact ordered identity gives

$$
 \begin{aligned}
 \langle w,Rw\rangle
   &=-\frac{1-m}{m}\langle w,Dw\rangle
       +\frac{(1-m)^2}{m}\langle D^\dagger w,D_m^{-1}Dw\rangle ,\\
 |\langle w,Rw\rangle|
   &\le C_r\left(\epsilon/m+\epsilon/(L m^2)\right).
 \end{aligned}
$$

By complex polarization the operator norm is bounded
by twice the unit numerical radius. Thus (1) follows
from (3). The two mean bounds follow by integration
and Jensen using the corresponding line of (3).

There is also a massless spectral consequence.
At $0<m\le1/2$,

$$
 -\operatorname{Re}R
   =\frac{(1-m)D^\dagger D}{m^2+(1-m^2)D^\dagger D}
   \ \ge\ \tfrac14\mathbf1_{[m,1]}(|D|).                             \tag{7}
$$

This follows on the circle $\operatorname{Re}D=D^\dagger D$.
Thus the same upper bound times four controls the norm
of the transported spectral weight above $m$, including
when the original $D$ has an exact kernel.

For the physical law at $m>0$, the ordered covariance at
fixed field is $-c_b C^{-1}-b^{-1}Q_bD_m^{-1}Q_b^T C^{-1}$,
$c_b=(1-b^{-1})/2$, with the original terminal charge
matrix. In any fixed $2j$ unit rows, replacing it by
$-(c_b+1/(bm))C^{-1}$ costs in mean absolute Pfaffian
difference at most

$$
 \frac{C_{r,j}}{bm}\left(c_b+\frac1{bm}\right)^{j-1}
                   \min\{1,(b^{-1}+\beta^{-1/4})/m\}.
$$

Use the pairing sum, telescope its products and bound
every other factor by $c_b+1/(bm)$. The rows may be
field-dependent. This also works against arbitrary
bounded fine spectators of modulus at most one. On a
prescribed terminal fiber replace $1/4$ by $1/5$.

## 5. Sharpness under a total energy bound alone

Use the admitted fields in the sharpness example of
[the carry calculation](carry_loop_filling.md). Namely
let $\ell=3h$ grow through powers of three and set
$b=\ell^2$. In each side-$\ell$ cube put the only
nontrivial links on the first $h$ bonds of the first
axis out of the root, all equal to
$\exp(i\pi\sigma_3/(4h))$. Then

$$
    E/V=6h[1-\cos(\pi/(4h))]/\ell^4\le C\ell^{-5}.
$$

Take the terminal column equal to a constant unit spinor
times color perpendicular to the third axis, with
norm $32^{-2}$ per terminal site. Its actual lift $v$
has norm $V^{-1/2}$ at every fine site. On each cube
take sites with coordinates $0\le x_1<h$ and
$h\le x_2<2h$, arbitrary $x_3,x_4$. The paths to
$x$ and $x+h\hat 1$ agree down to this cube. In its
first child step the second path traverses the active
line. The first path leaves that axis along direction
two before any finer first-axis step. All finer
transports there are trivial. Common prefixes rotate
around the third axis only. The two adjoint colors
therefore differ by an angle $\pi/2$. For the **free**
spatial shift $T_{1,\rm f}$ this gives

$$
              \|(T_{1,\rm f}^h-1)v\|_2^2\ge2/9 .                    \tag{8}
$$

Take $m=1/\ell$ and let $D_{\rm f}$ be the free operator.
The free version of (7) dominates a constant times
$(T_{1,\rm f}^h-1)^\dagger(T_{1,\rm f}^h-1)$ by the
thermal symbol. Indeed $|e^{ihp_1}-1|^2\le\min(4,h^2|p|^2)$
and $|D_{\rm f}(p)|\ge c|p|$ by
[the free grid §2](../joint65_20261211/thermal_mass_response_dec12.md)
**8ce6b397e8c87036f9fdb1c252c96a0a04980f4c**.
Thus (8) gives a positive lower
bound independent of $\ell$ for the real deficit in
the free inverse tested on this same $v$.

To pass back to the actual inverse set
$w=m[m+(1-m)D_{\rm f}]^{-1}v$. The free grid bound
gives $\|w\|_2\le1$ and
$\|(T_{2,\rm f}-1)w\|_2\le C m$ since
$|e^{ip_2}-1|\le C |D_{\rm f}(p)|$.
For the free Hermitian Wilson resolvent at height $t$,
apply it to $w$ and call the result $w_t$. It commutes
with the spatial shifts. Both bounds therefore hold
for $w_t$ with an additional factor $C/(1+|t|)$.

The initial and final sites of every changed bond
lie on planes $x_2=0$ modulo $\ell$. The first
$J=\lfloor\sqrt\ell\rfloor$ translates of these planes
along axis two are disjoint. Averaging the squared
restriction norms on these translates and telescoping
the shift gives

$$
 \|\mathbf1_{\{x_2=0\bmod\ell\}} w_t\|_2
       \le C (J^{-1/2}+Jm)/(1+|t|).
$$

Indeed some translate has norm at most
$J^{-1/2}\|w_t\|_2$, and the norm difference is at
most $J\|(T_{2,\rm f}-1)w_t\|_2$. The Hermitian
Wilson stencil difference therefore costs on $w_t$
at most $C\ell^{-1}(J^{-1/2}+Jm)/(1+|t|)$.
Use the sign resolvent identity with the actual left
resolvent bounded by $C/(1+|t|)$ on the collar, as in
[the relative sign estimate (3)–(4)](thin_terminal_lines.md)
**4d86bcbcf620442b7eed937caa3d8faf03285e17**.
Integration gives
$\|(D-D_{\rm f})w\|_2\le C\ell^{-1}(J^{-1/2}+Jm)$.
The inverse identity now yields

$$
 \|mD_m^{-1}v-w\|_2
        \le C(J^{-1/2}+Jm)\longrightarrow0 .
$$

So the left side of (1) stays bounded below by a positive
constant on these fields. Replacing $1/5$ by any larger
power of $E/V$ would make its right side tend to zero.
This uses no claim about the probability of these fields.
The physical massless source and the joint limit at
bounded $bm$ remain open.

[Exact tests](check_overlap_two_ended_decay_dec13.py)
cover the ordered differences, the polar identities,
the circle inequality and the sharpness geometry.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
