# Analytic and scope review of the local Wilson spectral filter

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), Wilson–Majorana. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 12 December 2026, Los Angeles.

**Accepted through (8)** for each fixed $a>0$, fixed coefficient constant and fixed bound on distinguished multiplicity per center. The auxiliary inverse still includes the spectral shift.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| [Input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/5a30a25aeb748d2d64b7ccd8c702c519a2b53093) | `5a30a25aeb748d2d64b7ccd8c702c519a2b53093` | `6224251f699c98edde71051eb612475656d56b79` |
| Immediate parent | `c6e1e4da59d024631077291324e3b5b3f378c1ee` | `0aa3d53ca6ea4a6a72e1a7193799c1bd91e68792` |
| [Reviewed filter](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ce84f36373360af785998112ddee5b72903f0ddc) | `ce84f36373360af785998112ddee5b72903f0ddc` | `f8abc3696192eac62a3b650583d1d6f725fdfae7` |

| File | Git blob |
|---|---|
| `wilson_local_spectral_filter_dec13.md` | `25e55c61e8d90a18dfc293a1231bfcf28c83585e` |
| `check_wilson_local_spectral_filter_dec13.py` | `3abdb17e0588d6e23ab14bb7cb9cbd0cd9d0a253` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` |
| `wilson_signed_marks_dec12.md` | `18f53ebb511168a3489498d9f172d093ce5d0adc` |
| `wilson_many_line_dec12.md` | `0b9c9b70c2525f261b7132c1d999b318567fa96a` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `wilson_compact_pressure_dec12.md` | `040aac2f82b0fb505e4b23cd6bafa513cf13ef2d` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` |

I read the pinned [Gap.lean, lines 21–216](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216), blob `db71bd3e8cf38dc64154e75552717e434acbc64d`, and [Squares.lean, lines 57–106](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Finite/Squares.lean#L57-L106), blob `54c559d296f3d93181a2b035994c0d4967a9f8da`. Both returned file hashes agree. This was source inspection without a Lean build.

## Local use of the gap and the charge form

I retain the symbols of (1)–(8). The November gap theorem assumes global switch bounds. The note instead evaluates its expanded identity on $z$ supported inside radius $R-4$. All four directed path comparisons stay inside the good cube. The flat real seam factors agree on the two routes. For $A=1-T_i$ the entire Laplacian error in the quadratic form is

$$
 \operatorname{Re}\langle Az,[A,L_j]z\rangle,
 \qquad |\operatorname{Re}\langle Az,[A,L_j]z\rangle|
 \le 2e\|z\|^2 .
$$

The three other commutators add at most $3e\|z\|^2$ per pair. With six pairs and $e=u/120$ the negative mass estimate gives

$$
 \sqrt{1-30e}-(1-|m|)\ge |m|-u/4\ge 3u/4.
$$

Positive mass uses accretivity directly. The original shifts are unitary throughout. Compression occurs only on $H^2$ after (2). Its degree-$n$ polynomial reproduces the entire central row because $2n<R-4$ eventually. Multiplication by $J$ mixes only coordinates of that same site.

The real seams and adjoint rotations give $H^TJ=JH$, hence $[Jq(H)]^T=-Jq(H)$ and $B^\eta(t)$ is skew. Any real eigenvalue other than zero supplies a nonzero real part to the shifted scalar, while $q(0)+t=u+t>0$. The original negative exponent and $\operatorname{Pf}(C)$ division stay in $I^\eta$. No pointwise sign is required of the shifted Pfaffian.

## Polynomial degree and coefficient sums

The Chebyshev denominator is at least $\beta^{200}/2$. On the good compressed spectrum the norm is at most $2u\beta^{-200}$. On the full real interval the norm is at most $u$. The Laurent growth estimate on the interior strip of width $c/n$ gives $|q'|\le Cnu\le C\log\beta$. Thus the real denominator has modulus at least $cu/\log\beta$, uniformly for $t\ge0$. Passing to imaginary distance $c'u/(\log\beta)^2$ costs at most half this lower bound for small enough $c'$.

For a truncation of degree $j$ the two geometric tails together cost at most

$$
 C u^{-2}(\log\beta)^3
      \exp[-c j u/(\log\beta)^2].
$$

Taking $j=\lceil C u^{-1}(\log\beta)^3\rceil$ for fixed sufficiently large $C$ makes this at most $\beta^{-90}$, including the geometric prefactor. Multiplication by $16+u+\beta^2$ proves (4). The Laurent coefficients depend continuously on the shift on its compact range. Both $j+2n$ and $2n$ are eventually below $R$, including the factor $a^{-1}$ in the degree bound. For $t>\beta^2$ the residual is $-(H+\mathrm i q(H))/(\mathrm i t)$. Products $D^j Q$ have the correct inverse order.

For $Q,D$ divide by the stated scalar upper bounds on the **whole** approximation interval. A degree-$R$ polynomial of supremum at most one there has at most $R+1$ Chebyshev coefficients of modulus at most two. The recurrence and the bounded absolute quaternion coefficient sum per row of $H$ then cost at most $\exp(CR)$ per entry, with degree at most $2R$. The number of links in a cube never enters this coefficient estimate. All contributing paths have a common short lift and seam sign since $N>4R$. Products concatenate those lifts without discarding winding.

## Pure tails and terminal pressure

In (6) dropping touched indicators before reflecting is allowed by the positive pure density. Conjugation or reversal of a face preserves its deficit. Untouched faces lie strictly in the retained or discarded interior, so their reflected copies stay distinct. The expected surviving count is at least $k/2$ with fixed large $L_0$. The image estimate makes the mean terminal log price at most

$$
 9V\log 2\,\Pr(k'>0)-\tfrac12\beta\lambda\,\mathbb E k'
 \le C_{L_0}k-\tfrac14\beta\lambda k .
$$

Here the factor $2^{9V}$ follows by applying the one-link comparison at coupling ratio two in each of six orientations. At odd periods the shared slice is split by its positive spatial weight. Null branches cannot increase an upper bound on the logarithm.

Each greedily retained cube eliminates at most $C R^4$ members of any sublist, with the constant including the fixed center multiplicity. The witness entropy per retained cube is at most $\log(CR^4)$, absorbed by $c\beta u^2$. Thus (7) holds with rate at least $c_a\beta^{1/4}/(\log\beta)^{16}$, eventually greater than $200\log\beta$. Expanding the product of squared bounds and taking its pure expectation gives $(2\beta^{-200})^{l'}$ even for intersecting original cubes.

For clarity, the disjoint-box theorem in the signed-marks note uses a fixed coupling ratio. The required **moment** (2) at floor $1/\beta$ holds uniformly over the full compact ratio interval directly by the many-line estimate (2) with zero imaginary shift, followed by the signed pressure comparison (1). The additional log cost is at most $144 N^3/(1+m)$ for the second moment, absorbed by $CVs$ with $s=\beta^{-221/220}$. Complementary Pfaffians cost $\beta^{h'/2}$ for $h'$ unit rows, also at exact kernels. Cauchy–Schwarz leaves the factor $2^{l'/2}\beta^{-100l'}\le\beta^{-99l'}$.

## Growing reflections and scope

The November Schwarz lemma requires support and invariance. Here a cut polynomial is first expanded on the unprojected coherent space. Splitting each crossing quaternion costs at most four coordinate products per occurrence. The sum of absolute coefficients is paid before maximizing the two norms. Haar gluing of a repeated crossing uses one common auxiliary quaternion on that link, leaving at most one linear factor of norm at most one per occurrence. Interior scalar conjugation and link inversion preserve the good-cube bound. The split coherent source keeps the ordered lists on opposite sides of the full density. Odd permutations and the seam parity have unit modulus. Site sign changes have determinant one on twelve coordinates. Each axis change preserves the charge form, and only four changes are needed.

A first touch costs $CR$ in log units and creates at most $CR$ elementary factors. The expected total first touches are bounded by $CkR/L$. Later cuts have probability at most $2/N$ per elementary factor, with mean descendant count one, costing at most $CkR^2/L^2$ in total. Strict interiors preserve distinguished multiplicity even for coincident centers. Neither the term choices nor the auxiliary Haar variables change the footprint containment. The image in one axis must meet the initial **interval**, costing at most $C(L+R)/N$. Independence across axes supplies the fourth power once per cube.

After the terminal roots the log bound in $Z_4$ units is at most

$$
 CkR^2/L+C(k+h)s(L+R)^4+h\log(C\sqrt\beta)
 -99(1-CR/L)l\log\beta .
$$

Here $R^2/L\le C\beta^{-1/1760}(\log\beta)^8$ and $s(L+R)^4\le C\beta^{-1/440}$. Both vanish. The row cost absorbs its own pressure term and the scalar cost fits any fixed $\delta k$. This yields (8) uniformly in list lengths. An empty terminal word has unit cost.

I ran the immutable scripts via `git show` and `python3 -I -B -`. The filter, random-reflection, signed-mark and many-line checks passed 20,147, 112,169, 36,686 and 3,814 assertions respectively. Independent exact tests passed 116,047 assertions on doubled-grid folds, multiplicities, loss and arc intersections for periods 9 through 34, plus 320 on spin rotations, all sixteen sign lists and skew polynomial matrices with noncommuting real color rotations. The filter commit passed `git diff --check` against its parent.

Removing the shift, restoring nonlocal pairs and proving physical-resolution source and multiscale normalization estimates are outside this result. No C14 or C18 grade change.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, under Li Botao, 12 December 2026.
