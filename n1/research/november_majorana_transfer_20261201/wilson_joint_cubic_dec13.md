# Two classes of cubic Wilson contacts with jointly dependent rows

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51**.

This verifies the [one-surplus calculation](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7676701308)
and the [weighted sum](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7677597815)
of Li Botao and ChatGPT GPT-6.2. We give a signed version
allowing every spin and arbitrary joint dependence on the
insertion positions, on a specified mass interval.

## 1. Original coefficient

Use the [whole defect and contacts (1)–(13)](../joint65_20261209/wilson/equation_surplus_defect_dec09.md)
**1562c0e1fdadac919f4fa5e91f5d79759179b694**
with [current (1)–(22)](../stage30_20261124/wilson/ward/current_and_ward.md)
**05529a8a27a14f7d99d927dc5f1daac5a51e85f5**.
The order is the defect $B$ first, then $k=l+1$ equations
$D_W(m)\lambda$, then $l$ ordinary Majorana fields $\lambda$,
with $h$ bounded gauge spectators. Keep the full
equation–equation contact exponential on the combined
list before extraction. Use

$$
 a=(36\cdot3^n)^{-1},\quad N=36\cdot3^{2n},\quad
       g^2=1/\log N,\quad\beta=4/g^2 .
$$

The mass satisfies $-cg^2<m\le1/2592$ with
$0<c<\alpha_*=2G_0+4I_W$ fixed as in the
[absolute row sum (1)](wilson_absolute_rows_dec13.md)
**a03f66771ef603c8a20273ec8dd570aae4dea954**. Use its signed normalization,
negative exponent, full spin and color, thermal seam
and undivided two-field matrix $J_2$.

Every fiber row acts at its specified site with Euclidean
norm at most one, including the output covector of $B$.
Use spectator moduli and joint scalar test modulus at most
one, and support of every anchor in $[-R,R]^4$ in physical
units. Restore the product of all bounds by multilinearity.
All these data may be measurable in the entire gauge field
and all anchors. For fixed $R>0$ let $L_*=(2R+2)^4$,
so each anchor costs at most $a^{-4}L_*$ sites eventually.
The support with nearest neighbors fits in a thermal chart.

For the three cubic slots numbered $0,1,2$, followed by
the ordinary tests in order, the two remaining positions
$u<v$ after equation contacts have sign

$$
                  (-1)^{3k+k(k-1)/2+u+v+1}.
$$

The ordered undivided pair multiplies the determinant on
the remaining columns in their original order, with
the actual contracted gauge coefficient. Indeed use
[one surplus §2](wilson_one_surplus_dec13.md)
**af6ec5836db173aadb5cc58d42e7c0b24fa5f1c8**.
Moving the three fields past the equations costs $3k$
transpositions and moving the two unpaired columns to
the end costs $(l+1-u)+(l+2-v)$. Interlacing the other
columns gives $k(k-1)/2$. This is an undivided polynomial
calculation, valid at either mass sign. The five linear
terms have sign $(-1)^{k+k(k-1)/2}$ with the vacuum and
the full paired determinant. None is set to zero.

Counting the original ordinary tests in the unpaired
pair gives classes zero, one and two with respective
counts $3,3l,\binom l2$. Let the contribution of each
class include all $k!$ pairing terms, gauge integration
and physical weights. After extracting $g^2$ from the
cubic these weights are

$$
       (a^{-1/2}/g)a^{3k/2}a^{5l/2}a^{4h}g^2
                         =g\,a^{4(l+h)+1}.
$$

The sum of absolute cubic coefficients after extraction
at a common output covector is at most $864$ by the original (8)–(9), including
both hopping orientations, four directions, the backward
transport and the contracted spin output. If the output covector
varies with other anchors after the contact deltas,
bound each component by one and sum the four component
bounds $432$ instead. Write $D=1$ if the output depends
only on $x$ and the links, and $D=2$ in the general case.

## 2. Joint dependence

For classes one and two the respective absolute bounds are

$$
 \boxed{\begin{aligned}
  &7776 D\, k!\,(3l)\,g a L_*^{l+h}\, C_1\beta^2 ,\\
  &864 D\, k!\,\binom l2\,g a L_*^{l+h}\, C_1\beta^2 ,
 \end{aligned}}                                                       \tag{1}
$$

where $C_1$ is from the absolute row sum. Each tends to
zero. A missing class gives zero without a site count.

For class one there are $l-1$ test–test contacts, the
$h$ spectators, the defect at $x$ and the unpaired
ordinary test at $y$. The other two cubic slots have
their equations fixed at the corresponding shifted
positions. All paired charge entries cost at most
one by unitarity. The unpaired cubic site is $x+d$
with $d$ among zero and the eight unit steps. The
norm of the remaining two-field coefficient is bounded
by the sum over these nine choices of
$\|J_2(x+d,y)\|_{\rm HS}$. One can now sum the componentwise absolute cubic coefficients
at each remaining tuple, after bounding all their paired
entries and allowing for $D$. In particular no test value at
one of the shifted anchors must be pulled through
a position sum. For each $x$ the integral summed over
$y$ divided by $Z_m$ costs at most $9 C_1\beta^2$.
The other $l+h$ free anchors including $x$ cost at most
$(a^{-4}L_*)^{l+h}$. This proves the first line.

In class two there are $l-2$ test–test contacts and
all three cubic slots meet equations. The defect and
spectators cost $1+h$ anchors. Sum the second unpaired
ordinary position at fixed first position by the same
bound with just one displacement. The first unpaired
position brings the total number of absolutely counted
anchors to $l+h$. This proves the second line. The
absolute row sum also permits a factor
$e^{\rho d(x+d,y)/\beta}$ for the unpaired block in
class one, or the corresponding factor for the ordinary
pair in class two, evaluated on each actual term.

## 3. Better power for separately smeared tests

Suppose first the scalar test is a product of single-site
profiles and each fiber row and spectator depends on the
links and its own anchor only. At nonnegative mass both
lines of (1) hold replacing $C_1\beta^2$ by

$$
          B_1=\frac{135}{134}\,746496\,D_\beta,\qquad
          D_\beta=e\pi\,49^4\max(256,36\beta).                       \tag{2}
$$

Here is the weighted proof. Use the disjoint side-three
cubes $Q$ and their minima $\lambda_3(Q)$ in
[directional density (2)–(3)](wilson_directional_density_dec13.md)
**b574f516b343ed9c6510fe7e71ab0f5848de77fd**. Denote the full kinetic form
$\operatorname{Re} D_W(0)$ by $K$. Each unpaired
ordinary row smeared with $a^4$ has squared norm at
most $a^4 L_*$ and deterministic cube budgets summing
to at most that number. The same holds for the column
$f$ obtained by transpose and multiplication by the
unitary inverse charge. Thus

$$
              \mathbb E_m f^\dagger K^{-1} f\le a^4 L_* B_1 .
$$

For class two the full sandwich
$\|K^{1/2}D_W(m)^{-1}K^{1/2}\|\le1$ and Cauchy–Schwarz
in the probability give the same bound on the mean
absolute covariance of two such smeared rows. The
remaining $l+h-1$ anchors, summed with $a^4$, cost
at most $L_*^{l+h-1}$.

For class one $f$ is independent of $x$ at fixed links.
Put $w=D_W(m)^{-1}f$. For every displacement $d$ above,

$$
 \begin{aligned}
 \sum_{z\ {\rm sites}}\lambda_3(Q(z)) |w_z|^2
    &\le w^\dagger K w\le f^\dagger K^{-1}f ,\\
 a^4\sum_{x\ {\rm defect\ support}} |w_{x+d}|
    &\le a^4\left(\sum_{x\ {\rm defect\ support}}
           \lambda_3(Q(x+d))^{-1}\right)^{1/2}
                    (f^\dagger K^{-1}f)^{1/2}.
 \end{aligned}
$$

The shift is a bijection with unitary thermal sign.
The mean of the first squared factor in parentheses is
at most $a^{-4}L_* B_1$. Apply Cauchy–Schwarz to the
two random factors. The answer is at most $a^4 L_*B_1$
per displacement, with nine choices and the same
$l+h-1$ other anchors. In both classes writing the
$l+h+1$ position sums with $a^4$ leaves $g a^{-3}$.
This proves (2) in the two bounds, including $m=0$
by the almost sure kinetic argument or undivided
polynomial continuity.

Throughout the signed interval a constant times $\beta$
also suffices for these product tests. Indeed use
[restoration (1)](wilson_defect_exterior_dec13.md)
**0c714bb29691da2bb622e73988fe60d271efcd0e**
and [defect cost (2)](wilson_defect_cost_dec13.md)
**ddf655349c3d4c094d74a606e9473ce096e3d07a**
for $\int\|J_2\|\,d\mu_\beta/Z_m\le C\beta$ below
their upper endpoint, and deterministic accretivity
above it. For class two take the product of the vector
norms directly. In class one use $J_2$ on the transposed
smeared row before taking site lengths. Cauchy–Schwarz
on the defect sites costs $a^2\sqrt{L_*}$ with the
$a^4$ weight. The remaining vector norm costs at most
$a^2\sqrt{L_*}\|J_2\|$. This proof uses exactly the
original divisor.

For smooth compact joint **scalar** tests with these
own-site rows extend by zero to a larger fixed product
torus. Multiply the Fourier factors by individual smooth
cutoffs supported inside this larger box and equal to one
on the original projections. Their moduli may be at most
one. Applying $(1-\Delta)^s$ before Fourier integration
bounds the sum of absolute coefficients by a constant
times the maximum derivative supremum through order $2s$
for $2s>4(1+k+l+h)$, since the frequency sum of
$(1+|n|^2)^{-s}$ then converges. Use the larger box in
the bounds and sum term by term.

These estimates include the opposite temporal spin
choices on the specified mass interval. The earlier
signed result on spatial polynomials uses the full cap
with its stated spin condition. Class zero and the linear
terms still appear together in the physical coefficient.
No renormalized contact cancellation is assumed.

[Exact checks](check_wilson_joint_cubic_dec13.py)
cover permutation signs, counts, powers and the two
site sums.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
