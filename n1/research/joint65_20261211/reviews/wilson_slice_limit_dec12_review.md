# Independent AI technical review of the ordered Wilson slice limit

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 with C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(11) on the all-period thermal family with $\beta\to\infty$, $4\le\beta\le B_0\log N$ and $m\in J\Subset(-1,\infty)$. The conclusion covers arbitrary fixed ordered words, including colored components in the specified common frames, on one patch or finitely many mutually diverging patches. The locations and paths within each patch have fixed length bounds. The estimates give no rate for the polynomial limits, growing word lengths, time-separated derivatives or continuum field normalization.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/9e455e2e567f9afe4a45af68665d32a9b0cc72b0) `9e455e2e567f9afe4a45af68665d32a9b0cc72b0` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/3f24e26da76991bd1818cde603e038a43570ddd8) `3f24e26da76991bd1818cde603e038a43570ddd8`. Only the first two files were added. The next four files are the previously reviewed Fock and all-period inputs. All remaining listed files agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/4e13758411b0e111875feb77b2c05c567aabdb09) `4e13758411b0e111875feb77b2c05c567aabdb09`. I checked `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_slice_limit_dec12.md` | `f3c7dcc0c2942c6a53b9fbcdb10d286c8c4a0ea5` |
| `check_wilson_slice_limit_dec12.py` | `92d629273a23424a4a3a75d0a19c78a5b8fd5ff3` |
| `wilson_fock_limit_dec12.md` | `f16b0bda11775e81fbec2a49f78dcd4f758888c7` |
| `check_wilson_fock_limit_dec12.py` | `81168e099d94511335f444baae5c461890c4ad4d` |
| `wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` |
| `check_wilson_all_periods_dec12.py` | `68be1838464ff6d03507087c725ae4f53572ec23` |
| `wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` |
| `signed_surface_dec12.md` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |
| `wilson_clifford_static_dec12.md` | `4bd4ee937c973d8279bdb4117bc687c3f00004b0` |

## Weighted adjoint and local frames

For the spatial density $B=vF$, use the submitted weighted reading $\Phi$, adjoint $W^\sharp=B^{-1}W^\dagger B$ and squared norm $\mathcal I(W)=\Phi(W^\sharp W)$. In $\Phi(RW)$ the two vectors paired at eigenstate $i$ are $B^{1/2}R^\sharp Y_i$ and $B^{1/2}W Y_i$. Cauchy–Schwarz with the positive weights gives (2) before any projection of intermediate colors. The mixed-moment closure under conjugation by $B$ bounds both adjoint orders. Fixed-cutoff convolution smoothing justifies integrations by parts.

Differentiate first in the original variables. For each fixed enlarged local box the difference of two transports is a loop bounded by a fixed sum of face chords. With the submitted envelope $M^2=1+\beta\sum_{f\ \mathrm{box}}E_f$, this costs $O(M/\sqrt\beta)$. Every positive-order scaled hit on an unscaled path costs at least one inverse square root of $\beta$. The scalar remainder $\sqrt\beta(q_{0,f}-1)$ costs at most $M^2/\sqrt\beta$, its first scaled derivative $O(M/\sqrt\beta)$ and higher derivatives $O(1/\sqrt\beta)$. Moving the other derivatives to the right and applying the mixed bounds makes these errors small inside each fixed word.

For the tested left hit on a positive link, the generator $-i\sigma_j/2$ gives $+\delta_{jk}/2$ on the scaled imaginary coordinate $x_{f,k}$ at identity. The reversed link gives its negative. The scalar quaternion derivative gives minus half the imaginary component when cyclically based at the hit. Thus for the real spatial curl $C$ and the rotated log derivative $\alpha$,

$$
 [p_{e,j},x_{f,k}]=C_{fe}\delta_{jk}/2+o(1),\qquad
 \alpha=-C^\dagger x/2+o(1).
$$

Before transport $p=v^{-1/2}dv^{1/2}$, with $d$ the scaled group derivative. The Lie bracket carries one extra $\beta^{-1/2}$. Placing the rotation on the left makes every derivative of a rotation another small term. This verifies (3), including commutators with transported canonical rows. For fixed polynomial ranges different separated patches eventually have disjoint support.

## The two measurements and the sharp correction

For $X=C^\dagger C$ and $H=[X(X+4)]^{1/2}$ the spatial curl symbol has squared singular values $a,a,0$, where $a$ is the squared norm of the forward difference symbol. The spatial block of the four-dimensional curl projection is $CC^\dagger/(a+2-2\cos t)$ at temporal momentum $t$. Polarizing the all-period law and averaging the common color rotation divides the three-color dot product by three. For $a>0$ the temporal integral is $1/\sqrt{a(a+4)}$, giving $CH^{-1}C^\dagger$ per color. Its norm is bounded by one and the omitted zero momentum has no limiting weight. By four-axis symmetry the trace per spatial site satisfies $\operatorname{tr}_s(XH^{-1})=2(3/4)=3/2$.

For an unrotated derivative let $\alpha=d\log v$. Expanding $p=d+\alpha/2$ directly gives

$$
 \mathcal I(p)=\mathcal I(d)
 -\tfrac12\Phi\big((d\alpha)+\alpha B^{-1}(dB)\big)
 +\tfrac14\Phi(\alpha^2).
$$

In the unrestricted transfer the double commutator of $d$ with $T$ is $K^{1/2}(d^2 B)K^{1/2}$. The two outside powers of $d$ in the expansion pair with the physical eigenvalue on either side. Hence $\mathcal I(d)=\operatorname{Tr}\rho\,d^\dagger d+\Phi(B^{-1}(d^2 B))/2$ in the kinetic-centered state $\rho$. Substitution leaves exactly

$$
 \mathcal I(p)-\operatorname{Tr}\rho\,d^\dagger d-\tfrac14\Phi(\alpha^2)
 =\tfrac12\Phi\big(\alpha F^{-1}(dF)+F^{-1}(d^2F)\big).
$$

The relative Fock derivative bounds and the bounded second moment of $\alpha$ make this $o(1)$. Also $p^\sharp+p=-F^{-1}(dF)$ before rotation. After rotation the extra divergence consists of scaled hits on its coefficients. Its squared reading together with the Fock term is $O_J(\beta^{-1})$. The rotation is orthogonal on the left, so the sum of squared readings over colors is unchanged.

The kinetic energy summed over colors per bond is $\mathbb E_Q[l(l+2)]/(4\beta)\to3/8$. There are three outgoing bonds and three color copies of the face covariance. Since $H^2=X^2+4X$,

$$
 \frac98+\frac3{16}\operatorname{tr}_s(X^2H^{-1})
 =\frac3{16}\operatorname{tr}_s H .
$$

This establishes the saturation in (7) using the exact kinetic coefficient.

## Annihilation estimate and both orders

For a fixed real polynomial $q$, put $Z_q=q(X)C^\dagger x$ and $A_q=p+Z_q/4$. In its squared norm the cross term is $-\Phi([p,Z_q])/4+o(1)$ by (6) and (2). It contributes $-(q(X)X)_{ee}/8$ per color. The variance term contributes $(q(X)^2 X^2 H^{-1})_{ee}/16$. Adding (7) gives exactly the nonnegative square in (8).

For the prescribed $q_n$, $u q_n(u)$ converges to $\sqrt{u(u+4)}$ and is bounded in modulus by $\sqrt{u(u+4)}+u$ on $[0,12]$. The quotient in (8) is bounded by a constant times $\sqrt{u(u+4)}$ there, with value zero at zero. Thus every one of the nine nonnegative squared readings has vanishing iterated upper limit. The left estimate uses

$$
 -p+Z_q/4=A_q^\sharp-(p^\sharp+p).
$$

The last parenthesis is self-adjoint for the weighted adjoint. Together with the right estimate on $\Phi(WA_q)$ this proves (9) without assuming that $\mathcal I(A_q^\sharp)$ vanishes. A fixed remaining word $W$ requires no moment estimate uniform in $n$.

The surviving single-row commutators in order are $[A_q,x]\to C^\dagger/2$ and $[A_q,p]\to-q(X)X/8$, at fixed polynomial and matching color. Half their limiting values gives $C^\dagger/4,-H/16$ for the leading $p$ row. To recover $x$ apply $C r_b(X)$ to the last relation of (9) at fixed $b$. The squared face error has multiplier $(1-r_b(a)q_n(a)a)^2$ on the covariance range. Take the thermal limit first, then $n\to\infty$, then $b\to\infty$. The last multiplier is bounded after the $n$ limit and tends to zero on the positive spectrum. The covariance vanishes at zero. This proves (11). Twice $C r_b(X)$ applied to the two commutators gives $CH^{-1}C^\dagger,-C/4$ in the same order of limits. In particular the two mixed entries differ by the required commutator. The longitudinal kernel contributes nothing.

Commuting a leading bosonic row past prior fermions costs only (3). The product rule then removes that row and each possible later partner with the remaining order intact. The moment bounds control the fixed remaining words at every recursion step. The limiting recurrence therefore gives all bosonic pairings, including repetitions and unequal orders.

## Colored fermionic remainder

For multiplication insertions the spatial-centered operator is $F^{1/2} W F^{-1/2}$. Averaging free indices at each common site is allowed by Gauss invariance of the original reading. This makes the tested coefficient invariant before passing to the randomly translated frame. Each fixed transport there differs from identity in mean by $O_J(\beta^{-1/4})$. The half similarities are uniformly bounded. The equal-slice Fock result then applies and the simultaneous free conjugation cancels in the free thermal trace.

For a free energy $E_j$, the annihilator-first factor is $(1+e^{-N E_j})^{-1}$ and the creator-first factor is $(1+e^{N E_j})^{-1}$. The free projection symbol away from zero momentum is continuous uniformly for $m\in J$. A ball of radius $\delta$ costs $O_J((\delta+1/N)^3)$ per matrix element. Outside that ball the thermal correction tends uniformly to zero. After a continuous cutoff, a uniform trigonometric polynomial approximation has vanishing discrete coefficient eventually for every diverging periodic separation. Thus cross-patch fermion contractions vanish. Each remaining patch has global free color invariance, so its independent common-site average leaves the answer unchanged. Collecting the fermions by patch retains the permutation sign.

## Checks executed

All **7,502** submitted assertions passed. I separately ran **16,013** exact assertions.

* **9,730** compared direct Gaussian wavefunction differentiation with the ordered recurrence in a coupled three-component model having two distinct transverse modes and a null direction. I included all words through degree five, sampled words at degrees six and eight, the residual norm and face recovery.
* **3,552** used rational unit quaternions with independent vertex frames, forward and reversed faces, and a second noncommuting loop as transport. Differentiated products included hits on both the face and its stem, the cyclic scalar derivative and the colored commutator.
* **144** used periodic Fourier polynomials with a positive scalar weight and a varying positive two-by-two matrix density. Constant-mode extraction checked the kinetic, Fock derivative, cross and rotated divergence terms. Dropping the Fock remainder failed in all nine models.
* **2,587** used six fermionic modes in two patches, independent color rotations and exact occupation traces. Direct products agreed with thermal Wick pairing and the signs from collecting the two patches. In 331 nonzero cases an odd exchange changed the sign.

These finite tests check the algebra. The iterated limits and uniformities use the analytic bounds above.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
