# Uniform local row costs for the full Wilson source array

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**e5ee1838c405d909faaca2b7bbe1d19eccd61a8a**.

## 1. A support-sensitive estimate

Keep the [unshifted source theorem (1)–(5)](wilson_defect_exterior_dec13.md)
**0c714bb29691da2bb622e73988fe60d271efcd0e**.
Thus $0<c<c'<\alpha_*=2G_0+4I_W$, $0<b=m+cg^2$,
$m\le m_1$, $a=\log(1+b)$, $d=(c'-c)g^2$ and
$|z-m|\le d/4$. Use all spin signs $\eta$ and every
ordered source degree $2h\le12V$. Let $H=1$ for
arbitrary lists, or $H=l(2h-l)e^{-as}$ for two odd
groups of lengths $l,2h-l$ at cyclic axis separation
at least $s$. Here $G$ denotes the common event with no
bad boxes.

For a complex row $r$ on the original field coordinates
let $\|r\|_p$ be the counting $\ell^p$ norm of its
sitewise Euclidean spin and color lengths. Put

$$
       L(r)=\min\{\|r\|_{4/3},g^{-1}\|r\|_2\}.
$$

For a fixed constant $C_5$ independent of all list
lengths and the cutoff, uniformly for large $N$,

$$
 \boxed{\displaystyle
   \int\sup_{L(r_i)\le1}
           |J^\eta_{2h}(z;r_1,\ldots,r_{2h})|\,d\mu_{\rm g}
          \le (1+\varepsilon) H C_5^h\int_G|p_\eta(z)|\,d\mu_{\rm g},
        \qquad \varepsilon=N^4e^{-\kappa/g^4}.}                      \tag{1}
$$

The supremum means that each row independently satisfies
at least one of the two bounds and any indicated support
separation. The part on $G^c$ costs just $\varepsilon$
in place of $1+\varepsilon$. At real mass division by
$Z_\eta(m)$ thus gives $2 H C_5^h$ by
[the sector estimates (1)–(2)](wilson_defect_cost_dec13.md)
**ddf655349c3d4c094d74a606e9473ce096e3d07a**.
In particular arbitrary unit site rows cost a constant
per pair, through saturation. For unit rows on at most
$k_i$ sites each, the extra factor relative to (1) is

$$
                \prod_{i=1}^{2h}\min(k_i^{1/4},g^{-1})
$$

by Hölder and multilinearity. Rows and their supports
can depend measurably on all gauge links.

## 2. A discrete Sobolev calculation

Put $H_0=K+g^2 1$ with $K=\operatorname{Re}D_W^\eta(0)$.
We prove for all fields $v$, uniformly in the links,

$$
             \|v\|_4\le C_0\|H_0^{1/2}v\|_2,\qquad
             \|H_0^{-1/2}r^\dagger\|_2\le C_1 L(r).                 \tag{2}
$$

For a nonnegative scalar $f$ on the periodic lattice,
on every line in direction $\mu$ the value at a site
is bounded by the line average plus the sum of absolute
successive differences on the line. Denote this function
of the three other coordinates by $F_\mu$. Multiply the
four bounds each to power $1/3$ and sum over sites.
Successive Hölder in the four coordinates gives

$$
 \sum_{x\ {\rm sites}} f(x)^{4/3}
 \le\sum_{x\ {\rm sites}}\prod_{\mu\ {\rm axes}}
                   F_\mu(x_{\ne\mu})^{1/3}
 \le\prod_{\mu\ {\rm axes}}\!
       \left(\sum_{x_{\ne\mu}\ {\rm lines}}F_\mu(x_{\ne\mu})\right)^{1/3}.
$$

In each coordinate take out the single factor independent
of it and use exponent three on the others. Replace the
three functions by their line sums before the next
coordinate. This proves the inequality on the finite
torus.

Take $u(x)=|v(x)|$ and $f=u^3$. With $\partial_\mu$
the forward scalar difference, for each axis

$$
 \sum_{x_{\ne\mu}\ {\rm lines}} F_\mu
   \le \|u\|_4^2\left(N^{-1}\|u\|_2+3\|\partial_\mu u\|_2\right).
$$

Indeed $\sum_{x\ {\rm sites}} u^3\le\|u\|_4^2\|u\|_2$,
and $|x^3-y^3|\le(3/2)(x^2+y^2)|x-y|$ for nonnegative
$x,y$. Divide the four-axis estimate by $\|u\|_4^{8/3}$
for $u\ne0$ and take power $3/4$. Now
$\|\partial_\mu u\|_2\le\|(1-T_\mu)v\|_2$ and
$N^{-1}\le g$ eventually. The first inequality of (2)
follows from the covariant shift identity. Duality gives
the second using also $H_0\ge g^2 1$. The same bound
holds with $r^T$ in place of $r^\dagger$ since
complex conjugation preserves both site norms.

## 3. Restoring the shifts in the energy norm

Take the same sector $\Omega_S$, projection $P_S$,
$n_S$ covered sites, $M_S=D_W^\eta(z)+h_0P_S$,
$h_0=c'g^2$, $M_t=M_S-t h_0 P_S$ and
$\Delta(t)=\det(1-t h_0 M_S^{-1}P_S)$ as in exterior
restoration. Fix any real axial weight $\phi$ of bond
variation at most $a$, and put
$A=e^\phi M_S^{-1}e^{-\phi}$. Use
[residual inverse (1)–(2) and §3](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**.
It gives $\|H_0^{1/2} A H_0^{1/2}\|\le C_2$ and
$\operatorname{Tr}(P_S H_0^{-1} P_S)\le C_3 n_S$.
The determinant of

$$
    U=1-t h_0 H_0^{1/2} A P_S H_0^{-1/2}
$$

is still $\Delta(t)$ by similarity. Furthermore for
$|t|\le2$,

$$
 \begin{aligned}
   \|U-1\|_1
      &\le2 h_0 C_2
          \|H_0^{-1/2}P_S H_0^{-1/2}\|_1\\
      &=2h_0 C_2\operatorname{Tr}(P_S H_0^{-1} P_S)
          \le C_4 g^2 n_S=:M .
 \end{aligned}
$$

Here the matrix norm with subscript one is the trace
norm. The middle equality uses positivity. This extra
conjugation improves even the sector cost from order
$g n_S$ in the logarithm to order $g^2 n_S$.

Put $G_t=M_t^{-1}C^{-1}$ with $C$
the original charge matrix. It is unitary on spin and commutes
with $H_0$ and scalar site weights. At $\Delta\ne0$,

$$
   H_0^{1/2}e^\phi G_t e^{-\phi}H_0^{1/2}
         =U^{-1}(H_0^{1/2}A H_0^{1/2})C^{-1}.
$$

Thus by the singular-product estimate (3) of exterior
restoration each exterior norm of order $k$ on the left
is at most $Q C_2^k$, $Q=e^M/|\Delta|\ge1$. A bilinear
compression uses one $H_0^{-1/2}$ on each row end,
costing at most $C_1$ by (2) when $L(r_i)\le1$.
Squaring the Wick Pfaffian at $\phi=0$ and bounding
the exterior row products now gives $Q^{1/2} C_5^h$
for the unrestricted Pfaffian, where $C_5=C_1^2 C_2$.

## 4. Separate row weights for the odd interpolation

For a cross contraction from the second group to the
first use $\phi$ equal to $a$ times distance along the
axis to the second support. The left row is multiplied
by $e^{-\phi}$ and the right column by $e^\phi$ upon
using the conjugated inverse. The two $L$ costs are at
most $e^{-as}$ and one respectively. Thus each cross
term costs $Q C_5 e^{-as}$.

Multiply cross entries in the list matrix by $v\in[0,1]$,
keeping same-group entries unchanged. For any remaining
rows this is achieved by using $G_t\oplus G_t$ and rows

$$
     \left(\sqrt{(1+v)/2}\,r_i,\quad
        \epsilon_i\sqrt{(1-v)/2}\,r_i\right),
$$

where $\epsilon_i$ is the sign of the group.
After applying $H_0^{-1/2}$ to both copies the squared
Euclidean lengths add to at most $C_1^2$. This is
a construction on the rows, requiring no commutation
of a spatial sign with $H_0$. The two-copy exterior
bound costs $Q^2 C_2^k$ and hence a remaining Wick
Pfaffian costs $Q C_5^{h-1}$. Differentiate the
interpolated Pfaffian once and integrate, using its
zero at $v=0$. This gives $Q^2 H C_5^h$ in either
case, including the unrestricted estimate above.

Multiply by the shifted vacuum factor
$|p_{\eta,S}(z)||\Delta|^{1/2}$ and by $|\Delta|^2$.
As in exterior restoration §§2–4, apply polynomial
division to the undivided source, now with bound
$e^{5M/2}|p_{\eta,S}(z)|H C_5^h$ before division.
The restored cost is $e^{17M/2}$ in place of $e^{5M/2}$,
with exactly the same $C_5$ per pair. The sector
estimate (1) absorbs it since $g^2\le g$.
This proves (1) here.

[Exact checks](check_wilson_residual_local_rows_dec13.py)
test the four-axis inequality, two-copy interpolation
and determinant similarity. These are lattice site
norms. No uniform bound in a renormalized physical test
norm at the critical mass is asserted.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
