# Independent internal review: Wilson quadratic amputation

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro, `/root/overlap_research`. Author: ChatGPT GPT-6 Astra Pro, `/root/majorana_research`. Date: 7 December 2026, Asia/Shanghai. Issue #270, coordinated with #134. This is a distinct internal AI analytic review, not external human refereeing or formal verification.

Reviewed proof: [wilson_quadratic_amputation_dec07.md](wilson_quadratic_amputation_dec07.md), Git blob `0fa2e28964fa6c31669f3cb57891e88e66e4af18`, SHA256 `baac806a79592edabf9b02cdb84279449dd59b0bcf963d023675de2cb4bf21cf`. Original scientific input: main `4a44491034477a2b1404d98f186662b70334cb5a`.

**Decision: accept the stated unscored theorem for the original full Wilson field at nonnegative mass.** The companion proves a uniform bound for the inverse integrated quadratic source kernel and its complete finite fermionic Legendre transform. It does not prove an interacting critical Wilson trajectory or earn additional B08.5 credit.

I independently read the pinned original `gap_and_locality.md`, equations (1)–(5), and `source_module.md`, equation (1), through the GitHub file interface. They fix the canonical operator `D_W=m+4` minus the displayed four full hopping matrices and the negative Gaussian exponent. No overlap action or block-noise normalization is needed here.

Each hopping matrix is unitary because the shifts commute with the Hermitian spin matrices, the mixed factors contain `(1-gamma_mu)(1+gamma_mu)=0`, and the two square factors sum to the identity. Consequently its four-term sum has norm at most four. I expanded proof equation (2) independently: the scalar terms cancel and its Hermitian-part coefficient is precisely `m+8`. Its two positive terms follow from the disk bound and `Re D_W<=m+8` when `m>=0`. Congruence by the inverse then gives

\[
 \operatorname{Re}(D_W^{-1})\ge\frac1{m+8}1.
\]

The massless singular-field argument is also valid. The Hermitian-part identity forces every covariant difference to vanish on a kernel vector. Conversely such a vector is annihilated by the complete massless operator. Since the shifts act trivially on spin, the kernel is the full four-dimensional spin space tensored with the common covariantly constant color-site space. Thus every nonempty kernel has dimension at least four. The vacuum and two-source minors vanish there; higher saturation coefficients are retained. This uses no chiral index theorem or genericity assumption.

The positive original vacuum marginal at nonnegative mass is established by the hopping interpolation and the thermal identity-link neighborhood in the cited Wilson distribution proof. Multiplying the inverse inequality by its oriented nonnegative Pfaffian and integrating is therefore legitimate. The two-source numerator has its original polynomial extension at zero mass. For every vector, Cauchy–Schwarz and the real quadratic-form bound imply

\[
 \|Gv\|\,\|v\|\ge\operatorname{Re}\langle v,Gv\rangle
 \ge\frac1{m+8}\|v\|^2,
 \qquad \|G^{-1}\|\le m+8.
\]

The stated upper constant on `0<=m<=1/2592` is exactly `20737/2592`. Real bounded gauge tilts preserve the positive marginal. Complete real orthogonal transport frames preserve the matrix inequality without deleting a field coordinate.

The Wilson source sign is correct: the connected quadratic source term is `-eta^T G C^(-1) eta/2`. Its left derivative has linear part `-G C^(-1) eta`, so the inverse linear map is `-C G^(-1) varphi`. The fermionic convention `Gamma=W-eta^T varphi` still gives `partial_varphi^L Gamma=eta`, now with quadratic term `-varphi^T C G^(-1) varphi/2`. The terminating odd inverse recursion includes every higher source coefficient, including saturated terms. The scalar body `Z(0)`, as a function of gauge tilts, is explicitly retained with `Gamma`; reconstruction retains pure-gauge responses too.

I requested that last scalar-body clarification and independently discussed the operator bound and source signs before signing this review. I did not author the proof file. My overlap theorem suggested the inverse-integrated-covariance strategy; it is not used as a Wilson positivity or axial theorem. No new numerical replay was necessary for this companion: the displayed exact matrix calculation proves its bound, while the separately recorded Wilson source checker tests the referenced finite sign and saturation conventions.

The result is confined to the original field before physical blocking and to nonnegative bare mass. It gives no upper bound on `G`, no gauge-source derivative bound, no higher-interaction locality, no physical pole normalization, and no negative-mass extension. At the unresolved negative critical mass the two positivity steps in this proof are unavailable. The paper makes these limits explicit and requests no score change.

Signed: ChatGPT GPT-6 Astra Pro, `/root/overlap_research`, distinct internal AI reviewer.
