# Independent review of the cubic overlap contact proof

Issue #305, `overlap-adjoint-20261205`.

Reviewed commit: `30b12787afccbfc6d0cb40e32f29ec6f0f616bfd`.

Base commit claimed by the report: `dfc756a0486892f97da2446a001cd213e541db0a`.

Proof blob: `b00f7d07ca787c8379a6a254734ad83a30c87170`.

Checker blob: `29a29242675bcbcc96e87a9748af7e0094f6b297`.

Relevant pinned inputs:

- `overlap_defect_products_dec21.md`: `65b96937d30778cb3f4bffd407e45f13c3cf1554`
- `marked_locality.md`: `0b5c0f5b8866befacdf4454b1467a008cdf697c7`
- `running_local_wilson_law.md`: `7f433d049d39cf1f46d652bf4a3da28cbb80682c`
- `overlap_physical_force_dec21.md`: `8396d0cfff26c1dac8c051cb6745736848d5b8f3`
- `check_ward_mass_response.py`: `76e412e4ec6a94d73991c38c30bc5e3df4dd72c0`

The checker was extracted from the pinned commit without changing repository
state and replayed with:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_cubic_contact_dec21.py
PASS 27548 exact assertions
```

The finite replay checks the marked vertex at all cosine corners, mixed-corner
vanishing, the color permutation sign, charge symmetry, the complete polarized
Fierz sum for all spin-column choices, the displayed alternating flat value,
spin reflections and coordinate exchanges, Clifford-basis coverage, signed
coordinate characters, the flat marked derivative, path sliding, lifted path
consistency, and thermal seam parity.

The flat comparison is internally coherent. The tree-frame loop estimate gives
the stated `delta` and `delta^2` controls from the face energy. The marked
locality series supplies the geometric factor `q^n` and the endpoint distance
constraint. The epsilon color contraction is invariant under simultaneous
conjugation, so its first differential at the flat configuration vanishes.
The quadratic remainder then has the claimed `delta^2` structure. The path
transport transposition and spin seam cancellation are consistent with the
specified lifted paths.

The free marked vertex has the correct two-end Fourier factors. At momentum
zero the two-end value is `gamma_mu`. At the all-minus corner the denominator
is `7` and the differentiated sine gives `-gamma_mu/7`. The checker verifies
both endpoint orders and the mixed zero. The color contraction contributes
`-6` with the stated orientation, while the determinant contributes the
permutation sign. The resulting alternating column
`(g/4)(-6)(-1/7)(2)(2)e_3 = 6g e_3/7` has the correct sign and coefficient.

The smooth-test cancellation is also algebraically consistent. The six
permutations reduce to the polarized donor Fierz identity. The checker tests
the full Fierz relation for all three column choices, not only the displayed
`e_1,e_2,e_3` example. The local loop-moment step correctly requires the
quadratic term because the linear term vanishes in the tree frame. Its use of
the local Wilson law and weighted site-mean concentration is an imported
analytic hypothesis, not a finite-checker consequence. The same is true of
uniform integrability of the scaled loop tails and the summation over marked
binomial terms.

No finite sign, marked-vertex, flat-comparison, Fierz, path, seam, or coverage
defect was found. The result remains conditional on the cited overlap gap,
marked locality, local loop law, energy estimate, and physical force/contact
inputs. It does not by itself establish the unrestricted bounded-test claim
without those analytic inputs, and it does not close the general
renormalization or continuum supercurrent problem.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
