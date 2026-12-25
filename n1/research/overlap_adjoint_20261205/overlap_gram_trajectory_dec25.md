# A real comparison mass and exponential agreement at the observing scale

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B09, C18 and D07.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [step (1)–(4)](overlap_gram_step_dec25.md)
through **319bd014f576ce5bfe9dd5a43df6ef0558757ae5**.
Keep the original comparison increments, target
and domains of [trajectory (1)–(6)](overlap_occupied_trajectory_dec24.md).
In particular $x_j=x+j\ell$, $c_j$ is the center of
the inverse coupling disk, $r_j=x_j/(1+\log x_j)^{30}$,
and $\delta=x_*-x$ with $|\delta|<r_0/8$.
The integer $N$ and the physical period are arbitrary.
Unlike the subdivision in [November (125.5)](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
the onsite preparation has every one-site translation.

## 1. Directions of the equations

Take simultaneous trial variables
$\beta_j$ for $0\le j\le N$, the regular residual
$E_j$ and exceptional array $K_j$ for $0\le j<N$,
and the coefficient $v_j$ for $1\le j\le N$.
Fix $v_0=0$. At the bare level take the startup
of heat (5) at $\beta_N-2\kappa$ with raw multiplier
$e^{v_N B/h^2}$. At the other levels use
$E_j+v_jU,K_j$. An update uses the trial inputs,
without recursively changing them inside that
update. At each $s<N$ form
$E'_s,K'_s,v'_s,z_s,\Delta_s$ of step (3).
Use the following new trial values
$$
 \begin{aligned}
   E_s^{\rm new}&=E'_s-v'_sU,&
   K_s^{\rm new}&=K'_s,\\
   v_{s+1}^{\rm new}
     &=\{v_s-(v'_s-Lv_{s+1})\}/L,&
   \beta_j^{\rm new}
     &=c_j+\delta+
           \sum_{\substack{0\le s<j\\\mathrm{levels}}}\Delta_s .
                                                                    \tag{1}
 \end{aligned}
$$
In the mass equation the two large terms are
subtracted **before** estimating. At a fixed point
$v'_s=v_s$, including the terminal condition.
Hence $E_s+v_sU=E'_s$ at every output.
The adjacent differences in the last equation
are the actual coupling updates. Neither a
projection of the output onto charge zero nor
an extra exponential mass operation at a coarse
level is involved.

For differences take the maximum over all levels
and all present variables of
$$
 \frac{|\delta\beta_j|}{r_j},\quad
 \frac{\|\delta E_j\|}{W_j},\quad
 \frac{\|\delta K_j\|}{W_j},\quad
                  \frac{L^{3/2}|\delta v_j|}{W_j}.                  \tag{2}
$$
For sizes use center $c_j$ in the first quotient
and zero in the others. Impose all linear short
zeros on the residuals and the complexified
tensor, domain and translation conditions of step §1.
Use a common list at each level. At the first step
it can include the heat labels with coefficient
zero for the original calculation. At each
subsequent step retain the union of the labels with
all step decorations. Marks of a separated scalar
stencil are read in their own singleton convention
of pair §3. When its coefficient is zero these
additional labeled occurrences vanish. The
non-stencil operations on charge zero are exactly
those of the original integration. In particular
the lift alignment of the **opposite-type**
two-leg sum is unchanged.

## 2. Bounds for (1)

On the ball of size two the first two new arrays,
in (2), are bounded by
$C(L^{-1}+4L^{-1/2})$ plus the exceptional
ratio tending to zero at fixed $L,h$.
For the mass direction use $W_s/W_{s+1}\le2$
by the adjacent $w$ ratio after delay and (1) of
step. Its new size is at most
$$
      \frac4L+C\left(\frac{2}{\sqrt L}+\frac2L\right).
$$
Make all these bounds below $1/64$ by the
choice of $L$ and delay. These estimates are
individual bounds with dependence only on
level $s+1$ and, for the mass equation, $v_s$.

For the changes in the coupling equations set
$d_s=C_{L,h}W_s/\tau(x_s)^2$, with the constant
large enough to bound $|\Delta_s|$ on the same
ball. We need a bound on its **partial sums**.
From step (1),
$$
 d_s\le C_{L,h}
     \{S_{x_s}^{-1}+2^{-(N-s)} S_{x_N}^{K}\}.
$$
In the second term we used $x_s\le x_N$ and
$S_{x_s}\ge1$. Choose $x$ so large that
$S_{x_{j+1}}^K/S_{x_j}^K\le\sqrt2$ throughout.
For $j\le N$ the sum of these second terms
over $s<j$ is at most
$C_{L,h}2^{-(N-j)}S_{x_N}^K\le C_{L,h}S_{x_j}^K$.
Dividing by $r_j$ makes this uniformly as small
as desired. For the first sum use trajectory
(5) with the new fixed constant, or differentiate
$r(y)=y/(1+\log y)^{30}$ to obtain
$C_{L,h}/S_{x_s}\le(r_{s+1}-r_s)/256$ after
delay. In particular
$$
        \sup_{j\le N}\frac1{r_j}
           \sum_{\substack{0\le s<j\\\mathrm{levels}}} d_s
                           \le 1/64 .                               \tag{3}
$$
The possible large gauge shift near the cutoff
is thus paid on the disks at which it is used.
The displacement term alone costs at most $1/8$.
Equation (1) maps the unit ball into itself.

Every analytic estimate is on lines varying all
the indicated coefficients with their tests and
support labels fixed. Between two arguments of
size at most one a disk of radius one in a unit
direction stays in the size-two domain, using
a smaller open disk and passing to the radius
one bound if necessary. Cauchy's estimate on
such lines shows that each normalized array and
mass output varies by at most $1/64$ times the
**local** maximum input difference. Each
$\Delta_s$ varies by at most $d_s$ times the
maximum at $s+1$. The center and target cancel
in differences. By (3) the whole map is a
contraction. Iteration on the common lists
converges in their weighted absolute sums and
the regular derivatives through six. Equivalently
take the uniform limits of the derivatives on
each allowed chart, using the fundamental theorem
of calculus along chart segments to recover
the derivatives of the limits. The absolute
estimates give continuity of the integrated
updates on these limits. All linear conditions
and the zero extensions on their own predicates
are preserved. This proves existence and uniqueness
in these disks. Uniform convergence also gives
holomorphy in the allowed target displacement.
The real subspace is preserved, hence the fitted
$v_N/h^2$ is real. The fitted bare gauge parameter
is positive for real data.

It follows that [plane (2)](overlap_gram_plane_dec25.md)
applies to this choice of comparison parameters.
The bare **physical** mass remains zero. With the
original startup, the trajectory of the physical
integral with every $v_j=0$ is itself a fixed point,
by its charge selection and the unchanged operations
on charge zero. This identifies which physical
fit is being compared.

## 3. Comparison on the common steps

For the two fixed points let $e_j$ be their largest
difference at level $j$ in (2), taking only the
variables present. Thus $e_j\le2$. Put
$$
                D=\max_{0\le j\le N}2^{N-j}e_j .
$$
For $s<N-1$ both regular and exceptional updates
are identical maps, with normalized output
difference at most $e_{s+1}/64$. For the same
$s$ the mass update at $s+1$ costs at most
$\max(e_s,e_{s+1})/64$. The coupling output
at $j<N$ costs at most
$r_j^{-1}\sum_{s<j\ {\rm levels}}d_s e_{s+1}$.
Multiplying by the weight in $D$ costs at most
two for a neighbor, and
$2^{s+1-j}\le1$ in this sum. Only outputs
at $N$ and $N-1$ can see the changed startup
directly, and their weighted difference is
at most four. Consequently
$$
     D\le\max(4,D/32),\qquad
            \boxed{\displaystyle e_j\le4\,2^{-(N-j)}}.              \tag{4}
$$
The wave is also given on the common steps by
the same holomorphic map. Step (3) and the same
Cauchy argument give
$$
       h^2|\widetilde z_s-z_s|
                 \le C W_s\,2^{-(N-s)},\qquad 0\le s<N ,            \tag{5}
$$
using the separate bounds at $s=N-1$.
Consecutive scalar constants above a retained
level need not be close. They must be divided
out **before** comparing any coefficients.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
