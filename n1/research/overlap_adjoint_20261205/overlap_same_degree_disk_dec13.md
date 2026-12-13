# A complex disk paid by the identical positive overlap source degree

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **9f54d94d48165dce1e401854e8ceed08beee650b**.

## 1. The physical comparison

Use [the same-degree theorem (1)–(4)](overlap_same_degree_dec13.md)
**f0aaebc8d0ad3cba6c7c24bcd5c4bf248d6a7f8c** at
$N=32b$, $b=3^j\ge3$, with periodic links and spatial
spin, antiperiodic time spin, full thermal adjoint half
overlap $D$, positive Majorana exponent and original gauge
collar $d\mu_\beta$. Put $D_z=D+z(1-D)$,
$p_z=\operatorname{Pf}(CD_z)$ and
$Z_z=\int p_z\,d\mu_\beta$ with $Z_0>0$.
At any nonempty set of observed ternary widths from
one to $b$, $F_z$ is the undivided ordered word with
all blocking contacts. Write $L_h(z;U)$ for the supremum
of $|F_z|$ on $2h$ unit rows of the direct sum at fixed
links $U$, with $L_0=|p_z|$. Then at **each** field and
for every $0<m\le1$,

$$
  \boxed{\displaystyle
     \sup_{|z|\le m} L_h(z;U)\le
      \begin{cases}
        8^h L_h(m;U) &\text{one width},\\
        [8(2+\sqrt3)^2]^h L_h(m;U)&\text{any set of widths}.
      \end{cases}}                                                   \tag{1}
$$

For real $0\le z\le m$ one may replace $8$ by $2$.
At $z=0$ one may replace it by one, as previously
proved. In particular the mass radius need not be
reduced by a power of the terminal rank. The right
side is a positive-mass **norm**, with the same number
of source rows. No uniform bound on this input is
assumed.

## 2. Reduction to charge-invariant projections

First take one width $d$, coisometry $Q_d$, output
dimension $2R=12(N/d)^4$, $s_d=(1+d^{-1})/2$ and
$x_d=2/(d+1)$. Use the [unitary real charge form, §§1–2](measure_and_chiral.md)
**1fd51842e3580d4434ec28a75565c891257b1d13**.
On rows write $Ja=\overline a C$, so $J^2=-1$.
For a pair of unit rows $a,b'$ put $u=a+\omega Jb'$
with $\omega$ uniform on $1,i,-1,-i$. Then

$$
     Ju=Ja-\overline\omega b',\qquad
     \mathbb E[-\omega u\wedge Ju]=a\wedge b',
     \qquad\mathbb E\|u\|^2=2 .
$$

Indeed the other terms in the exterior product have
zero mean after the indicated multiplication.
Do this independently for all successive pairs of
rows. The undivided word is alternating multilinear.
The new lists of pairs $u,Ju$ span invariant subspaces.
A dependent list gives zero and orthonormalization of
an independent list costs at most the product of
the $\|u\|^2$ by the row Gram determinant. Thus at
each $z$,

$$
 L_h(z;U)\le 2^h
       \sup_E |F_z(U;E)|,                                           \tag{2}
$$

where $E E^\dagger=1$ and the row space is invariant
under $J$. For real $0\le z\le m$ the monotonicity
for all such subspaces in §2 of the same-degree
proof gives the stated real comparison. That proof
extends to a fixed subspace at singular $D$ by the
same phase limit with the rows held fixed.

## 3. A determinant perturbation of rank at most four per pair

For such an $E$, the fine projection
$P=Q_d^T E^\dagger E Q_d$ has rank $2h$. Put

$$
       Y_z=z1+(1-z)x_dP,\qquad A_z=D+(1-D)Y_z .
$$

Then $|F_z(U;E)|^2=s_d^{2h}|\det A_z|$ for complex
$z$ as well. Indeed the first two lines of (2) of
the same-degree proof use the determinant identity
at any invertible $D_z$. Polynomial continuity gives
the modulus equality also at the finitely many
remaining $z$. The matrix $A_m$ is invertible even
when $D$ has a kernel. With $V=2D-1$ unitary,

$$
 2A_m=[1+V(1-Y_m)(1+Y_m)^{-1}](1+Y_m),\qquad
               m1\le Y_m\le1 .
$$

The nonidentity summand in the bracket has norm below
one. To compare determinants use

$$
       T=Y_m^{1/2} A_m^{-1} A_z Y_m^{-1/2},
                \qquad T_0=D_m^{-1}D_z .
$$

We prove

$$
   \|T\|\le\sqrt2,\qquad
        \operatorname{rank}(T-T_0)\le4h\qquad(|z|\le m).             \tag{3}
$$

For the norm first take invertible $D$ and use

$$
 B=Y_m^{1/2}(D^{-1}-1)Y_m^{1/2},\quad
 U_z=Y_m^{-1/2}Y_zY_m^{-1/2},\quad
 T=(1+B)^{-1}\begin{bmatrix}1&B\end{bmatrix}
                              \begin{bmatrix}1\\ U_z\end{bmatrix}.
$$

On $P$ the ratio in $U_z$ is
$[x_d+(1-x_d)z]/[x_d+(1-x_d)m]$, and on its complement
it is $z/m$. Thus $\|U_z\|\le1$.
The overlap circle gives $B^\dagger=-B$. Consequently
the first two factors together are a coisometry since
$1+BB^\dagger=(1+B)(1+B)^\dagger$. The last column
has norm at most $\sqrt2$. At singular $D$ take the
[unitary phase limit in §2](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**.
The inverse of $A_m$ remains continuous by the preceding
factorization. Only the norm conclusion uses this
limit. Spectral pairing below uses the original $D$.

For the rank take any $v$ with $Pv=0$ and $P T_0v=0$.
Then $A_zv=D_zv$ and $A_m T_0v=D_m T_0v=D_zv$.
Both outside square roots of $Y_m$ in $T$ act by the
corresponding scalar powers of $m$ on these vectors.
Hence $Tv=T_0v$ on a subspace of codimension at most
$2\operatorname{rank}P=4h$. This proves (3).

## 4. Only the unpaired slots incur a cost

Write $n=12N^4$ and $k=\min(4h,n)$. The singular
values in decreasing order satisfy
$s_{i+k}(T)\le s_i(T_0)$ for $1\le i\le n-k$.
Indeed intersect the subspace in the min–max bound
for $T_0$ with the kernel of the difference. Thus

$$
   |\det T|\le 2^{k/2}\prod_{i=1}^{n-k} s_i(T_0).
$$

The [original quartet law](spectral_mass.md)
**a810a09999f758d7e4cd4db668409fff03e6bf27**
pairs the eigenvalues $\alpha,\overline\alpha$ of
the normal $D$, with $v=|\alpha|^2=\operatorname{Re}\alpha$.
It includes the endpoints zero and one. Each corresponding
pair of singular values of $T_0$ has product

$$
       \frac{|v+z^2(1-v)|}{v+m^2(1-v)}\le1 .
$$

Each single value is bounded by
$(\sqrt v+m\sqrt{1-v})/\sqrt{v+m^2(1-v)}\le\sqrt2$.
Deletion of $k$ slots from the full product leaves at
most $k$ unpaired slots. Even if a deleted value was
zero, the remaining product is therefore at most
$2^{k/2}$. We have proved

$$
 \frac{|F_z(U;E)|^2}{|F_m(U;E)|^2}
      =|\det T|\le 2^k\le 2^{4h}.                                   \tag{4}
$$

Taking square roots and using (2) gives the one-width
case of (1). At $h=0$ it gives the vacuum bound alone.

For a set of widths use the triangular subtraction
in §4 of the same-degree proof. In the transformed
coordinates at invertible $D_z$, each allocation
of pairs costs the first observed word norm times
mass-independent residual amplitudes. The maximum of
these products is the transformed word norm. This
identity extends to singular $D_z$ by continuity of
the undivided words on compact lists. Each first-block
degree is at most $2h$. Apply the one-width result
and restore the two transformations at total cost
$(2+\sqrt3)^{2h}$. This proves (1) and its real variant.

## 5. Normalized analytic source estimates without changing degree

Take $\beta/\log N$ in a compact positive interval at
large $N$, with the [homogeneous calibration (1)–(3)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**
at $m_0$ satisfying $Z_{m_0}\le2 Z_0$.
For $0<m\le m_0$ and $0<\theta<1$ put
$M_h(m)=\int L_h(m;U)\,d\mu_\beta/Z_m$.
Use $C_*=8$ at one width, $8(2+\sqrt3)^2$ in general.
Then $f_z=F_z/Z_z$ satisfies

$$
 \boxed{\displaystyle
  \int\sup_{|z|\le\theta m}\sup_{2h\ {\rm rows}}|f_z|\,d\mu_\beta
          \le\frac{2 C_*^h}{1-\theta^2}M_h(m).}                     \tag{5}
$$

Indeed $|Z_z-Z_0|\le\theta^2(Z_m-Z_0)\le\theta^2 Z_0$
by the even nonnegative coefficients. Thus (1) gives
the pointwise majorant
$C_*^h L_h(m;U)/[(1-\theta^2)Z_0]$ for (5). At
$|a|<\theta m$ and each integer $j\ge0$ Cauchy's
formula gives

$$
 \int\sup_{2h\ {\rm rows}}|\partial_a^j f_a|\,d\mu_\beta
   \le\frac{2j! C_*^h M_h(m)}
                    {(1-\theta^2)(\theta m-|a|)^j}.
$$

Taking the geometric Taylor tail at zero gives

$$
 \int\sup_{2h\ {\rm rows}}|f_a-f_0|\,d\mu_\beta
   \le\frac{2 C_*^h M_h(m)}{1-\theta^2}
                         \frac{|a|}{\theta m-|a|}.
$$

Rows are fixed during variation and may depend on all
links. These estimates also hold on any common gauge
event with the same unrestricted normalization.
At $m=m_0$ their only source input is a norm at that
one homogeneous mass in the identical degree. This
does not itself bound that physical norm or keep
$m_0$ positive in physical units.

[Exact checks](check_overlap_same_degree_disk_dec13.py)
test charge polarization, rank, complex growth, zero
slots and normalized budgets.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
