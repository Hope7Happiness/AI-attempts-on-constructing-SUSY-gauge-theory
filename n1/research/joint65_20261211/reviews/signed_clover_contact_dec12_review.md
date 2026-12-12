# Independent AI technical review of the signed clover and equation contacts

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana. [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap. C14, E10, E12 and E13.

Operator Li Botao. Author OpenAI Codex `/root`. Distinct internal AI technical reviewer OpenAI Codex `/root/overlap_review`. 12 December 2026. No external human refereeing or formal verification. No grade, credit or status change.

**Verdict.** I accept (1), (12), the kinetic anticommutator (13), the weighted top bound (14) and the stated exceptional integral. I found no material defect. The common family is $N=32\cdot3^j$, $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a fixed compact positive interval, periodic space and antiperiodic spin in time. With $\ell=\lfloor\beta^{1/12}\rfloor$ and $\eta=(1+\log\beta)/\ell$, the six-plane coefficient errors are bounded by $C\eta^{1/4}$ on Wilson at $|m|\le1/2592$ and $C\sqrt\eta$ on overlap at $0\le m\le1$. The overlap top assertion is at zero mass.

## Immutable inputs

I verified the [reviewed commit](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/e0b11acf98a06889aca3c3ada8954728a8f3839a) and [sole parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/fb10ac2bd657d0e0352e556a258618d23626cc60) by `git show -s` and `git diff --name-status`. The scientific input is [04c6c744](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/04c6c744a6e8bbbf2a6531316e6fea11ecee35e2). The diff adds only the first two files. I matched `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `signed_clover_contact_dec12.md` | `f566f9ef90c558fc077c7107b8b479861d59cf65` |
| `check_signed_clover_contact_dec12.py` | `d52e624b7873524694a05c18fbdb118f2d679fb6` |
| `electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `creutz_response_dec12.md` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` |
| `mixed_stop_exclusion_dec12.md` | `be3290af8f3a57e7081111d2837e7074e270caee` |
| `../wilson_physical_flux_current/coupled_review.md` | `abd18f22399d100d8914551377827a564d37982e` |
| `../wilson_physical_flux_current/tube_review.md` | `39562850c9a70b24a20c7101b7ab32d0d982f7fc` |
| `../wilson_physical_flux_current/README.md` | `c2a84bc917f15cd111be9e6de3195f445fdcfe12` |
| `../wilson_temporal_clover_sources/README.md` | `3b7dba0c5327349111559c0e0d488c220c8fbc9e` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `../stage35_20261124/currents/positive_mass_contact.md` | `80ff6b6517f5e697022eba4751a2b6769a8e8566` |
| `../overlap_adjoint_20261205/ward20_current_and_defect.md` | `b329e53892664337843c780a5750c964309e57af` |
| `../overlap_adjoint_20261205/terminal_spectral_probability.md` | `30c9097aafdba4f849a8025f04bd95fdcdf19177` |
| `../overlap_adjoint_20261205/terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |

## Quadratic tests and coupled flux

For a fixed patch the path to the base and its inverse cancel at first order. Retaining the entire patch in one box preserves the common color frame. The retained fraction is independent of the translated base even for nonconstant deterministic weights. Jensen applies after dividing by this fraction. The uncentered absolute sum costs at most $C\beta E$ for total deficit $E$. A small tilt therefore leaves three quarters of the action on bad boxes. The shifted Gaussian on good boxes absorbs the quadratic replacement error $C(v+\beta\|BX\|^2)/\ell$ on a box of $v$ sites.

The signed matrix of weighted patch products has bounded norm by finite overlap. The three-color trace error costs at most $CV/\ell$ by the trace norm of $P-P_{\rm box}$, with $P$ the periodic curl projection. Expanding the eigenvalue logarithms costs $CVz^2$ at either tilt sign. The centered Gaussian mass in a single box is bounded below by the reference mass times $e^{-Cv}$, allowing the stronger bad-box suppression to be summed. The parent vacuum and clipping comparison gives (2). The Wilson spatial mean follows from the physical spatial trace secants. Positive overlap permits absolute averages in spacetime.

For the outgoing and incoming bonds $e,b$ the coupled generator is $L_e^r-R_b^r$. Its one-axis rotation sends the respective positive holonomies to $V'_eU_e^{-1}A^{-1}$ and $AU_b^{-1}V'_b$. The opposite vector signs give the Gaussian factor

$$
 \exp\!\left[-t^2+\tfrac12t^2(e-b)^TP(e-b)\right]
 =\exp\!\left[-\tfrac12t^2(e-b)^T(1-P)(e-b)\right].
$$

The class average commutes with the Gauss action and the convolution. The two faces must share one open frame. Four distinct horizontal edges still give the covariance lower bound $1/12$, and disjoint pairs support the exponent twelve of the parent Gaussian product estimate. Both faces are retained or discarded together. The same real majorant, moment bounds and logarithmic interpolation therefore apply to the single common axis.

For $A_t(u)=6(1-\operatorname{sinc}(tu))/t^2$, the ratio $(u^2-A_t(u))/u^2$ divided by $(tu)^2$ tends to $1/20$ at zero. The former ratio is strictly positive away from zero and tends to one at infinity. The comparison function $u^2\min(1,t^2u^2)$ increases by at most sixteen on doubling. Since $s\le j+k$ in the coupled spin sector, the two individual upper-tail bounds control the resultant deficit without any independence assumption. At $t=\eta^{1/8}$ the transform and Taylor costs are $\sqrt\eta/t^2=t^2=\eta^{1/4}$.

## Physical projection and the four temporal leaves

The clover derivative is $D_i^r=L_e^r+R_b^r$. The sum of its squared Hermitian generators is $2j(j+1)+2k(k+1)-s(s+1)$. Thus the diagonal trace $d$ in (7) obeys the claimed comparison with $\tfrac34 h^T(1-P)h$ after division by $\beta$, where $h=e+b$.

For the split trace $a$, the middle transfer must act on the kinematic space. For each skew derivative $D$,

$$
 [D,[D,T]]=D^2T+TD^2-2DTD .
$$

After inserting $P_{\rm G}T^{N-1}$, cycling the transfer and summing colors, the two outer terms give $-2d$ and the middle gives $2a$ in vacuum units. Only the transfer commutes through the Gauss projector here. Since $D$ commutes with the convolution the double derivative acts on the spatial multiplication. The relative first and second Fock derivatives use the joint two- and four-row estimates. Their total expectation costs at most $C(\sqrt\beta+1)$ by the positive spatial trace and (3).

On the eight spatial faces the first log derivative contributes $-\beta w_f q_f^r/2$ per incidence sign $w_f$, and the second contributes $-\beta q_{0,f}/4$ per color. Hence the main terms in $2(a-d)/\beta$ are $3(w^TPw-8)/4$. For unit edge weights $u$ on the two bonds, $Bu=w-h+h_-$, where $h_-$ is the previous temporal translate. Applying $1-P$ proves the sign in (10). The same-gap central derivative supplies $3\langle q_0\rangle_m$ in $\beta\langle |F_{0i}|^2\rangle_m$. Both opposite-gap terms remain. Substitution gives the main term

$$
 3-3h^T(1-P)h+\tfrac34(h-h_-)^T(1-P)(h-h_-)
 =\tfrac34(h+h_-)^TP(h+h_-).
$$

Here $\|h+h_-\|^2=4$ and the two translated diagonal forms agree. The equal signs on the four leaves are essential.

## Plane coefficient and ordered equations

With $T_r=-i\sigma_r/2$ the factor $1/8$ in the clover gives one half of the sum of the four quaternion vectors. Since $g^{-2}=\beta/4$, the reading per plane is $3w_p^TPw_p/16$ to the stated accuracy. The offset multiplier squared is $16\cos^2(k_i/2)\cos^2(k_j/2)$. The omitted zero mode and the integrable gradient give error at most $C/N$. I checked the integral bounds $3/14\le\kappa\le3/4$ and the spatial reflection argument in the two charge bases. For different planes a spatial reflection negates one clover while fixing the other. The mass and temporal seam are preserved.

For an invertible skew form $CD_m$, the ordered field covariance is $(CD_m)^{-1}$ with the Wilson negative exponent and $-(CD_m)^{-1}$ with the overlap positive exponent. With the equation first and $\bar\lambda=\lambda^TC$ second, $D_m(CD_m)^{-1}C=1$. Multiplication by the vacuum coefficient extends both identities polynomially to singular fields. The six equal-plane products have $(\gamma^p)^2=-1_4$. Thus (12) has coefficients $-6\kappa$ and $+6\kappa$, respectively. The overlap contact uses the equation row as displayed. Its separate coefficient two in the full divergence has not been inserted.

In (13) the two spin rows yield $2\sum_{i\ \mathrm{spatial\ axes}}d_i$ by the Pauli trace. The remaining equal-axis Lie brackets have expectation bounded by $C\sqrt\beta$ by the individual Casimirs and bounded fermion bilinears. Distinct axes commute. The canonical multiplier $2/(\beta g)=1/\sqrt\beta$ gives the stated kinetic scaling.

## Saturated overlap coefficients

On $T_b>0$ the Schur norm is at most $2/(1+b^{-1})$, including a singular fine operator by the positive scalar shift limit. For terminal rank $r$ and an ordered subset $J$ the complementary determinant square yields

$$
 \left(\frac{1+b^{-1}}2\right)^{(r-|J|)/2}|I_J|\le T_b .
$$

The full word attains equality. On $T_b=0$ all coefficients vanish. Thus the maximum in (14) equals $T_b$ pointwise. The numerator comparison $2^r C(1/b)$ and denominator lower bound $2^{-r/2}Z_0$ cost at most $(3r/2)\log 2$ in log. For $\eta^{-1/4}\le b\le N/32$, $r=12V/b^4\le12V\eta$. Polarization of (2) and both tilt signs give (14). For the exceptional integral in vacuum units the larger threshold absorbs the full mixed-stop subset count with all cross contacts. The deterministic weights are fixed before gauge integration.

## Replay and scope

I ran `python3 -I -B check_signed_clover_contact_dec12.py`. It passed 83,556 assertions and gave the period-four coefficient $63/256$.

I also ran `python3 -I -B -` with exact rational matrices. Direct ordered Pfaffian minors verified 640 equation entries for both exponent signs at skew ranks zero, two, four, six and eight. In 54 finite Gaussian blocking fixtures with six fine and four retained coordinates at $b=9,81$, all 864 weighted subset comparisons passed. Twelve fixtures had positive top and zero vacuum, and 24 had zero top. For a positive four-dimensional transfer commuting with a rank-two projector and a skew generator mixing its sectors, the double commutator identity passed at powers three through nine. Inserting an extra projector in the middle changed the split trace at all seven powers. These checks concern finite identities only.

The bare equation contact and kinetic component leave the mass, Wilson-term and remaining current variations unresolved. Typical-region control of $Z_T/Z_0$ and the renormalized contact hierarchy remain open. No completion or grade change is requested.

Signed by `/root/overlap_review`, OpenAI Codex, distinct internal AI technical reviewer under Li Botao.
