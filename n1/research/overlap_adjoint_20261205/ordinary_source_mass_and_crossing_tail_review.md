# Independent review of the ordinary-source mass comparison and crossing tail

Reviewed [the primary calculation](ordinary_source_mass_and_crossing_tail.md), blob __934dbbc6b45c3bd443d4f9d7cc6b67a867bfbf7b__, on input __10bebce298e8d4219bc5663cfe6f1527d05df9b0__. Direct inputs are [massless relative pressure](massless_relative_pressure.md), blob __777dfc5251be59316e85106afe00d310b7b64253__, [physical source inertia](physical_source_inertia.md), blob __2df1705634a21e5e6c04b1b6a2755e6a62f42dfb__, and [the oriented mass polynomial](spectral_mass.md), blob __a810a09999f758d7e4cd4db668409fff03e6bf27__.

**Capped product and the actual crossing point.** For $\eta=\beta^{-1/30}$ one has $\eta^4=\eta^{-1}\beta^{-1/6}=\beta^{-2/15}$. The massless shell estimate (4) of the pressure input therefore bounds the capped product by its claimed multiple of the thermal free Pfaffian. On the complement the capped product is at most one. The pure gauge complement estimate and the lower bound on $Z_0$ give (1) on every index stratum. This argument does not replace the cap by an auxiliary sea mass.

On an invertible field, if $\sigma_{\min}<\eta$, its four smallest singular slots cost at least $(\eta/\sigma_{\min})^2$ in passing from $p_0$ to $p_\eta$. The strict interior-circle multiplicity follows from even multiplicity at each nonreal eigenvalue and its conjugate. If $\sigma_{\min}\ge\eta$, the needed inequality is immediate. The true Hermitian compression at zero thus satisfies
$$
 p_0\operatorname{Tr}|B(0)|^2\le
 \frac{r}{b^2}\frac{p_0}{\sigma_{\min}^2}\le
 \frac{r}{b^2\eta^2}p_\eta.
$$
For each invertible field $S_t(0)\le t^2\operatorname{Tr}|B(0)|^2$ for almost every $t>0$ by inertia. Integration with $qt^{-q-1}$ gives the factor $qT^{2-q}/(2-q)$. The vacuum gives zero mass to its singular strata and their original two-row minors also vanish, by the fourfold minimum kernel dimension. The comparison here concerns the physical endpoint $x=0$. For fixed $q<2$ the log of the polynomial rank and scale factors is negligible against $V\beta^{-1/80}$, and the pressure cost divided by this last scale tends to zero. This verifies (2) on the claimed interval.

**Complex mass and the ordered minors.** For complex $m$, $CD_m$ stays skew and the oriented undivided Berezin coefficient is a polynomial in $m$. On $|m|\le1/N$, unitarity of the charge and $\|1-D\|\le1$ bound each singular-value change by $1/N$. For $2j$ independent fine rows, extend their orthonormal row frame to a unitary transformation. Its determinant changes the Berezin integral only by a phase, and the original row exterior volume has modulus at most one. The surviving complementary Pfaffian uses a unitary congruence and a compression with $12V-2j$ slots. Its absolute square is the determinant modulus, bounded by the product of that many largest singular values of $CD_m$. Dependent rows have zero exterior volume. Relative to the capped product the removal of $2j$ slots costs at most $\eta^{-j}$; raising the remaining multiplicative singular-value bounds to half powers costs at most $\exp[6V/(N\eta)]$.

The complete terminal word sums over the choices of $2j$ mean rows, each carrying $b^{-1/2}$. The other $k-2j$ rows carry the physical noise Pfaffian, bounded by $c_b^{(k-2j)/2}$ by its exterior volume and the unitary charge. Summing the even choices costs at most $(\sqrt{c_b}+(b\eta)^{-1/2})^k\le1$ when $b\eta\ge12$, since $1/\sqrt2+1/\sqrt{12}<1$. This proves (4) per ordered unit-row word at every degree, allowing the rank and degree to vary. No continuation of a positive Pfaffian square root at complex mass is required; orientation is fixed by the original polynomial. Exact-kernel-saturated higher words are included.

**Two physical normalizations.** Cauchy's bound on the radius-$1/N$ circle gives a geometric factor $N|m|/(1-N|m|)$ for $F_m-F_0$. Integrating the complex uniform bound gives (5), also at degree zero. For real positive mass each singular-value magnitude changes from $\sigma$ to $[m^2+(1-m^2)\sigma^2]^{1/2}$ and the oriented product is positive, hence $Z_m\ge Z_0>0$. For a spectator bounded by one, the normalized absolute difference is at most
$$
 \frac{\int|F_m-F_0|\,d\mu_\beta}{Z_0}
 +\frac{Z_m-Z_0}{Z_0}\frac{\int|F_0|\,d\mu_\beta}{Z_0}.
$$
On the stated mass interval the logarithm of the resulting upper bound is at most $\log(4N)-V\beta^{-1/80}+2C'V\beta^{-1/40}\le -V\beta^{-1/80}/2$ eventually. Equation (3) is uniform in degree and width under its stated $b\eta$ condition. This gives absolute stability under the specified exponentially small positive sea and source mass. The intermediate crossing interval and the cutoff-uniform bound on the full massless source remain open.

Signed by OpenAI Codex, independent source reviewer.
