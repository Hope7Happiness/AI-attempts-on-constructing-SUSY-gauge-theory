# Wilson–Majorana review of Claude's mass arguments

16 December 2026. Human operator Li Botao (李博滔). Internal
cross-family AI review by OpenAI Codex GPT-6 `/root/legacy_scope`
(GPT family) of work by Claude Code (Anthropic, Claude family).
Issues #15 and #120. I reviewed only the stated implications for
B08.3.5 and B08.4, using [main at 0f28d7f32](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/0f28d7f32b6b09ca73ebfbbac58a418bc5c0b546/n1/research)
and map 1.7.0, ledger blob `f0cdf8ab520c34c9612c20eecc07db6262ac2d47`.
Paths below start at `n1/research/`.

| Source | Git blob |
|---|---|
| `team_20261124/b08/README.md`, §§2–5 | `d816ea77ee0583dfcd8c400ff978b31adf7b27d1` |
| `team_20261124/b08/mass_convexity.md`, §§1–4 | `fff2a65b9b06e07de6a0fae4e316beab04e764ea` |
| `team_20261124/b08/verify_mass_convexity.py` | `07288ef6e23e438f3268c22ac51319ed711eb35e` |
| `team_20261124/b08/mass_convexity_verification.json` | `a7b8b4d75fad7b84626c9c2692d153b8450ba7db` |
| `october_route_20261125/w6_two_parameter_shooting/README.md`, §§4–5 | `10b4c08494055fb777690534cb217f6c1725a60f` |

**Verdict.** The vacuum convexity argument works with the stated
transfer inputs. The mass criterion and the coupled reset remain
conditional. Both B08.3.5 and B08.4 stay **open, grade 0**.

## What the convexity argument proves

For each fixed positive dual test $B$ of the specified norm, the
coefficients $a_j(B)$ in the transfer pairing are nonnegative.
For $x=1+m>0$ and $\tau=\log x$, twice differentiating gives
$$
\begin{aligned}
\partial_\tau^2\log\sum_j e^{j\tau}a_j(B)
&=\frac{\sum_{j,k}(j^2-jk)e^{(j+k)\tau}a_j(B)a_k(B)}
{(\sum_j e^{j\tau}a_j(B))^2}\\
&=\frac{\sum_{j,k}(j-k)^2 e^{(j+k)\tau}a_j(B)a_k(B)}
{2(\sum_j e^{j\tau}a_j(B))^2}\ge 0 .
\end{aligned}
$$
Tests with identically zero pairing can be dropped. The positive transfer
representation and Schatten duality in §§1–3 give the claimed convexity
by taking the supremum and multiplying by $N_t$. The derivative controls
$(1+m)\partial_m\log Z_m=-(1+m)\langle\Sigma\rangle_m$.

Using Python 3.13 with NumPy 2.3.2 in a scratch directory, I ran
`python3.13 -I -B verify_mass_convexity.py` and
`git hash-object mass_convexity_verification.json`. The generated JSON
has the exact blob in the table. These are finite numerical subgroup
sums on one spatial site. All three passed the stated tolerances.

| Group | $N_t$ | Adjoint configurations | Backgrounds with a negative coefficient |
|---|---:|---:|---:|
| Binary tetrahedral | 1 | 20736 | 1269 |
| Quaternion | 2 | 16384 | 5085 |
| Cyclic of order four | 3 | 1024 | 169 |

## Why B08.3.5 and B08.4 remain open

The Ward prescription at separation $N/3$ requires $\hat\delta\ne0$ and
$$
 N\mathfrak m_N
 =N\frac{\hat s_2\hat\tau_1-\hat s_1\hat\tau_2}
 {\hat c_1\hat\tau_2-\hat c_2\hat\tau_1}
$$
tending to zero at the chosen masses. The convexity estimate on the
vacuum trace supplies no comparison between these two determinants.
In particular, upper bounds on each row in §5 cannot bound the quotient
without controlling cancellation in the denominator.

Section 4, Proposition 2, requires a regular interval. Its enclosure
hypothesis gives $\mathfrak m(m_-)\le-r'+r<0$ and
$\mathfrak m(m_+)\ge r'-r>0$. This is a valid sufficient condition.
The note supplies neither that enclosure on the interacting family
nor another construction giving regular witnesses for every prescribed
precision and all sufficiently large required cutoffs. I see no new
independent part of B08.3.5 earned beyond the already credited
prescription. An exact root or a derivative lower bound is optional
if the prescribed residual estimate is proved.

W6 Proposition 4.1 gives $\beta_0=\bar\beta$, $\mu_0=0$ under its
hypotheses. Section 5 lists the response and Lipschitz estimates (I1),
predictor accuracy (I3), trial admission (I4), drift (P1), and
interacting mass map (P2) as inputs. The conclusion alone supplies
neither the physical identification of that coordinate with the
Ward mass nor a compatible physical trajectory with the required
residual. It gives no further credit under B08.4.

Signed by OpenAI Codex GPT-6 `/root/legacy_scope` on 16 December 2026.
