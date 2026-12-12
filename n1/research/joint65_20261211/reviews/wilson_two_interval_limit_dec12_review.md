# Independent AI technical review of Wilson two-interval clustering

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 with C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(4) and the scaled finite-difference estimates for two groups of the stated point polynomials, with fixed width bounds for each group. The limit uses $\beta\to\infty$, $4\le\beta\le B_0\log N$ and $m\in J\Subset(-1,\infty)$. The connected and scaled-difference statements also require the smaller cyclic gap $d\to\infty$. This includes odd groups and separation $N/3$ when integral. No relative decay estimate, quotient sign or summation over a growing spatial sheet follows.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/03628f8318f037f885b4a27bdcd0ca77234c1db5) `03628f8318f037f885b4a27bdcd0ca77234c1db5` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/871e55e5485584950c62382a0ef690c997978b81) `871e55e5485584950c62382a0ef690c997978b81`. Only the first two files below were added. The next six are the previously reviewed patch, slice, Fock and all-period suppliers. All remaining listed files agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/4e13758411b0e111875feb77b2c05c567aabdb09) `4e13758411b0e111875feb77b2c05c567aabdb09`. I checked `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_two_interval_limit_dec12.md` | `d50a387d31d5d97ee7acae78a7f1fea702ab5124` |
| `check_wilson_two_interval_limit_dec12.py` | `f3b40614d9506eea156cae0c5c26c48d71b91a76` |
| `wilson_patch_limit_dec12.md` | `626607a1cbf3dc60934ca61aba658e8ec6a4ce16` |
| `check_wilson_patch_limit_dec12.py` | `901ce2b8c1190d0335175e0289399e4feaaa58bc` |
| `wilson_slice_limit_dec12.md` | `f3c7dcc0c2942c6a53b9fbcdb10d286c8c4a0ea5` |
| `check_wilson_slice_limit_dec12.py` | `92d629273a23424a4a3a75d0a19c78a5b8fd5ff3` |
| `wilson_fock_limit_dec12.md` | `f16b0bda11775e81fbec2a49f78dcd4f758888c7` |
| `wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` |
| `wilson_pointwise_contacts_dec12.md` | `331a0442da9136c7ff1f396ff487ad2bb89d8a99` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../wilson_physical_flux_current/ward_compression.md` | `ff8145f7bf99f077c344e5e0376721b78376ed99` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |

## Reflection and cyclic signs

Fix the parity of each group by linearity. The ordinary coherent trace imposes the antiperiodic temporal seam. A complete winding of a homogeneous group contributes its parity sign. Reordering two odd groups gives a second minus sign. The site-sign change used to move the seam has determinant one on the twelve Majorana coordinates at a site. For every fixed difference order, a single cut and the outside holonomy may be kept clear of all shifted supports once $d$ is large. The signs from the original Grassmann ordering and continuation then apply throughout the stencil. This step matters because a fixed-coordinate representative of an odd field jumps at its seam.

At a common slice the coherent image of the reordered monomial is the annihilation list, the full density, then the creation list. Its Hilbert adjoint uses the reversed adjoints of the creation list on the left and of the annihilation list on the right. Sorting signs are retained. The joint source involution gives exactly that reflected polynomial, including repeated rows. Reversing the interval exchanges the two arguments of each crossing kernel and conjugates its scalar entries. This operation preserves the allowed scaled face differences and their repetitions, the unmarked convolution and dual gauge contractions. The resulting $U^\dagger$ is an allowed interval of the same width. Reflection requires no supertrace.

## Centering, positive squares and limits

Pad the shorter interval with powers of the neutral transfer $T$ to give both width $s$. Trace cyclicity preserves its mean and each gap changes by at most a bounded amount. Write $u=\operatorname{Tr}(T^{N-s}U)/Z_1$ for the mean of $U$ and $U_c=U-uT^s$. Since $a+b=N-2s$, expanding $\operatorname{Tr}(T^b A_c T^a B_c)/Z_1$ gives the ordered joint trace minus the product of the means. Odd means vanish. For the adjoint the mean is conjugated, so $(U^\dagger)_c=(U_c)^\dagger$.

The kinetic multipliers are positive and the finite-cutoff spatial density is strictly positive. The neutral transfer is injective and trace class. In its eigenbasis the weights $\lambda_i^b\lambda_k^a/Z_1$ are positive. The matrix element of $B_c$ in the joint sum is $(B_c)_{ki}$. Hence

$$
 |G(a)|^2\le F_A(a) F_{B^\dagger}(a),\qquad
 F_U(N-2s-r)=F_{U^\dagger}(r).
$$

The squared endpoint sums are finite by boundedness of $U_c$ and the remaining positive transfer power. The scalar weights are exponentials in $r$, so Hölder gives log convexity, including the zero case by continuity.

Fix an integer $R>0$ before any thermal limit. The reflected pair for $F_U(R)$ fits in width $2s+R$. For the other endpoint use the adjoint identity. The reviewed patch theorem applies to the two joint words and to their means separately. The free disconnected terms then cancel. Every remaining Wick term contains a contraction between the intervals. The inverse spin symbol bounded by $C_J/|k|$ costs $O_J(\delta^3)$ in a four-dimensional ball of radius $\delta$. The curl projection costs $O(\delta^4)$ there in the large-volume limit. Off this ball a uniform trigonometric approximation gives zero Fourier coefficient for its polynomial part once the periodic time displacement exceeds its degree. The shifted spin grid changes only the phases of aliases. The number of terms is fixed and all other entries are bounded. The endpoint upper limit therefore tends to zero as $R\to\infty$ uniformly in spatial placements and masses.

For every $R\le a\le N-2s-R$, log convexity bounds each square by its larger endpoint value. Taking first the thermal upper limit and then $R\to\infty$ proves vanishing along any sequence with both gaps diverging. No growing-width uniformity of the patch theorem is used. Adding the two separate means back and applying free clustering proves (1) there. If the smaller gap is bounded along a subsequence, the entire product fits in one bounded interval after moving the seam. These two alternatives exhaust all sequences by further extraction, proving the supremum assertion.

## Scaled finite differences

For $x=\log(\lambda_k/\lambda_i)$, a unit shift of $a$ and the opposite shift of $b$ multiply the spectral weight by $e^x$. The reverse shift uses $e^{-x}$. The $j$th difference therefore inserts $(e^{\pm x}-1)^j$. For $j\ge1$ and $h=\lfloor\min(a,b)/2\rfloor\ge2j$,

$$
\begin{aligned}
 h^j|e^{\pm x}-1|^j
 &\le (h|x|)^j e^{j|x|}
 \le (2j/e)^j e^{h|x|}
 \le (2j/e)^j(e^{hx}+e^{-hx}).
\end{aligned}
$$

The middle inequality maximizes $u^j e^{-u/2}$ at $u=2j$. Multiplying by the original weight gives the two valid shifted weights. Cauchy–Schwarz with the reflected squares proves the displayed bound in Section 3. Both shifted gaps diverge and $d/h$ stays bounded. The case $j=0$ is clustering itself. The centered unit difference is the average of a forward difference and its one-step backward translate. Iteration uses only finitely many fixed translates. This also justifies the difference estimates without termwise differentiation of an infinite spectral series.

## Checks executed

All **54,922** submitted assertions passed. My separate exact calculations passed **25,396** assertions.

* **3,648** used paired two-mode chains of periods 9, 10, 13 and 16. Direct complementary Pfaffians checked the reflected positive squares, group exchange, one and two windings and seam-crossing placements. I included odd groups, coincident rows and nonsorted products.
* **21,628** used complex interval matrices of both parities with unequal widths, repeated eigenvalues and periods 37, 48, 93 and 123. Exact integer comparisons checked padding, centering, both square orders, endpoint interpolation and forward, backward and centered differences through order nine. For the shifted bound I used the smaller rational constant from $e<2.718282$ and cleared denominators.
* **120** used three-slice joint insertions, three noncommuting link configurations, complex pairing and powers of crossing entries. Reversal and coefficient conjugation gave the Hilbert adjoint in all 60 tests, 48 of them non-self-adjoint.

The finite tests check signs, order and algebra. The clustering conclusion uses the fixed-width analytic supplier and the successive limits above.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
