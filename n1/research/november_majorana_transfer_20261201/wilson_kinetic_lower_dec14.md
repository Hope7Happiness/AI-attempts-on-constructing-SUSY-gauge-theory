# Sharp profile dependence on the Wilson Gauss space

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and
C18 at B08 and E07. Human operator Li Botao. OpenAI Codex GPT-6
/root, proof and finite checks. 14 December 2026, Los Angeles.
Input main **9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4**.

## 1. The two operator norms

Use [kinetic operator §§1–4](wilson_kinetic_operator_dec14.md)
**a8c4b09f37572fbe6344db325bb1b162f6504402** at
**68a8bf2be1ce9b7fb3c4e0a2846ab54d265d903f**.
Keep its $N\ge36$, $\beta=4/g^2\ge1$,
$-3/4\le m\le1/2592$, the original real clover profiles
$f_\alpha$ at $\alpha=(y,i,j)$ with $i<j$, and all four
fermion outputs. Take $A=\widehat\chi_f$ without a mass derivative,
$Q$ the normalized gauge convolution and $H_K=-\log Q$.
The Gauss norm restricts the input to the gauge-invariant
subspace of the original spatial Haar and canonical Fock space.
Gauge covariance of the full spatial matrix and invariance of
the color contraction give invariant output in each component.
The operator norm allows arbitrary inputs.

There are absolute constants $0<c<C<\infty$ such that
for $0<s\le\beta$, with the allocation $\mathcal B_f(s)$
of kinetic operator §1,

$$
 \boxed{\begin{aligned}
 c s\big(\|f\|_2/\beta+\mathcal B_f(s)\big)
 &\le\|[Q^s,A]\|_{\rm Gauss}
 \le\|[Q^s,A]\|_{\rm op}\\
 &\le C s\big(\|f\|_2/\beta+\mathcal B_f(s)\big).
 \end{aligned}}                                                       \tag{1}
$$

For $s\ge\beta$ the two norms lie between $c\|f\|_2$ and
$C\|f\|_2$. All upper estimates follow from kinetic operator (1).

For equal absolute weights on $M\ge1$ slots and zero elsewhere,

$$
 \mathcal B_f(s)=\|f\|_2\log\left(1+\frac1{\sqrt{\beta M s}}\right).
                                                                         \tag{2}
$$

Indeed for $L(v)=\log(1+\sqrt{v/\beta})$ the derivative of
$L(v)^2$ at $v>0$ is $\log(1+z)/[\beta z(1+z)]$,
$z=\sqrt{v/\beta}$. Both $\log(1+z)/z$ and $1/(1+z)$
decrease. Concavity and equal allocation prove (2).
For the physical $f_{ij}=N^{-3/2}$ on all planes the two
commutators with $g^{-1}A$ therefore have upper and lower
bounds given by constant multiples of

$$
 \frac{\sqrt3\,s}{g}
 \left[\frac1\beta+\log\left(1+\frac1{\sqrt{3\beta N^3 s}}\right)\right]
 \qquad (0<s\le\beta).
$$

## 2. One invariant input for the whole profile

Take maximizing $v_\alpha\ge0$ with total at most $1/s$.
The maximum exists on the closed budget simplex. Separate by
plane and color the sites greedily, excluding equal colors
at nonzero periodic maximum-coordinate distance at most four.
There are at most $3\cdot9^3$ classes including the plane.
Choose a class $D$ with

$$
 \sum_{\alpha\in D\ {\rm site\ planes}}
    |f_\alpha|^2[\beta^{-1}+L(v_\alpha)]^2
 \ \ge\ \frac{(\|f\|_2/\beta+\mathcal B_f(s))^2}{6\cdot9^3}.
                                                                         \tag{3}
$$

This follows by summing the squares and using
$2(a^2+b^2)\ge(a+b)^2$ for the two norms.
For each selected $\alpha$ take the positive square $p$
starting at $y$ in directions $i,j$ and the adjacent square
$\widetilde p$ starting at $y-\hat j$ in the same directions.
Here $\hat j$ is one step on the $j$ axis. The two share
just the link $e=(y,i)$. Different pairs have disjoint vertices.

On $\widetilde p$ choose the largest doubled spin $l\ge0$
with $u_l\le v_\alpha$, where $u_l=\log(I_1(\beta)/I_{l+1}(\beta))$.
The adjacent bounds of [kinetic cut §3](wilson_kinetic_cut_dec13.md)
**6f98eefc66519ada12048b3d934343d7c0b5b9ad** imply strict
increase to infinity and

$$
 v_\alpha<u_{l+1}\le \frac{(l+1)(l+4)}{2\beta},\qquad
 \delta_l=u_{l+1}-u_l\ge\log(1+(l+3/2)/\beta).
$$

Since $(l+1)(l+4)\le2(l+3/2)^2$, the last logarithm
dominates $L(v_\alpha)$ and is at least $3/(5\beta)$.
Kinetic operator (3) gives
$s\delta_l\le C(s/\beta+sL(u_l))\le C(1+\sqrt{s/\beta})$.
In particular, with $u_1\le2/\beta$,

$$
 c s[\beta^{-1}+L(v_\alpha)]\le s(\delta_l+3u_1)\le C.              \tag{4}
$$

Write $\chi_l$ for the character of the $(l+1)$-dimensional
irreducible representation of $\mathrm{SU}(2)$ and
$G_{\widetilde p}$ for the ordered holonomy of $\widetilde p$.
Take the input $\psi$ equal to the canonical Fock vacuum times
the product of $\chi_l(G_{\widetilde p})$ over the chosen pairs,
using their respective $l$. Each character is invariant under
conjugation and the exterior action fixes the degree-zero vector.
The input lies in the Gauss space. One independent Haar link in
each square and character orthogonality give $\|\psi\|=1$.
Each edge of $\widetilde p$ has precisely doubled spin $l$,
by expansion in matrix elements. Thus

$$
 H_K\psi=E\psi,\qquad
 E=4\sum_{\alpha\in D\ {\rm site\ planes}} u_{l_\alpha}
 \le 4/s .                                                            \tag{5}
$$

## 3. Separation by center parity and a projected bare row

Negating any one spatial link commutes with the gauge action,
the kinetic convolution and the adjoint matrix $B_m^{-1/2}$.
It multiplies a spin-$l/2$ component on that link by $(-1)^l$.
The input is a joint eigenvector for these involutions.
A clover leaf changes exactly the four signs on its boundary.
The boundaries of distinct elementary squares differ for
$N\ge36$. Hence the output with the input parity changed on
$p$ is exactly $W_p\psi$, where $W_p$ includes **all four**
corner contributions of $p$ with their actual weights, orientation
signs and the complete frame $B_m^{-1/2}$. Different selected $p$
give orthogonal sectors preserved by $Q$.

Write $V_p$ for the real site-color vector of these four
weighted leaves in this plane. In the test multiplier
$W_p^\circ$ only, use the identity in place of $B_m^{-1/2}$.
Use the full CAR square of [open PR #292, §§1,3](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d6bffee514273087b97dde167bc66598b41695e/n1/research/november_b08_ward_sign_20261202/transport_leakage_20261202/original_color_fermion_contraction.md)
**c7583abcece761d8ac4a7362f31b2bc2f6291110**, by
ChatGPT GPT-6 Astra Pro /root/transverse_physical_bound at
**1d6bffee514273087b97dde167bc66598b41695e**.
For any real spin-independent frame $D_0$ acting on $V_p$,
the output square on each field is $2|D_0V_p|^2$ times the
identity. Indeed pairing the creator and annihilator blocks
gives the two-spin trace times the Euclidean color square.

For one leaf with $G=a1+i\,b\cdot\sigma$ in the Pauli basis,
$(G-G^\dagger)/8$ has coordinates $-b/2$ in $-i\sigma/2$.
A link of $p$ outside $\widetilde p$ is Haar independently
of the input. Thus $G$ has uniform $(a,b)$ on the unit
three-sphere and $\int |b|^2=3/4$. The four corners occupy
different site slots. In product Haar probability $dU$,

$$
 \|W_p^\circ\psi\|^2=2\int |V_p|^2|\psi|^2\,dU
       =\frac38\sum_{x\ {\rm corners\ of}\ p}|f_{ij}(x)|^2
       \ge\frac38|f_\alpha|^2 .                                        \tag{6}
$$

Let $P$ project on the unchanged input spins off $p$,
doubled spin one on the three unshared edges of $p$ and
$l+1$ on $e$. It acts trivially on Fock and output labels.
The first two conditions already hold on $W_p^\circ\psi$.
The last one gives exactly

$$
 \|P W_p^\circ\psi\|^2=
       \frac{l+2}{2(l+1)}\|W_p^\circ\psi\|^2 .                         \tag{7}
$$

To verify (7), write $U,U'$ now for the shared link on
the two sides of the projector kernel. Reverse the orientation
of $\widetilde p$ if needed, since the character is real.
The product $R$ of its three remaining links is Haar and
independent of the bare leaf. Schur orthogonality gives

$$
 \int \chi_l(UR)\overline{\chi_l(U'R)}\,dR
      =\frac{\chi_l(UU'^{-1})}{l+1}.
$$

The spin projection kernel on $e$ is
$(l+2)\chi_{l+1}(UU'^{-1})$. Multiplication by the preceding
average gives the character product
$\chi_{l+1}\chi_l=\chi_1+\chi_3+\cdots+\chi_{2l+1}$ with
prefactor $(l+2)/(l+1)$, by the finite geometric sums for
the weights $-l,-l+2,\ldots,l$. Each bare component as a
function of $U$ lies in the fundamental matrix elements,
including the inverse orientation by self-duality.
Only $\chi_1$ contributes, and its projection kernel is
$2\chi_1$. This proves (7), including $l=0$.

## 4. Stability under the complete spatial matrix

Let $\lambda=1+m$. By the spatial Wilson bound in kinetic
operator §3 the spectrum of $B_m^{-1/2}$ lies between
$a=(\lambda+6)^{-1/2}$ and $b=\lambda^{-1/2}$.
Put $c_0=(a+b)/2$. Since $\lambda\ge1/4$, $b/a\le5$.
The pointwise CAR square for the difference of the frames gives

$$
 \begin{aligned}
 \|(W_p-c_0 W_p^\circ)\psi\|
 &\le \tfrac23 c_0\|W_p^\circ\psi\|,\\
 \|P W_p\psi\|
 &\ge c_0(1/\sqrt2-2/3)\|W_p^\circ\psi\|.
 \end{aligned}                                                        \tag{8}
$$

The difference estimate is taken **before** projection.
No commutation of the frame with $P$ is used.
The lower factor is strictly positive uniformly in the band.
On the range of $P$ the energy is $E+\delta_l+3u_1$.
Consequently (4)–(8) imply

$$
 \begin{aligned}
 \|P[Q^s,A]\psi\|
 &=e^{-sE}(1-e^{-s(\delta_l+3u_1)})\|P W_p\psi\|\\
 &\ge c s[\beta^{-1}+L(v_\alpha)]|f_\alpha|.
 \end{aligned}
$$

Here $1-e^{-z}\ge z/(1+z)$ at $z\ge0$.
Sum the squares over the different parity sectors and
use (3) to prove (1).

For $s\ge\beta$ use the constant Haar vector times the Fock
vacuum. Every sector $p$ has energy at least $4u_1$ since
its four labels are odd. Hence the commutator norm on this
input is at least $(1-e^{-4s u_1})\|A\psi\|$. On summing
(6) over all squares and using $B_m^{-1/2}\ge a1$ one gets
$\|A\psi\|^2\ge(3/2)a^2\|f\|_2^2$. The lower bound on
$u_1$ completes this case.

[Exact diagnostics](check_wilson_kinetic_lower_dec14.py)
cover the finite character, parity, Haar, allocation and
frame calculations. The test vectors establish sharpness
on the Gauss space. They do not give a lower bound in the
interacting thermal state or a sign of the physical Ward numerator.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
