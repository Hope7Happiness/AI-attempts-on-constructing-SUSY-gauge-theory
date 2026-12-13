# A site potential with a linear gap for both Wilson mass signs

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, derivation and finite diagnostics.
12 December 2026, Los Angeles. Input main
**46949282b1886f485cb50bfdb0db12561ae2159f**.

## 1. The auxiliary skew matrix

Keep [the signed Wilson conventions, §1](wilson_local_spectral_filter_dec13.md)
**25e55c61e8d90a18dfc293a1231bfcf28c83585e**.
Use all large integer periods $N$, $V=N^4$, $\beta=4/g^2$
with $\beta/\log N$ in a fixed compact positive interval,
periodic $SU(2)$ gauge links, and any of the sixteen
Majorana spin seams $\eta$. The thermal one has periodic
space and antiperiodic time. Fix $a>0$ and $0<\alpha<1/2$.
Take

$$
             u=a\beta^{-\alpha},\qquad u\le |m|\le1/2592 .
$$

Write $H_m=\mathrm{chir}\,D_W(m)$ for the original
Hermitian matrix and $J=C\,\mathrm{chir}$, unitary skew
with $H_m^T J=JH_m$ by the
[charge calculation, §3](wilson_restricted_sign_dec12.md)
**14f86db51fda6831c02d9430ae7229d6d4124eb2**.
We construct a real nonnegative site diagonal $q\le1$,
scalar on the twelve coordinates, such that for every
field and $t\ge0$ the skew matrix

$$
 B^\eta(t)=J[H_m+\mathrm i(q+t1)]
$$

satisfies

$$
 \boxed{\displaystyle
 \frac{u}{512}\le
 \sigma_{\min}\!\left(\frac{B^\eta(t)}{1+t}\right)
 \le\left\|\frac{B^\eta(t)}{1+t}\right\|\le16 .}                     \tag{1}
$$

Here $\sigma_{\min}$ is the least singular value. The
potential depends on links within a fixed radius. Its
removal must be done in the original signed integral.

## 2. Plaquettes and a quadratic form estimate

For a fundamental face $f$ let
$E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$, so the chord
is $|1-U_f|=\sqrt{2E_f}$. Let $\mathcal F_x$ be all faces
with vertices in the cube of maximum radius four about
site $x$. Write $\nu=1/2-\alpha$, $K=\lceil120/\nu\rceil$ and take

$$
        d_0=\left\lceil u^{-2}
                    \max(10^7,4\cdot240^2\log(2K))\right\rceil ,
$$

$$
 q_f=[1-(1-E_f/2)^{d_0}]^K,\qquad
 q_x=1-\prod_{f\in\mathcal F_x}(1-q_f).
$$

Both lie in $[0,1]$. If one face in this cube has chord
greater than $u/240$, then
$d_0 E_f/2\ge\log(2K)$. Thus $(1-E_f/2)^{d_0}\le1/(2K)$
and $q_x\ge q_f\ge1/2$. If instead all faces in
the cube have $E_f\le\beta^{-1/2-\alpha}$ then

$$
            q_x\le |\mathcal F_x|(C\beta^{-\nu})^K
                                      \le\beta^{-100}                 \tag{2}
$$

eventually. The real quaternion coordinate degree of $q_x$
is at most $4|\mathcal F_x|K d_0$. All constants may
depend on $\alpha,a$.

For any column $z$ the local version of the November
[WilsonFrame, self_inc](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L109)
and [lap_pair_err, cross_bound, gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L128-L216),
blob **db71bd3e8cf38dc64154e75552717e434acbc64d**, is

$$
 \boxed{\displaystyle
       \|H_{-1}z\|^2\ge(1-u/4)\|z\|^2-120\langle z,qz\rangle .}       \tag{3}
$$

Indeed for distinct axes $i,j$ let $S_i,S_j$ independently
denote their forward unitary shifts $T_i,T_j$ or their
adjoints. Spin commutes with transport. For $U$ equal to
the identity or one such shift, and $G$ any fixed spin
unitary, consider $\langle Uz,G[S_i,S_j]z\rangle$. Brackets
denote commutators. At each output site $x$ the two paths
to their common input $y$ differ by one represented face.
The seam cancels. Its adjoint chord is at most twice
the fundamental one. On faces of chord at most $u/240$
Cauchy–Schwarz therefore costs at most $(u/120)\|z\|^2$
in total. Elsewhere use the bound two for the difference
of unitaries. With $x'$ the input of $U$ at $x$, both
$\mathcal F_{x'}$ and $\mathcal F_y$ contain the face.
Consequently

$$
 2\|z_{x'}\|\|z_y\|\le
        2 q_{x'}\|z_{x'}\|^2+2q_y\|z_y\|^2 .
$$

The maps $x\mapsto x'$ and $x\mapsto y$ are permutations.
The total cost for this commutator form is therefore
$(u/120)\|z\|^2+4\langle z,qz\rangle$.

Use $L_i=1-(T_i+T_i^\dagger)/2$,
$D_i=(T_i-T_i^\dagger)/2$, $X_i=L_i+\gamma_i D_i$,
with the original Euclidean Clifford matrices. We have
$X_i^\dagger X_i=2L_i$ and, writing $A=1-T_i$,

$$
 \begin{aligned}
 H_{-1}^2
 &=1+\sum_{i<j\ \mathrm{axis\ pairs}}
                  (X_i^\dagger X_j+X_j^\dagger X_i),\\
 X_i^\dagger X_j+X_j^\dagger X_i
 &= A^\dagger L_j A+
    \tfrac12\big(A^\dagger[A,L_j]+[A,L_j]^\dagger A\big)\\
 &\quad+\gamma_j[L_i,D_j]+\gamma_i[L_j,D_i]
                         -\gamma_i\gamma_j[D_i,D_j].
 \end{aligned}
$$

The first term in each pair is positive. The half sum
uses at most twice the preceding commutator cost upon
expanding $Az$. Each of the last three uses it once
since the absolute coefficients of the two shifted
parts sum to one. Six pairs give (3).

For a unit column $z$ put $v=\|B^\eta(t)z\|$. The imaginary
part of $\langle z,J^{-1}B^\eta(t)z\rangle$ gives
$\langle z,qz\rangle+t\le v$. For $m>0$ use the real
part after multiplication by $\mathrm{chir}$. It is at
least $m$ since $\mathrm{chir}$ commutes with $q$ and
$\operatorname{Re}D_W(m)\ge m1$ in Hermitian order.
For $m<0$ and $v\le1$,

$$
 \begin{aligned}
 H_{-1}z
 &=J^{-1}B^\eta(t)z-[(1+m)\mathrm{chir}+\mathrm i(q+t1)]z,\\
 \|[(1+m)\mathrm{chir}+\mathrm i(q+t1)]z\|^2
 &=(1+m)^2+\|(q+t1)z\|^2\le (1+m)^2+2v,\\
 \|H_{-1}z\|^2&\le(1+m)^2+2v+2\sqrt3\,v+v^2\\
             &\le1-u+7v .
 \end{aligned}
$$

The cross term vanishes by commutation with chirality.
Thus $3u/4\le127v$ by (3). For $t\le1$ division by
$1+t$ costs at most two, including the case $v>1$.
For $t\ge1$ use $v\ge t$. Finally $\|X_i\|\le2$ and
$\|q\|\le1$ give the upper bound. This proves (1).

## 3. Polynomial inverse steps

On the doubled matrix space use the Hermitian dilation

$$
 W=J^{-1} B^\eta(t),\qquad
 H=\frac{1}{1+t}\begin{pmatrix}0&W\\W^\dagger&0\end{pmatrix},
 \qquad b=u/512,\quad M=16 .
$$

The spectrum of $H$ satisfies $b\le|x|\le M$ by (1).
Thus the following matrix is a Hermitian contraction,

$$
        Y=\frac{(M^2+b^2)1-2H^2}{M^2-b^2}.
$$

For $T_n(\cos\theta)=\cos(n\theta)$, the first-kind
Chebyshev polynomial, now with a degree subscript, put

$$
 \begin{aligned}
 n&=\lceil64 M b^{-1}\log\beta\rceil,\qquad R=2n+8,\qquad
 y(x)=\frac{M^2+b^2-2x^2}{M^2-b^2},\\
 F(x)&=\frac{T_n(y(x))}{T_n(y(0))},\qquad
 p(x)=\frac{1-F(x)}{x}.
 \end{aligned}
$$

The last expression extends to an odd polynomial of degree
$2n-1$. Since $\operatorname{arcosh}y(0)=2\operatorname{artanh}(b/M)$,
$T_n(y(0))\ge\beta^{128}/2$. On the full interval $[-M,M]$
one has

$$
                     |p(x)|\le 2/b+n/M .                            \tag{4}
$$

Indeed for $|x|\ge b$ the numerator of $F$ is at most
one in modulus. For $|x|<b$ the maximum derivative of
$T_n$ on $[1,y(0)]$ is at $y(0)$, since
$n\sinh(nv)/\sinh(v)$ increases for $v\ge0$ by pairing
the opposite powers in the geometric sum in $e^v$.
Using $\sqrt{y(0)^2-1}=2Mb/(M^2-b^2)$ gives

$$
 0\le 1-F(x)\le
   \frac{2x^2}{M^2-b^2}\frac{n}{\sqrt{y(0)^2-1}}
                =\frac{nx^2}{Mb}.
$$

For $t\le\beta^2$ take the lower left block of $p(H)$
and set
$Q=p(H)_{21}J^{-1}/(1+t)$, $D=1-QB^\eta(t)$.
The lower diagonal block of $1-p(H)H$ gives exactly
$D=T_n(Y)_{22}/T_n(y(0))$. For $t>\beta^2$ use instead
$Q=(\mathrm i t)^{-1}J^{-1}$ and the same definition of $D$.
Hence

$$
 \begin{array}{c|cc}
       & \|Q\| & \|D\| \\ \hline
 0\le t\le\beta^2 & 2/b+n/M & \beta^{-80}\\
 t>\beta^2 & 1/t & 16/t
 \end{array}                                                         \tag{5}
$$

are upper bounds. Crucially, after division by these bounds,
each scalar entry is a matrix element of a polynomial of
supremum at most one on $[-1,1]$ applied to $H/M$ or $Y$,
or a bounded fixed-radius link polynomial for the large
$t$ line. Indeed (4) holds across the gap, and the
normalized residual uses $Y$ directly. The endpoint
spin changes in the entries are fixed unitary matrices.
Both contractions have fixed hopping range at most two,
fixed fiber dimension, and entries of quaternion degree
at most $C\beta^{2\alpha}$ on a fixed cube. These properties
persist under any common reflection and complex conjugation
of their entries.

The inverse is the absolutely convergent series
$\sum_{j\ge0\ \mathrm{Neumann\ series}}D^j Q$ in matrix norm.
Each individual step $Q,D$ has displacement of sum norm
at most $R$ and its links are within maximum radius $R$
of the start. Each hop carries its original real seam.
Site insertions have no seam. For $N>4R$ every summand
in an entry has the sign of its unique short lift, also
in $H^2$ and in products involving $W^\dagger$. In
particular these signs can be concatenated without a
choice of branch in the inverse.

## 4. Simultaneous exceptions

Call the radius-four cube at $x$ bad if some face in
$\mathcal F_x$ has $E_f>\beta^{-1/2-\alpha}$. Under the
original pure Wilson probability $\mathbb P_{\rm g}$, any
list of $l$ such centers of bounded fixed multiplicity
satisfies

$$
     \mathbb P_{\rm g}(\text{all listed cubes bad})
                           \le e^{-c l\beta^\nu}.                    \tag{6}
$$

Indeed select at least $c l$ vertex-disjoint cubes by
greedy deletion. Sum over the fixed number of possible
witness faces per selected cube. For each choice apply
[the distinct-face estimate (6)](wilson_local_spectral_filter_dec13.md)
with $\lambda=\beta^{-1/2-\alpha}$, so $\beta\lambda=\beta^\nu$.
The same proof covers every sublist and reflected list.
For the full list, by (2) and $0\le q\le1$,

$$
       \mathbb E_{\rm g}\prod_{i\ \mathrm{listed\ occurrences}}
                q_{x_i}^2\le (\beta^{-200}+e^{-c\beta^\nu})^l .       \tag{7}
$$

These estimates concern a fixed spatial radius even
though the link degree grows. The normalized inverse
steps have a larger radius $R$. Their cost under signed
reflection requires a separate argument.

[Finite checks](check_wilson_onsite_gap_dec13.py) test the
site penalties, the noncommuting shift, the two blocks of
the residual and the polynomial bounds.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
