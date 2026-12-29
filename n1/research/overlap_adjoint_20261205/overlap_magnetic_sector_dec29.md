# Original magnetic integrals and the separated two-source limit

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap, U14–U16. Li Botao, operator. OpenAI Codex GPT-6
/root, derivation and formalization, 29 December 2026 UTC.
Input [dbedf002](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/dbedf00210b0ded2e7bb918a653004dd7402f3ed).
[Lean sources and replay](MagneticSector/README.md).

## 1. The two patches at the original cutoff

Use P with magnetic seam in plane 12 and the same bare data as A in
[Pair (1)–(3)](../mass_gap_20261227/gap_twisted_pair_dec27.md).
Here $n$ is the **microscopic** side `b.side`, called $n_N$ there.
The coefficient per marked site is
$$
 \mathrm{b.mass}=a_N^4 h^{-2}
 \frac{L^{3N}}{\prod_{\substack{0\le j<N\\\mathrm{levels}}}\lambda_j}>0 .
$$
The two minus signs cancel. [FineQuotient](MagneticFine/FineQuotient.lean)
identifies `normalizedMass` with the original quotient for even $n$.
The numerator and denominator are integrated separately.

Fix [the choice $p$](NativeGrid/PatchChoice.lean) of perturbation,
loop bound and probes. The vacuum center is the identity link array.
The marked center is `reference p.s.ε n`. For the center's lifted
square bound $C/n^2$, the respective values of $C$ are zero and
$\mathrm{chartPrice}(p.s)$. On a ball of chord $\rho/n$ on every
link, replacing the four factors gives
$$
 \|1-\mathrm{coverSquare}\|\le C/n^2+4\rho/n .
$$
Take the actual occupied projection at the displaced array.
[WideBand](MagneticSector/WideBand.lean) compares its Dirac operator
with the transported width-one word at the **center**. The Wilson
sign comparison and the change of paths give, after multiplication by $n^2$,
$$
 \mathrm{meshCost}(C,\rho,n)
 =\mathrm{fineCost}\,\mathrm{uniform\_color.choose}\,C
      +\mathrm{meshSlope}\,\rho n,\qquad
 \mathrm{meshSlope}
 =4\,\mathrm{fineCost}\,\mathrm{uniform\_color.choose}+\mathrm{vacuumPath}.
$$
Take $\rho=1/M$ for a positive integer $M$ with
$$
 4\,\mathrm{flatPrice}\,\mathrm{meshSlope}/M\le1,\qquad
 128\,\mathrm{meshSlope}/M\le p.s.\varepsilon .
$$
[WideDelay](MagneticSector/WideDelay.lean) and
[WideThreshold](MagneticSector/WideThreshold.lean) give a common
depth for the flat and marked bounds and $C/n^2+4/(Mn)\le1/960$.
The choice works for all retained A periods.

For $k=Mn$, the Haar covering count per link is bounded by
$8(8k+1)^3\le5832k^3$. Thus
$$
 \mathrm{fineVolume}(M,n)=
   \left(\frac{1}{5832(Mn)^3}\right)^{4n^4}
 \le \mathrm{linkMeasure}(\mathrm{patch}).
$$
In the collar integral restrict to the ball of radius $1/960$ at
the identity. Both bump arguments have chord at most $1/480$,
so each bump is at least $e^{-2}$. With normalized Haar measure,
$$
 \mathrm{capPrice}=
 \mathrm{gaugeHaar}(\mathrm{linkBall}(1,1/960))e^{-4}>0 .
$$
By the fundamental chord square identity the full gauge weight obeys
$$
 \mathrm{twistedGauge}(\beta,A)\ge
 \left[\exp\left(\beta-\frac{\beta}{2}
        \left(\frac C{n^2}+\frac4{Mn}\right)^2\right)
        \mathrm{capPrice}\right]^{6n^4}.
$$
See [WideHaar](MagneticSector/WideHaar.lean),
[TopCollar](MagneticSector/TopCollar.lean) and
[TopGauge](MagneticSector/TopGauge.lean).

## 2. The ordered determinant

For the ordered reading $Z$ of dimension $m$, $Z.D$ is the reduced
square matrix and $Z.R$ is its output isometry. The physical projection
of the lifted inverse is $Z.R$. For an occupied column $u$ the norm
of the band Dirac action equals the norm of that projection. Apply
the complement point estimate with constant $C$ to the lifted inverse,
then sum the squared row norms over the $12n^4$ spin, color and site
slots. With $e_i$ the standard column in the ordered basis,
[TopInverse](MagneticSector/TopInverse.lean) gives
$$
 \sum_{\substack{1\le i\le m\\\mathrm{ordered\ columns}}}
 \|Z.R\,(Z.D)^{-1}e_i\|^2\le12n^4 C^2 .
$$
For $t=1/(2C)$ the scaled sum is at most $3n^4\le m$.
The exterior determinant bound applied to $t(Z.D)^{-1}$ gives
$$
 \frac{t^m}{|\det Z.D|}
 \le \exp\left(\frac12\left[
 t^2\sum_{\substack{1\le i\le m\\\mathrm{ordered\ columns}}}
 \|Z.R\,(Z.D)^{-1}e_i\|^2-m\right]\right)\le1.
$$
The paired order fixes the determinant sign. In the two patches,
[TopScale](MagneticSector/TopScale.lean) and
[WideRead](MagneticSector/WideRead.lean) give
$$
\begin{aligned}
 \mathrm{emptyRead}&\ge
 (4\,\mathrm{pointCost}(\mathrm{vacuumD}))^{-6n^4}
 =\mathrm{emptyFloor}(n),\\
 \mathrm{doubleRead}&\ge
 \frac{\mathrm{b.mass}^2}{32}
 (2\,\mathrm{complementCost}(p.D,p.s))^{-(6n^4-4)}
 =\mathrm{markedFloor}(p,n,\mathrm{b.mass}).
\end{aligned}
$$
The second bound uses the two grid probes at $0,\pi$ with $K=3^{p.j}$.
For a reading bounded below by $v$ on its patch, put the above
volume and gauge factors together as in [WideIntegral](MagneticSector/WideIntegral.lean),
$$
 \mathrm{sectorFloor}(M,n,\beta,C,v)=
 \mathrm{fineVolume}(M,n)
 \left[\exp\left(\beta-\frac{\beta}{2}
        \left(\frac C{n^2}+\frac4{Mn}\right)^2\right)
        \mathrm{capPrice}\right]^{6n^4} v .
$$
Nonnegativity outside each patch yields
$$
\begin{aligned}
 0&<\mathrm{sectorFloor}(M,n,\beta,0,\mathrm{emptyFloor}(n))
 \le\mathcal Z_P\le e^{6\beta n^4},\\
 0&<\mathrm{sectorFloor}(M,n,\beta,\mathrm{chartPrice}(p.s),
            \mathrm{markedFloor}(p,n,\mathrm{b.mass}))
 \le\mathcal Z_P(f,g).
\end{aligned}
$$
[magnetic_positive](MagneticSector/WideOriginal.lean) divides the second
lower bound by the first upper bound and proves that the imaginary
parts vanish. These bounds depend on the cutoff. They use neither
terminal coefficient prices nor an assumed lower bound for an interacting marginal.

## 3. Which configurations contribute

[PairTotal](MagneticSector/PairTotal.lean) takes `fourWeight` to be
half the real unit-pair reading at unit source weight. Wherever the
gauge density is nonzero,
$$
 0<\mathrm{fourWeight}(U)
 \ \Longleftrightarrow\
 \dim_{\mathbb C}\mathrm{periodicSpace}(U)+4=6n^4
 \quad\text{and}\quad
 \mathrm{plusRead}\big|_{\mathrm{periodicSpace}(U)}
 \text{ is injective}.
$$
The weight is at most one. On this sector every paired orthonormal
frame $u,Ju,v,Jv$ of the missing space gives
$$
 \mathrm{barePair}(f,g,c)=c^2\,\mathrm{fourWeight}(U)
                     \,\mathrm{slotPair}(f,g,u,Ju,v,Jv).
$$
In particular the last factor is $2$ at $f=g=1$. The ordered
coefficients vanish on the other sectors. For $|f|\le C$, $|g|\le R$,
$$
 |\mathrm{barePair}(f,g,c)|\le2c^2 C R\,\mathrm{fourWeight}(U),
 \qquad \mathrm{fourWeight}(U)\,\mathrm{emptyRead}(U)=0 .
$$
Thus pointwise division by the vacuum on the contributing sector
would lose the entire answer. [PairCeiling](MagneticSector/PairCeiling.lean)
and [PairPartition](MagneticSector/PairPartition.lean) give instead
$$
\begin{aligned}
 \mathrm{fourIntegral}(b)
 &=\int 2\,\mathrm{fourWeight}(U)\,\mathrm{twistedGauge}(\beta,U)
                                  \,d\mathrm{linkMeasure}(U),\\
 \mathrm{normalizedMass}(b,1,1)
 &=\frac{\mathrm{b.mass}^2\,\mathrm{fourIntegral}(b)}{\mathcal Z_P}.
\end{aligned}
$$

## 4. The ordered limit

Normalize the nonnegative symmetric pair entries by their integrated
sum `fourIntegral` to obtain `sectorLaw` on two closed unit cubes.
The other coordinate of [pairStage](MagneticSector/PairSelection.lean)
is the share
$$
 \mathrm{pairStage}(b).1=
 \frac{\mathrm{b.mass}^2\,\mathrm{fourIntegral}(b)}
 {\mathcal Z_P+\mathrm{b.mass}^2\,\mathrm{fourIntegral}(b)}\in(0,1).
$$
The two coordinates lie in a compact metrizable space. Select one
fine subsequence at all retained periods, then a period subsequence.
For the resulting `SectorLimits` $L$, $L.\mathrm{out}.1$ is the limiting
share and $L.\mathrm{law}$ the limiting probability measure.
Here and below `inOrder` means eventually in the outer index and
then eventually in the fine index, with the latter threshold allowed
to depend on the former.

If $L.\mathrm{out}.1<1$, [all_pair_limits](MagneticSector/PairDichotomy.lean)
gives simultaneously for all continuous real profiles
$$
 \lim_{\mathrm{inOrder}}\frac{\mathcal Z_P(f,g)}{\mathcal Z_P}
 =\frac{L.\mathrm{out}.1}{1-L.\mathrm{out}.1}
   \int f(x)g(y)\,dL.\mathrm{law}(x,y).
$$
If $L.\mathrm{out}.1=1$, the unit-pair quotient tends to $+\infty$.
This alternative concerns the unit test, which includes the diagonal.

## 5. Variance within each configuration

Write $\mathrm{configurationPair}(U,f,g)$ for the real pair at unit
source weight. Center $f$ by subtracting
$\mathrm{configurationPair}(U,f,1)/\mathrm{configurationPair}(U,1,1)$
on the contributing sector. At zero weight all readings vanish.
The paired frame formula gives
$$
 \mathrm{configurationPair}(U,1,1)\,\mathrm{configurationPair}(U,f,f)
 \le \mathrm{configurationPair}(U,f,1)^2 .
$$
Indeed the difference is $\mathrm{fourWeight}(U)^2$ times the
squared difference of the two diagonal weights plus the two
squared cross norms with coefficient four. For the centered test
the equal-profile reading is therefore nonpositive. Expanding
$(f(x)-f(y))^2$ against the pair entries yields twice the centered
second moment minus twice this equal-profile reading. The upper
bound follows from $(r-s)^2\le2r^2+2s^2$. After integration,
[PairMoment](MagneticSector/PairMoment.lean) gives
$$
 2\,\mathrm{meanVariance}(b,f)
 \le\int(f(x)-f(y))^2\,d\mathrm{sectorLaw}(b)
 \le4\,\mathrm{meanVariance}(b,f).
$$
The centering precedes gauge averaging.

The eight functions $\cos(2\pi x^i),\sin(2\pi x^i)$, one pair for
each coordinate, separate points modulo periods. Their nonzero
difference sets cover exactly the off-diagonal set on the torus.
If this set has positive limiting measure, a support point admits
arbitrarily small disjoint periodic bump neighborhoods with positive
pair integral. Conversely any positive separated integral charges
this set. See [PairCoordinates](MagneticSector/PairCoordinates.lean)
and [PairWitness](MagneticSector/PairWitness.lean).

Consequently, **under an eventual finite upper bound on the unit
quotient**, [separated_criterion](MagneticSector/PairCriterion.lean)
proves equivalence between a strictly positive finite ordered limit
for some separated nonnegative smooth periodic tests and the conjunction
$$
 \exists r>0,\quad
 \mathrm{normalizedMass}(b,1,1)\ge r\ \text{eventually},
 \qquad
 \exists i,s,\ c>0,\quad
 \mathrm{meanVariance}(b,\mathrm{circleMode}(i,s))\ge c\
 \text{eventually}.
$$
Section 2 supplies strict finite positivity. Uniform estimates in
this criterion, localization to the required common short chart,
the actual interacting history bounds of Pair and the physical
vacuum-sector mass gap remain separate obligations.
