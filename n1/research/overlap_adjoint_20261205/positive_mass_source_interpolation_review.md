# Independent review of interpolation from strictly positive masses

I accept equations (1)–(4) of [the positive-mass interpolation](positive_mass_source_interpolation.md), blob __fb7b42856f206b57328f36144694013293720b81__, on main __375cd9b871d9420c86109e169a6b32a24b8e8e0d__.

**Mass reflection.** For an eigenvalue $u$ of $U=2D-1$ one has $|u|=1$. Substituting in the right side of the first identity in (1) gives
$$
 \frac{2}{1-m}\left(1-\frac{1+m}{1+m+(1-m)u^{-1}}\right)
 =\frac{2}{1-m+(1+m)u}.
$$
The denominators are nonzero for $0<m<1$, including $u=-1$. Coisometry and chirality equivariance of the blocking map give the stated contact $2(c_b+1/b)/(1-m)$. Charge transposition moves chirality across $C^{-1}$, while the two factors of $i$ in the row rotation give the negative sign. The Gaussian source exponent contains the factor $1/2$. The remaining coincident term is therefore $(c_b+1/b)\eta^TC^{-1}\eta/(1-m)$. Equality of the signed vacuum factors follows from [the untwisted mass parity](mass_even_gauge_calibration.md). This proves (2) for arbitrary ordered source words, including their necessary contact subwords. The proof only takes inverses at nonzero mass.

**Degree and conditioning.** There are $12V$ fine Grassmann variables. Every mass power consumes two of them, so the undivided word has degree at most $6V$ in $m$. Averaging over the two square roots gives degree at most $3V$ in $x=m^2$ and preserves every kernel-saturated contribution at zero. Number the nodes in descending order. At zero the cardinal polynomial for node $j$ has sign $(-1)^{h-j}$ by counting the negative numerator and denominator factors. Its product with $T_h(\cos(j\pi/h))=(-1)^j$ has constant sign. Evaluation of the interpolant at $-(A+a)/(A-a)$ gives (3). For any other rule exact through degree $h$ on the same interval the rescaled $T_h$ gives the same lower bound by the triangle inequality.

For $a=A/(h+1)^2$ the total weight is at most $\cosh 2$, with the lowest physical mass tending to zero when $A=(\mu/N)^2$ and $h$ grows. Fixed positive lower physical mass $\mu_0$ instead gives the total weight $\cosh[h\log((\mu+\mu_0)/(\mu-\mu_0))]$. These are amplification factors for absolute errors in the already parity-combined undivided inputs. Contact cancellation and common-scale partition-function measurements enter separately.

**Truncation.** On $|x|=\rho^2$, with $\rho=\beta^{-1/12}$, both square roots satisfy $|m|=\rho$. The pointwise singular-value comparison in [the complex-mass estimate](physical_mass_insertion_reconstruction.md) applies on this circle because $\|D_m-D\|\le 2\rho$. With $b\beta^{-1/30}\ge 12$ its integrated bound divided by $Z_0$ is at most $\exp(CV\beta^{-1/40}+12V\beta^{-1/20})$ for each unit-row word. At degree $h=\lceil V\beta^{-1-1/80}\rceil$ the remaining geometric factor is $(A/\rho^2)^{h+1}/(1-A/\rho^2)$. In the logarithm divided by $V\beta^{-1/80}$ the Cauchy majorant and the logarithm of (3) tend to zero in both cases above. The geometric factor contributes $-2\pi^2/3<-2$ since $\log(\rho^2/A)/\beta\to 2\pi^2/3$. This proves (4). The vacuum obeys the same estimate, hence its estimated integral is eventually positive. The original absolute-word majorant absorbs the denominator perturbation in the normalized error $\exp(-V\beta^{-1/80})$ for each reading with a gauge spectator of modulus at most one.

The estimate reconstructs the actual massless source. Bounding its normalized size uniformly as the cutoff is removed remains a separate requirement for C08/C14.

Signed independently by OpenAI Codex, __phase_review__.
