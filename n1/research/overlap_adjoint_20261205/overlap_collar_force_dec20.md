# The six-face collar force in the thermal and terminal laws

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14, C18 and E07 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **b15f5ac0f49251a24e19824042bd3b2dc19fc424**.

Use [local action (1)–(6)](overlap_local_action_dec20.md)
at **dc5a3704e3cc8401ca61d5be59405aa42814af00** and
[simultaneous pieces (1)](overlap_collar_pieces_dec20.md)
at **4324b885ae2d5325a2ad61d53eff607bc987b4a6**. Use $N=32\cdot3^i$,
$V=N^4$, $T=1+\log N$, $0\le\beta\le N$ and $0\le m\le1$.
Let $\mathbb E$ denote either $\mathbb E_m$ under the true
thermal vacuum or $\mathbb E_{\rm top}$ under the complete
massless terminal density, as in local action §3. For a
link quantity $A_e$ use the average
$$
              \langle A_e\rangle=
          \mathbb E\left[\frac1{4V}
             \sum_{\substack{e\\\mathrm{positive\ links}}} A_e\right].
$$
For $\mathbb E_m$ every positive bound in this average also
bounds the expectation on each link up to a factor four,
by translation within its direction.

## 1. Force and the variational estimate

Write $B=1+\beta$, $T_0=1+\log(2+\beta)$.
For $e$ put $J_e=\max_{f\ni e}s_f^{-1}$ over incident
faces and $s_*=1-\cos(4\arcsin(1/480))$. In the original
colour basis $T_i=-\mathrm i\sigma_i/2$ of Pauli matrices
take $X_{e,i}$ on $U_e\mapsto\exp(tT_i)U_e$.
Write $X_e$ for the three derivatives and use their
Euclidean norm. On the open gauge support set
$$
     A_e=\left|X_e\log\prod_{\substack{f\ni e\\\mathrm{incident\ faces}}}
                                      w(U_f)\right|,\qquad
     F_e=|X_e S_{\{e\}}| ,
$$
where $w$ is the original convolution, and $S_{\{e\}}$
includes the Wilson factors as in local action §1. Evaluate
all weighted expressions by zero off the support. With
$f$ any incident face, take $\Delta_f$ for $R=0$. We have
$$
 \boxed{\displaystyle
 A_e\le C J_e^2,\quad |F_e-A_e|\le C\beta,\qquad
       F_e^2\le C (J_e^3+\beta J_e)\Delta_f .}                       \tag{1}
$$
The first two inequalities follow from
[angular derivatives (4)](overlap_collar_rotations_dec20.md)
at **2e36d0760e17253db78b3e45d2556e96522a0d2a**
and the bounded derivative of each deficit. In particular
$F_e\le C(J_e^2+\beta)$. For $F_e>0$ move along its
negative gradient direction of unit length in these
coordinates. For parameter length at most $c/J_e$ with
$c>0$ sufficiently small, all six margins are at least
$1/(2J_e)$, since each product changes at speed at most
one. This is within the $1/58$ chart. Along the motion
the second derivative of $S_{\{e\}}$ is bounded by
$C(J_e^3+\beta)$ by the same angular estimate. Choose
length $\epsilon F_e/(J_e^3+\beta J_e)$, where the fixed
$\epsilon>0$ is small enough for both the length and the
Taylor remainder. The action decreases by at least
$\epsilon F_e^2/[2(J_e^3+\beta J_e)]$. This is a trial
in $M_f$. The case $F_e=0$ needs no motion. This proves (1).

## 2. Averaged inputs including exact vacuum zeros

For the event $\mathcal C_e=\{J_e>2/s_*\}$ and
$0\le l<7/6$,
$$
 \left\langle \mathbf1_{\mathcal C_e}J_e^l\right\rangle
                   \le C_l B^{l-7/6}T_0^{7/3},\qquad
 \left\langle\sum_{\substack{f\ni e\\\mathrm{incident\ faces}}}
                                   E_f\right\rangle \le C/B.        \tag{2}
$$
In the vacuum use [unrestricted collar (1)–(2)](overlap_unrestricted_collar_dec20.md)
and bounded incidence for the first estimate. For the top
density use (5) there with $r$ the full fixed terminal rank
and the probability comparison of local action §3. With
$y=B+u$ and $R_0=N^3T^2+\sqrt{Vr}\,T^{3/2}$ the mean
fraction of links in $\mathcal C_e$ with $J_e>u$ is bounded by
$$
 C\left[y^{-7/6}(1+\log y)^{7/3}
               +\frac{R_0+1}{Vy}\right]
$$
by integrating the exponential exception in $z$.
For $0\le l\le1$ use $u=0$ for $l=0$ and interpolate
the first moment with the probability. To justify the
first moment and the whole range $1\le l<7/6$, use
instead unrestricted collar (6) at any
$1<l'<7/6$ greater than $l$, retaining the cutoff on
$y$ in its preceding count. This gives
$$
 \left\langle\mathbf1_{\mathcal C_e}J_e^{l'}\right\rangle
  \le C_{l'}[B^{l'-7/6}T_0^{7/3}+(1+R_0)^{l'}/V].
$$
Since $B\le1+N$, both the correction here and the one
at $u=0$ are absorbed by the principal terms. Indeed
$4-3l'-(7/6-l')\ge1/2$ and
$(R_0+1)B^{1/6}/V$ is bounded. Interpolate with the
probability at zero to obtain (2). This avoids integrating
a bare $1/y$ bound at infinity.

For the second estimate take every face in the common
tilt of [thermal masks (1)](overlap_thermal_masks_dec20.md)
at **c24b503708da6f1dbda8d17421688c864af40b99**. With
either probability the integral of
$\exp(c\beta\sum_{f\ {\rm faces}}E_f)$ is at most
$C_r e^{CV}$ since $p_m\le1$ and
$T_b\le C_r p_0^{[r]}\le C_r$, $T_b\ge2^{-r/2}p_0$.
Jensen, bounded incidence and $E_f\le2$ give the assertion.
In particular on the complement of $\mathcal C_e$ the
smooth class function $\log w$ has zero derivative at
identity and bounded Hessian on the central cap. Thus
$A_e\le C\sum_{f\ni e\ {\rm incident}}\sqrt{E_f}$ there
and for $0<q\le1$ its $q$-th moment on that set is
at most $C_q B^{-q/2}$.

## 3. A fractional moment without a cutoff, and a first moment with a weight

Fix $1<p<4/3$, $0<q\le1$, $0\le\rho\le1$ with
$$
          l=\frac{(3/2-\rho)q}{1-q/(2p)}<7/6 .
$$
Then
$$
 \boxed{\displaystyle
   \left\langle (J_e^{-\rho} A_e)^q\right\rangle
       \le C_{p,q,\rho}\left[
          B^{-q/2}+
          T_0^{7/2} B^{(3/2-\rho)q-(7/6)(1-q/(2p))}\right].}        \tag{3}
$$
In $\mathcal C_e$ first take $A_e\le C_1 B$ for a
sufficiently large fixed $C_1$. Interpolating with the
first bound of (1) gives $J_e^{-\rho}A_e\le C B^{1-\rho/2}$.
Use (2) at zero. Its resulting exponent $(1-\rho/2)q-7/6$
is at most that in (3), because $\rho\le1$.
For $A_e>C_1 B$, (1) gives $J_e^2\ge\beta$, $F_e\ge A_e/2$,
and
$$
    \mathbf1_{\mathcal C_e}(J_e^{-\rho} A_e)^q
       \le C\mathbf1_{\mathcal C_e}
                          J_e^{(3/2-\rho)q}\Delta_f^{q/2} .
$$
Choose one incident face per link. Each face occurs at
most four times. By Hölder with exponents $2p/q$ and
$1/(1-q/(2p))$ the average is bounded by
$$
 C\left\langle\Delta_f^p\right\rangle^{q/(2p)}
  \left\langle \mathbf1_{\mathcal C_e} J_e^l\right\rangle^{1-q/(2p)}.
$$
Apply (2) and [local action (5)](overlap_local_action_dec20.md).
The log exponent $7q/6+(7/3)(1-q/(2p))$ is at most
$7/2$. Together with the central cap this proves (3).

Letting $p$ approach $4/3$ from below in the strict
admissible range gives the following two conclusions.
Without any margin weight every $0<q<56/93$ gives decay.
For the absolute first power, every $\rho>37/48$ gives
decay, using monotonicity also above one. In particular
$p=53/40$ gives
$$
 \boxed{\begin{aligned}
      \langle A_e^{3/5}\rangle
               &\le C T_0^{7/2} B^{-2/795},\\
      \langle J_e^{-4/5} A_e\rangle
               &\le C T_0^{7/2} B^{-7/265}.
 \end{aligned}}                                                     \tag{4}
$$
The estimate using $A_e\le C J_e^2$ alone needs
$q<7/12$ without a weight, or $\rho>5/6$ for the first
power. In (4) the six incident terms have been summed
before taking the magnitude.

## 4. Contributions at the removable faces

Fix the parameters of the simultaneous pieces. For
$f\in\mathcal F_h$ apply their trial to this single
face. Increase the fixed $R$ to contain the trial mask.
Every incident factor on the changed mask then costs at
most $C(1+\beta)$ at the trial by
[junctions (3)](overlap_collar_junctions_dec19.md).
At the input its sum costs at least $c/s_f-C$, since
the mask touches $f$. Consequently
$$
              \mathbf1_{\{f\in\mathcal F_h\}}s_f^{-1}
                           \le C(B+\Delta_f).                       \tag{5}
$$
Choose a face realizing $J_e$, using fixed tie breaking,
and let $\mathcal R_e$ be the event that this face is
in $\mathcal F_h$. The constants below can depend on the
selection parameters. Use $\theta=1$ on $\mathcal R_e$.
One can take $\theta=2/3$ on the subevent where the face
is in an eligible piece of type 2 of exactly 377 faces,
or type 3, in the first round. On that subevent (5)
improves to $s_f^{-1}\le C(B^{2/3}+\Delta_f)$.
Indeed the quadratic shortening of
[closed sheet §1](overlap_collar_closed_dec19.md)
gives a margin $c\epsilon^2$ on that type 2 piece.
The free-pivot construction gives at least as much on
the type 3 piece. Use $\epsilon=c_0 B^{-1/3}$ with
$c_0$ small compared with $d_0$. Exterior faces touched
by designated links then keep at least $d_0/2$ margin.
The change of the Wilson part costs $C\beta\epsilon$
by Lipschitz continuity, the **outgoing** convolution
part costs $C\epsilon^{-2}$ and the incoming convolution
part alone is at least $c/s_f-C$. This proves the
improvement. Denote the chosen event by $\mathcal R_e(\theta)$.

For $0<q\le1$, $0\le\rho\le1$ and $a=(2-\rho)q<4/3$,
choose $\max(1,a)<p<4/3$. Then
$$
 \boxed{\displaystyle
 \left\langle\mathbf1_{\mathcal R_e(\theta)}
                        (J_e^{-\rho}A_e)^q\right\rangle
 \le C\left[B^{-q/2}+B^{\theta a-7/6}T_0^{7/3}
                           +B^{\theta(a-p)}T_0^{7p/3}\right].}      \tag{6}
$$
The central cap was treated in §2. On $J_e\le C_2 B^\theta$
inside $\mathcal C_e$ apply $A_e\le C J_e^2$ and (2) at zero.
For $C_2$ large enough and $J_e>C_2 B^\theta$ on the
selected event, $J_e\le C\Delta_f$ for the realizing face.
Thus $J_e^a\le C B^{\theta(a-p)}\Delta_f^p$.
Apply local action (5), counting each face at most four
times. In particular on the indicated first-round pieces
the unweighted moment decays for every $0<q<2/3$ and the
first power decays for $\rho>2/3$.

## 5. Physical coefficients of the force

Use [the actual force (2)–(4)](ward20_current_and_defect.md)
at **e15e7ad13ed0742d07ce68b7cd1c07cabbcfda36**.
In its convolution term the two link derivatives have
factor $g^2/2=2/\beta$ and the second has an orthogonal
adjoint transport. For $\beta\ge1$, the average of the
$3/5$ power of the magnitude of this term over all sites
and directions is at most
$$
                   C T_0^{7/2} B^{-3/5-2/795}.
$$
Indeed $(a+b)^{3/5}\le a^{3/5}+b^{3/5}$ for $a,b\ge0$
and each link occurs twice. If testing each derivative
with a row of norm at most $J_e^{-4/5}$, the averaged
absolute pairing is at most $C T_0^{7/2}B^{-1-7/265}$.
Here apply (4) and the triangle inequality. At zero mass
the latter estimate also applies with a bounded terminal
coefficient multiplying each row in the integral, **dividing
by the integral of $T_b$**. Indeed the absolute coefficient
on bounded rows and spectators is at most $C_r T_b$ by the
[terminal criterion](terminal_normalization_equivalence.md).
The force on weight-zero fields is always evaluated by
the smooth weighted derivative.

The unweighted fractional moment is below one. It does
not control the first absolute moment, growing physical
support sums, or arbitrary current insertions. The
margin factor on the test row is an explicit restriction.
No comparison of the full top integral from above by
$Z_0$ is used or obtained.

[Exact checks](check_overlap_collar_force_dec20.py)
cover the exponents, angular descent, and two transported
derivatives in the original generator convention.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
