# Independent scope and grade review

Reviewer: `/root/scope`, GPT-5.6 Luna. This is an independent internal AI review from a model family different from the GPT-6 authors. Operator: Li Botao.

The scientific input is `04c6c744a6e8bbbf2a6531316e6fea11ecee35e2`. The electric-law commit is `fb10ac2bd657d0e0352e556a258618d23626cc60`, whose parent is `56b4349af60525a0119a1a8d0c4f198063a95af6`. The signed-clover commit is `e0b11acf98a06889aca3c3ada8954728a8f3839a`, whose parent is the electric-law commit. No repository file, registry, ledger, or score is changed by this review.

## Exact evidence pins

At commit `fb10ac2bd657d0e0352e556a258618d23626cc60`:

| File | Git blob |
|---|---|
| `n1/research/joint65_20261211/electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` |
| `n1/research/joint65_20261211/check_electric_thermal_law_dec12.py` | `c0f2b2c97b8f139e80b2913cf393e674ec30a8bb` |

At commit `e0b11acf98a06889aca3c3ada8954728a8f3839a`:

| File | Git blob |
|---|---|
| `n1/research/joint65_20261211/signed_clover_contact_dec12.md` | `f566f9ef90c558fc077c7107b8b479861d59cf65` |
| `n1/research/joint65_20261211/check_signed_clover_contact_dec12.py` | `d52e624b7873524694a05c18fbdb118f2d679fb6` |

Read-only replay on the child checkout gives:

```text
python3 -I -B n1/research/joint65_20261211/check_electric_thermal_law_dec12.py
electric thermal law ... total 46301
grid kappa on period four 63/256
python3 -I -B n1/research/joint65_20261211/check_signed_clover_contact_dec12.py
signed clover contact ... total 83556
```

The finite checkers cover the stated Bessel, character, projection, packing, sign, Casimir, Clifford, contact, rank, and symbol identities. They do not evaluate the full interacting thermal integrals, prove a continuum limit, or replace the source hierarchy.

## Electric thermal law

The electric proof keeps the original Wilson signed Majorana integral and the original positive overlap integral on

$$
N=32\cdot3^j,\qquad V=N^4,\qquad \ell=\left\lfloor\beta^{1/12}\right\rfloor,\qquad \eta=\frac{1+\log\beta}{\ell},
$$

with $\beta/\log N$ in a fixed positive compact interval. Wilson allows a fixed compact $J\subset(-1,\infty)$ and overlap allows $0\le m\le1$. For every fixed number $k$ of marked faces or bonds and fixed bounded test parameters, it proves a simultaneous Gaussian comparison with error bounded by $C_{J,k,T}\sqrt\eta$.

For Wilson electric labels, the commuting physical projections have a positive kinetic-centered law $Q$ even though the original signed gauge marginal is not pointwise positive. For the original face chords, the proof gives

$$
\left|\langle F(Y)\rangle_m-\mathbb E F\big((|G_i|)_{i\ \mathrm{faces}}\big)\right|\le C_{J,k}\sqrt\eta,
$$

for every real bounded one-Lipschitz test $F$ on the marked nonnegative radii. For one face in any plane, including a signed Wilson temporal face,

$$
\left|\beta\langle E_f\rangle_m-\frac34\right|\le C_J\sqrt\eta.
$$

In the Wilson interval $|m|\le1/2592$, the temporal quaternion moments satisfy

$$
\left|\mathbb E_Q\frac{l(l+2)}\beta-\frac32\right|
+\left|\beta\langle|\boldsymbol q|^2\rangle_m-\frac32\right|
+\beta|\langle E_f^2\rangle_m|\le C\eta^{1/4}.
$$

The proof constructs the bounded electric multiplier and its unbounded real kernel, packs a positive density of disjoint patterns, and controls fixed moments through an open Gaussian product inequality. It derives the signed temporal first moment and removes the electric moment cutoff. These results are valid for fixed $k$ and bounded tests. They do not give an absolute spacetime bound for arbitrary marked fermion coefficients at physical resolution. The proof itself states that C14 and C18 remain open beyond the displayed observables.

## Signed clover contacts

For each plane pair $p,q$, the signed-clover proof defines the four-leaf clover coefficient

$$
G_{pq}(x)=\frac1{g^2}\sum_{r\ \mathrm{colors}}F_p^r(x)F_q^r(x).
$$

In the original vacuum, uniformly in the stated mass domains, it obtains

$$
\left|\langle G_{pq}(x)\rangle_m-\kappa\delta_{pq}\right|
\le
\begin{cases}
C\eta^{1/4}&\text{Wilson},\\
C\sqrt\eta&\text{overlap},
\end{cases}
$$

where

$$
\kappa=3\int_{[-\pi,\pi]^4}
\cos^2(k_i/2)\cos^2(k_j/2)
\frac{\sin^2(k_i/2)+\sin^2(k_j/2)}{\sum_{\mu\ \mathrm{axes}}\sin^2(k_\mu/2)}
\frac{d^4k}{(2\pi)^4},qquad \frac3{14}\le\kappa\le\frac34.
$$

The positive temporal square therefore has an inverse contact coefficient bounded uniformly at sufficiently large cutoffs. The proof also establishes centered quadratic tests on fixed finite spacetime patches,

$$
\frac1{Z_m}\int C(u')e^{zS}\,d\mu_\beta\le\exp\left[C V(\eta+z^2)\right],
$$

for sufficiently small fixed $|z|$ and $0<u'\le\eta^{1/4}$. It derives a coupled two-bond law, a Wilson temporal clover moment, and the corresponding spatial and overlap clover moments. It obtains local equation contacts with opposite Wilson and overlap fermion signs and an inverse bound controlled by $\kappa$.

For Wilson the kinetic current anticommutator also has a strictly positive limiting quadratic form. This is a kinetic-current result. The proof explicitly says that the full supercharge anticommutator requires the other current terms and their contacts.

For overlap top words at every ternary width satisfying $\eta^{-1/4}\le b\le N/32$, it proves a uniform normalized bound for all $r=12V/b^4$ top coordinates, all ordered subsets, all plane labels, and all deterministic weights $|a_x|\le1$. In the notation of the proof,

$$
\frac1{Z_T}\int |L_{pq}|
\max_{J\ \mathrm{subsets}}
\left(\frac{1+b^{-1}}2\right)^{(r-|J|)/2}|I_J|\,d\mu_\beta
\le C\sqrt\eta.
$$

The complement factor $((1+b^{-1})/2)^{(r-|J|)/2}$ is retained in this estimate. At fixed resolution $N/b=32$, it is bounded by a fixed constant. The estimate controls the top words in top units and gives a separate vacuum-unit exceptional estimate. The ratio $Z_T/Z_0$ on the typical region and the renormalized contact hierarchy remain unresolved. Additional gluino rows require derivatives of the source rows.

## Comparison with map 1.7.0

### C14

Map 1.7.0 requires:

1. Physical-resolution infrared and source integrability for the selected observables and blocking norm.
2. Retention and control of near-zero quartets and topological saturation with weighted source coefficients or a valid low-moment or resolvent criterion.
3. For the chiral-pair route, uniform control of the near-zero expectation ratio and separated profile factor, or another proved normalization mechanism.

The electric law gives a fixed-$k$ Gaussian law for bounded electric or face tests. The clover result gives fixed finite-patch quadratic tests, a positive local coefficient matrix, and fixed-resolution overlap top-word control. These are genuine partial suppliers. They do not control arbitrary marked fermion coefficients at physical resolution, do not close the full source hierarchy, and do not supply the overlap near-zero expectation ratio with its terminal normalization. The Wilson statements remain signed and do not construct a critical mass trajectory.

Decision: Wilson--Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$. No nondefault grade is justified.

### C18

Map 1.7.0 requires:

1. Extraction of the extensive vacuum contribution and a bound on the remaining normalization in the same scale induction.
2. Uniform normalized retained source functionals after all gauge and fermion integrations.
3. Exclusion of an uncontrolled exponential-in-volume numerator or denominator loss in physical observables.

The fixed-pattern electric cumulant bounds and clover quadratic bounds do not extract the complete vacuum scalar through the scale induction. The overlap top-word estimate leaves $Z_T/Z_0$ and the renormalized contact hierarchy unresolved. The signed Wilson local estimates do not provide a positive normalized full-history law. Fixed finite patches and fixed $k$ do not prevent a source loss when the physical hierarchy grows.

Decision: Wilson--Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$. No nondefault grade is justified.

### E10

Map 1.7.0 requires:

1. Renormalized Schwinger--Dyson identities for the gauge and Majorana fields in the same continuum source functional.
2. Every contact term when these equations are inserted beside an arbitrary physical composite observable.
3. Proof that replacing an equation-of-motion term in the current channel produces only the prescribed contacts.

The signed-clover result computes substantial finite-cutoff local contacts and their Wilson or overlap signs. Its contact matrix has an inverse bounded by $2/\kappa$ for sufficiently large cutoffs. However, the result is explicitly a bare local equation contact. It does not subtract the Wilson mass and Wilson-term variations, does not establish both renormalized field equations in one continuum source functional, and does not treat arbitrary physical composite insertions or the current-channel replacement.

Decision: Wilson--Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$. No status or grade change is justified.

### E12

Map 1.7.0 requires:

1. The local contact distribution when a renormalized supercurrent collides with each generator of the physical observable algebra and its allowed composite products.
2. The intended full supersymmetry transformation with exact coefficients, fermionic signs, and operator mixing.
3. Explicit improvement and contact-scheme freedom preserving the fixed physical transformation normalization.

The clover matrix and the signed gluino equation contact are not a renormalized single-supercurrent transformation distribution. The Wilson kinetic current result omits the other current terms and their contacts. The overlap top-word result is a source-coefficient bound at fixed resolution, not a transformation law for every physical generator and composite product. No E12 clause is closed.

Decision: Wilson--Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$. No status or grade change is justified.

### E13

Map 1.7.0 requires:

1. Renormalization of two and then arbitrary finite products of supercurrent insertions on coincident and nested collision diagonals.
2. The local current-current contact supplying the stress tensor and all gauge, derivative, improvement, or surface terms.
3. Compatibility of different collision orders and overlapping subtractions.

The two-bond Wilson contact and the clover quadratic identities are not a two-supercurrent collision algebra. The proof does not construct the renormalized multi-current source functional, the stress-tensor contact, or compatible overlapping subtractions. The positive kinetic-current quadratic form is not a current-current operator identity.

Decision: Wilson--Majorana remains partial, grade $1/2$. Adjoint overlap remains partial, grade $1/2$. No status or grade change is justified.

## Errors and scope boundaries

No material source-file transcription error was found in the pinned proof texts. The displayed section ordering and the single temporal-mark sentence are consistent with the files at their pinned commits.

The electric proof uses fixed $k$, bounded tests, and logarithmic thermal scaling. The signed-clover proof uses fixed finite patches and fixed-resolution top words. Neither scope is the arbitrary physical source hierarchy required by C14 or C18.

The clover equation contact is a bare finite-cutoff contact. The proof itself states that Wilson mass and Wilson-term variations have not been subtracted. This is the material obstruction to treating it as E10 closure.

The overlap top-word estimate has a normalized fixed-resolution bound, but its typical-region ratio $Z_T/Z_0$ and renormalized contact hierarchy remain unresolved. This is the material obstruction to treating it as E12 or E13 closure and to upgrading C18.

## Independent route decision

| Gate | Wilson--Majorana | Adjoint overlap | Independent decision |
|---|---:|---:|---|
| C14, weight 2 | partial, $1/2$ | partial, $1/2$ | No change |
| C18, weight 1 | partial, $1/2$ | partial, $1/2$ | No change |
| E10, weight 1 | partial, $1/2$ | partial, $1/2$ | No change |
| E12, weight 2 | partial, $1/2$ | partial, $1/2$ | No change |
| E13, weight 2 | partial, $1/2$ | partial, $1/2$ | No change |

The two results are accepted as substantial partial suppliers within their stated scopes. No gate closes, no nondefault grade is defensible, and no ledger change is justified on either route.

Signed: `/root/scope`, GPT-5.6 Luna, independent internal AI reviewer. Operator: Li Botao.
