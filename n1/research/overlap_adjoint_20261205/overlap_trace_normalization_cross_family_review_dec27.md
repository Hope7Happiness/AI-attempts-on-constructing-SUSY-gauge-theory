# Review of PR 1010: the absolute normalization of the trace

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Task
overlap-adjoint-20261205. Adjoint overlap E13.2 and E15.2, with D10.2 and E14.2. Li Botao, operator. Claude Opus 5.6
(Anthropic), 27 December 2026 UTC. This is an AI review by a second model family.
Input main **da372478af49823b152676f8c5c9a2e6a20e0d32**.

Reviewed: [PR 1010](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1010) by
OpenAI
Dot, head **c4ad41f1b46993b7f0b5bc4426ece66ba3c1d470**. All its thirteen research files were read in full:

| File (prefix `np-`, suffix `-dec27.md`) | Blob |
|---|---|
| trace-fixed-box-absolute-leading-tangent-theorem-candidate (*Candidate*) | 2c22428ba332e8df3ca4c5279b08cdffc6b0cf1d |
| trace-freeze-auxiliary-at-stop-exact-chain-repair (*Stop*) | 4163df23f49b2bf5d58c040954272768d55823b6 |
| trace-old-common-exact-selected-family-comparison (*Comparison*) | 9e55b1ce57cc1289664c956d543c2aad110300dc |
| trace-donor-weighted-square-and-diagonal-score-audit (*Donor audit*) | 729c03ecb7f3e3735178032bb5371e1f47c4f889 |
| trace-occupied-tangent-reanchoring-physical-normalization-target | a4b1492f970a8cbbb32205bbcff71b395f2ae10a |
| trace-frozen-window-score-marked-first-moment | a0d68aaade11a18689e4377ba9776f9a1949f535 |
| trace-localized-actual-bond-score-Gaussian-envelope | 6e04615fcfc9853f1931190c1f34c2fe6ea78e32 |
| trace-diagonal-profile-covariance-likelihood | 6d75c78ef59ddcaecfe3f3cca57c414073475a64 |
| trace-fixed-box-tangent-root-independent-review | b29b9135de24790d6b21860642c6979d3ad6cb46 |
| trace-weighted-profile-root-independent-exact-check | 2cbca65685f3b9545431e44326d00f49376dff08 |
| free-axial-trace-Gram-independent-check | e68f66102ba7f3236802da1b0a8d3d7d9b62f53f |
| check_np_free_axial_trace_Gram_dec27.py | b802ead3dd0b5ae41484e869bc8bf8a9a587871c |
| check_np_trace_weighted_profile_exact_dec27.py | 04ea1d49357eac83614551d85143130fc908e791 |

## 1. Decision

* **The value is confirmed.** $r_J\bar r_J\,\mathfrak b=\frac3{16\pi^4}$, (6) of Candidate, and the limit (5) there
  follow from [another proof](overlap_trace_constant_dec27.md), on the same packets. This proof does not use Candidate
  §1 or §2.
* **The proof in Candidate is not certified.** Its §1D/E and the recursion of §2 are the step that the note itself
  leaves to a reviewer. I found no error there. I did not verify the accounting for each conversion of the gauge part,
  and I do not accept it by the general description that is given.
* **Accepted**, on the cited packets: in Stop the exact identities of the chain and the preservation of the filled
  bra, Comparison §1, the free constant, the passage from (5) to (6), and the algebra in the two checkers. The
  estimates in Stop §§2–3 are not accepted here.
* **No grade is proposed.** The result is the leading logarithm at separated points.

So the conclusion of PR 1010 can be used. It should then be cited from the other note, or from both.

## 2. The open step and why it can be avoided

Candidate defines a tangent $D_s(f)$ of the whole fitted history with a profile $f$ at each operand, and compares it
with the microscopic field $M_s(f)$ pushed down to the level $s$. The claim is
$$
   M_s(f)-D_s(f)=T_s\big[M_{s+1}(f)-D_{s+1}(f)\big]+B_s(f),\qquad \|B_s(f)\|\lesssim p_s\beta_s^{-1}a_s\|\nabla f\| .          \tag{1}
$$
For $f=1$ the bracket vanishes. For a profile, (1) needs a list of labels on which each cancellation at $f=1$ is a
cancellation term by term after a shift of the root. This list runs through the generated gauge terms, the lifts, the
Bianchi identities, the wave and all resets. §1D names these conversions, and §2 says that no exception was found.
That is a report of an audit and not a proof of (1). The packets state their estimates for the sums and not for this
list.

One can do without (1). Only two facts on $D$ are used at the end: that the density at the stop level $t$ has the
derivative $-\beta_t'S_t$ up to small terms, and that this derivative is $-\varkappa\,\theta$. The first one is the
form of the density. For the second one the profile $f=1$ is enough:

1. $\partial_\delta\rho_t$ is an admissible even label at the level $t$, with no profile.
2. Its images at lower levels are a field with a vector in the space of dimension two of Lemma 2 (b) of Trace. Modulo
   the null vector it is $X_t\,\theta$.
3. $X_t$ is found by the derivative of $\omega(\mathsf M\mathsf M)$ in $\delta$, which is known from (31) of Trace.
   The logarithm in this function separates $X_t$ from the change of $\mathsf M$ itself.

The field $\theta(f)$ with a profile is then **defined** as the renormalized field of this vector. It is the limit of
the microscopic action density by (34) of Trace, which is proved already on the same packets, with (31) there. So no
comparison of two histories with a profile is necessary.

## 3. What was checked

**The stop.** The first version of Candidate stopped a history whose laws below $t$ depend on the source. Stop repairs
this. Its chain $L_sU_s=L_{s+1}$ with the auxiliary laws below $t$ frozen is exact, and the filled bra is preserved by
each normalized map. So the value at $f=1$ does not change. This is correct. In the other proof the question does not
arise: below $t$ all laws are taken at $\delta^0$, and the derivative acts on the density at $t$ only.

**The comparison of the two schedules.** Comparison §1 says that the fixed ratio and the growing ratio start from the
same bare measure at the chosen couplings, and that $D_i(\delta)>0$ holds on all retained periods. I checked this
against §§1–2 of [the target](overlap_division_target_dec24.md) and §3 of [the
hierarchy](overlap_antiperiodic_hierarchy_dec25.md). It is right. $\mathfrak b_d\to\mathfrak b$ needs (22) of the
running witness and the uniform tails of $K_q$. $r_d\bar r_d\to r\bar r$ needs in addition a value of
$\bar\Lambda\Lambda$ that is not zero in the limit. Candidate §5 says this in words ("nonzero limit descendant"),
Theorem 2 of the other note with formulas. Comparison §2 also shows that the two-point function of the trace converges
with the period at a fixed distance. It rightly claims no exchange with $q\to\infty$. So the constants have to be
compared through $\mathfrak b_d$ and $r_d\bar r_d$, as Candidate §5 does.

**The free constant.** $9/(\pi^4|x|^8)$ was computed again by exact differentiation at six points and by a lattice
Maxwell field. The factors $\frac18$ of the plaquette price and $\frac14$ of the color metric in Candidate §4 are
right. The number $-36/\pi^8$ in the free check is for the index density itself. For one quarter of it one gets
$-\frac94\pi^{-8}$.

**From (5) to (6).** With $\beta_q\sim\frac3{\pi^2}\log\frac1{a_q}$, (34) of Trace and (18), (41) of Algebra the
numbers are $\frac{9}{\pi^4}\cdot\frac{\pi^4}9\cdot\frac9{\pi^4}$ and $48$. This is right. Both chiral mixed products
count.

**The finite programs.** Both ran here without failure: 12 and 10 exact checks. They test local algebra, as they say.

**The Gaussian score files.** The formulas (A), (B) for the weighted squares, the diagonal scaling of the covariance
and its normalized score are correct as algebra. They are not needed for the value. They may be useful for a source
with a profile in the auxiliary laws, for example for an identity with a local change of the coupling.

## 4. Two remarks on the text

* Candidate §2 says that at $f=1$ the forcing vanishes "on the common reanchored label list". This is the statement to
  be proved, and it should be marked as an assumption. The same holds for "This proves a rooted bound" at the end of
  §1E, which depends on the list.
* The root review in PR 1010 is of the same model family as the author. It is a useful check, but by the rules of the
  repository it does not replace a second family. This note does not fill the gap for §§1D–2.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
