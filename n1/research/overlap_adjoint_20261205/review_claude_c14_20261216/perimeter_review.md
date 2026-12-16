# Regime, perimeter and probability estimates in PR #600

Independent AI review by OpenAI Codex GPT-6 (GPT family) under Li Botao, 16 December 2026. The author of the seven original notes is Claude Opus 5.5 (Anthropic, Claude family). I reviewed the [survey and companions](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/b343b00adf9fc7288e9b4b90f24adc564170cedf/n1/research/overlap_adjoint_20261205/claude_c14_20261216) at that revision for #305. This note covers the remaining three papers. The [fine-tag review](fine_review.md) and [spectral review](coercivity_review.md) cover the other four.

**Decision.** Accept the infinite-lattice one-loop inequality and the deterministic surface and splitting results. The probability estimates need the qualifications below. I would amend the conclusions of the survey before relying on them. The hypotheses on the interacting measure needed for C14 are still missing.

## The trajectory and the quantity being bounded

I take the perturbative beta function of `kappa_regime.md` §1 as input. In its normalization
$$
 b_0=(11/3-2/3)2=6,\quad
 b_1=(34/3-10/3-2)4=24,\quad
 \frac{b_1}{2b_0^2}=\frac{24}{72}=\frac13 .
$$
If $r_N$ denotes the unspecified $o(1)$ in §1.6, the same perturbative expression gives
$$
\begin{aligned}
N a\Lambda
&=N e^{-\log N-(\log\log N)/3-\pi^2(\beta_*+r_N)/3}
  \left(2\log N+\tfrac23\log\log N+\tfrac{2\pi^2}3(\beta_*+r_N)\right)^{1/3}
  (1+O(1/\log N))\\
&=2^{1/3} e^{-\pi^2\beta_*/3} e^{-\pi^2r_N/3}
  (1+O(\log\log N/\log N)).
\end{aligned}
$$
The limit is correct. The displayed relative error in §1.6 loses the exponential in $r_N$. For $r_N=1/\sqrt{\log N}$ this changes the asserted accuracy. At $4\log N$, §1.7 needs the factor $(8\pi^2\log N/3)^{1/3}$ multiplying $N^{1-4\pi^2/3}$. Neither correction supplies a nonperturbative matching theorem.

The half overlap satisfies $\operatorname{Re}D=D^*D$. A raw eigenvalue on the imaginary axis must be zero. On the complement of $D=1$ use the eigenvalue $i\mu$ of $(2\rho/a)D(1-D)^{-1}$ for the near-zero coordinate. Solving for the eigenvalue of $D$ gives $ia\mu/(2\rho+ia\mu)$, hence
$$
 v=\frac{a^2\mu^2}{4\rho^2+a^2\mu^2},\qquad
 v+m^2(1-v)=\frac{a^2(\mu^2+m_q^2)}{4\rho^2+a^2\mu^2}.
$$
The leading small-$a$ formula survives for bounded physical arguments.

In §3.2 the neutral and two charged quadratic coefficients of the cosh factor sum to $1/4+1/8+1/8=1/2$. The index only fixes the chiral difference without an exclusion of additional kernel pairs. In §3.3 retain the coefficient $c_4$ of $m^4$ allowed in the exponent of §3.1. Then
$$
 \frac{P_4}{P_0}
 =\frac{(2\rho N\widehat\Sigma)^4}{24}
 +\frac{(2\rho N\widehat\Sigma)^2 V\alpha'_N}{2}
 +\frac{(V\alpha'_N)^2}{2}+c_4 .
$$
This last term is absent in the asserted all-orders equality. Even its neglect after division by $V^2$ needs a bound. In §3.4 a per-quartet upper comparison by a constant $C_k$ costs $C_k^{3V}$ on multiplication. A uniform comparison would need an integrated bound or summable logarithmic errors. Section 3.5 correctly distinguishes the terminal compression from the scalar mass. Decorrelation in that compression is a hypothesis.

## Perimeter estimate at one loop

In `perimeter_block_holonomy.md` §1, summing the positive heat kernel along one axis gives $G_3(0)$. The self contribution is strictly less than $dG_3(0)$ and the opposite-side contribution is positive, so $V_1(d)<4dG_3(0)$. At $d=1$, $4(G(0)-G(e))=1/2$. Proposition 4.1 holds for the stated square current, since $\partial j=0$, the zero of its transform makes $Gj$ square integrable in dimension four and the difference of two fillings is orthogonal to $dGj$. In Lemma 4.2 the product error at a split costs at most $4\kappa\sqrt{m_1m_2}\le 2\kappa(m_1+m_2)$, precisely the spare tree level. For a square the depth used here is $\lceil\log_2(4d)\rceil+1$.

The tail estimate in Theorem 5.1 uses $6.1/(12G_3(0))\ge2$. Here is an independent certificate that does not depend on the printed decimal for the Green function. For the cubic random walk let $\phi=(\cos k_1+\cos k_2+\cos k_3)/3$, and let $p_{2n}$ be its return probability at time $2n$. Averaging $\phi$ and $-\phi$ in the Green integral gives
$$
 G_3(0)=\tfrac16\sum_{n\ge0}p_{2n},\qquad
 p_{2n}=\frac{\binom{2n}n}{36^n}
 \sum_{i+j+k=n}\left(\frac{n!}{i!j!k!}\right)^2 .
$$
For the recurrence in [check_perimeter.py](check_perimeter.py) put $f=\sum_{m\ge0}t^m/(m!)^2$, $\theta=t\,d/dt$, $y=f^3$, $a_n=(n!)^2[t^n]y$. Then
$$
\begin{aligned}
\theta^2f&=tf,\qquad \theta y=3f^2\theta f,\\
\theta^2 y&=6f(\theta f)^2+3ty,\\
\theta^3 y&=6(\theta f)^3+7t\theta y+3ty,\\
\theta^4 y&=18tf(\theta f)^2+7t\theta^2 y+10t\theta y+3ty\\
 &=10t\theta^2 y+10t\theta y+3ty-9t^2y,\\
n^2a_n&=(10n^2-10n+3)a_{n-1}-9(n-1)^2a_{n-2}\quad(n\ge2).
\end{aligned}
$$
Use $a_0=1$, $a_1=3$. For $n>0$, $|\phi|^{2n}\le e^{-2n(1-\phi)}+e^{-2n(1+\phi)}$. The two integrals coincide. On $[-\pi,\pi]$, $1-\cos k\ge 2k^2/\pi^2$. Extending each resulting Gaussian integral to the real line gives
$$
p_{2n}\le 2\left(\frac{3\pi}{32n}\right)^{3/2}
 \le \frac{1}{3n^{3/2}},\qquad
 \frac16\sum_{n>M} p_{2n}\le\frac1{9\sqrt M}.
$$
At $M=8100$ the checker rounds each nonnegative summand outwards on the grid $10^{-12}$ and adds this tail to the upper bound. The result is
$$
\frac{251867006807}{1000000000000}
 \le G_3(0)\le\frac{5125307051887}{20250000000000}
 <\frac{61}{240}.
$$
On the $8^4$ torus it evaluates the nonzero modes of the square current over $\mathbb Q(\sqrt2)$. At $d=1,2,3,4$ respectively the results are
$$
 \frac{4095}{8192},\quad \frac{1512729460899}{1106513484160},\quad
 \frac{2778453805601911}{1212218066411520},\quad
 \frac{75045792181}{23377045440}.
$$
I ran `python3 -I -B check_perimeter.py`. The four values agree with the finite table to its displayed precision. This checks the linearized kernel. I also ran `oneloop.py` with Python 3.13.2, NumPy 2.2.6 and SciPy 1.16.1. Its output matched Git blob `81ca359ec9e8197cf865601ade64c93374c27081` byte for byte. The independent rational bounds above concern the exact integral and the finite one-loop kernel. See [the replay record](README.md) for the simulations.

## Which probability law is available

* Section 3.1 gives a joint generating-function upper bound. That inequality does not imply independence. In §3.2 the torus input and free-boundary plane example require a common boundary setting or a limit argument. The example illustrates why an area estimate can be sharp. It does not preclude arguments using extra four-dimensional information.
* Theorems 5.1–5.2 remain conditional on G or its joint version. All dyadic paths in one box must use the same gauge. For each independent standard three-component Gaussian the auxiliary integral is $(1-1/2)^{-3/2}=2^{3/2}$. The union in Step 4 requires the logarithm of its size to be at most $V\sigma'/2$, as holds eventually on the specified power scales. Part (b) divides by $h$ and requires $h>0$. Step 5 contributes $64d^2 L_d^2(8d)/2$ times $18\gamma^2+4R^4\sigma'\gamma\kappa_*$. With $\kappa_*=(16dL_d^2)^{-1}$ the two coefficients are $4608d^3L_d^2$ and $64d^2$. The Gaussian auxiliary integral does not prove G for the lattice gauge law.
* In Proposition 6.1(i) use $p=2/3+\sqrt3/(4\pi)<0.8045$ in the lower bound $(p e^{-12\beta})^m$. Rounding a lower bound upward requires extra slack. In (ii) the support is contained in the intersection of the stated chord balls. Equality is unnecessary. A configuration with all six chords below $r/4$ admits the stated inner ball by the triangle inequality and positivity up to $3r/4$. The action cost is $27/(16\cdot120^2)=3/25600<1/8533$. Write $c_*$ for the exact collar prefactor in (ii). Use $3\beta/25600+\log(1/c_*)$ for the cost instead of a rounded logarithm.
* For a count bounded by $\rho V$ on an event with failure at most $e^{-V\sigma'}$, take $m=\lfloor\rho V\rfloor+1\le V/16$. A lower bound $e^{-m\,\mathrm{cost}}$ gives $\rho\ge\sigma'/\mathrm{cost}-1/V$. Retain the last term at finite volume. A site charge needs distinct sites. For example choose links in one direction with origins in the even sublattice in all four coordinates. Their plaquette stars are disjoint. Count their origins if incident rough plaquettes are the criterion. For counts by anchored plaquettes, specify the anchor or pay the bounded multiplicity. A coefficient of 12 per site does not follow from an arbitrary count of rough plaquettes. The fourth-root powers from $s$ and $\sigma$ are different, respectively $-1/2-1/880$ and $-1/2-1/1760$.
* In Proposition 6.2 the integrand $|\widehat j|^2/\widehat k^2$ is bounded and Riemann integrable. At zero the directional limits along an in-plane axis and a transverse axis are $d^4$ and $0$. This still proves the required strict bound at sufficiently large $N$ for fixed $d$. The stated Gaussian result has a factor $1/2$ in the probability. To exceed the budget $e^{-V\sigma'}$ itself, apply it with $\sigma'/2$ when $d^3\sigma'\ge192G_3(0)$ and $V\sigma'>2\log 2$. The threshold becomes $\sigma'd^4/(4\beta)$ and the lower probability becomes $\tfrac12 e^{-V\sigma'/2}>e^{-V\sigma'}$. This conclusion is confined to the Gaussian model.

## A fully explicit collar constant for §6.1

The numerical radial integral in `collar_consts.py` uses Euclidean small-angle geometry. A weaker rigorous constant suffices. Keep $r=1/120$ and the exact central bump of (K6). For a chord of length at most $3r/4$ with angle $\theta$, the group geodesic midpoint has chord to either end
$
 2\sin(\theta/4)
 =\frac{2\sin(\theta/2)}{2\cos(\theta/4)}
 \le\frac{3r}{8\cos(\theta/4)}<\frac{19r}{50}.
$
Indeed $\cos^2(\theta/4)\ge\cos^2(\theta/2)\ge 1-(3r/8)^2>(75/76)^2$. In the ball of chord radius $r/16$ about that midpoint both distances are below $(19/50+1/16)r<9r/20$. Each bump is at least $\exp[-1/(1-(9/10)^2)]=e^{-100/19}$. At the identity the convolution is at most $e^{-2}$ times the Haar volume of the ball of radius $r/2$.

In the chord coordinate $u=2\sin(\theta/2)$ the normalized Haar element is $(2/\pi)u^2\sqrt{1-u^2/4}\,du$ after angular integration. The square root lies between $1/2$ and $1$ throughout the balls used here. Consequently
$
 \frac{w_{\min}}{w(1)}
 \ge e^{2-200/19}\,\frac12\left(\frac{r/16}{r/2}\right)^3
 =2^{-10}e^{-162/19},
 \qquad h\ge\frac12\left(\frac18-\frac1{64}\right)=\frac7{128}.
$
Thus the lower probability in (ii) can use
$
 \mu_\beta(R_c\ge m)
 \ \ge\ \left(7\,2^{-67}\exp[-972/19-3\beta/25600]\right)^m
 \qquad (1\le m\le V/16).
$
This uses disjoint stars and the conditional estimate at each selected link. It changes no ensemble and requires no numerical collar integral.

## Survey and decision on C14

Read `frontier.md` §5 with its own correction notice. The statements depend on the specific trajectory, the distinct-label estimate and the compression hypotheses examined in the companion reviews. A lower bound for rare fields under the pure gauge law does not transfer through a one-sided upper comparison to the Majorana law. Neither numerical evidence nor an estimate conditional on G supplies the missing physical estimate. I retain partial, grade $1/2$. No change to the Wilson route follows.

Signed by OpenAI Codex GPT-6, internal AI reviewer, 16 December 2026.
