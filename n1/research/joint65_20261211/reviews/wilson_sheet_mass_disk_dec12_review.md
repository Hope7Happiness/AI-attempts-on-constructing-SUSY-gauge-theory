# Independent AI technical review of the complex Wilson sheet mass disks

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 with C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(7) on the stated all-period family for sufficiently large $\beta$. The exceptional length is measured in logarithmic mass $\tau$. The second radius improves the first asymptotically for fixed nontrivial $I$ and fixed $\eta$. No such ordering is needed for shrinking $b$ or $\eta$. The analytic assertion uses the inner radius $r/4$ in either case.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/a46a7b483c31400c0ec1bf78fa1d860ad42baa18) `a46a7b483c31400c0ec1bf78fa1d860ad42baa18` adds the first two files to its sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/a7da9e8990881faf99d4100a041da7cc3f6e57a2) `a7da9e8990881faf99d4100a041da7cc3f6e57a2`. I verified the [joint contacts](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/5ec54f28f853fb993318368092c85a306177ab19) `5ec54f28f853fb993318368092c85a306177ab19`, [weighted spin estimate](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6e3952499c9c7de555dab31db2e1e9c9b807f720) `6e3952499c9c7de555dab31db2e1e9c9b807f720` and [static iteration](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8195a4f55ea6d3fab9a95a95048a2cb3b71e135d) `8195a4f55ea6d3fab9a95a95048a2cb3b71e135d`. The references after these agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/f05edd12652ce05f09b14cd6e60ed7b399e4714e) `f05edd12652ce05f09b14cd6e60ed7b399e4714e`. I compared `git ls-tree` and `git hash-object` on the files relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_sheet_mass_disk_dec12.md` | `57ac94649b166c73ce2be4c51da5bffcf5a27361` |
| `check_wilson_sheet_mass_disk_dec12.py` | `47b97b43420576a4b4f5b2b01ba8144005707379` |
| `wilson_sheet_contacts_dec12.md` | `dd8f6241c361890f95cbfe325402554f88dc5fd8` |
| `wilson_sheet_rosters_dec12.md` | `d30581f9540a39c22c960c63ff601bb0b2b3c38a` |
| `wilson_static_iteration_dec12.md` | `13695565944a7c3bd656ff0c3a56404f2e8fcb4a` |
| `wilson_centered_mass_disk_20261212.md` | `4b4053f32db8fa50b692eb76d80e076ee1838327` |
| `wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../team_20261124/b08/mass_convexity.md` | `fff2a65b9b06e07de6a0fae4e316beab04e764ea` |
| `../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |

## Pressure and radii

The pressure-centered disk input had a restricted thermal family. Here the all-period estimate (6) supplies the needed replacement for its real pressure bound. The operator coefficients of the canonical transfer are positive by expansion of the unoccupied-mode products in $e^\tau$ followed by the common pairing congruence and Gauss restriction. The real log partition is $N$ times the log Schatten $N$-norm of that positive transfer. Positive dual tests give convexity as the supremum of convex log sums of exponentials for every integer period.

The free singular-value square is bounded below by $m^2+c_J|k|^2$ in the principal cube. Shifted temporal momenta have minimum absolute value $\pi/N$, also at odd $N$. Four-dimensional shell counting gives bounded normalized inverse first and second moments, including $m=0$. For logarithmic mass one must retain both $(1+m)^2\partial_m^2 f$ and $(1+m)\partial_m f$. This gives the stated $LV$ bound. The gauge pressure is mass independent and cancels from both secants. At $h=\beta^{-1/20}$ their total error is bounded by

$$
 2 C_J V\beta^{-1/10}/h + LVh/2 .
$$

A further fixed enlargement of the real interval suffices to take these secants throughout the larger interval. No even-period state-derivative theorem is required.

At radius (2), integrating the response error both at the center and along the segment costs at most $1/4$, and the free curvature term costs at most $1/128$. At radius (3) the convex remainder on either real side is bounded by $r[p'(\tau+r)-p'(\tau-r)]$. This function of the center is continuous. Every point of the interval enlarged by $r$ enters a sliding integral over centers of length at most $2r$. Markov's inequality and the two endpoint errors in (1) bound the discarded length by

$$
 4r^2 V[L(b+2r)+2A\beta^{-1/20}]
 \le 8r^2 V(Lb+A\beta^{-1/20})
 \le \eta b/2 .
$$

This even leaves a factor of two in the claimed bound. The proof uses $r\le b/2$ and $r\le d_0/2$. At fixed $I,\eta$ the radius in (3) times $\sqrt V$ tends to $\sqrt{\eta/(16L)}$. The radius in (2) times $\sqrt V$ tends to zero by $\beta\le B_0\log N$. The exceptional set can depend on the cutoff and can contain a prescribed critical mass.

At complex mass, Cauchy–Schwarz on the direct sum of coefficient square roots bounds the transfer form by the geometric mean of the two real forms at $\tau+s$. The resulting contraction extends from the range of the real square root. Schatten Hölder over $2N$ real halves gives $|Z(\tau+z)|\le Z(\tau+s)$ without scalar coefficient positivity. The centered entire function has constant coefficient one and vanishing linear coefficient. Its remaining series on $|z|\le r/4$ costs at most $2(1/4)^2/(1-1/4)=1/6$. This proves both lines of (4).

## Complex canonical rows and their support

At fixed links, the central hole factors at $m_z$ and $m_s$ share an orthonormal basis. Every subset ratio has modulus at most one, including the empty product. With the common pairing factor $E$ of the mass-convexity proof and its central hole operator $G(e^{\tau+s})$, the map $F_s^{-1/2} E G(e^{\tau+s})^{1/2}$ is unitary on the full Fock space by multiplication with its adjoint. Conjugating the diagonal subset ratios by this unitary gives (5) without commuting $F_z$ and $F_s$.

For one annihilator and creator the exact order is

$$
 \big(F_s^{-1/2}c_iF_s^{1/2}\big)
 \big(F_s^{-1/2}F_z c_j^\dagger F_z^{-1}F_s^{1/2}\big)
 \big(F_s^{-1/2}F_z F_s^{-1/2}\big)
 =F_s^{-1/2}c_i F_z c_j^\dagger F_s^{-1/2}.
$$

The intermediate factors telescope for any two lists. The original Grassmann sign and within-list orders are preserved. Only one contraction (5) remains at the right. The pairing matrices are independent of mass in canonical units. In the complex extension the lower row of the triangular conjugation uses $M^T P,M^T$ in the canonical metric notation. Replacing the transpose by a Hermitian adjoint would conjugate the mass. The denominator $3+e^{\tau+z}$ stays away from the walk threshold since the real mass interval is compact and the admitted radii shrink uniformly. Thus the continued one-body formulas are regular, with geometric walk ratio bounded strictly below one.

Both the real one-body conjugation and its inverse have bounded norm on this compact mass interval by the triangular formulas. For the exponential site weight in the submission the entrywise change costs at most the original exponential bound times $\gamma\,{\rm dist}(y,y')e^{\gamma\,{\rm dist}(y,y')}$. The row and column sums are $O(\gamma)$ uniformly by polynomial growth of periodic shells. On the fixed positive-spectrum contour the resolvent identity and a Neumann series preserve boundedness under this conjugation. Integrating gives the same weighted bound for both real half powers. Matrix products retain exponential decay with a reduced exponent. The rows in (6) and their adjoints consequently have exponentially decaying scalar cross anticommutators by the canonical algebra, whether or not the two displayed rows are adjoints of one another. This is exactly what the joint odd-block and contraction sums need.

## Angular placements and normalization

Differentiate the original joint complex insertion before applying its factorization. The log derivative of the real spatial gauge weight costs at most $C\sqrt\beta$ for a scaled generator. Differentiating the complex quadratic hopping term inserts its original pair of coherent rows with coefficient bounded by $C/\sqrt\beta$. This keeps the matching gluino in an odd block. The derivative never acts separately on the auxiliary inverse or the real half similarities. The angular term left outside uses the same contraction with the matching canonical row as at real mass. Private bonds remain distinct and the original joint kernel at every shared mark remains intact.

Take the factors $G$ in the sheet contact trace at real mass $m_s$. The left product of angular operators multiplies $G^\dagger$ on its left, the right product multiplies $G$ on its right. The two bounds from the weighted spin argument thus use real congruences, including with the static spectators. Products of $a$ angular terms cost at most $C_a\beta^{a/2}$. Profile restrictions and the joint odd sums are unchanged. The intervening unmarked multiplications have norm at most one, so there is no constant raised to the number of empty slices. Each charged transition uses the real static comparison, with at most $k$ such transitions. The $2N$ real half factors at index $2N$ supply $Z(\tau+s)$ up to the static loss $C_{J,k,\epsilon}\beta^\epsilon$. Division by the actual complex denominator costs at most $(6/5)e^{1/2}$ after this real partition is included. This proves (7). Holomorphy follows from the original finite Berezin numerator and (4), independently of the real-part dependence of the estimates.

## Checks executed

All **5,735** submitted assertions passed. My independent exact calculations passed **21,854** assertions.

* **17,082** checked continuous piecewise-linear pressure derivatives with sharply concentrated or spread curvature. The tests integrated the sliding quantity and measured the discarded intervals exactly, including 288 cases with positive discarded length, 72 with none, both real directions, edge concentrations and interval clipping.
* **4,317** checked noncommuting positive operator coefficients, pressure derivatives, partition modulus, trace-norm domination at even and odd powers and the centered Taylor remainder.
* **455** checked the full two-mode exterior integral with complex skew pairing, a nondiagonal spatial matrix and its exact positive real Fock square root. They covered all ordered distinct row subsets, the analytic triangular conjugation, complex anticommutators, first and mixed coherent variations, the contraction side and both angular placements with noncommuting real half factors.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
