# Independent scope assessment of the overlap many-link opening

Human operator: Li Botao.
Reviewer: OpenAI GPT-5.6 Luna, distinct internal GPT reviewer. This is not external human approval and not approval from a different model family.
Date: 12 December 2026.
Issue: #305, adjoint-overlap route.
Input base: `7cd04130c4fd087b984ac7ce257df1064d7c31ed`.
Primary proof commits: `ca6581287974d3e017ae0b2141836a29511f4ca9` and `8fd794c10f6d744f8e3f2ab701c40142143b191a`.
Later density proof: `94f3290154bde3e3619629f5fb4b4d5aaca987a5`.
Latest physical-consequence proof: `32cc8b0b4cfa518c058d2933563b7a5739f2140c`.

The first two proofs and their checkers change four files and 893 lines from the input base. The later density proof adds two files and 358 lines; the latest physical-consequence packet adds two files and 360 lines. The ledger is unchanged at the latest tip: `n1/milestones/ledger.json` has Git blob `247ea74b8bf2b5a803ebe017fe132760790d4cd4`. No repository, ledger, posting, or external state was changed by this assessment.

Decision: the finite checker replays pass, and the analytic claims are accepted only at their explicitly restricted field-class scopes. The opening gives a genuine conditional volume gain, but it does not close the unrestricted massless overlap normalization required by C14 or C18.

## Immutable artifact ledger

All listed blobs are the exact bytes at the latest tip `32cc8b0b4cfa518c058d2933563b7a5739f2140c`.

| Proof | Blob | Checker | Blob | Proof commit |
|---|---|---|---|---|
| `overlap_many_links_dec12.md` | `ea3ef033520ea51019dfa62972e6e66160d92f5c` | `check_overlap_many_links_dec12.py` | `09f9598bfa877e489f79df873eda21606c2d59f5` | `ca6581287974d3e017ae0b2141836a29511f4ca9` |
| `overlap_joint_opening_dec12.md` | `5a3f620d50a30e191860d46b68f33a1dc9625322` | `check_overlap_joint_opening_dec12.py` | `5103393094412cd0600a489e01ef48b9b3628a99` | `8fd794c10f6d744f8e3f2ab701c40142143b191a` |
| `overlap_joint_density_dec12.md` | `4f74e22e1cd8825819e3395bfdf498945a879f93` | `check_overlap_joint_density_dec12.py` | `5f5f195b158b9cf3063cdc3c4c28a79135fef3a4` | `94f3290154bde3e3619629f5fb4b4d5aaca987a5` |
| `overlap_opening_sources_dec12.md` | `417a3df8282b50ac41b9460efa52ef29d570662f` | `check_overlap_opening_sources_dec12.py` | `bccabce8914e75b5cbb9efc2d6635d71eb05b0f7` | `32cc8b0b4cfa518c058d2933563b7a5739f2140c` |

The final opening commit `8fd794c...` explicitly restricts all field sets to the positive gauge-weight locus while retaining every fermionic Pfaffian zero there. This is the final pin used below.

## Portable checker replay

Run from the repository root using immutable final-tip bytes:

```sh
for f in \
  check_overlap_many_links_dec12.py \
  check_overlap_joint_opening_dec12.py \
  check_overlap_joint_density_dec12.py \
  check_overlap_opening_sources_dec12.py
do
  python3 -I -B - < <(git show 32cc8b0b4cfa518c058d2933563b7a5739f2140c:n1/research/joint65_20261211/$f)
done
```

All four commands exited with status zero:

| Checker | Total |
|---|---:|
| `check_overlap_many_links_dec12.py` | 3,717 |
| `check_overlap_joint_opening_dec12.py` | 18,552 |
| `check_overlap_joint_density_dec12.py` | 10,601 |
| `check_overlap_opening_sources_dec12.py` | 9,814 |

The finite tests check the stated Schur identities, moving projections, sparse estimates, ordered-list normalization, field-shift comparison, variance addition, mixed differences, and four-dimensional Fourier powers. They do not evaluate the interacting Haar integral or prove the analytic thermodynamic limits.

## Analytic scope and field-dependent multiplicity audit

### Simultaneous link variation

The many-link proof starts with a neutral lowest quartet whose singular value obeys $\sigma\le C_0V^{-2/3}$ and whose fifth singular value is at least $c_0V^{-1/2}$. It chooses at most $L=V^{1/8}$ mutually separated link shapes and assumes bounded local readings together with

$$
\left(\sum_{i\ne j\ \mathrm{chosen,\ ordered}}
\|K_i R K_j\|_{\mathrm{HS}}^2\right)^{1/2}
\le B V^{-1/4}.
$$

The Schur-compression identities give simultaneous spectral stability, hard determinant factorization, and local control of the moving low projection and inverse. The pairwise separation makes the non-additive stencil remainder trace-norm negligible. The proof retains exact zero Pfaffians and never divides by a low singular value.

The result is conditional on the chosen readings and cross-term bound. It is not an unrestricted gauge-field theorem.

### Field class and support correction

The opening defines a field class $\mathcal A$ with a small neutral quartet, a hard Hilbert–Schmidt bound, a gauge-energy deficit bound, and a positive fraction of sites with a nontrivial product of the two chiral line profiles. The corrected final pin restricts every field set in the opening proof to the positive gauge-weight locus. Its complement contributes zero to the undivided integral. Fermionic Pfaffian zeros remain included.

This correction removes the support ambiguity in the conditional density argument. It does not remove the other restrictions defining $\mathcal A$, and it does not turn the conditional estimate into a full-vacuum estimate.

### Ordered-list selection and subset multiplicity

At each field, the proof defines

$$
M(U)=\sum_i\int f_i(U,z)\,d\nu_i(z\mid U_i)
$$

and samples ordered lists of $L$ translates and centers with independent factors $f_i/M(U)$. A successful list has probability at least one half on $\mathcal A$. This ordered-list sampling is the key multiplicity device: the proof does not sum over all subsets of good translates.

For a fixed successful list and centers, section 4 compares every filling $U'$ in the same link balls with the reference filling $U$:

$$
f_i(U,z_i)\le f_i(U',z_i)+C/L,\qquad
M(U')\le M(U)+CV/L.
$$

Since $M(U)\ge\theta V$, the product of denominators costs at most $(1+C/L)^L$, which is bounded independently of $L$. Padding each numerator by $C_1/L$ makes the right-hand ordered-list density normalize to at most one after summing over translates and allowing repeats. Thus the field-dependent selection does not introduce an exponential-in-$L$ subset factor.

I find this part internally consistent under the stated pointwise comparison. Its needed hypotheses are the uniform section-4 comparison for every filling in the same balls, Haar symmetry of the center balls, and measurability of the spectral tests. The checker exercises the finite analogue of the normalization and padding, but does not establish these analytic hypotheses.

### Conditional vacuum gain

For a fixed successful ordered list, centers, and exterior links, the proof freezes the hard projection and compares the conditional vacuum density with a product probability on the selected link balls. Separation prevents gauge faces from coupling distinct selected shapes. The many-link hard determinant estimate gives a product of one-shape factors up to a small joint error; no uniform product bound is silently assumed.

Each good shape has a two-link mixed Schur derivative, giving a variance contribution of order $h^4$ to $V S_i$. Independence under the product conditional probability makes these variances add over at least a fixed fraction of the $L$ good shapes. Since the four Schur singular values coincide,

$$
\int p_0w_\beta\,d\lambda
\ge \frac{cLh^4}{V^2}\int b\,w_\beta\,d\lambda.
$$

The field-dependent selection is then integrated by taking the supremum of the left selection weight, applying the pointwise weight comparison to every filling, and using the conditional vacuum inequality. The ordered-list normalization on the right is at most one. The resulting estimate gains $Lh^4/V^2$ on every field class $\mathcal A$ after integration.

The proof explicitly concludes that it does not bound the unrestricted one-mark odds by a constant. Two or more quartets below the hard threshold and separated chiral profiles require further analysis.

### Later four-dimensional density consequence

The later density proof uses the same positive-gauge field class and the same conditional product law. It strengthens the good-shape condition to a nine-dimensional Hessian lower bound for every unit output covector, expands the multi-shape remainder by the number of off-diagonal factors, and obtains a four-dimensional characteristic-function density bound of order $L^{-2}$. Restoring the vacuum normalization gives, for

$$
s_*=\frac{\sqrt L\,h^2}{V},
$$

the restricted small-pole estimates

$$
\frac{s_*^2}{Z_0}\int_{\mathcal A\cap\{\sigma\le s\}}p_h\,d\mu_\beta
\le C\left(\frac{s}{s_*}\right)^4,
\qquad
\mathbb P_0(\mathcal A,\sigma\le s)
\le C\left(\frac{s}{s_*}\right)^6.
$$

This is a genuine strengthening: it improves the pole tail and gives bounded moments of $(s_*/\sigma)^p$ on $\mathcal A$ for $0<p<6$. It still explicitly retains the $\mathcal A$ restriction and supplies no unrestricted one-mark odds bound.

### Latest physical-consequence packet

Commit `32cc8b0b4cfa518c058d2933563b7a5739f2140c` adds `overlap_opening_sources_dec12.md` and its checker. Its terminal estimate uses the actual transported physical coisometry at $b=N/32$, retains the positive contact exponent, and proves on the class $\mathcal T$ with the stated inverse and profile conditions

$$
\mathbb P_0(\mathcal T,T_b>Rp_0)\le CR^{-3},\qquad
Z_0^{-1}\int_{\mathcal T\cap\{T_b>Rp_0\}}T_b\,d\mu_\beta\le CR^{-2},
$$

and bounded moments for $1\le p<3$. There is no selected-class renormalization. The proof uses the earlier conditional pole tail and explicitly retains the zero-Pfaffian locus.

Without terminal visibility, the two-current result defines a translation-invariant class $\mathcal G_2$ and gives

$$
\mathbb E_0[\mathbf1_{\mathcal G_2}|B_{xy}|]
\le C(\beta^{-\epsilon/2}+\beta^2/\sqrt L+\beta V^{-1/4}),
$$

with the stated comparison to the free massless current after subtracting the complementary contribution. For four currents, the class $\mathcal G_4$ leaves the residual positive mark

$$
b_{\rm rem}^2=Z_0^{-1}\int_{\mathcal G_4^c}Y_x^2(\operatorname{tr}_x\Pi_h)\operatorname{tr}_x(\Pi_hM)\,d\mu_\beta,
$$

and proves

$$
|\mathcal W_0-\mathcal W_{0,\mathrm f}|
\le o(1)+C(b_{\rm rem}+b_{\rm rem}^2).
$$

The packet is a conditional supplier only. It does not establish the remaining neutral or charged terminal bound, vanishing of the remaining current marks, or convergence in physical smearing norms.

## Scientific limitations

1. The analytic gain is for $\mathcal A$, not the full original gauge ensemble. The class requires a neutral lowest quartet, hard Hilbert–Schmidt control, gauge-energy control, and a positive density of separated profile sites.

2. The field-dependent subset multiplicity is controlled by ordered-list sampling and the padded normalization, not by a direct sum over subsets. This is adequate if the pointwise section-4 comparison holds uniformly over every filling in each selected product ball. The finite checker does not prove that uniform analytic comparison.

3. The conditional density factorization uses separated shapes and the many-link determinant error. It does not establish a global lower bound for the full massless vacuum, nor does it control configurations with multiple unresolved quartets outside $\mathcal A$.

4. The later density proof improves the conditional pole tail but its own final line leaves the unrestricted one-mark odds open. No full source ratio, physical row normalization, or scale-induction closure follows.

## Unchanged ledger comparison

The actual overlap ledger remains unchanged:

| Gate | Existing status | Effect of this packet |
|---|---|---|
| C14 | Partial, $1/2$ | Unchanged. The packet supplies a conditional neutral-quartet cofactor and later conditional pole moments, but not full physical-resolution source integrability, unrestricted near-zero ratios, or a valid normalization mechanism on the complete ensemble. |
| C18 | Partial, $1/2$ | Unchanged. The factor $L$ improves a selected vacuum/cofactor comparison, but the proof does not extract the complete extensive vacuum normalization or prevent volume loss for all retained source functionals. |
| B08 and D/E/F gates | Unchanged | The packet is an overlap massless-source estimate. It supplies no Wilson trajectory, physical charge-domain theorem, continuum hierarchy, complete Ward defect, or supersymmetry algebra result. |

No nondefault grade is assigned. No score, acceptance criterion, or ledger status changes. The packet is a substantive conditional supplier for future C14/C18 work, not a completion of either gate.

Signed scope assessment: **OpenAI GPT-5.6 Luna**, distinct internal GPT reviewer. This attribution is neither external human approval nor approval from a different model family.
