# A growing Fourier character gives the quadratic lower bound

Human operator Li Botao (李博滔), 16 December 2026. OpenAI Codex GPT-6
`/root/scope`. [Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at D02.
Input `26b129885a391399e506eb9781f6badb5f4d6e26`.
I checked the coefficient proposed by `/root` independently.
This argument uses a character of growing frequency so that the
rank estimate for a single inverse suffices.

Keep the [ordered moments](visibility.md) on the original thermal
adjoint half overlap with both chirality assignments, $N=32b$,
$V=N^4$, $\beta/\log N$ in a fixed compact positive interval,
and the positive exponent and smooth collar unchanged.
Use the edge weight $t^2$ from [the pair estimate](pairs.md).
Then, for some fixed $C$ and all large $N$,
$$
 A_2^{\rm sep}\ge 98304\log\beta-C\log\log\beta.                    \tag{1}
$$

## 1. From a chord to one massive inverse

At positive vacuum density $p_0$, write $K=D^{-1}-1$ and
$K_m=(1-D)D_m^{-1}=K(1+mK)^{-1}$ with $D_m=D+m(1-D)$.
For an integer $k\ge4$ let $X_\mu$ multiply each lattice site
$x$ by $\exp(2\pi i k x_\mu/N)$. For the clipped distance of two
distinct sites the sum over axes of the squared character differences
divided by $k^2$ is bounded by $t^2$. Indeed telescoping bounds the
sum by the squared first-harmonic chord and $16/k^2\le1$.
At equal sites the character differences vanish.

On this vacuum support two opposite-chirality lines have reading
$p_0|K_{ij}|^2$ in quaternionic norm. The two assignments count both
off-diagonal blocks. Each quaternionic entry has complex squared
Hilbert–Schmidt norm twice its squared quaternion norm. The remaining
gauge fields have nonnegative readings. Consequently
$$
 A_2^{\rm sep}\ge \frac{x_b^2}{2k^2}
     E_0\sum_{\mu=1}^4\|[X_\mu,K_m]\|_{\rm HS}^2,                     \tag{2}
$$
where $E_0$ uses $p_0d\mu_\beta/Z_0$. Indeed
$[X,K_m]=(1+mK)^{-1}[X,K]\,(1+mK)^{-1}$ and both outside factors are
contractions since $K$ is skew-adjoint. Kernel contributions above
were bounded below by zero without any massless inverse there.

Set $u_0=\sqrt{\log\beta/\beta}$, $m=u_0\log\beta$,
$k=\lceil Nm\rceil$, $s=k/N$. Thus $m\le s\le2m$ eventually.
Use the common event of [spectral windows (1)–(2)](../overlap_adjoint_20261205/overlap_spectral_windows_dec13.md),
of failure probability at most $\exp[-V/(\beta\log^2\beta)]$ under $E_0$.
Use the sitewise color coisometry $F$ from
[color resolution (1)](../overlap_adjoint_20261205/overlap_color_resolution_dec13.md)
and write subscript $\mathrm f$ for the free operators on all copies.
Put $A=\mathrm{chir}\,D_m$ and $L=(AF-FA_{\rm f})A_{\rm f}^{-1}$.
By [all ranks (1)](../overlap_adjoint_20261205/overlap_all_rank_inverse_dec13.md)
the sum of squared row norms of $L$ in any $r$ orthonormal output
directions is at most $C u_0^2\sqrt{rV}$.
For $|D|\le m$ there are at most $CVm^4$ directions and the squared
inverse costs at most $m^{-2}$. On each dyadic band
$t<|D|\le2t$ starting at $m$, there are at most $CVt^4$ directions
and the squared inverse costs at most $C/t^2$, since
$A^2=m^2+(1-m^2)D^*D$. Each band contributes at most $C u_0^2 V$.
Thus
$$
 \begin{aligned}
 K_m F-F K_{m,\rm f}&=-(1-m)^{-1}A^{-1} L\,\mathrm{chir},\\
 \|K_m F-F K_{m,\rm f}\|_{\rm HS}^2
 &\le C u_0^2 V\log(2/m).
 \end{aligned}
$$
The identity uses $K_m=(D_m^{-1}-1)/(1-m)$ and $F$ commutes with
chirality and each character. Since $FF^*=1$, the norm of a matrix
is unchanged in Hilbert–Schmidt norm after right multiplication by $F$.
Applying the triangle inequality in the four-axis direct sum gives
$$
 \left|
 \left(\frac1{Vs^2}\sum_\mu\|[X_\mu,K_m]\|_{\rm HS}^2\right)^{1/2}
 -\left(\frac1{Vs^2}\sum_\mu\|F[X_\mu,K_{m,\rm f}]\|_{\rm HS}^2\right)^{1/2}
 \right|\le C\frac{u_0}s\sqrt{\log(2/m)}.                           \tag{3}
$$
No estimate of a differentiated color error is required.

## 2. Free coefficient and the two assignments

On each thermal momentum the shifted free multiplier is the same on
all copies. The squared norm after multiplication by $F$ is exactly
the ordinary twelve-component squared norm of that multiplier.
At each output site its color trace is $\operatorname{Tr}F(x)F(x)^*=3$
in color units and the squared plane wave has weight $1/V$.

Let $r=|p|$ on the centered cube. The [free symbol](../overlap_adjoint_20261205/free_anchor.md)
has $D_{\rm f}(p)=i\gamma\cdot p/2+O(r^2)$,
$\partial_\mu D_{\rm f}=i\gamma_\mu/2+O(r)$ with bounded second
derivatives. The massive inverse has norm at most $C/(r+m)$ by
the unique quadratic zero of the squared singular value.
For $16\pi s\le r\le c_0$ with $c_0$ fixed small, write
$R=D_{m,\rm f}(p)^{-1}$ and $R_0=-2i\gamma\cdot p/r^2$.
The identity $R-R_0=R(i\gamma\cdot p/2-D_{m,\rm f})R_0$
bounds the difference by $C(1+m/r^2)$. Since
$\partial_\mu K_{m,\rm f}=-R(\partial_\mu D_{\rm f})R$,
the derivative differs from $\partial_\mu R_0$ by at most
$C(r^{-1}+m/r^3)$. On the shift segment a second derivative costs
$C/r^3$ by the inverse derivative rule. The free difference divided
by $s$ thus equals, up to the direction of subtraction,
$$
 -\frac{4\pi i}{r^2}\gamma\cdot(e_\mu-2p_\mu p/r^2)
       +O(r^{-1}+s/r^3).
$$
The reflected vector has norm one. Each axis contributes
$12\cdot16\pi^2/r^4$ plus error at most $C(r^{-3}+s/r^5)$
in squared Hilbert–Schmidt norm. The normalized grid sum of the
error is bounded by summing $C(t+s/t)$ on dyadic bands of radius $t$.
The inner ball contributes at most $Cs^4/(s^2m^2)$, and the exterior
of the fixed ball costs a bounded amount by smooth periodicity.

On the annulus, comparison with the integral using grid cubes of
side $2\pi/N$ costs at most $C/(Ns)$ for the normalized sum of
$r^{-4}$. Each band has gradient bound $Ct^{-5}$ on volume $Ct^4$,
and boundary cubes at either end cost $C/(Nt)$ at that end.
Thus the square of the free expression in (3) is
$$
 4\cdot12\cdot16\pi^2\frac{2\pi^2}{(2\pi)^4}\log(1/s)+O(1)
      =96\log(1/m)+O(1).
$$
The error in (3) changes the square by at most
$C(u_0/s)\log(2/m)\le C'$. Keep only the common event in (2).
Here $V s^2/k^2=N^2$, $N x_b=64N/(N+32)$ and
$\log(1/m)=\tfrac12\log\beta-\tfrac32\log\log\beta$.
This gives (1) since $64^2\cdot96/4=98304$.
The coefficient is a lower bound. No upper control of lower modes
or equality for the unrestricted moment is asserted.

## Internal review of the fixed-character argument

I also checked [the fourth-harmonic proof](critical_power.md) against
the same pinned inputs. The differentiated rectangular resolvent
identity has exactly one bond error or differentiated bond error in
each term, and its free factors can shift the input momentum only by
the single character frequency. The spectral gap is for $H$, so
the fixed contours need no lower bound on a singular value of $D$.
The identity $S=-B R B_{\rm f}$ differentiates with the displayed
three minus signs. The inverse estimate on each dyadic band has
squared cost $C V u_0^2$ independent of band, and the one-inverse
sum for the differentiated error is integrable in four dimensions.
The massive skew part used there has scalar map $s/(1+m^2s^2)$
on the imaginary axis with absolute derivative at most one.

The derivative-square trace leading coefficient there is $192$
before angular integration. Multiplying by $1/(8\pi^2)$ gives
$24/\pi^2$ in its difference quotient convention, exactly
$96$ after restoring $(2\pi)^2$ as above. The thermal grid and
finite difference errors vanish since $Nm^5$ diverges at the
stated logarithmic mass. I accept the lower bound and the resulting
failure of the separated quadratic test. The all-orders consequence
uses [pairs (1)](pairs.md), reviewed [separately](terminal_review.md).

I ran `python3 -I -B check_power.py` and
`python3 -I -B check_pairs.py` on Python 3.14.3. The first returned
52,248 spin and harmonic checks with maximum scaled error
$5.518\cdot10^{-15}$ or less, and coefficients 24 and 98,304.
The second returned 20 commutator, 133 augmented-minor and
84 threshold checks. These finite tests do not estimate the
remaining infrared contribution.
