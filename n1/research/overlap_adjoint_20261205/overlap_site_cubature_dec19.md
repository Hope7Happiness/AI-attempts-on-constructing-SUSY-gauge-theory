# Error bounds for the reflected five-angle integral

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14, C18. Li Botao, operator. OpenAI Codex GPT-6, analysis and computation. Use the integrand of [the mixed Hessian (3)–(4)](overlap_site_hessian_dec19.md) with the same spin trace and angle measure. The [node generator](check_overlap_site_hessian_dec19.py) and [interval arithmetic](check_overlap_site_hessian_dec19.cpp) are pinned at **cc16fe42320e14868e85753f80f551f9daeb0e95**.

## 1. A finite arithmetic certificate

For this check alone take $n_*=160$ equally spaced midpoint nodes $(2j+1)\pi/n_*$ in **every** angle. The following bounds are on the auxiliary quadrature, independently of the physical torus size. Write $Q$ for the mean of (3) on those nodes. Evaluation gives
$$
                    -600/10^6<Q<-580/10^6.                           \tag{1}
$$
Here are the details for reproducing (1). In the program $a,b,c$ are the cosines of the three spatial momenta and $d$ the cosine at the current temporal node. The stored left and right values of the Wilson scalar are $3-a-b-c-\cos u$ and $3+a-b-c-\cos v$. With $t=1-a^2$ the stored values of the longitudinal dot products before division by $\omega,\omega'$ are $a\kappa-t$ and $a\kappa'+t$. Thus the two entries called leg are $\tilde e\cdot n$ and $e\cdot d$ of the spin formula. The code uses
$$
 \xi=\frac{2(a\kappa-t)(a\kappa'+t)
      -(\kappa\kappa'-t+2-b^2-c^2+\sin u\sin v)}{\omega\omega'} .
$$
It combines the two signs of $\sin u\sin v$ with the corresponding signs in $\cos(2(v-u))$. Each spatial angle can be negated separately, the two times can be negated simultaneously, and the second and third spatial angles can be interchanged. Shifting $k_1$ by $\pi$ and interchanging $u,v$ preserves (3). These account for the factors 32 and 64 according to equality of the last two spatial cosine nodes. The code checks the exact total multiplicity $160^5$.

Machin's identity follows from the tangent addition law, with $4\arctan(1/5)-\arctan(1/239)$ in the first quadrant. Alternating rational remainders for the two arctangents, rounding to the nearest multiple of $2^{-80}$ and Taylor's formula through degree 48 give absolute error below $2^{-52}$ for sine and cosine before final rounding to multiples of $2^{-50}$. The supplied radii $2^{-50}$ cover both errors. For real centers $x,y$ and radii $r,s$, the product radius before arithmetic rounding is $(|x|+r)s+|y|r$. For a reciprocal at positive $y-s$ it is $s/[y(y-s)]$. For a square root with $y-s>0$ one may use $s/\sqrt y$ by rationalization. The program evaluates these expressions with strict binary64, round to nearest, contraction off. For center result $z$ and computed nonnegative radius $R$ it returns radius
$$
                  (R+2^{-49}|z|+2^{-900})(1+2^{-49}).
$$
In each of the nonnegative product, quotient and root radius formulas there are at most six rounding operations along any path including a rounded reciprocal or square root and the subtraction $y-s$. Each normal relative error is at most $2^{-53}$ and each denominator before inversion is checked to exceed $2^{-24}$. Thus the factor $1+2^{-49}$ covers the accumulated relative errors, including the final three positive additions and rounding of the product, since $(1-2^{-53})^{-12}<1+2^{-49}$. The $2^{-49}|z|$ covers the single center rounding. Any underflow error within a radius calculation starts below $2^{-1074}$ in absolute value and even amplification by $2^{48}$ there is covered by $2^{-900}$. Radii of computed balls are padded before the next operation. The final threshold comparisons use slack $10^{-7}$ in the mean for rounding of the endpoints and decimal thresholds. All checks are live and the sum and radius are finite.

Replay from the research directory with Python 3.13.2 and Apple clang 17.0.0 on arm64,
```sh
python3 -I -B check_overlap_site_hessian_dec19.py
```

```
count 104857600000 sum -61986651.740577832 error 0.006623629771787958
```

## 2. Contours for one varying angle

Replace the integrals by the midpoint rules one coordinate at a time, first the three spatial coordinates, then the two temporal ones. Hold the other coordinates real during each replacement. For one variable $z$ in $k$ the complex square obeys
$$
 \operatorname{Re}\omega^2
 \ge\omega(\operatorname{Re}z)^2-12(\cosh(0.34)-1)
 >\tfrac14\,\omega(\operatorname{Re}z)^2
                    \qquad(|\operatorname{Im}z|\le0.34).
$$
This uses the sum over axis pairs in Hessian §3. Use the principal branch, so $\operatorname{Re}\omega\ge1/2$. The same bound holds for $\omega'$, including a shift by $\pi$. The change of the Wilson matrix from the real argument has norm at most $e^{0.34}-1$ by the two orthogonal hopping projectors. Consequently $\|\varepsilon\|,\|\varepsilon'\|\le3$, $\|B\|\le e^{0.34}<1.41$, $|h|\ge1$. The latter norm of $B$ follows from the two spin projectors for direction one. By Hessian (2) and the six nonzero second divided differences,
$$
             \|E_{12}\|,\|E_{21}\|\le15,\qquad
             \|T_{121}\|,\|T_{212}\|\le200 .
$$
Each of the six terms costs at most $2\cdot2^3\cdot1.41^2$ from the divided difference, three projections and two vertices.

For each momentum involving this variable let $\rho$ be the sum of the other three squared momentum sines and put $\mu=\operatorname{arsinh}\sqrt\rho$. The only possible poles of $G$ come from
$$
 (\omega+\kappa)(\omega-\kappa)
               =\rho+\sin^2 z=\sin(z+\mathrm i\mu)\sin(z-\mathrm i\mu).
$$
Here $z$ can also include the shift by $\pi$. Choose one $\delta$ among $0.26,0.30,0.34$ at distance at least $0.02$ from each of the at most two values of $\mu$. On the lines at heights $\pm\delta$ the product has modulus at least $\sinh(0.26)\sinh(0.02)>1/200$. Since $|\omega|,|\kappa|<7.5$ and the norm of the spatial and temporal gamma sine sum is at most $\sqrt3+\cosh(0.34)$, the identity
$$
 G=\tfrac12\left(1-\frac{\mathrm i
          \sum_{\nu\ {\rm axes}}\gamma_\nu\sin k_\nu}{\omega+\kappa}\right)
                         \mathrm{chir}
$$
gives $\|G\|\le5000$. The same holds for $G'$. When one momentum is independent of the varying time, its real spatial midpoint grid already keeps its first angle at distance at least $\pi/160$ from zero. The real bound of Hessian §3 also costs less than 5000. The absolute value of (3) on the two lines is thus below $3\cdot10^{10}$ including the factor $|\cos(2(v-u))|\le1.25$.

## 3. Residues and the integrated error

At a true pole of $G$ the Wilson scalar must equal $-\omega$. On the stated strip this requires real part of the varying momentum zero modulo $2\pi$, with the other three principal angles all of magnitude below $0.36$. Indeed their sines have magnitudes at most $\sinh(0.34)$, and a single cosine near $-1$ would force $\kappa>0$. At the pole the sum of their cosine deficits is at most $\rho/(1+\cos(0.36))$. Thus
$$
 0.93<\omega=-\kappa\le\cosh\mu,\qquad
 \|\varepsilon\|\le1+2\sinh(0.34)/0.93<1.75,\qquad
 \|\operatorname{Res}G\|\le\frac{|\kappa|}{\cosh\mu}\le1 .
$$
For the residue use the displayed inverse, the gamma sine norm at most $2\sinh\mu$, and derivative modulus $2\sinh\mu\cosh\mu$ of the product. The case of three exactly zero angles has measure zero in the continuous variables, or is absent because of the midpoint rule.

The other momentum has its first angle shifted by $\pi$. Hence $\operatorname{Re}\kappa'>0.87$. If its variable is complex, the other three real cosine deficits there sum to at most $4.14$, allowing both the shifted angle and the independent time their full ranges. Therefore
$$
 \operatorname{Re}(\omega'^2)
   \ge\omega'(\operatorname{Re}z)^2-2(4.14)(\cosh(0.34)-1)
   >0.5\,\omega'(\operatorname{Re}z)^2.
$$
In particular $\operatorname{Re}\omega'>0.7$, $\|\varepsilon'\|\le2.05$ and $\|G'\|\le2$. These bounds also hold for an independent real momentum. No two poles coincide. It follows that $|h|\ge1.63$, both first variations have norm at most four, $\|\slashed d\|\le4.1$, and $|\xi|\le1.75\cdot4.1$ by the normalized trace of $\varepsilon\slashed d$. Formula (2) gives $\|T_{121}\|\le17$. The residue of (3) is bounded in absolute value by
$$
                     4\cdot1.25(17+2\cdot4^2)<260 .
$$
The exchanged pole uses the same bounds.

For a single coordinate the midpoint error is the sum of nonzero Fourier coefficients at multiples of 160 with alternating signs. Shifting the contour on each side gives a total line contribution at most $2(3\cdot10^{10})/(e^{160\delta}-1)$, and at most $260/(e^{160\mu}-1)$ per enclosed pole by the residue theorem and geometric summation. These statements apply off the null set just described. To integrate the pole bound, let $\theta_i$ be the other three principal angles for that pole. On its support,
$$
 \mu\ge\frac{0.34}{\sinh(0.34)}
        \frac{\sin(0.36)}{0.36}
        \left(\sum_{i\ {\rm three\ angles}}\theta_i^2\right)^{1/2}
      \ge0.54\sum_{i\ {\rm three\ angles}}|\theta_i|.
$$
The mean of $e^{-z|\theta|}$ for $z>0$ is at most $1/(\pi z)$ under either the real integral or the midpoint rule, by convexity on each half interval. The shift by $\pi$ permutes the nodes. Expand $1/(e^{160\mu}-1)$ into exponentials and apply this estimate separately on the three coordinates. Each pole costs at most $260(5/4)/(0.54\pi\cdot160)^3$ since $\sum_{k\ge1,\ {\rm series}} k^{-3}\le1+1/8+\int_2^\infty x^{-3}dx$. There are at most two poles per momentum for each of its four angles. The five line errors and sixteen pole errors give
$$
 \left|\int\text{(3)}\,\frac{d^3k\,du\,dv}{(2\pi)^5}-Q\right|
 \le\frac{3\cdot10^{11}}{e^{41.6}-1}
      +\frac{16\cdot260\cdot(5/4)}{(0.54\pi\cdot160)^3}
 <\frac{262}{10^6}.
$$
All decimal cutoffs here are rational. The elementary comparisons follow, for example, from $3.14<\pi<22/7$, the alternating sine and cosine series through degree eight with the next term, and the exponential series through degree twelve with the geometric remainder at arguments of magnitude at most one, using $e^{41.6}=(e^{0.65})^{64}$. Combining with (1) gives the claimed strict bound.

Signed by OpenAI Codex GPT-6.
