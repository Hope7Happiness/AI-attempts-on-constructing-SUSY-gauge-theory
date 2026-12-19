# Independent review: charged terminal words and sitewise regular families

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`
Operator: Li Botao
Review date: 19 December 2026 UTC
Audited immutable commit: `5e90a59327875eec223120422d694314ef7ddfb4`
Template clarification: `6920500e747efa58857c53b24ca2fb2ff5355a57`

## Verdict

Conditionally acceptable on the charged event intersected with the full path and sitewise regularity tests. The integrated powers, smooth frame cutoffs, dressed/smooth family construction, and every-site bounds are coherent under the cited cluster-tree, template, and smooth spectral inputs. The result does not assert that these open families exhaust the massless vacuum or control their complement.

At checker commit `4659f3c0dba7503ba87f94a6be572e6dc7f51c1c`, `check_overlap_charge_dec19.py` returned `3184 exact checks passed`. The categories cover bordered determinants, Pfaffian powers, singular-$K$ updates, signs and index compression, quaternionic color contractions, finite rotations, placement gains, terminal powers, and strict action gain.

## Integrated powers

The lifted charged density obeys the charged comparison bound $N^{(10-\delta)k}Z_0$. Combining it with the cluster-tree minor factor for index $|\nu|=4k$ gives

$$
N^{(10-\delta)k}
\left(\frac{L^4}{N^5}\right)^{2k}
\left(\frac{L^4}{N}\right)^{l-2k}
\le N^{-(\delta-8\theta)k},
$$

for $L=N^\theta$. The choice $\theta<\delta/8$ is therefore sufficient. The argument uses the original gauge weight and remains valid at exact zeros because the complementary-minor estimate is polynomial and never divides by the charged vacuum density.

## Smooth and dressed families

The smooth seed is perturbed in a flat exterior ball so that terminal detection and full-rank kernel evaluation hold simultaneously. The additional noise about a dressed center changes each link by $O(N^{-1})$ in fundamental chord. The fast gauge dressing itself is of order $A/\sqrt\beta$; its relative estimate gives the required small graph error. The fixed fifth gap preserves four zero slots, index, and terminal detection for sufficiently small added noise. The charged vacuum density is identically zero on the exact charged zero sector, so no positive charged vacuum mass is asserted there. The issue is control of the source contribution outside the tested event. The local energy comparison and smooth-kernel compactness give a positive fraction of sites on which the rescaled evaluated two-plane retains a uniform lower singular-value margin. The ceiling $L=\lceil N^\theta\rceil$ changes only fixed constants in the power estimate.

The template clarification correctly supports the needed compact defect: its chiral evaluation map is injective in the opposite Weyl space, its infinite-lattice modes are compactness-controlled, and its real-analytic Fredholm continuation supplies the finite seed. These are imported analytic inputs rather than consequences of the terminal note alone.

## Every-site estimates

The smooth Wilson form bound and four-dimensional Sobolev inequality give the pointwise $J$ estimate

$$
\|P_x(1+G^2)^{-1/2}\|\le C/N,
\qquad
\operatorname{Tr}J^2\le CN^2.
$$

The chartwise $L^p$ comparison, exponential kernel row sums, and finite atlas then yield the stronger uniform bound $V\operatorname{Tr}(P_xP)\le C$ at every site. The collar remains positive by the strict link/face balls. This step is conditional on the cited nontrivial-bundle comparison and its uniform $L^p$ multiplier estimates; it is not obtained solely from an average site bound.

The frame-dependent lower singular-value test is made smooth by upper Gram cutoffs and a determinant cutoff. Averaging over the compact quaternionic frame manifold is legitimate because the construction is frame-independent and has a uniform positive spherical-ball measure. Flow derivatives remain $O(L^{l/2})$ for fixed order.

## Scope

The result controls bounded fixed-resolution terminal words, contacts, and spectators on the explicitly tested charged families in original $Z_0$ units. It does not prove that the families or the larger spectral/path event have positive limiting vacuum mass, nor does it control growing low rank, fields failing the spatial/path tests, protected sectors beyond the stated event, signed normalization outside the event, or continuum/volume reconstruction. It is an input to C14/C18 rather than a completion of either; no complete C14, C18, D01, D02, D03, D04, or E11 closure follows.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
