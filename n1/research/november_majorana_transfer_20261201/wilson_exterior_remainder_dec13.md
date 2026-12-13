# Restoring every Wilson source coefficient by a single block determinant

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51**.

## 1. An exterior estimate at fixed radius

Use the original [ordered source conventions (3)–(6)](wilson_equation_distributions_dec07.md)
**3e30c28545f76b2563ca8681e35fe39fafca7275**
and the [exterior norm (5), (8)](../stage35_20261124/sources/full_block_source_probe.md)
**ff60d94a8f9a5c9ef51224e83d31c4b307867a80**.
Keep periodic links and spatial spin, antiperiodic time
spin, $N^4=V$, $\beta=4/g^2$ with $\beta/\log N$ in a
fixed compact positive interval. Denote the thermal Wilson
matrix by $D=D_W(m)$, the charge by $C$, and the full
ordinary source polynomial on the $12V$ coordinate
rows, with odd tags $\eta$ on the left, by

$$
 Z(\eta;U)=\int\frac{d\lambda}{\operatorname{Pf}(C)}
       e^{-\lambda^T CD\lambda/2+\eta^T\lambda},\qquad
 P_m=Z(0;U),\qquad Z_m=\int P_m\,d\mu_\beta .
$$

Here $d\mu_\beta=e^{-S_W/g^2}dU$ with Haar probability.
For the exterior coefficients $F_I$ in increasing tag
order use $\|F\|_t^2=\sum_{I\ {\rm subsets}} t^{|I|}|F_I|^2$.

Fix $0<c<c'<\alpha_*=2G_0+4I_W$ and
$-cg^2<m\le1/2592$. Through the fixed upper endpoint
$m_1$ of [residual inverse (1)–(3)](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**
use its boxes, $h_0=c'g^2$ and the **exact** bad set $S$
on each field as in [defect cost (1)–(4)](wilson_defect_cost_dec13.md)
**ddf655349c3d4c094d74a606e9473ce096e3d07a**.
Write $\Omega_S$ for this event, $G=\Omega_\varnothing$.
Let $P_S$ project onto the $n_S$ sites in these boxes,
with all twelve components, and set

$$
 M_S=D+h_0P_S,\qquad G_S=M_S^{-1} C^{-1},\qquad
 p_S=\operatorname{Pf}(-C M_S)/\operatorname{Pf}(C).
$$

These are defined on $\Omega_S$ even when $D$ is singular.
Above $m_1$ take only $S=\varnothing$ by accretivity.
Define the even exterior polynomial

$$
 R_S(\eta)=p_S^{-1}Z(\eta;U)\exp(\eta^T G_S\eta/2).
$$

Thus the full original polynomial is exactly
$p_S R_S(\eta)\exp(-\eta^T G_S\eta/2)$. On $G$, $R_S=1$.
There are constants $t_0,\kappa>0$ independent of the
cutoff and the mass in this range such that

$$
 \boxed{\begin{aligned}
 \frac1{Z_m}\sum_{\substack{S\ne\varnothing\\{\rm box\ subsets}}}
      \int_{\Omega_S}|p_S|\,\|R_S\|_{t_0}\,d\mu_\beta
                          &\le V e^{-\kappa/g^4},\\
 \frac1{Z_m}\sum_{S\ {\rm box\ subsets}}
      \int_{\Omega_S}|p_S|\,\|R_S\|_{t_0}\,d\mu_\beta
                          &\le 1+V e^{-\kappa/g^4}.
 \end{aligned}}                                                       \tag{1}
$$

The fixed radius is for the polynomial multiplying the
shifted Gaussian. Keeping this Gaussian in the physical
estimates is necessary. The absolute integrals use the
unchanged signed divisor.

## 2. Exact determinant including zeros

Let $E$ be the real coordinate restriction to the sites
of $S$, with $E^T E=P_S$ and $E E^T=1$ there. Use
$C_S=E C E^T$ with $C E^T=E^T C_S$. On the restricted
space put

$$
 H=1-h_0 E G_S E^T C_S,\qquad
 X=\sqrt{h_0}\,G_S E^T C_S,\qquad
 Y=\sqrt{h_0}\,E G_S .
$$

Then for every $t\ge0$,

$$
 \boxed{\displaystyle
 \|R_S\|_t^4=\det
      \begin{pmatrix}
            H & -t\,Y Y^\dagger\\
            t\,X^\dagger X & H^\dagger
      \end{pmatrix}.}                                                \tag{2}
$$

Indeed $CD=G_S^{-1}-h_0 E^T C_S E$.
Interchanging rectangular factors in the determinant
gives $(P_m/p_S)^2=\det H$. When $H$ is invertible,
direct multiplication gives

$$
              (CD)^{-1}-G_S=X H^{-1}Y .
$$

The left source convention gives
$R_S=(P_m/p_S)\exp[-\eta^T X H^{-1}Y\eta/2]$.
For a skew matrix $B$ the fourth power of the norm
of its exterior exponential is
$\det(1+t^2 B^\dagger B)$ by unitary skew congruence.
Each singular pair of size $\sigma$ contributes
$1+t^2\sigma^2$ to the **squared** norm. Thus

$$
 \begin{aligned}
 \|R_S\|_t^4
 &=|\det H|^2
    \det(1+t^2 Y^\dagger H^{-\dagger}X^\dagger X H^{-1}Y)\\
 &=\det H\,\det(H^\dagger+t^2 X^\dagger X H^{-1}Y Y^\dagger),
 \end{aligned}
$$

where $H^{-\dagger}$ denotes the adjoint of $H^{-1}$.
This is (2) by block elimination. At singular $H$ hold
$G_S,p_S$ fixed and replace $h_0$ in the subtraction
from $G_S^{-1}$ by $s h_0$ with $0\le s\le1$. In
$X,Y$ use $\sqrt{s h_0}$. The restricted determinant
equals one at $s=0$ and vanishes at only finitely many
$s$. The undivided coefficients are polynomials in $s$,
so continuity gives (2) also at $s=1$. This argument
preserves every saturated minor without dividing by
the unshifted vacuum there.

## 3. Trace costs and normalization

From residual inverse (1)–(2) and its proof in §3,

$$
 \|H-1\|_1\le C_1 g^2 n_S,\qquad
 \|X\|_{\rm HS}^2+\|Y\|_{\rm HS}^2\le C_2 n_S .
$$

Here $\|\cdot\|_1$ is the trace norm. For the first
bound use the trace norm of the inverse compressed to
$n_S$ sites. For the second, factor $M_S^{-1}$ between
two copies of $(\operatorname{Re}D_W(0)+g^2)^{-1/2}$
with middle operator bounded. One outside factor has
norm at most $1/g$ and the other restricted to $S$ has
squared Hilbert–Schmidt norm at most $C n_S$ by the
local heat bound. Both orders work, and $\sqrt{h_0}$
absorbs $1/g$.

The determinant in (2) therefore has modulus at most

$$
 \exp\left[2\|H-1\|_1+
         t\left(\|Y\|_{\rm HS}^2+\|X\|_{\rm HS}^2\right)\right].
$$

Indeed use $|\det(1+L)|\le\exp\|L\|_1$ and the triangle
inequality on the four blocks. Consequently
$\|R_S\|_t\le e^{C_3(g^2+t)n_S}$. The cost contains
neither the full volume nor a power of a small divisor.

For the fixed radius use the bound **before** summing
in defect cost (3) and §3. With $b_1>0$ there,

$$
 \int_{\Omega_S}|p_S|\,d\mu_\beta
       \le 2e^{(-b_1+C_4g^2)n_S}\int_G P_m\,d\mu_\beta
                 \qquad(S\ne\varnothing).
$$

Take $C_3 t_0\le b_1/4$ and then
$(C_3+C_4)g^2\le b_1/4$. Each box has at least
$\lfloor a_0/g\rfloor^4$ sites for the constant $a_0>0$
of [residual boxes (1)](wilson_residual_boxes_dec13.md)
**ad298f044deb59396fd87f373906ca20657f378a**.
There are at most $V$ boxes. Hence the total cost relative
to the good vacuum is at most

$$
 2\big[(1+e^{-b_1\lfloor a_0/g\rfloor^4/2})^V-1\big]
                    \le V e^{-\kappa_1/g^4}
$$

for large $N$, since $\log V=O(g^{-2})$. Defect cost
(2) supplies the original positive $Z_m$ and bounds
$\int_G P_m\,d\mu_\beta/Z_m$ by
$(1-Ve^{-\kappa_2/g^4})^{-1}$. Decreasing the exponent
constant gives both lines of (1).

[Exact checks](check_wilson_exterior_remainder_dec13.py)
test (2) in the original exterior algebra at invertible
and singular endpoints, also for complex skew matrices.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
