# Independent technical review: Wilson holonomy with spatial spin signs

Issue #270, `november-majorana-source-pressure-20261201`.

Date: 20 December 2026 UTC. Input base:
`2723903ba33b75e43ae681bba77096e6dc7b3405`.

Technical commit: `a666b76950950f21768562de15d3febbe8475189`.

Proof blob: `ae656f3ca0b9d4b3870cb6ec70d400f2cdd0ce06`.
Checker blob: `c037cf0e55259ef2fdb8c38943be9bec21f2e469`.

Operator and proof author: Li Botao, OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_holonomy_spin_dec20.py
```

Result: `PASS 96764 exact assertions`.

## Technical audit

The seam move is implemented by a diagonal site-sign conjugation on the two
spin components and three colors. Its Grassmann Jacobian is one, it commutes
with site rotations and static matrices, and it leaves the temporal trace
unchanged. Thus all eight independent spatial spin choices reduce to the
same local transfer algebra with unitary shifted spatial operators.

The identity
`B_m=(m+1)1+1/2 sum_i(1-T_i)^dagger(1-T_i)` has the correct normalization.
Weakening individual spatial hops by real factors of modulus at most one
preserves the stated lower and upper bounds. The coherent derivative estimate
retains both endpoint bilinears and the mutual second-derivative contact, so
the relative form bounds and tile estimates apply without a parity assumption.
The kinetic/spatial paired bases use the same eigenvalue square-root ratio on
every static tensor; no boundary correction enters the added static slots.

The static maximum comparison is conditional on the explicitly stated
positive trace, bounded-label, local-limit, and bounded-ratio hypotheses. The
adjoint Coulomb comparison includes both orders and the adjoint metric, and
the output labels are unrestricted. The seam transport preserves the local
Fock isometry, center action, and nonvanishing triplet insertion.

The occupation extension has the correct shifted momentum grid
`k_i=(2 pi n_i+theta_i)/N`; the grid is invariant under momentum reversal,
and the image formula carries the phase `exp(i p dot theta)`. The row-tail,
off-diagonal resolvent, and free-count estimates are insensitive to the seam
sign. The local Gauss term therefore has the same color-traceless annihilation
and vanishing Fock contribution in every spatial spin structure.

The application retains the original thermal divisor. Its current, flow,
potential, separation, and bounded-deficit arguments use the preceding
conditional estimates on fixed lifts. The finite checker covers seam
conjugation, shifted Fourier sums, spin caps, and center action; it does not
independently prove the cited analytic supplier lemmas.

## Verdict

No finite sign, seam, Fourier-grid, spin-cap, center-action, or ordering defect
was found. The extension is valid under its stated conditional suppliers:
positive trace, bounded static labels, local-limit and bounded-ratio
hypotheses, coherent derivative bounds, and the cited static comparison,
occupation, flow, potential, and separation results. It does not by itself
close the full Wilson C14/C18 source hierarchy, additive tuning, or continuum
limit.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
