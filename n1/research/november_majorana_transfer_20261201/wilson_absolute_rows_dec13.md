# An absolute row sum for the signed Wilson two-field integral

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51**.

## 1. Statement on the original mass interval above the one-loop boundary

Use the [ordered thermal two-row coefficient §1](wilson_inverse_moments_dec13.md)
**fda4b2906c2c1e2b73718868e30acaf7fb063b7d**. Thus $N$ is the torus side, $V=N^4$,
$\beta=4/g^2$ with $\beta/\log N$ in a compact positive
interval. Gauge and spatial spin are periodic, time spin
antiperiodic. Keep the full negative-exponent Wilson
vacuum $P_m$, charge division by $\operatorname{Pf}(C)$,
$d\mu_\beta=e^{-S_W/g^2}dU$ with Haar probability and
$Z_m=\int P_m\,d\mu_\beta$. Write $J_2(x,y)$ for the
$12$ by $12$ block of the undivided two-field matrix.
Use periodic graph distance $d(x,y)$, and let
$\alpha_*=2G_0+4I_W$ have the [one-loop normalization §1](wilson_one_loop_exclusion_dec13.md)
**8356333b95a52ba2c8135ff5ea0c855ca514ebca**.

Fix $0<c<\alpha_*$. Uniformly on $-cg^2<m\le1/2592$
for sufficiently large $N$ there exist $\rho,C_1>0$
independent of $N,m$ such that

$$
 \boxed{\displaystyle
 \sup_x\sum_{y\ {\rm sites}} e^{\rho d(x,y)/\beta}
        \frac1{Z_m}\int\|J_2(x,y)\|_{\rm HS}\,d\mu_\beta
                  \le C_1\beta^2 .}                                 \tag{1}
$$

Here the Hilbert–Schmidt norm counts every spin and color
component. Both the norm and the absolute site sum are
inside the comparison to the signed partition. In particular
bounded spin-color rows supported at $x$ and $y$ respectively,
and any bounded gauge multiplier, may depend jointly on
both sites and on all links. The
constant depends on the strict margin in $c$.

## 2. The good fields and a spectral count

Choose $c<c_0<c'<\alpha_*$. Apply
[residual inverse (1)](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**,
[defect cost (2)](wilson_defect_cost_dec13.md)
**ddf655349c3d4c094d74a606e9473ce096e3d07a**
and [exterior restoration (1)](wilson_defect_exterior_dec13.md)
**0c714bb29691da2bb622e73988fe60d271efcd0e**
with $c_0,c'$ up to their fixed upper mass $m_1$.
On their event $G$ of no bad boxes, for
$A=\mathrm{chir}\,D_W(m)$ with the spin chirality,

$$
 \sigma_{\min}(A)\ge u=\kappa_0/\beta,\quad
 P_m>0,\quad \int_G P_m\,d\mu_\beta\le2 Z_m
                                                                         \tag{2}
$$

for some $\kappa_0>0$. Above $m_1$ take $G$ to be the
whole space by accretivity. The Hermitian matrix $A$
has norm at most $16$ by the stencil. On $G$ the
absolute eigenvalue count through $t$ satisfies

$$
                   n(t)\le C_2 V t^2\qquad(t>0).                    \tag{3}
$$

Indeed below $u$ it vanishes, and above $u$ use the
second count in inverse moments (3), proved for all fields
by the heat trace, with $\max(0,-m)\le4c/\beta$.
Also $Vu^2\ge1$ eventually.

## 3. Finite propagation and the squared tail

For a positive integer $L$ and $|z|\le16$ put

$$
 r_L(z)=\left[\frac{\sin(L\arcsin(z/16))}{L z/16}\right]^2,\qquad
 r_L(0)=1 .
$$

This is an even polynomial of degree at most $2L-2$.
Indeed $\sin(L\theta)/\sin\theta$ is a polynomial in
$\cos\theta$ of degree $L-1$ and its parity, by the
two-step sine recurrence. Squaring removes odd powers
of $\cos\theta$. The geometric sum of $L$ unit phases
and the unit bound on the sine give

$$
       |r_L(z)|\le\min\{1,(16/(L|z|))^2\}.
$$

For $j\ge1$ an integer, $(1-r_L^j)/z$ is a polynomial
of degree strictly below $2Lj$, with zero polynomial
allowed. Its matrix on $A$ cannot connect sites at
distance at least $2Lj$, since the Wilson stencil has
range one, also across the seam. Hence on $G$,

$$
 \frac1V\sum_{\substack{x,y\ {\rm site\ pairs}\\d(x,y)\ge2Lj}}
       \|A^{-1}(x,y)\|_{\rm HS}^2
 \le\frac1V\sum_{i\ {\rm eigenstates}}
           \frac{|r_L(\lambda_i)|^{2j}}{|\lambda_i|^2},              \tag{4}
$$

where $\lambda_i$ are the eigenvalues of $A$.
By (3) each dyadic band $2^k u\le|\lambda_i|<2^{k+1}u$
for $k\ge0$ contributes at most
$4 C_2\min(1,(16/(2^k u L))^{4j})$ to the right.
Let $L_*$ be the smallest power of two at least $32/u$.
For $1\le L\le L_*$ and $j=1$ the sum is at most
$C_3(1+\log(L_*/L))$. For $L=L_*$ and arbitrary $j\ge1$
it is at most $C_3 2^{-4j}$. With no spatial restriction
and no polynomial the same dyadic count through the
stencil bound gives $V^{-1}\|A^{-1}\|_{\rm HS}^2
\le C_3(1+\log L_*)$.

For $2L\le d(x,y)<4L$ with $L<L_*$ dyadic, there are at
most $C_4 V L^4$ pairs. Cauchy–Schwarz and (4) bound
the absolute block sum divided by $V$ by
$C_5 L^2\sqrt{1+\log(L_*/L)}$. For distances zero and
one use the unrestricted bound. As $L_*/\beta$ is bounded,
the weight in (1) costs a constant on these shells.
The sum costs at most $C_6 L_*^2$ since
$\sum_{k\ge1,\ {\rm dyadic\ levels}}4^{-k}\sqrt{1+k}<\infty$.
For $2L_*j\le d(x,y)<2L_*(j+1)$ the weighted cost is at most

$$
 C_7 L_*^2 (j+1)^2 2^{-2j}
                       e^{2\rho L_*(j+1)/\beta}.
$$

Take $\rho$ so $2\rho L_*/\beta\le\log2$. Summation gives

$$
 \frac1V\sum_{x,y\ {\rm site\ pairs}} e^{\rho d(x,y)/\beta}
     \|A^{-1}(x,y)\|_{\rm HS}\le C_8\beta^2
                    \qquad\text{on }G .                              \tag{5}
$$

The logarithm in the unrestricted squared sum does not
multiply the final bound. Each shell uses its own polynomial.

## 4. Singular fields and the individual row

On $G$, $J_2=P_m A^{-1}\mathrm{chir}\,C^{-1}$, so the
block norm is $P_m$ times that of the inverse. Integrate
(5) using (2). On $G^c$ choose the axis of largest cyclic
separation for each pair. The separation is at least
$d(x,y)/4$. In exterior restoration (1) its exponent
$\log(1+m+c_0g^2)$ is at least $2(c_0-c)/\beta$ for
large $\beta$. Using the two single rows for each
coordinate entry, we obtain for the entire block

$$
 \frac1{Z_m}\int_{G^c}\|J_2(x,y)\|_{\rm HS}\,d\mu_\beta
 \le C_9\beta V e^{-\kappa/g^4}
                    e^{-(c_0-c)d(x,y)/(2\beta)} .
$$

Decrease $\rho$ to at most $(c_0-c)/4$. The sum of the
remaining spatial exponential costs $C_{10}\beta^4$
per site. This is absorbed since $\log V=O(\beta)$.
All undivided coefficients on the exceptional fields
were retained.

Finally the **full** integrated block norms are invariant
under simultaneous translation. Translating the thermal
seam back multiplies the field coordinates by site signs,
with determinant one on twelve components. It preserves
the oriented vacuum and multiplies each block by an
endpoint sign, also at singular fields by the polynomial
identity. Thus the full weighted sum for an individual
$x$ equals the average already bounded. The auxiliary
partition into boxes need not commute with translations.
This proves (1).

[Exact checks](check_wilson_absolute_rows_dec13.py)
test the polynomial, wraparound propagation, signed
translations and shell costs. The critical mass is not
known to satisfy this strict mass bound.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
