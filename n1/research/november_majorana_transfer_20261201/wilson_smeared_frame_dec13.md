# State-relative Wilson commutator with the full spatial mass frame

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at B08 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles.
Input main **f073dbaf3f3caefe03f11efa0e5420c6e93fbf92**.

We verify (A) and (B) of the [state-relative proposal by
Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7687341324)
and retain the spectral weight inside its first term.
This estimate applies to arbitrary columns without the
local moment conditions in the [generator estimate](wilson_magnetic_generator_dec13.md)
**7f7f715d36921086cab865a35b4e9a3a9ba06564**.

## 1. Bound in the current norm

Use the complete balanced row of [magnetic increments §§1–3](wilson_magnetic_increments_dec13.md)
**14c7ed6b8ddf66afadb2d476a6e7b4217265e180**,
including the independent-link symmetric Markov kernel
of [#292 (4)–(9)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d6bffee514273087b97dde167bc66598b41695e/n1/research/november_b08_ward_sign_20261202/analytic_continuation_20261205/full_wilson_fractional_positivity.md)
**91b5a7e008fc63cd0d0cbdae7dd5449514e36c9f**
at the separate open-PR input **1d6bffee514273087b97dde167bc66598b41695e**.
Keep every gauge link and canonical mode on the periodic
spatial slice $N^3$, $N\ge36$. Let $m>-1$, $\lambda=1+m$,
$\beta\ge1$ and $s\ge0$. Write $Q^s$ for the fractional
gauge convolution of magnetic increments and put
$h=(I_2/I_1)^s$, $u=(I_3/I_1)^s$ for the modified
Bessel functions at $\beta$. For spatial links $U$ set
$B=B_m(U)$ for the full spatial matrix with
$\lambda1\le B\le(\lambda+6)1$. Let $v_{ij}=f_{ij}F_{ij}$
be the product on sites of the deterministic real plane
profile and the original real adjoint clover. Denote the sum
of squared profile values over all sites and planes by $F_2$.
Use any kinematic column $\psi$ with arbitrary Hilbert–Schmidt
spectators, summing output norms in squares. In the notation
of the proposal the complete current satisfies

$$
 C_f(\psi)=\|\widehat\chi_f\psi\|^2
 =2\int dU\,\|\psi(U)\|^2
   \sum_{i<j\ {\rm planes}}\langle v_{ij},B^{-1}v_{ij}\rangle
 \le 8 F_2\|\psi\|^2/\lambda
$$

by the full [canonical square (6)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d6bffee514273087b97dde167bc66598b41695e/n1/research/november_b08_ward_sign_20261202/transport_leakage_20261202/original_color_fermion_contraction.md)
**c7583abcece761d8ac4a7362f31b2bc2f6291110** and
$|F_{ij}(y)|\le2$ at each site. Define on its spectrum

$$
 \kappa(z)=\tfrac32(1-u^2)+(1-u)^2(\lambda+3-z)^2,\qquad
 D(h)=1-h^8+2h^6(1-h^2)+4(1-h^4)^2 .
$$

With $dU$ product Haar probability we obtain

$$
 \boxed{\begin{aligned}
 \|[Q^s,\widehat\chi_f]\psi\|
  &\le\left(\frac1{2\lambda^{3/2}}\int dU\,\|\psi(U)\|^2
      \sum_{i<j\ {\rm planes}}
      \langle v_{ij},\kappa(B) B^{-3/2}v_{ij}\rangle\right)^{1/2}\\
  &\quad+\sqrt{2 D(h)F_2/\lambda}\,\|\psi\|\\
  &\le\frac{\sqrt{\kappa(\lambda)}}{2\lambda}
                 \sqrt{C_f(\psi)}
         +\sqrt{2D(h)F_2/\lambda}\,\|\psi\| .
 \end{aligned}}                                                       \tag{1}
$$

## 2. The change of the inverse square root

Condition on $U$, with $V$ distributed by $Q^s(U,dV)$,
and put $B'=B_m(V)$. Magnetic increments (3) gives
for every vector $w$ fixed at $U$,

$$
        \mathbb E_{V|U}\|(B'-B)w\|^2=\langle w,\kappa(B)w\rangle .
$$

For clarity, the six incident hops are independent at
each site. Their summed variances count each input six
times with factor $(1-u^2)/4$. Their bias is
$(1-u)((\lambda+3)1-B)w$. No independence between
different output sites is used.

Put $S=\sqrt B$ and $S'=\sqrt{B'}$. Direct differentiation
of $e^{-tS'}(S'-S)e^{-tS}$ gives the ordered integral

$$
    (B'^{-1/2}-B^{-1/2})v
     =-\int_0^\infty S'^{-1}e^{-tS'}(B'-B)e^{-tS}S^{-1}v\,dt.
$$

Use Minkowski in conditional square mean, bounding the
left factor by $\lambda^{-1/2} e^{-t\sqrt\lambda}$.
Apply Cauchy in $t$ and integrate on the original right
spectrum. This gives

$$
 \begin{aligned}
 \mathbb E_{V|U}\|(B'^{-1/2}-B^{-1/2})v\|^2
 &\le\frac{1}{2\lambda^{3/2}}\int_0^\infty
       \langle v,\kappa(B)e^{-2tS}B^{-1}v\rangle\,dt\\
 &=\frac{\langle v,\kappa(B)B^{-3/2}v\rangle}
                {4\lambda^{3/2}} .
 \end{aligned}                                                        \tag{2}
$$

The remaining change is $B'^{-1/2}(v_{ij}(V)-v_{ij}(U))$.
The four-leaf variance and bias in magnetic increments §2
give its summed conditional squared norm at most
$D(h)F_2/\lambda$. Indeed each opposite leaf pair is
independent and each neighboring pair has covariance
bounded by $h^6(1-h^2)$ after conditioning on its shared
link. The mean clover is $h^4F_{ij}(U)$.

The commutator kernel multiplies $\psi(V)$ by the
row difference. Jensen and symmetry give an upper
bound in squared norm by the integrated conditional
square of that difference on $\psi(U)$. Apply the
canonical square on the difference, then Minkowski
and (2). This proves the first bound of (1).
For the second use $\kappa(B)\le\kappa(\lambda)1$
and $B^{-1/2}\le\lambda^{-1/2}1$ in the same spectrum.

## 3. Constants on the physical mass cap

Put $\alpha=1-u$ and $\zeta=1-h^4$ as in the proposal.
Then $\kappa(\lambda)=3\alpha+15\alpha^2/2\le(21/2)\alpha$,
and $5\zeta-D(h)=h^4(3-2h^2-h^4)\ge0$.
Thus the two coefficients in the second bound of (1)
are within the proposed ones since
$21/8<72/\pi^2$ and $10<16$. Inserting the bound on
$C_f$ gives the absolute version with squared constants
$21\alpha/\lambda^3$ and $10\zeta/\lambda$ inside
the two radicals.

By the adjacent ratios in [kinetic cut §3](wilson_kinetic_cut_dec13.md)
**6f98eefc66519ada12048b3d934343d7c0b5b9ad**,
$-\log u\le 5s/\beta$ and $\zeta\le8s/\beta$.
As $3-9\alpha/2+2\alpha^2\ge1/2$ on $[0,1]$,

$$
 \kappa(\lambda)\le6(\alpha+\alpha^2/2+\alpha^3/3)
                     \le -6\log u\le30s/\beta .
$$

Consequently for $|m|\le1/2592$, $\lambda\ge999/1000$,

$$
 \boxed{\displaystyle
 \|[Q^s,\widehat\chi_f]\psi\|^2
   \le\left(\sqrt{60/\lambda^3}+\sqrt{80/\lambda}\right)^2
                   \frac{s}{\beta}F_2\|\psi\|^2
   \le 288\,\frac{s}{\beta}F_2\|\psi\|^2 .}                          \tag{3}
$$

Indeed the square costs at most $120/\lambda^3+160/\lambda$.
For a common profile $f$ the constant is $864$ multiplying
its squared site norm. No differentiability of $\psi$
or division by the spatial volume was used. These are
bounds for the gauge convolution alone. They do not
carry a magnetic insertion through the full interacting
density or fix the lower Ward sign.

[Exact checks](check_wilson_smeared_frame_dec13.py)
include noncommuting positive square roots, the two
integrals and the uniform constants.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
