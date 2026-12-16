# A power remainder in the one-sided Wilson mass exclusion

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**922fc36c9d7f77184b94d47245dd294c1da19fea**.

## 1. Moving threshold in the actual law

Keep the [one-loop exclusion (1)–(4)](wilson_one_loop_exclusion_dec13.md)
**8356333b95a52ba2c8135ff5ea0c855ca514ebca**.
Use its magnitude $\alpha_*=2G_0+4I_W$ of the formal one-loop
coefficient. The signed Wilson–Majorana law on the periodic
gauge torus has $\beta=4/g^2$ with $\beta/\log N$ in a
fixed compact positive interval, $|m|\le1/2592$ and
$V=N^4$. For each spin sign choice $\eta$, with $C$ the
original charge and $dU$ product probability Haar, keep

$$
 p_\eta=\operatorname{Pf}(-C D_W^\eta(m))/\operatorname{Pf}(C),
 \quad d\mu_{\rm g}=e^{-S_W/g^2}\,dU,\qquad
 Z_\eta=\int p_\eta\,d\mu_{\rm g}.
$$

The physical partition $Z_N$ has periodic spatial spin and
antiperiodic time. For $p_-$ the physical thermal probability
of odd fermion parity use $2p_-=1-Z_{\rm periodic}/Z_N$
from one-loop exclusion §2.

Let $C_*$ be the fixed constant of
[the moving cell (1), (5)](wilson_moving_cell_dec15.md)
**3a58b80703adf9c674d98fb9234ec21567b33d32** at **9c1beb0ca6f1ac5efa9a6c6f2750909f62d5baa6**. Use

$$
 \begin{aligned}
 \epsilon&=g^{1/100},\qquad \rho=\epsilon^{-2},\qquad
 c'=\alpha_*-C_*\epsilon,\qquad c=c'-\epsilon,\\
 h_0&=c'g^2,\quad d=\epsilon g^2,\quad b=m+cg^2 .
 \end{aligned}
$$

For all sufficiently large periods and $-c g^2<m\le0$,

$$
              \boxed{p_-\le \min(1,C_1 N^3(1+b)^{-N}).}             \tag{1}
$$

The coefficient $c$ now depends on $g$. The proof below
tracks the constants in the local inverse, auxiliary
weight, defect cost and winding comparison.

In particular take $3\mid N$, $\beta=4\log N$, $t=N/3$.
Keep the two independent histories, point probe and spatial
sink, original clover outputs with both placements and
unit centered difference. For the determinant $\widehat\delta$
and numerator $P$ in [spectral rate §§5–6](wilson_spectral_rate_dec15.md)
**c5f9acd7ae0dde98a537873ceb39a8d85fe0964b**, at fixed
$\kappa>0$ either floor implies

$$
 \boxed{\displaystyle
 \max\left(\frac{N^9|\widehat\delta|}{Z_N^2g^4},
           \frac{N^{10}|P|}{Z_N^2g^4}\right)\ge\kappa
 \quad\Longrightarrow\quad
            m\le-\alpha_*g^2+C_\kappa g^{2+1/100}.}                 \tag{2}
$$

This is a bound from above only. It supplies no floor
and gives no lower estimate for the mass.

## 2. The real shifted inverse

Work on a field with all failed boxes of the moving cell
covered by the box collection $S$. Denote its site projection
by $P_S$ and site count by $n_S$. Use arbitrary unit scalar
seam phases, $D_0=D_W(0)$, $K=\operatorname{Re}D_0$,
$D_S=D_0+h_0P_S$ and $K_S=K+h_0P_S$.
By moving cell (5) and
$\|D_0u\|^2\le2\|D_Su\|^2+2h_0^2\|u\|^2$,

$$
             K_S+2\rho D_S^\dagger D_S\ge (h_0-2\rho h_0^2)1 .
$$

For any matrix $E$ with $\|E\|\le b+d/4$ and
$f=(D_S+m+E)u$, we have
$\|m+E\|\le c g^2+d/4=:\delta$ since $m\le0$.
Consequently

$$
 \begin{aligned}
 \langle u,K_Su\rangle
     &\le |\langle u,f\rangle|+\delta\|u\|^2,\\
 \tfrac d2\|u\|^2
     &\le|\langle u,f\rangle|+4\rho\|f\|^2 .
 \end{aligned}
$$

Indeed the second coefficient before weakening it is
$h_0-\delta-2\rho h_0^2-4\rho\delta^2
=3d/4-O(\rho g^4)\ge d/2$ since $\rho g^4/d=\epsilon^{197}$.
This implies invertibility and inverse norm at most $4/d$
for small $g$ by the second inequality. With $H=K+g^2 1$
combine both inequalities to obtain

$$
 \|H^{1/2}u\|^2
 \le C_1\left[\epsilon^{-1}|\langle u,f\rangle|
                        +\epsilon^{-3}\|f\|^2\right].
$$

By the weighted Cauchy–Schwarz inequality and $\|H\|\le9$
this gives for $G=(D_S+m+E)^{-1}$

$$
 \|H^{1/2}G H^{1/2}\|\le C_1\epsilon^{-2},
 \qquad
 \|P' G P'\|_{\rm tr}\le C_1\epsilon^{-2} n'                         \tag{3}
$$

for the orthogonal projection $P'$ onto any $n'$ sites with
all spin and color components, using the sum of singular
values in the second bound. Indeed the [return probability
argument in residual inverse §3](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**
has no dependence on the residual parameters. It yields
$\operatorname{Tr}(P'H^{-1}P')\le C_1 n'$ from $Vg^4\to\infty$.
Use the two Hilbert–Schmidt factors $H^{-1/2}P'$ and its
adjoint. The bound in (3) includes the perturbations from
distributing a seam modulus between $(1+b)^{-N}$ and
$(1+b)^N$. Their norm is at most $b$ because the two
hopping projections on that axis have orthogonal spin
ranges and domains.

## 3. Paying for the covering boxes

Let $\Omega_S$ denote the event that the failed set is
exactly $S$ and put $G_0^{\rm good}=\Omega_\varnothing$.
For the real signs let $p_{\eta,S}$ denote the Pfaffian
ratio with the same charge and $D_W^\eta(m)$ replaced
by $D_W^\eta(m)+h_0P_S$. Whenever $S$ covers the failed
boxes, the shifted Pfaffian is positive. Increase $m$
to zero using §2, then use $K_S\ge0$ for strictly positive
mass. Chirality makes the determinant real and the
leading Pfaffian coefficient is positive since $6V$
is even, as in [defect cost §2](wilson_defect_cost_dec13.md)
**ddf655349c3d4c094d74a606e9473ce096e3d07a**.

Condition on all but the separate internal links of the
boxes in $S$, holding also the between-box links fixed.
If any box outside $S$ fails then $\Omega_S$ is empty.
Otherwise every remaining assignment has all failures
covered by $S$. Thus $W=p_{\eta,S}>0$ and

$$
  \partial\log W=\tfrac12\operatorname{Re}\operatorname{Tr}
                [(D_S+m)^{-1}\partial D_0].
$$

A single link derivative at unit speed has bounded norm
on its two endpoints only. Use (3) there, integrate along
the shorter great circle of length at most $\pi/2$ times
chord, and vary one link at a time. The log Lipschitz
constant is at most $C_1\epsilon^{-2}\le\epsilon^{-4}$.
This verifies the weight hypothesis of moving cell (1)
on each box, uniformly in all other variables.

In this conditional measure the chance all specified boxes
fail is at most $\exp(-c_*\epsilon^9 n_S)$ by successive
conditioning. The chance none fail is at least
$1-N^4\exp(-c_*\epsilon^9 R^4)\ge1/2$, where
$R=\lfloor\epsilon/g\rfloor$. Indeed
$\epsilon^9R^4\ge\epsilon^{13}/(16g^4)$ dominates
$\log N=O(g^{-2})$. The same union bound with unit weight
gives positive measure to $G_0^{\rm good}$.
Taking the conditional ratio and then integrating,

$$
 \int_{\Omega_S} p_{\eta,S}\,d\mu_{\rm g}
 \le 2 e^{-c_*\epsilon^9 n_S}
               \int_{G_0^{\rm good}} p_{\eta,S}\,d\mu_{\rm g}.
$$

On $G_0^{\rm good}$ add the shift to the unshifted matrix,
and on $\Omega_S$ remove it from the shifted one.
The determinant ratios, taken in those directions,
are bounded by $\exp(C_1 g^2\epsilon^{-2} n_S)$ by
(3) and $|\det(1+T)|\le e^{\|T\|_{\rm tr}}$ on the projected
space. This covers a zero of the original Pfaffian.

In particular, for any fixed $A_0>0$ and some fixed $c_2>0$,
uniformly for small $g$,

$$
 \begin{aligned}
 &\sum_{\substack{S\ne\varnothing\\{\rm box\ subsets}}}
 e^{A_0g^2\epsilon^{-2}n_S}
 \int_{\Omega_S}p_{\eta,S}\,d\mu_{\rm g}
     \le N^4e^{-c_2\epsilon^{13}/g^4}
                 \int_{G_0^{\rm good}}p_\eta\,d\mu_{\rm g},\\
 &Z_\eta\ge(1-N^4e^{-c_2\epsilon^{13}/g^4})
                      \int_{G_0^{\rm good}}p_\eta\,d\mu_{\rm g}>0 .   \tag{4}
 \end{aligned}
$$

Indeed $g^2\epsilon^{-2}=\epsilon^{198}$ is absorbed
by $c_*\epsilon^9/2$. Sum the products over nonempty
subsets at cost at most
$2[(1+e^{-c_*\epsilon^9R^4/2})^{N^4}-1]$.
Enlarge $A_0$ to include the second determinant comparison
to obtain the second line.

## 4. Winding with the original determinant restored

Take two physical sign choices $\eta,\xi$ differing
in the time sign. Put $q=(1+b)^{-N}$. Suppose
$N^3 q\le1/1000$. Work on $\Omega_S$ for any $S$.
The [Laurent argument in residual winding §§2–3](wilson_residual_winding_dec13.md)
**fce50a0781c00b6744b5cc14fec820e9b6c51dbe**
uses the following inputs.

* For the shifted Dirac matrix $M(w)$ at forward seam
  $w$ and reverse seam $w^{-1}$, §2 gives invertibility
  on $q\le|w|\le q^{-1}$ by diagonal similarity.
  The site shift commutes with that similarity.
* Reciprocity under charge transpose and the two seam
  ranks at most $6N^3$ are unchanged. Thus the reciprocal
  determinant factors into at most $6N^3$ pairs
  $(1-u w)(1-u/w)$, $|u|\le q$, times a nonzero constant.
  At both real signs positivity selects the positive
  square-root ratio. The log power series of the product
  of the ratios $(1-u)/(1+u)$ has absolute value at most
  $24N^3 q$. Thus $|p_{\eta,S}/p_{\xi,S}-1|\le48N^3q$.

For the shift parameter $t'$ define
$\Delta(w,t')=\det(1-t'h_0P_S M(w)^{-1}P_S)$
on the projected space. Compute it after the same
similarity. By (3), for $|t'|\le2$ and the entire annulus,

$$
 |\Delta(w,t')|\le e^{M_*},\qquad M_*=C_1 g^2\epsilon^{-2} n_S .
$$

In particular $|\Delta(1,t')-\Delta(-1,t')|
\le4 q e^{M_*}/(1-q)$ by Laurent coefficient bounds.
Write $p_\nu(t')$ for the polynomial with shift
$(1-t')h_0P_S$ at sign $\nu=\eta,\xi$. Its square
is $p_{\nu,S}^2$ times the corresponding $\Delta$.
Consequently on $|t'|\le2$,

$$
 |p_\eta(t')^2-p_\xi(t')^2|\le
                         C_1 N^3 q e^{M_*}p_{\xi,S}^2 .
$$

The polynomial
$\Gamma(t')=(p_\eta(t')+p_\xi(t'))/(p_{\eta,S}+p_{\xi,S})$
has value one at zero and modulus at most $e^{M_*/2}$.
Apply [polynomial division (2)](wilson_defect_exterior_dec13.md)
**0c714bb29691da2bb622e73988fe60d271efcd0e**
to $p_\eta(t')-p_\xi(t')$ times $\Gamma(t')$ with
one divisor. This gives at $t'=1$

$$
       |p_\eta-p_\xi|\le C_1 N^3 q e^{5 M_*/2}p_{\xi,S}.
$$

This estimate holds also on the unshifted singular sectors.
Use (4) with the fixed coefficient covering $5M_*/2$ and
add the $S=\varnothing$ term. Thus

$$
        \int|p_\eta-p_\xi|\,d\mu_{\rm g}\le C_1 N^3 q Z_\xi .
$$

Take $\xi$ thermal. This proves (1) when $N^3q\le1/1000$,
and otherwise use $p_-\le1$ with an enlarged constant.

## 5. Physical consequence

By one-loop exclusion §3 either floor in (2) already
implies $m<0$ eventually. If $b\le0$ then
$m\le-\alpha_*g^2+(C_*+1)g^{2+1/100}$.
Otherwise combine (1) with spectral rate (8).
For the smaller probability $p$, $X=\log((1-p)/p)$,
and $j=1,2$ respectively for the determinant and numerator,

$$
 c_\kappa N^{-12} u^{-3}(1+X)^{-3j/2}
     \le p\le p_-\le C_1 N^3 e^{-N\log(1+b)},\qquad
 u=\left(\frac{1+\log\beta}{\lfloor\beta^{1/12}\rfloor}\right)^{1/4}.
$$

In particular $X=O_\kappa(\log N)$ by the same result, hence

$$
 N\log(1+b)
 \le15\log N+(3j/2-1/16)\log\log N
               +\tfrac34\log\log\log N+C_\kappa .
$$

This gives $b\le C_\kappa\log(N)/N=o(g^{2+1/100})$ and
proves (2). The argument also applies if the two alternatives
occur on different subsequences. A regular zero without a
floor can have a much smaller determinant. The existence
of a regular physical trajectory remains open.

[Exact diagnostics](check_wilson_moving_exclusion_dec15.py)
test the moving coercivity, conditional costs, reciprocal
pairs, shifted determinants and exponent arithmetic.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
