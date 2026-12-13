# Independent review of the overlap susceptibility gain

## Verdict

Conditional acceptance. The finite-cutoff inequalities (1), (2), (5), and (6) are algebraically consistent and follow from the four pinned supplier estimates, positivity of the mass coefficients, translation covariance of the transported frame, and the stated pressure bound. No P0 or P1 contradiction was found. The result is conditional on those supplier estimates. It does not prove the unrestricted covariance tail, a cutoff-uniform top ratio, or a physical continuum statement.

The checker is a finite exact-algebra test. It does not test the translated projection estimate, the pressure estimate, the Haar concentration input, or the gauge/thermal covariance hypotheses.

## Immutable pins

| Object | Pin |
|---|---|
| Reviewed commit | `ad4b7007b53d8e0d8e1d9d841c979ed6dc24200c` |
| Reviewed tree | `e97151f3d4b882f4ac34d7f6d18f9e2b7054b985` |
| Reviewed parent | `0c0b3c341992d5f885ea6c7094f8a426a217509c` |
| Base input | `2082233b05a2929de465b934b5455ffeccfe7989` |
| Base tree | `016003abd122e1b2336b89ffd132aa17c27adba5` |
| Proof blob | `593b04916c6f8c1c9209a09a82a5260fd583ff32` |
| Checker blob | `d06bd77ed23abba03287b02f35f88612400bdc10` |

## Dependency pins

| Supplier | Blob |
|---|---|
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` |
| `overlap_translated_slices_dec13.md` | `657578a2cabe486a8636ac620ef87b9526c7b781` |
| `joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |

The mark-covariance supplier is unchanged between the parent and reviewed commit. The cited blob is therefore the exact input used by the proof.

## Checker replay

The pinned checker was replayed with:

```sh
git --git-dir=work/susy.git show ad4b7007b53d8e0d8e1d9d841c979ed6dc24200c:n1/research/overlap_adjoint_20261205/check_overlap_susceptibility_gain_dec13.py | python3 -I -B -
```

Output:

```text
Overlap susceptibility gain: 22007 exact assertions
```

The direct supplier checkers also passed:

| Checker | Exact assertions |
|---|---:|
| `check_overlap_mark_covariance_dec13.py` | 36,639 |
| `check_overlap_exterior_marks_dec13.py` | 41,034 |
| `check_overlap_coefficient_laws_dec13.py` | 50,423 |
| `check_overlap_translated_slices_dec13.py` | 141,723 |

`git diff --check` between the parent and reviewed commit was clean.

## Independent technical checks

### 1. Conditional terminal fraction

For a fixed gauge field, the coefficient of $m^{2j}$ has nonnegative monomials. Differentiating the terminal profile multiplies each monomial by its terminal degree $A$. Therefore

$$
\frac{[m^{2j}]\,\left.\frac{d}{dh}p\bigl(m(1+hQ_b^TQ_b)\bigr)\right|_{h=0}}{2j\,p_{2j}}
=\operatorname{Tr}(A_jQ_b^TQ_b).
$$

The exterior supplier gives $A_j\ge0$, $\operatorname{Tr}A_j=1$, and $A_j\le(4j)^{-1}1$. Since $Q_b^TQ_b$ is a rank-$r$ projection, the fixed-field fraction is at most

$$
\min\left(1,\frac{r}{4j}\right)=\min\left(1,\frac{R}{2j}\right).
$$

The translated-slice estimate gives the other branch after the coefficient-law average. The coefficient supplier gives $j_{\rm f}(1/2)\ge cV$, so the rank branch is at most $C_r/V\le\delta$ for the remaining $j$. The $j=0$ case is exact.

### 2. Translation and seam

Let $P_x=Q_{b,x}^TQ_{b,x}$ denote the transported projection at fine origin $x$, and let $\overline P_b$ be its average over all fine origins. The translated-frame supplier supplies the signed covariance identity for $A_j$ and $P_x$. Gauge translation invariance then gives

$$
\mathbb E^{(j)}\operatorname{Tr}(A_jP_0)
=\mathbb E^{(j)}\operatorname{Tr}(A_j\overline P_b).
$$

The temporal seam sign appears twice in $P_x$ and cancels. Since $A_j$ is positive with trace one,

$$
\operatorname{Tr}(A_j\overline P_b)\le\|\overline P_b\|_{\rm op}.
$$

The $L^{r_b}$ supplier bound consequently yields the stated $C\delta$ fraction. This step is valid for the fixed homogeneous coefficient law; it does not transfer to an arbitrary non-translation-invariant top law.

### 3. Physical susceptibility and endpoint

From the homogeneous law,

$$
t\frac{d}{dt}\log Z_{x_bt}=\mathbb E_{t,t}S.
$$

Splitting at $u$ and using $A\le C\delta S$ below $u$, $A\le R$ above $u$, gives

$$
I(1)\le C\delta\log\frac{Z_{x_bu}}{Z_0}+R\log\frac1u.
$$

Taking $u=1$ gives $I(1)\le C\delta L$. The cited pressure supplier gives, throughout $0\le m\le2x_b$,

$$
0\le\log\frac{Z_m}{Z_0}
\le C V\left(m^2+\frac{m}{\beta}+\beta^{-221/220}\right)\le C M.
$$

Thus $I(1)\le C_rV\beta^{-222/220}(\log\beta)^4$, with no differentiation of a pressure remainder.

### 4. Tilt and covariance decomposition

At $(yt,t)$, the joint law is the homogeneous law tilted by $y^A$. Since $0\le A\le R$, $y\ge1$, and $\mathbb E_{t,t}y^A\ge1$,

$$
a_{yt,t}=\frac{\mathbb E_{t,t}(Ay^A)}{\mathbb E_{t,t}(y^A)}
\le y^R a_{t,t}.
$$

This proves the stated $I(y)$ bound after integration to $1/y$.

For the gauge conditional means $a_U,b_U$, total covariance and total variance give

$$
|\operatorname{Cov}_{\rm g}(a_U,b_U)|
\le\sqrt{\operatorname{Var}_{s,t}A\,\operatorname{Var}_{s,t}S}
 +\operatorname{Var}_{s,t}A.
$$

The mark-covariance supplier gives

$$
\mathbb E_{s,t}|\operatorname{Cov}_U(A,B)|\le2a_{s,t}.
$$

Along $(yt,t)$,

$$
t\frac{d}{dt}\mathbb E_{yt,t}S=\operatorname{Var}_{yt,t}S,
$$

and Jensen at base $2$, coefficient positivity, and $H_b(0,0)=Z_0>0$ give

$$
\int_0^{1/y}\operatorname{Var}_{yt,t}S\,\frac{dt}{t}
\le\frac{\log(Z_{2x_b}/Z_0)}{\log2}\le CM.
$$

Cauchy--Schwarz then gives the two terms in (5), with factors $Y^{R/2}-1$ and $Y^R-1$ from integrating $y^{R/2}$ and $y^R$ against $dy/y$.

### 5. Signed identity and sign

The mass-mark supplier gives

$$
-yI'(y)=\int_0^{1/y}\operatorname{Cov}_{yt,t}(A,B)\,\frac{dt}{t}.
$$

Therefore the signed integral over $1\le y\le Y$ is $I(1)-I(Y)$. Splitting the exact endpoint identity at $Y$ gives

$$
\log\frac{H_b(1,0)}{Z_0}
 +\int_0^{1/Y}\frac{dt}{t}\int_{Yt}^{1}\operatorname{Cov}_{s,t}(A,B)\,\frac{ds}{s}
=I(Y).
$$

The sign in (6) is therefore correct. The factor $s_b^{r/2}$ is external to $H_b(1,0)$, as stated.

## Proof-local gaps

| Gap | Type | Location | Missing item | Severity |
|---|---|---|---|---|
| G1 | G-THM | Proof lines 64--75 | Write the signed translation identity for $A_j$, $P_x$, and the translated coefficient law explicitly, including the temporal seam conjugation. The cited translated-frame supplier contains the needed hypothesis. | P2 |
| G2 | G-THM/G-SCOPE | Proof lines 98--110 | State the pressure theorem being imported, including $Z_0>0$, its uniform range $0\le m\le2x_b$, and dependence of its constant. The coefficient-law proof and pressure suppliers provide this input. | P2 |
| G3 | G-ALG | Proof lines 114--127 | Insert the displayed tilt calculation $a_{yt,t}=\mathbb E_{t,t}(Ay^A)/\mathbb E_{t,t}(y^A)\le y^Ra_{t,t}$. The claim is correct and the repair is one line. | P3 |
| G4 | G-THM | Proof lines 154--162 | State explicitly $H_b(2,2/y)\le Z_{2x_b}$ and $H_b(1,1/y)\ge Z_0$, which use nonnegative coefficients and $y\ge1$. | P3 |

These are proof-local omissions, not counterexamples. The supplied dependencies and the exact checker replay close the corresponding finite algebraic obligations.

## Limitations

The absolute covariance estimate is proved only on $1\le s/t\le Y$, with $Y=\delta^{-\theta/R}$. The tail $s/t>Y$ is explicitly unresolved. Equation (6) controls the endpoint only up to $I(Y)$; it does not bound $H_b(1,0)/Z_0$ by a cutoff-independent order-one constant. The factor $s_b^{r/2}$ remains exact. No continuum or physical-vacuum normalization follows.

The checker and supplier replays do not certify the analytic centered-matrix, pressure, spectral-density, gauge-translation, or seam hypotheses. They certify only the finite combinatorial, polynomial, variance, and integration algebra used after those hypotheses are supplied.

Signed by OpenAI Codex GPT-6 `/root/scope`, under Li Botao. Review date: 13 December 2026, Los Angeles.
