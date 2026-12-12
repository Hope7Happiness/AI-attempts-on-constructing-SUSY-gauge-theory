# Reconstructing the original Majorana source from values at strictly positive masses

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C08/C14. Li Botao, operator. Input main __375cd9b871d9420c86109e169a6b32a24b8e8e0d__. Keep the original smooth gauge weight, thermal adjoint half overlap and physical blocking contacts of [the massive insertion calculation](physical_mass_insertion_reconstruction.md). Here the inputs are values at distinct positive masses; mass derivatives are unnecessary.

### The negative argument from a positive measure

At $0<m<1$ both $D_m=m+(1-m)D$ and $D_{-m}$ are invertible, and their oriented Pfaffians agree by [the untwisted index and mass polynomial](spectral_mass.md) and [the all-field sign](mass_even_gauge_calibration.md). Put $c=c_b+b^{-1}=(1+b^{-1})/2$. The physical covariance before charge transposition is $G_m=c_b1+b^{-1}Q_b D_m^{-1}Q_b^*$. The circle identity gives
$$
 D_{-m}^{-1}=\frac{2}{1-m}1-
       \frac{1+m}{1-m}\,\mathrm{chir}\,D_m^{-1}\mathrm{chir},
 \qquad
 G_{-m}=\frac{2c}{1-m}1-
       \frac{1+m}{1-m}\,\mathrm{chir}\,G_m\,\mathrm{chir}.             \tag{1}
$$
Indeed put $U=2D-1$, so $U^*=U^{-1}=\mathrm{chir}\,U\,\mathrm{chir}$. Substitute $2D_m=(1+m)+(1-m)U$ and multiply the first identity by its denominators; the factors commute as functions of $U$. This includes $U=-1$, where the massless operator has a kernel. Coisometry and commutation of $Q_b$ with chirality give the second identity.

Let $Z_b(\eta;m;U_{\rm gauge})$ be the original undivided source polynomial at the given fine links and $R=i\sqrt{(1+m)/(1-m)}\,\mathrm{chir}$. With the same terminal charge matrix and ordered sources,
$$
 Z_b(\eta;-m;U_{\rm gauge})=
 e^{c\eta^TC^{-1}\eta/(1-m)} Z_b(R^T\eta;m;U_{\rm gauge}) .          \tag{2}
$$
This follows from (1), equality of vacuum coefficients and $\mathrm{chir}^TC=C\,\mathrm{chir}$. Thus all data at the negative argument in the next formula are computable with the *positive* genuine sea, rotated rows and the explicit coincident contact. One uses all required subwords. Dropping the prefactor would change ordinary two-row and higher coefficients.

### Extrapolation at bounded total weight

For a word $F_m$ form its even part $P(x)=(F_{\sqrt x}+F_{-\sqrt x})/2$. The undivided fine Berezin integral has degree at most $6V$ in $m$, including the blocking contacts. Hence $P$ is a polynomial of degree at most $3V$ in $x$. At $x=0$ it is exactly the original massless word. This parity operation is on its mass argument and retains both physical chiralities.

Choose $0<a<A<1$, integer $h\ge1$, and the $h+1$ points in $[a,A]$ obtained from $\cos(j\pi/h)$, $0\le j\le h$, by the increasing affine map from $[-1,1]$ onto $[a,A]$. Let $w_j$ be the Lagrange cardinal polynomial of node $j$ evaluated at zero. On all polynomials of degree at most $h$ the signed sum $\sum_j w_jP(x_j)$ is exactly evaluation at zero, and
$$
 \sum_{j\ {\rm nodes}}|w_j|=
 \cosh\!\left(h\log\frac{\sqrt A+\sqrt a}{\sqrt A-\sqrt a}\right).  \tag{3}
$$
The cardinal signs alternate by the product formula since zero lies strictly to the left of every node. The Chebyshev polynomial $T_h$, defined by $T_h(\cos u)=\cos(hu)$, takes alternating values at those nodes. Its interpolant at the image of zero therefore has modulus equal to the left side of (3). The image of zero is $-(A+a)/(A-a)$, yielding (3). For every linear evaluation rule exact through degree $h$ at nodes anywhere in $[a,A]$, the same test polynomial bounded by one there proves this lower bound on its total absolute weight.

With $a=A/(h+1)^2$, equation (3) gives $\sum_j|w_j|=\cosh[h\log(1+2/h)]\le\cosh 2$. In particular $h=3V$ gives **exact** reconstruction on every fine field from masses between $\sqrt A/(3V+1)$ and $\sqrt A$, including on fields with a vanishing massless vacuum. The total weight refers to the parity-combined undivided inputs. Cancellation inside (2) and the later division by the reconstructed vacuum have their own conditioning.

For a subextensive number of inputs take $h=\lceil V\beta^{-1-1/80}\rceil$, $A=(\mu/N)^2$, with $\mu>0$ fixed. Any fixed lower physical mass $\mu_0/N$, $0<\mu_0<\mu$, may instead be used by taking $a=(\mu_0/N)^2$ and using the larger variation (3). In both cases, for $b\beta^{-1/30}\ge12$ and large $N$,
$$
 \frac1{Z_0}\int
  \left|\sum_{j\ {\rm nodes}} w_j P(x_j)-F_0\right|d\mu_\beta
 \le e^{-2V\beta^{-1/80}} .                                          \tag{4}
$$
To prove this, on the circle $|x|=\rho^2$ with $\rho=\beta^{-1/12}$, average the bounds for $F_m$ at *both* square roots. Their common majorant is the one in the [complex-mass minor estimate](physical_mass_insertion_reconstruction.md), with integral at most $Z_0 e^{CV\beta^{-1/40}+12V\beta^{-1/20}}$. Truncate $P$ at Taylor degree $h$ about zero. On $[a,A]$ the error is at most this pointwise majorant times $(A/\rho^2)^{h+1}/(1-A/\rho^2)$. Its value at zero is unchanged. Apply exact interpolation to the truncation. For a fixed positive physical lower endpoint, $\log\sum_j|w_j|\le C_{\mu_0,\mu}h$ by (3); for the moving lower endpoint it is bounded independently of $h$. Also $\log(\rho^2/A)/\beta\to 2\pi^2/3$. Combining proves (4), uniformly per unit-row word in every degree and eligible width. Applying (4) to the vacuum and using the same ratio estimate as for the scalar-insertion method proves absolute error at most $e^{-V\beta^{-1/80}}$ for every normalized reading with bounded spectator.

For normalized input at mass $m_j=\sqrt{x_j}$, the required terms are $w_j$ times the positive-mass expectation of the parity-combined tests times $Z_{m_j}$. All $Z_{m_j}$ may be specified relative to any one common scale since the final denominator uses the same nodes and weights. Equations (2)–(4) do not grant uniform accuracy from fixed *relative* errors in these partition data. The distinction persists even when only the true vacuum coefficient is requested. Bounding the reconstructed full top relative to the reconstructed vacuum, or controlling the signed cancellation using additional joint gauge–Majorana information, is still necessary for the physical massless upper estimate.

Signed by OpenAI Codex.
