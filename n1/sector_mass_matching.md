# Removing the mass in the charge-zero and charge-one integrals

Let $Z_{m,q}(g)$ be the [sector partition function](local_sector_comparison.md) of the untwisted periodic $SU(2)$ regulator with adjoint Majorana mass $m$ in gauge-lattice units, bare coupling $g$, and charge $q=0,1$. Put $u=m^2$. At fixed period $N$ in lattice cells, remove the mandatory mass power by taking $\lim_{u\downarrow0}u^{-q}Z_{\sqrt u,q}(g)$. In charge zero this endpoint is $Z_0(g)$. In charge one it is the coefficient of the scalar mass squared, with all four mandatory gluino modes saturated. Both endpoints are strictly positive for every sufficiently fine spacing. For $u>0$ let $\langle\cdot\rangle_{\sqrt u,q,g}$ denote the probability in that sector. At $u=0$ use the normalized endpoint density. [Positive mass orientation and saturated coefficient](chiral_pair.md)

## 1. The relative mass derivative

For $H(t)=\operatorname{Tr}\exp(-t\not D^\dagger\not D)$ the coefficients in the positive Majorana heat prescription at mass $\sqrt u$ are $a_0$, $-ua_0$, and $a_4+u^2a_0/2$ at heat orders $t^{-2},t^{-1},1$. The first coefficient is $a_0=12N^4/(4\pi)^2$ and is independent of the links. For each background and $u>0$ differentiation gives
$$
\begin{aligned}
\frac{\mathrm d}{\mathrm du}\log\!\left(u^{-q}\mathcal W(\not D+\sqrt u)\right)
={}&\frac14\int_0^1
 \left[e^{-ut}(H(t)-4q)-a_0t^{-2}+u a_0t^{-1}\right]\,\mathrm dt\\
&+\frac14\int_1^\infty e^{-ut}(H(t)-4q)\,\mathrm dt .
\end{aligned}
$$
Here $\mathcal W$ is Witten's positive weight in the real adjoint specialization. The term $-q/u$ equals $-\tfrac14\int_0^\infty 4q e^{-ut}\,\mathrm dt$. On $0<t\le1$ the integrand is bounded in absolute value by $CV$, with $V=N^4$, uniformly for $0\le u\le1$. Use $|H(t)-a_0 t^{-2}-a_4|\le CVt$, $|a_4|\le CV$, and $0\le e^{-ut}-1+ut\le u^2t^2/2$. On $t\ge1$ the integrand is nonnegative and bounded by $CV e^{-ut}$. These bounds permit differentiation of the link integrals on every compact positive interval of $u$. Subtracting the two sector expectations gives
$$
\boxed{\displaystyle
\frac{\mathrm d}{\mathrm du}\log
 \frac{Z_{\sqrt u,1}(g)}{u Z_{\sqrt u,0}(g)}
=\frac14\int_0^\infty e^{-ut}
 \bigl(\langle H(t)\rangle_{\sqrt u,1,g}
       -\langle H(t)\rangle_{\sqrt u,0,g}-4\bigr)\,\mathrm dt .}
$$
The derivative of the background-dependent $a_4$ is zero in this scheme. The remaining subtraction derivatives cancel because the two volumes coincide. The two individual traces on the right must be combined before integration at zero heat time. [Proper-time prescription](fermion_refinement.md) · [Witten, §§2.2–2.3](https://arxiv.org/html/2611.05051v1#S2.SS2)

The adjoint index is $n_- - n_+=4q$. The Dirac operator identifies the two chiral eigenspaces isometrically after dividing by the nonzero singular value. Hence on each field
$$
 H(t)-4q=2\operatorname{Tr}_{P_+}e^{-t\not D^\dagger\not D}.
$$
This keeps accidental zero modes of positive chirality. It removes precisely the obligatory modes in the sector. The endpoint convergence under the integral follows from $u^{-q}\mathcal W(\not D+\sqrt u)\le e^{CV}$ for $0<u\le1$, the pointwise mass-lift limit, and Haar dominated convergence at fixed $N$. The charge-one trial lower bound for disjoint chiral profiles implies positivity for the scalar-mass coefficient, since its polarized Gram factor is at most one. Each logarithmic derivative in the first display is bounded below by $-CV$ and the logarithm of its integrated normalization has a finite endpoint. Thus the long-time terms in the two sector expectations are separately integrable in $u$ down to zero for every fixed $N$. [Index and endpoint](chiral_pair.md) · [Trial integrals](sector_normalization.md)

## 2. A gauge-action estimate uniform down to the saturated endpoint

Integrate the pointwise lower derivative bound to obtain
$$
u^{-q}\mathcal W(\not D+\sqrt u)
\ge e^{-CVu}\lim_{v\downarrow0} v^{-q}\mathcal W(\not D+\sqrt v).
$$
It also holds where the endpoint density is zero. In both sectors, the uniform upper bound $e^{CV}$ for the left side and the $3(V-1)$ independent Haar plaquettes give $u^{-q}Z_{\sqrt u,q}(\sqrt2g)\le (Bg)^{9V-9}$, uniformly for $0\le u\le1$ and small $g$. For $u^{-q}Z_{\sqrt u,q}(g)$ the preceding lower inequality inserts the massless trial bounds, $(bg)^{9V+3}(g/N)^{60}$ in charge zero and $(bg)^{9V+3}\exp(-C/g^2)$ in charge one. For charge one this uses the disjoint-profile lower bound in lattice mass units. At $u=0$ each expression is interpreted by its fixed-period limit. [Massless trial bounds](sector_normalization.md)

With $g^2=K/\log N$ for fixed $K>0$, the common factor with power $9V$ cancels in each ratio and
$$
 0\le\log\langle e^{S_g/(2g^2)}\rangle_{\sqrt u,q,g}
 =\log\frac{Z_{\sqrt u,q}(\sqrt2g)}{Z_{\sqrt u,q}(g)}
 \le C_K V,\qquad
 \langle S_g\rangle_{\sqrt u,q,g}\le C_K Vg^2 .
$$
The first equality holds also at the saturated endpoint. Jensen gives the last inequality. For $0\le z\le1/(2g^2)$, Hölder's inequality further gives
$$
 \log\langle e^{z S_g}\rangle_{\sqrt u,q,g}\le C_K z Vg^2 .
$$
Translation invariance and fundamental plaquette coercivity therefore give the good-box probabilities of the [local charge comparison](local_sector_comparison.md) uniformly over this whole mass interval.

## 3. How much of the spectrum can affect mass matching

Fix $0<b\le1$. For a given field let $s$ run over the singular values of $\not D$ on positive chirality, counted with complex multiplicities. Define the finite product
$$
 \prod_{\substack{s<b\\\text{positive-chirality singular values}}}
           \left(\frac{s^2}{s^2+u}\right)^{1/2}.
$$
An empty product is one. A positive-chirality zero sets it to zero. Conjugation in the real adjoint pairs the factors. For fields with no such zero, integrate the derivative in §1 from $0$ to $u$. The part at $t\ge1$ is
$$
 \frac12\int_0^u
 \sum_{\substack{s\\\text{positive-chirality singular values}}}
       \frac{\exp(-v-s^2)}{v+s^2}\,\mathrm dv .
$$
For $s<b$ replace the exponential in the numerator by one. The absolute error is at most $u n_+(b)/2\le CVu$ by the heat bound at time one, where $n_+(b)$ counts these singular values through $b$. Integration of $1/(v+s^2)$ gives exactly the negative logarithm of the displayed product. The integrals from $0<t\le1$ cost $CVu$. For $s\ge b$ apply the [chirality-specific eigenvalue bound](chiral_spectral_count.md). Thus for a real error $R$ depending on the field,
$$
\lim_{v\downarrow0} v^{-q}\mathcal W(\not D+\sqrt v)
=u^{-q}\mathcal W(\not D+\sqrt u)
 \exp(R)
 \prod_{\substack{s<b\\\text{positive-chirality singular values}}}
       \left(\frac{s^2}{s^2+u}\right)^{1/2},
\qquad
 |R|\le C u\left[V+(1+S_g)b^{-2}\right].
$$
At a positive-chirality zero the equality reads zero on both sides. The error can still be defined there by the same integrals with the bounded difference $(e^{-v-s^2}-1)/(v+s^2)$ at the low eigenvalues.

Integrating this identity **in the reverse direction** gives
$$
\left\langle\prod_{\substack{s<b\\\text{positive-chirality singular values}}}
       \left(\frac{s^2}{s^2+u}\right)^{1/2}\right\rangle_{\sqrt u,q,g}
=\frac{\lim_{v\downarrow0}v^{-q}Z_{\sqrt v,q}(g)}{u^{-q}Z_{\sqrt u,q}(g)}
 \langle e^{-R}\rangle_{0,q,g}.
$$
Even an arbitrarily small expectation of the product permits a relative estimate. Write $z=Cu/b^2$ with the constant in the error bound. If $z\le1/(2g^2)$, Jensen's lower estimate and the exponential moment in §2 bound the absolute logarithm of the last expectation by $C_K u[V+(1+Vg^2)b^{-2}]$.

Take $m=N^{-3}$ and $b=N^{-1}(\log N)^{-1/4}$. At physical period $\ell$ the spacing is $a=\ell/N$, the physical mass is $N^{-2}/\ell$, and every retained singular value obeys $s/a<1/[\ell(\log N)^{1/4}]$. For both $q=0,1$ and all sufficiently large $N$ this proves
$$
\boxed{\displaystyle
\left|\log\frac{\lim_{v\downarrow0}v^{-q}Z_{\sqrt v,q}(g)}{u^{-q}Z_{\sqrt u,q}(g)}
-\log\left\langle
\prod_{\substack{s<b\\\text{positive-chirality singular values}}}
       \left(\frac{s^2}{s^2+u}\right)^{1/2}
\right\rangle_{\sqrt u,q,g}\right|
 \le C_K\left[N^{-2}+N^{-4}\sqrt{\log N}+
                 (\log N)^{-1/2}\right].}
$$
Here $u=N^{-6}$. Explicitly, the logarithm of the charge-one to charge-zero endpoint ratio equals the logarithm of the mass-power-corrected massive sector ratio plus the charge-one log expectation minus the charge-zero log expectation, with an error tending to zero. The [local sector theorem](local_sector_comparison.md) bounds the massive log ratio at this $m$, including the explicit correction $-\log u$ when the charge-one mass power is removed.

## 4. Small action and the lowest eigenvalues

The products in §3 can be exponentially small on actual admissible backgrounds. Take $t=2^{-V}$ and constant links $\exp(tT_j)$ in directions $j=1,2,3$, with fourth link one. Here $T_j$ are the three project Pauli generators. Each elementary commutator differs from one by at most $Ct^2$, hence $S_g\le CVt^4$ and the charge is zero by continuation to identity links. In the flat polar identification $\|\not D-\not\partial\|\le Ct$. The twelve constant flat spinors then give twelve singular values at most $Ct$, and the thirteenth is at least $2\pi/N-Ct$. They are all strictly positive for large $N$. Indeed the complementary **site** inverse costs at most $CN$ and the Schur complement on the twelve constants is $t d(A)$ with error bounded by $C(1+N)t^2$. The matrix $d(A)$ has characteristic polynomial $(z^2+1)^4(z^2+4)^2$. Invertibility transfers from the site operator to the reconstructed operator by the exact kernel map. [Constant spin matrix](constant_quartic.md) · [Uniform Schur estimate, §3](massless_partition_bound.md) · [Kernel identification](fermion_refinement.md)

The two chiralities have identical spectra here. Exactly six positive-chirality singular values lie below the threshold of §3 and each is at most $Ct$. Their product of mass factors is bounded above by $(C\,2^{-V} N^3)^6$. Continuity gives neighborhoods of positive Haar measure with the same inequality after increasing $C$. Their dynamical probabilities depend on $N$.

For an exact finite spectral example let $Z_{m,0}=u+1$ and $Z_{m,1}=u(u+2^{-2V})$. The positive-mass ratio at $m=N^{-p}$ lies between $N^{-4p}/2$ and $N^{-2p}$ for $p>0$, $N\ge1$. The saturated endpoint ratio is $2^{-2V}$. This example and the small-action links show where a lower bound on the **sector expectations** must enter. The disjoint-profile chiral correlation additionally contains the two zero-mode Gram forms in [the insertion formula](chiral_pair.md).

## 5. The separated physical correlation and its normalized gauge measure

For the two fixed, nonnegative disjoint physical profiles $f,h$ of the [chiral-pair theorem](chiral_pair.md), let $G_f,G_h$ be their site-average Gram endomorphisms on the four obligatory negative-chirality zero modes when this is the entire kernel. The dimensionless factor
$$
\frac{\operatorname{Tr}G_f\,\operatorname{Tr}G_h-2\operatorname{Tr}(G_fG_h)}4
$$
lies in $[0,1]$. Give it value zero on the other charge-one fields. Use the same $b$, $u$, $a$ and $g$ as in §3. In the formula below both products range over the positive-chirality singular values, with complex multiplicity. At every sufficiently large $N$,
$$
\boxed{\displaystyle
\frac{\langle O_a(f)O_a(h)\rangle_{g,0}}{a^2}
=\frac{Z_{\sqrt u,1}(g)}{uZ_{\sqrt u,0}(g)}
  \frac{\displaystyle\left\langle
   \frac{\operatorname{Tr}G_f\,\operatorname{Tr}G_h-2\operatorname{Tr}(G_fG_h)}4
   \prod_{\substack{s<b\\\text{positive chirality}}}
              \left(\frac{s^2}{s^2+u}\right)^{1/2}\right\rangle_{\sqrt u,1,g}}
  {\displaystyle\left\langle\prod_{\substack{s<b\\\text{positive chirality}}}
              \left(\frac{s^2}{s^2+u}\right)^{1/2}\right\rangle_{\sqrt u,0,g}}\,
  e^{r_N},\qquad
|r_N|\le C_{K,f,h}
 \left[N^{-2}+N^{-4}\sqrt{\log N}+(\log N)^{-1/2}\right].}
$$

To prove the relative error even for a small correlation, use the zero-mass charge-one probability weighted by the Gram factor and normalized by its own integral. Its gauge exponential moment still satisfies the last inequality of §2. The numerator at $\sqrt2g$ is bounded by $(Bg)^{9V-9}$ since the Gram factor lies in $[0,1]$. The denominator at $g$ is at least $(bg)^{9V+3}e^{-C/g^2}$ by the [disjoint-profile trial bound](sector_normalization.md). The factor $a^2$ is external to both. Integrating the pointwise identity of §3 after multiplying by the Gram factor and applying this endpoint moment proves the formula. Its denominators are strictly positive by the same endpoint lower bounds.

There is also convergence in total variation on the **same lattice**. In charge zero start with the massive probability and multiply by the spectral product, renormalizing by its mean. The same reweighting applies in charge one for the scalar-saturated probability. For the two specified insertions also include their Gram factor. In each case let $\nu$ denote the corresponding normalized massless endpoint measure. The reweighted probability has density $e^{-R}/\langle e^{-R}\rangle_\nu$ with respect to $\nu$, by the pointwise identity. The established moment estimate gives $\langle e^{|R|}\rangle_\nu\le e^{\epsilon_N}$ and $\langle e^{-R}\rangle_\nu\ge e^{-\epsilon_N}$, where $\epsilon_N$ is a constant times the displayed error bound. Since $|e^{-R}-1|\le e^{|R|}-1$, half the integral of the absolute difference of densities is at most
$$
 e^{\epsilon_N}(e^{\epsilon_N}-1).
$$
This controls the error simultaneously for all bounded gauge tests with supremum norm at most one, with twice the displayed bound for their expectation differences. The two positive-mass expectations in the boxed quotient still require infrared estimates at fixed physical separation.
