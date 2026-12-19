# Factoring the mixed massless sign through the two reflected boundary rows

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **859831affc8a35d4a4a461713a7fb379eba04ca4**.

Use [the link cuts (1)–(6)](overlap_cut_observation_dec19.md)
at **10cbb0a4d5c80efa2aa88251fac3fe802d8468e7** with all
its conventions and the original adjoint half overlap.
All results in this note are at fixed links. The only gap
in §§1–2 is that of the **Wilson** matrices. We use both
halves separately as well as the actual mixed pair.

## 1. Resolvent identities

Write $R_{AB}(t)=(H_{AB}-\mathrm i t)^{-1}$, and let
$S_{ij}=L^\dagger(R_{AB})_{ij}L$ be its four boundary blocks.
On $E\oplus E$ use
$$
 O_{AB}(t)=\begin{pmatrix}1-S_{21}&-S_{22}\\S_{11}&S_{12}\end{pmatrix},
 \qquad J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$
The thermal spin seam gives the positive projection on **both**
cuts in (1) of the link calculation. Hence the following identities
use the same isometry $L$ throughout:
$$
 \begin{aligned}
 (R_{AB})_{12}
    &=T_A(t) O_{AB}(t) T_B(t)^\dagger,\\
 (R_{AB})_{11}-(R_{AA})_{11}
    &=-T_A(t) O_{AB}(t) J T_A(-t)^\dagger,\\
 T_A(t)O_{AA}(t)&=T_A(t),\qquad
          O_{AA}(t) J T_A(-t)^\dagger=0 .
 \end{aligned}                                                       \tag{1}
$$
In particular $\|O_{AB}(t)\|\le1+\sqrt2$ even if a Dirichlet
matrix has kernel, by the full resolvent bound.

To verify (1) take $t\ne0$. Put $R_A=(H_A-\mathrm i t)^{-1}$,
$X=L^\dagger R_A L$, $Y=L^\dagger R_B^\dagger L$, using the
same formula for $R_B$. Define
$$
 d_A=(1+X^\dagger X)^{-1/2},\quad
 W_A=\binom1X d_A,\quad U_A=R_A L d_A,\qquad
 \Lambda=W_B^\dagger W_A=d_B(1+YX)d_A .
$$
Thus $W_A$ is isometric, $T_A(t)=U_A W_A^\dagger$ by the
first Schur calculation, and $W_A,JW_A(-t)$ have orthogonal
ranges summing to the full boundary space. Use the Schur
formula for the mixed inverse with $C=(1+YX)^{-1}$. This
inverse of $1+YX$ exists by invertibility of both Dirichlet
resolvents and the full matrix. One obtains
$$
 \begin{aligned}
 (R_{AB})_{11}&=R_A-R_A L C Y L^\dagger R_A,\qquad
 (R_{AB})_{12}=R_A L C L^\dagger R_B^\dagger,\\
 S_{11}&=XC,\quad S_{12}=XCY,\quad S_{21}=1-C,\quad S_{22}=-CY,\\
 O_{AB}&=\binom1X C(1\ \ Y)=W_A\Lambda^{-1}W_B^\dagger .
 \end{aligned}
$$
In particular $O_{AA}=W_A W_A^\dagger$.
The mixed off-diagonal is $U_A\Lambda^{-1}U_B^\dagger$,
giving the first identity. For the second one the correction
subtracted from $R_A$ is
$$
       U_A\Lambda^{-1} W_B^\dagger\binom01 L^\dagger R_A .
$$
Insert $1=W_AW_A^\dagger+JW_A(-t)W_A(-t)^\dagger J^\dagger$
after $W_B^\dagger$. The first projection gives the self
correction and the last factor in the second part is
$d_A(-t)L^\dagger R_A=U_A(-t)^\dagger$.
In particular the subtracted term is
$$
 (R_{AA})_{11}=R_A-R_A L(1+X^\dagger X)^{-1}X^\dagger L^\dagger R_A .
$$
It is the upper diagonal of the **full reflected inverse**.
In the scalar test $H_A=H_B=0,L=1,t=1$ one has
$R_A=\mathrm i$ but $(R_{AA})_{11}=(R_{AB})_{11}=\mathrm i/2$,
so both sides of the second equation of (1) vanish.
For $H_A=0,H_B=1,L=1,t=1$ the mixed entry is
$(1+\mathrm i)/(2-\mathrm i)$ with determinant $-2+\mathrm i$.
Thus both the difference from the self entry and
$$
 -\tfrac14(\mathrm i\ \ 1)
      \frac1{2-\mathrm i}
      \begin{pmatrix}1-\mathrm i&-\mathrm i\\
                      1+\mathrm i&1\end{pmatrix}
                J\binom{\mathrm i}1
$$
equal $(2+\mathrm i)/10$.
This proves (1) away from zero, and the identities written
with full resolvents extend to zero by continuity.
Interchanging the halves gives
$(R_{AB})_{22}(t)=-(R_{BA})_{11}(-t)$ and
$(R_{AB})_{21}(t)=(R_{BA})_{12}(-t)$ by the signed block
exchange in (1) of the link calculation.

## 2. Uniform bound and matching at the cuts

Let $M_{AB}$ denote twice the half overlap after multiplication
by full chirality on the left. Put $\mathcal T=\mathrm{diag}(T_A,T_B)$
acting from $\mathcal H\oplus\mathcal H$ as in the link calculation.
The operator $O_{AB}$ acts by multiplication in $t$, and
$\mathcal R f(t)=f(-t)$. Put $\Delta_{AB}=O_{AB}-O_{AA}$.
Integration of (1) gives
$$
 \boxed{\begin{aligned}
 M_{AB}&=\begin{pmatrix}a_A&0\\0&-a_B\end{pmatrix}
           +\mathcal T
              \left[\begin{pmatrix}0&1\\1&0\end{pmatrix}
                              +\mathcal E_{AB}\right]\mathcal T^\dagger,\\
 \mathcal E_{AB}&=
       \begin{pmatrix}
            -\Delta_{AB}J\mathcal R &\Delta_{AB}\\
                      \Delta_{BA}&\Delta_{BA}J\mathcal R
        \end{pmatrix},\qquad \|\mathcal E_{AB}\|\le C .
 \end{aligned}}                                                       \tag{2}
$$
All correction terms are absolutely integrable, and the
diagonal self terms use the symmetric sign integral.
The correction need only be Hermitian after the two
multiplications in (2).

Suppose in the reflected coordinates the two sets of internal
links agree within fundamental chord $\delta$ on the first and
last $d$ layers, including all bonds internal to those layers.
For any admitted pair obeying this condition,
$$
                  \|\mathcal E_{AB}\|\le C(\delta+e^{-c d}).          \tag{3}
$$
Indeed the boundary rows and columns of the full resolvent
restricted to sites at distance at least $r$ from both
boundary slices have norm $\le C e^{-cr}$ uniformly on the real
$t$ axis. Conjugate by the exponential of $\pm c$ times
distance to those slices. The Wilson stencil changes in norm
by at most $C(e^c-1)$ from the shifts. Choose $c$ so this is
less than $1/(2\sqrt2)$ and use the full gap. In the resolvent
identity for $R_{AB}-R_{AA}$ the changed stencil within the
layers has operator norm $\le C\delta$ by the adjoint action.
The rest lies on sites at distance at least $d-1$ from the
cuts up to a fixed one-site offset. Compressing on both sides
by the boundary isometries proves (3) for both orders.
This compares the **relative** boundary kernels, including
when $F_A,F_B$ have very small eigenvalues.

## 3. A common finite-dimensional approximation

For integers $j\ge1$ there are nested orthogonal projections
$P_j$ on $\mathcal H$, independent of all links, such that
$$
       \operatorname{rank}P_j\le C N^3 j,\qquad
       \|T_A(1-P_j)\|\le C e^{-c j}.                                 \tag{4}
$$
Use the isometry to $L^2((-\pi,\pi),d\theta/(2\pi);E\oplus E)$
given by $t=\tan(\theta/2)$ and multiplication by
$\sec(\theta/2)$. After this change, the kernel of $T_A$
is the corresponding compression of
$$
       \big[H_{AA}\cos(\theta/2)-\mathrm i\sin(\theta/2)\big]^{-1}.
$$
It is antiperiodic over $2\pi$. Each real singular value
of the denominator is at least $1/\sqrt2$ in modulus on
the real axis, by the Wilson gap. Since $\|H_{AA}\|\le7$
the kernel is analytic and uniformly bounded on a fixed
complex strip. Take the span of the half-integer frequencies
of absolute value at most $j$ with the full $E\oplus E$
fiber. Translating the scalar integral between arbitrary
unit vectors in the strip bounds the operator norm of each
Fourier coefficient by $C e^{-c|k|}$. Parseval on the adjoint
column proves (4). The auxiliary boundary space has no physical
source or field of its own.

## 4. Comparing small singular counts

For any matrix $X$ let $n_X(\epsilon)$ count its singular
values at most $\epsilon$, with full complex multiplicity.
At every admitted mixed pair, for $0<\epsilon\le1$,
$$
      n_{b_A}(\epsilon)+n_{b_B}(\epsilon)
                   \le n_{D_{AB}}(C\sqrt\epsilon).                   \tag{5}
$$
On the indicated right subspace of $b_A$ each vector $v$
satisfies
$$
 \|T_A^\dagger v\|^2
   =\operatorname{Im}\langle v,b_Av\rangle
       \le\epsilon\|v\|^2,\qquad
 \|a_A v\|\le(\epsilon+\sqrt\epsilon)\|v\| .
$$
Use $\|T_A\|\le1$ and the same bounds for $B$.
Apply (2) on the direct sum and the singular min–max principle.
No separation between paired and forced zeros enters (5).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
