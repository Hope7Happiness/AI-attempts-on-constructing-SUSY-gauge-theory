# Testing the full overlap mass interval with two positive masses

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **9f54d94d48165dce1e401854e8ceed08beee650b**.

## 1. A test using only absolute values on charge-invariant rows

Keep [the same-degree disk (1)–(5)](overlap_same_degree_disk_dec13.md)
**f2af630b58e2d99c86614216eb8dd23cd2be66ab** at
one observed ternary width $d$ from one to $b$,
$N=32b$, $b=3^j\ge3$. Keep the full thermal half
overlap $D$, periodic links and spatial spin,
antiperiodic temporal spin, original gauge collar
$d\mu_\beta$ and positive Majorana exponent.
At mass $r$ use $D_r=D+r(1-D)$,
$p_r=\operatorname{Pf}(CD_r)$, $Z_r=\int p_r\,d\mu_\beta$
with $Z_0>0$. Write $f_r=F_r/Z_r$ for the ordered
word with all blocking contacts divided by the original
partition function. The transported coisometry is $Q_d$,
$x_d=2/(d+1)$ and $s_d=(1+d^{-1})/2$.

Fix $0<m\le1$. At this cutoff and width take any
degree $2h\le12(N/d)^4$. In the next display the two
suprema are over orthonormal lists $E$ of $2h$ rows
invariant in span under $a\mapsto\bar a C$ with
the original unitary charge form $C$. Use only **two
strictly positive masses** to measure

$$
 \begin{aligned}
 v&=1-Z_{m/2}/Z_m,\qquad
 B_h=\int\sup_E |f_m(U;E)|\,d\mu_\beta,\\
 e_h&=\int\sup_E
         \big|\,|f_m(U;E)|-|f_{m/2}(U;E)|\,\big|\,d\mu_\beta .
 \end{aligned}
$$

Here $Z_{m/2}/Z_m$ is the mean of $p_{m/2}/p_m$
under the actual gauge law at $m$. The latter has
positive density relative to the original weight, so
both integrals can also be read in that law. All rows
may depend measurably on the links.

For $v\le1/4$, use **all ordered unit rows** on the
left below, with the same rows at both masses. Then

$$
 \boxed{\begin{aligned}
 e_h\ &\le
 \int\sup_{0\le a,a'\le m}\sup_{2h\ {\rm rows}}
                         |f_a-f_{a'}|\,d\mu_\beta\\
 &\le 3\cdot 2^h\left[
 (1+2\sqrt{2h})\sqrt{B_h(e_h+\tfrac43 v B_h)}
                          +v B_h\right].
 \end{aligned}}                                                       \tag{1}
$$

In particular at each fixed degree along any sequence
with $v\to0$ and bounded $B_h$, the two positive
absolute readings agreeing in this norm is necessary
and sufficient for uniform convergence of differences
on the **whole real interval**, including the original
complex phases and the zero-mass endpoint. The width
can vary. No cutoff-independent lower bound on $m$
is used. The test does not assert that these inputs
are bounded or converge on the physical trajectory.

## 2. A positive polynomial for a complex word

Fix the links and one of the charge-invariant lists
$E$. Put $P=Q_d^T E^\dagger E Q_d$, a projection of
rank $2h$, and set

$$
       Y_z=x_d P+z(1-x_d P),\qquad A_z=D+(1-D)Y_z .
$$

The [projection determinant (2)](overlap_same_degree_dec13.md)
**f0aaebc8d0ad3cba6c7c24bcd5c4bf248d6a7f8c**
before taking moduli gives

$$
       F_z(U;E)^2=s_d^{2h}\det(E C^{-1}E^T)\det A_z .
$$

Indeed $p_z^2=\det D_z$, the covariance sign disappears
in the determinant on $2h$ rows, and the compressed
charge factor has unit-modulus determinant. The identity
holds at singular $D_z$ by polynomial continuation.

Whenever $\operatorname{Re}z>0$, both eigenvalues
$z,x_d+(1-x_d)z$ permitted for $Y_z$ have positive
real part. Thus $\|(1-Y_z)(1+Y_z)^{-1}\|<1$, since
$P$ is orthogonal and $|1-w|<|1+w|$ in that half-plane.
By the overlap circle $2D-1$ is unitary, and

$$
   2A_z=[1+(2D-1)(1-Y_z)(1+Y_z)^{-1}](1+Y_z).
$$

This proves invertibility even at fields with $p_0=0$.
Every root $\rho$ of the polynomial $F_z(U;E)$ therefore
has $\operatorname{Re}\rho\le0$. For real $r$,
$q(r)=|F_r(U;E)|^2$ is a positive constant times

$$
   \prod_{\rho\ {\rm roots}}
          (r^2-2\operatorname{Re}\rho\,r+|\rho|^2)
$$

with multiplicities, including a possible factor at
zero. Hence **all** its coefficients are nonnegative.
In particular $q'$ is nondecreasing on the positive axis
and

$$
       q(m)-q(0)\le2[q(m)-q(m/2)].                                   \tag{2}
$$

This argument alone bounds the change of modulus.
The phase requires a separate estimate.

## 3. A rank bound on the phase derivative

For $0<r\le1$ write $H=(1-x_d P)^{1/2}$ and
$K=A_r^{-1}(1-D)$. Differentiating the squared
determinant gives, with $T=r H K H$,

$$
       2r\frac{\partial_r F_r}{F_r}=\operatorname{Tr}T,
       \qquad
       \operatorname{Re}\operatorname{Tr} T=r q'(r)/q(r).
$$

There is no inverse of the zero-mass vacuum.
Since $D+D^\dagger=2D D^\dagger$,

$$
 \begin{aligned}
 A_r(K+K^\dagger)A_r^\dagger
    &=(1-D)A_r^\dagger+A_r(1-D)^\dagger\\
    &=2(1-D)Y_r(1-D)^\dagger .
 \end{aligned}
$$

Thus $\operatorname{Re}K=K Y_r K^\dagger$ in the
Hermitian-part convention. Since $Y_r\ge r H^2$,

$$
          T T^\dagger\le \operatorname{Re} T .
$$

Let $K_{\rm f}=D_r^{-1}(1-D)$ on the full fine space.
By [the original chirality identity, §§1–2](measure_and_chiral.md)
**1fd51842e3580d4434ec28a75565c891257b1d13**,
$\Gamma=\mathrm{chir}$ obeys
$\Gamma K_{\rm f}^\dagger\Gamma=K_{\rm f}$.
The resolvent difference and the outside factors give

$$
 \begin{aligned}
  K-K_{\rm f}&=-(1-r)x_d K_{\rm f} P K,\\
  T/r-K_{\rm f}&=(H-1)KH+(K-K_{\rm f})H+K_{\rm f}(H-1).
 \end{aligned}
$$

The range in the second line lies in the sum of the
ranges of $P$ and $K_{\rm f} P$, of dimension at most
$4h$. Consequently $T-\Gamma T^\dagger\Gamma$ has
rank at most $8h$. The trace of a matrix has modulus
bounded by the square root of its rank times its
Hilbert–Schmidt norm, by summing its singular values.
This gives

$$
 \begin{aligned}
    2|\operatorname{Im}\operatorname{Tr} T|
       &\le\sqrt{8h}\,\|T-\Gamma T^\dagger\Gamma\|_{\rm HS}\\
       &\le 2\sqrt{8h}\,(\operatorname{Re}\operatorname{Tr} T)^{1/2}.
 \end{aligned}
$$

With $F_r=\sqrt{q(r)}e^{i\varphi(r)}$ on the positive
interval, the angular contribution to its speed is
therefore bounded by

$$
        \sqrt{q(r)}\,|\varphi'(r)|
                          \le\sqrt{2h}\sqrt{q'(r)/r}.                \tag{3}
$$

The two factors $\sqrt{q'(r)}$ and $1/\sqrt r$ are
respectively nondecreasing and decreasing. Their
mean product is at most the product of their means,
by integrating the signed product of differences
at two independent arguments. Cauchy–Schwarz then gives

$$
    \int_0^m\sqrt{q'(r)/r}\,dr
         \le\frac{2}{\sqrt m}\int_0^m\sqrt{q'(r)}\,dr
         \le2\sqrt{q(m)-q(0)} .
$$

The radial variation is $\sqrt{q(m)}-\sqrt{q(0)}$.
Combining it with (3) proves the pointwise bound

$$
 \boxed{\displaystyle
      \int_0^m|\partial_r F_r(U;E)|\,dr
          \le (1+2\sqrt{2h})\sqrt{q(m)-q(0)} .}                     \tag{4}
$$

Continuity of the original polynomial at zero suffices
even if its argument has no prescribed value there.

## 4. Restoring arbitrary rows and the physical denominator

The charge-pair polarization (2) of the disk proof
applies to differences of words by multilinearity.
It costs $2^h$ pointwise. For each $E$, (2) gives

$$
     \sqrt{q(m)-q(0)}
        \le 2\sqrt{|F_m|\big(|F_m|-|F_{m/2}|\big)} .
$$

The difference of the two moduli is nonnegative and

$$
 \frac{|F_m|-|F_{m/2}|}{Z_m}
    \le \big|\,|f_m|-|f_{m/2}|\,\big|
                        +\frac{v}{1-v}|f_m|,
$$

since $|f_{m/2}|\le |f_m|/(1-v)$. Apply (4),
take the supremum, divide by $Z_m$ and integrate
by Cauchy–Schwarz. This bounds the integrated maximum
of $|F_a-F_{a'}|/Z_m$ for all lists and $a,a'\in[0,m]$
by

$$
       2^{h+1}(1+2\sqrt{2h})
                    \sqrt{B_h(e_h+\tfrac43 v B_h)} .
$$

The full [quartet product](spectral_mass.md)
**a810a09999f758d7e4cd4db668409fff03e6bf27**
gives an even nonnegative-coefficient vacuum polynomial.
Consequently $Z_m-Z_0\le4(Z_m-Z_{m/2})/3$, so every
$Z_a$ on the interval is at least $2Z_m/3$ and

$$
    Z_m\,|Z_a^{-1}-Z_{a'}^{-1}|\le3v .
$$

Also $\sup_{a'}\sup_{\rm lists}|F_{a'}|\le
2^h\sup_E|F_m(U;E)|$ by polarization and monotonicity.
Combining the two normalization costs gives (1).
The first inequality follows by choosing $m,m/2$ and
taking moduli. All suprema can be taken on compact
sets or countable dense subsets. Nothing here divides
by a fieldwise $p_0$. For example the homogeneous
calibration $Z_{m_0}\le2Z_0$ from the disk proof gives
$v\le(m/m_0)^2$ for $m\le m_0$, but does not supply
the two source inputs of (1).

[Exact checks](check_overlap_two_mass_test_dec13.py)
test the positive polynomial, phase rank, saturation,
two-point inequalities and normalization constants.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
