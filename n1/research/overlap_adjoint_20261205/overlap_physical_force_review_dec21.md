# Independent review of the physical overlap force report

Issue #305, `overlap-adjoint-20261205`.

Initial review commit: `7cb44874d00a88aa119bfd834638ea6e8560e461`.

Updated proof commit: `24ce937e85984f402caf12789758f69b6bf8a78c`.

Base commit claimed by the report: `dfc756a0486892f97da2446a001cd213e541db0a`.

Updated physical-force report blob: `8396d0cfff26c1dac8c051cb6745736848d5b8f3`.

Checker blob: `a07a89b6e0c250fa387fb7415a54ba213fd21b82`.

Relevant source blobs:

- `ward20_current_and_defect.md`: `b329e53892664337843c780a5750c964309e57af`
- `chiral_supercurrent_first_ghost.md`: `1982ec9e425f945a31a7a378aee22cd60a42d2df`
- `chiral_supercurrent_contact.md`: `390a645bc9854d92fbb273236efeeeacede9a281`
- `one_susy_ghost_chiral_index_selection.md`: `e8c4b51bd6fdf69a43b60394a8247383a88a06a5`
- `overlap_signed_force_dec21.md`: `d20a213a205a53e2e9f601aa9b74adfdb4569127`
- `nonabelian_center_index.md`: `2d17682fdcb527df320e3797973cdd1b4a13802c`
- `spectral_mass.md`: `a810a09999f758d7e4cd4db668409fff03e6bf27`

Checker replay from the clean pinned checkout:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_physical_force_dec21.py
PASS 14988 exact assertions
```

The finite checker verifies the displayed spin identities, the ordered Berezin
signs in its four-component model, endpoint inversion and derivative signs,
thermal lift and seam identities, the four-corner Taylor coefficients, and the
coefficient `72/4=18`. It does not prove the imported pressure estimate, the
full overlap spectral calculus, the singular-stratum source identity, or the
continuum limit.

The regular algebra is consistent with the cited sources. In particular, the
positive-exponent contact has the stated minus sign, the endpoint force gives
the `-1/2` coefficient after the `1/g^2` row factor, the odd corner expansion
has coefficients `-2a`, `-a^3/12`, and `-a^3/4`, and the antiperiodic two-position
test gives the stated diagonal value `i sin(pi a)`. With
`beta <K^s_44> C -> 72 I P_s`, `g^2=4/beta`, and `V=a^{-4}`, the displayed
limit `18 i pi I` follows exactly. The source range for applying the signed
estimate to `I=h p_0` is valid only under the signed proof's stated second
moment and sigma-zero test-array hypotheses. Those hypotheses must remain
conditional imported assumptions.

The initial review flagged the singular extension because the earlier Ward
source allowed a two-dimensional index `+2` or `-2` kernel. The updated proof
closes that concern under its stated zero-center hypothesis. It pins the
all-component index theorem, observes that all six center periods vanish, and
uses the real-structure parity identity
`dim ker D = index(D) + 2 dim(ker D)_{chir=-1}`. Since the index is in `4 Z`
and the negative chiral multiplicity is even, every singular kernel in the
closed support has dimension in `4 Z`, so the two-slot case is excluded. The
Wilson-kernel gap makes the index locally constant, and the proof explicitly
extends the divisibility to a neighborhood before differentiation. I therefore
withdraw the earlier singular-stratum defect for this updated commit.

This acceptance remains conditional on the pinned all-component index theorem,
its zero-center specialization, and the stated real-structure and gap
hypotheses. The finite checker does not independently prove those imported
analytic inputs.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC. Updated after the
`24ce937e85984f402caf12789758f69b6bf8a78c` proof revision.
