# Necessary Taylor orders at one positive physical mass

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), task __overlap-adjoint-20261205__, C08/C14. Li Botao, operator. Input main __8408c0c69635077bbb1c821aaf0d7ac04d40799b__. The [one-mass reconstruction](physical_mass_insertion_reconstruction.md) uses ordinary derivatives in the bare mass. We compute a necessary order for this rule on the actual integrated vacuum and positive terminal top. The charge contact and massless normalization are those of that proof.

### The hard quartets on the original gauge law

Use the thermal sequence $N=32\cdot3^n$, $V=N^4$, $\beta=3\log N/\pi^2$ and physical mass $\mu>0$, with bare mass $s=\mu/N$. For the massless overlap $D$, a nonreal conjugate pair supplies one quartet for each pair of independent equal-eigenvalue spinors. Its squared singular value $u$ contributes $u+(1-u)m^2$ to the [vacuum Pfaffian at bare mass $m$](spectral_mass.md). Eigenvalue one contributes no mass dependence. On the support of the original massless vacuum law $p_0\,d\mu_\beta/Z_0$, there are no kernel factors. Keep only the quartets with $\sqrt u\ge\eta=\beta^{-1/30}$. The corresponding product divided by its value at zero mass, evaluated at $m=s$, is $\prod_i(1+w_i)$, with $w_i=s^2(1-u_i)/u_i$ and $i$ counting the retained quartets. Denote their sum by $W$. If $A(p)$ is the [squared free overlap singular value](free_anchor.md), put
$$
 \alpha=3\mu^2\int_{[-\pi,\pi]^4}\frac{1-A(p)}{A(p)}
                         \frac{d^4p}{(2\pi)^4}.                         \tag{1}
$$
It is positive and finite by the quadratic zero at the origin and the open set $0<A<1$. On the retained [Wilson action shell](massless_source_action_range.md), $W/N^2$ tends uniformly to $\alpha$. To see this, apply [the singular-value transport inequality (1)](bulk_spectral_limit.md) with box side a power of three of order $\beta^{1/4}$ to $f(v)=\max(v,\eta)^{-2}-1$. Its Lipschitz constant is $2\eta^{-3}$, so the error is at most $C\eta^{-3}(\beta^{-1/4}+N^{-1})$. Removing the capped entries below $\eta$ costs at most $C\eta^{-2}(\eta^4+N^{-4}+\beta^{-1})$ by [the on-shell count](plaquette_low_mode_count.md). The free cap costs at most $C\eta^2$ by the four-dimensional free count. Each nontrivial retained factor uses four singular slots and the full trace has $12V$ slots, giving the factor three in (1). Everywhere $W\le3\mu^2 N^2\eta^{-2}$ and $\max_i w_i\le s^2\eta^{-2}$, while the massless vacuum probability of the discarded shell is at most $2e^{-2V}$.

### The Taylor remainder

Let $q=1$ for Taylor expansion in $x=m^2$ at $x=s^2$ and $q=2$ for Taylor expansion in $m$ at $s$. In either variable use the ordinary order-$h$ Taylor sum evaluated at zero. A product term of mass degree $2k$ gives a monomial of degree $qk$ in the chosen variable. Its signed remainder (Taylor sum minus constant endpoint, multiplied by $(-1)^h$) is zero for $qk\le h$ and has coefficient $\binom{qk-1}{h}$ otherwise. Indeed it is the partial alternating binomial sum from order zero to $h$. Thus the nonnegative hard-product remainder in hard massless units is
$$
 R_h=\sum_{\substack{k\ge1\\\mathrm{quartets\ selected}}}
        \binom{qk-1}{h}e_k(w).
 \tag{2}
$$
Here $e_k(w)$ is the sum of products over unordered sets of $k$ distinct retained quartet weights. The binomial is zero if its upper argument is smaller than $h$.

Take $h/N^2\longrightarrow\gamma>0$. Let $t>0$ be the unique solution of $\gamma=q\alpha t(1+t)^{q-1}$. Then with the original vacuum expectation $\langle\cdot\rangle_0$,
$$
 \lim_{N\to\infty}\frac{\log\langle R_h\rangle_0}{N^2}
       =\alpha(1+t)^q-\gamma\log t .                                 \tag{3}
$$
For every field and $t>0$, $\binom{qk-1}{h}t^h\le(1+t)^{qk}$. Hence $R_h\le t^{-h}\exp[W(1+t)^q]$. On the shell this gives the upper rate in (3). Off the shell the deterministic bound on $W$ leaves the logarithm of its integrated contribution at most $-2V+C_t N^2\eta^{-2}+O(h)$, negligible even when (3) is negative.

For the lower bound retain $k=\lfloor \alpha(1+t)^q N^2\rfloor$. On the shell $W\ge\alpha N^2/2$ eventually. Sampling $k$ times independently from the weights $w_i/W$ gives
$$
 \frac{k!\,e_k(w)}{W^k}
 \ \ge\prod_{j=0}^{k-1}\left(1-\frac{j\max_i w_i}{W}\right)
 \ \ge\exp[-C_t k^2\max_i w_i/W].
$$
The product runs over previous draws. Its logarithmic loss is at most $C_t\eta^{-2}=o(N^2)$ uniformly there. Write $v=\alpha(1+t)^q$. Then $qv>\gamma$ and $h/(qk)\to t/(1+t)$. Using $\log(k!)=k\log k-k+O(\log(k+1))$ in $W^k/k!$ and in the binomial in (2), the lower logarithm divided by $N^2$ tends to
$$
 v[1+\log(\alpha/v)]
 +qv\log(qv)-\gamma\log\gamma-(qv-\gamma)\log(qv-\gamma)
 =v-\gamma\log t .
$$
Indeed the last three terms equal $qv\log(1+t)-\gamma\log t$. The shell has probability tending to one, which gives (3). If $h/N^2\to0$, the bound with $t$ fixed followed by $t\downarrow0$ gives the upper rate $\alpha$. For the lower bound take $k=\lfloor\alpha N^2\rfloor$ and use $\binom{qk-1}{h}\ge1$. Thus the hard error already grows exponentially for bounded or subquadratic order.

### Transfer to the vacuum and terminal source

The rate in (3) vanishes when $q t\log t=1+t$. The equation has exactly one root $t>1$ since the rate as a function of $\gamma$ has derivative $-\log t$, starts at $\alpha$ and tends to minus infinity. Below the critical order per $N^2$, namely $q\alpha t(1+t)^{q-1}$ at that root, the hard remainder grows exponentially. Above it the hard remainder decays exponentially. The rate alone makes no assertion at equality.

The vacuum polynomial has nonnegative coefficients in $x$ on every field, including charged fields by [untwisted mass parity](mass_even_gauge_calibration.md). On invertible fields its product contains the hard product times $p_0$ and soft factors $1+m^2(1-u)/u$, all with nonnegative coefficients. By (2) the normalized integrated signed vacuum remainder at order $h$ dominates $\langle R_h\rangle_0$. Fields with $p_0=0$ also have a nonnegative signed remainder without any division. The same lower rate consequently holds for the full vacuum below threshold, in both variables.

For the original terminal top $T_b(m)$ keep physical width $b=N/32$, fixed complex rank $r=12\cdot32^4$, contact $c_b=(1-b^{-1})/2$ and $t_b=(bc_b)^{-1}$. At each field its [occupation polynomial (3)](physical_mass_insertion_reconstruction.md) is the expectation of
$$
 c_b^{r/2}(1+t_b)^{r/2-K_{\rm in}}\,
 m^{K_{\rm out}}(m+t_b)^{K_{\rm in}},
$$
where $K_{\rm in},K_{\rm out}$ count the terminal and exterior mismatches in the same occupation. Setting $t_b=0$ inside this expression gives $c_b^{r/2}$ times the vacuum polynomial because it puts mass $m$ on every line. Since $K_{\rm in}\le r/2$, the displayed expression dominates that specialization coefficient by coefficient. Thus the signed remainder of the unmodified top in $m$, or of its even part in $x$, integrated in units of $Z_0$, is at least $c_b^{r/2}\langle R_h\rangle_0$. The prefactor has logarithm bounded independently of $N$. For every strictly subcritical limiting order the actual errors in these undivided readings therefore diverge. A ratio of two truncated readings can have additional cancellations. An upper bound on the full source, or on the covariance of those two errors, remains open.

### Any choice of positive physical interpolation masses

Fix $h+1$ positive interpolation nodes, counting repetitions. For $q=1$ use squared masses $y_j=m_j^2$ and the even part of a physical reading. For $q=2$ use masses $y_j=m_j$ and the original reading. Repeated nodes prescribe successive derivatives in the chosen variable. Let $I_h F(0)$ be the value at zero of the degree-at-most-$h$ polynomial matching the specified data of $F$. For a monomial $F(y)=y^d$ with $d>h$ the exact signed endpoint error is
$$
 (-1)^h I_h F(0)=
 \left(\prod_{j=0}^{h} y_j\right)
 \sum_{\substack{a_0+\cdots+a_h=d-h-1\\a_j\ge0\ {\rm multiplicities}}}
       y_0^{a_0}\cdots y_h^{a_h}.                                      \tag{4}
$$
For proof let $\omega(y)=\prod_{j=0}^h(y-y_j)$ and take a formal series variable $z$. The polynomial in $y$
$$
 \frac{1-\omega(y)z^{h+1}/\prod_{j=0}^h(1-y_j z)}{1-yz}
$$
has degree at most $h$ since the numerator vanishes at $y=1/z$. Its difference from $(1-yz)^{-1}$ is divisible by $\omega(y)$ in formal power series. Its coefficient of $z^d$ is therefore precisely the interpolant of $y^d$, including all derivative conditions at repeated nodes. At $y=0$ the coefficient at $d>h$ is (4); all lower degrees are exact. Taking every node equal to $y_*$ gives $\binom{d-1}{h}y_*^d$. Formula (4) is increasing in each positive coordinate. Consequently the signed endpoint error of **every nonnegative-coefficient polynomial** lies between the signed Taylor errors at the least and greatest nodes, pointwise. This comparison holds also for unequal multiplicities, and if the nodes on a field are chosen from that field's data.

Suppose all physical masses $Nm_j$ lie in a fixed interval $[\mu_0,\mu_1]$ with $\mu_0>0$. For the undivided vacuum and top, (3) at $\mu=\mu_0$ is a lower exponential rate in the original vacuum units for every such order-$h$ interpolation; for the squared-mass version take the even top. At each cutoff its smallest signed error among these rules is attained by taking all $h+1$ multiplicities at the lowest mass. For distinct masses alone this is the infimum, by continuity of (4) as all nodes approach the lower endpoint if $\mu_1>\mu_0$. The same extremal rule gives the sharp (3) on the hard product. Exact data are assumed in this comparison. The derivative-free fixed-band interpolation in [the positive-mass source proof](positive_mass_source_interpolation.md) also includes the conditioning of its weights. The bound here applies to the unique polynomial-exact degree-$h$ interpolant using $h+1$ scalar constraints; algorithms accessing the gauge field, using nonlinear ratios or using more data under different exactness conditions have separate error laws.

There is a stronger bound when a few nodes approach zero. In the sum in (4) the average exponent on any one node is $(d-h-1)/(h+1)$ by permutation symmetry. The arithmetic-geometric mean inequality gives
$$
 (-1)^h I_h(y^d)(0)\ \ge\
 \binom{d-1}{h}\left(\prod_{j=0}^{h}y_j\right)^{d/(h+1)}
 \qquad(d>h).                                                         \tag{5}
$$
Thus the Taylor error at the geometric mean of the nodes is a lower bound, coefficient by coefficient. In physical units this means the geometric mean of the masses for either $q$. It suffices that this mean tends to a positive value. In the proof of (3) the estimates on $W$ and $\max_i w_i$ hold uniformly when $\mu$ tends to that value.

For example, use the squared-mass Lobatto nodes of the [bounded-weight reconstruction](positive_mass_source_interpolation.md). In physical squared-mass units they are $(\mu_1^2+\mu_0^2)/2+(\mu_1^2-\mu_0^2)\cos(j\pi/h)/2$, $0\le j\le h$. Their product equals
$$
 \mu_0\mu_1\left[
   \left(\frac{\mu_1+\mu_0}{2}\right)^{2h}
  -\left(\frac{\mu_1-\mu_0}{2}\right)^{2h}\right].
$$
Indeed each node equals $|a+d\,e^{ij\pi/h}|^2$ with $a=(\mu_1+\mu_0)/2$ and $d=(\mu_1-\mu_0)/2$. In the product over all $2h$ roots of unity the conjugate pairs supply the interior factors once and the two real roots supply $\mu_0\mu_1$. Multiplication by another $\mu_0\mu_1$ gives the displayed product over the $h+1$ squared moduli. Taking $\mu_0=\mu_1/(h+1)$ gives $(d/a)^{2h}=[h/(h+2)]^{2h}\to e^{-4}$ as $h\to\infty$. The geometric mean of the physical masses consequently tends to $\mu_1/2$, even though the smallest tends to zero. Thus the bounded total absolute interpolation weight in this case still permits exponentially growing raw errors for every strictly subcritical order from (3) with $q=1$, $\mu=\mu_1/2$. This estimate concerns the vacuum and even top in their original massless vacuum units.

Signed by OpenAI Codex.
