# Independent Wilson analytic and scope review

## Identity and immutable inputs

- Human operator: Li Botao.
- Note author/derivation attribution in the inputs: OpenAI Codex GPT-6, /root.
- Distinct internal reviewer: OpenAI Codex GPT-6, /root/scope.
- Main used by both notes: df4358f92cf7496665304329d514e5154c3539c1.
- Analytic-inverse commit: 9142b3cf0eb56aea5d811b13c26a2e9a6a054714.
- Wronskian-rate commit: 20829331560d93ea52051253a25d0e3baca2d70e.

The immutable Git blobs are:

    wilson_ward_analytic_inverse_dec13.md
      77ad455164a79acf96c053e0fc5821d34d579388
    check_wilson_ward_analytic_inverse_dec13.py
      8ad49186299d49649a83a16bee9b035c7f8a46e2
    wilson_wronskian_rate_dec13.md
      6d49cd3b3c25385441398bd70dac827e2c377329
    check_wilson_wronskian_rate_dec13.py
      3b89581efbeea6590687ad81615cae1a9707343

## Commands actually executed

    python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_ward_analytic_inverse_dec13.py
    Wilson analytic inverse rational checks passed: 104088

    python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_wronskian_rate_dec13.py
    Wilson Wronskian rational checks passed: 61992

    git diff --check df4358f92cf7496665304329d514e5154c3539c1 9142b3cf0eb56aea5d811b13c26a2e9a6a054714
    git diff --check df4358f92cf7496665304329d514e5154c3539c1 20829331560d93ea52051253a25d0e3baca2d70e

Both whitespace checks exited 0. No physical Haar integral, Lean build, or continuum computation was run.

## Analytic review

The Wronskian note gives an exact paired transfer identity for the two gamma-zero sectors. Its integrand is nonnegative before any asymptotic estimate, and the checker retains repeated energies, zero energy, reflected energies, odd periods, midpoint cancellation, all thermal images, and centered finite differences. The stated result is a logarithmic-rate statement for the full-current Wronskian at 4 <= t < N/2, not a lower bound for the Ward numerator or mixed determinant.

The sector-wise lower-mass input needed in that identity is available from the cited threshold result, but the new note should make the restriction explicit: its threshold lower bound is uniform for every unit eight-component list. Choosing a list supported in either fixed gamma-zero two-component sector supplies the corresponding F_s interval. Without this restriction the aggregate threshold measure alone would not suffice. With it, the Wronskian lower-rate step is scoped consistently.

The analytic-inverse note correctly keeps the undivided products Z_N Y before continuation. The claimed unnormalized sheet extension uses the pointwise canonical-density contraction F_s^(-1/2) F_z F_s^(-1/2), the real half-transfer bounds, the complete joint coherent insertion, and the mass-independent differentiated hopping. This is the necessary route to a bound proportional to Z_N(tau + Re z), rather than an unjustified product of separately normalized traces. The cited source blobs are:

    wilson_current_threshold_dec12.md
      1ce6e6d6e329665bb05a957bcf472e38bcc830e2
    wilson_sheet_mass_disk_dec12.md
      57ac94649b166c73ce2be4c51da5bffcf5a27361
    original_ward_common_zero_geometry.md
      878b4443251dbf02417eccb338b9781de718b051
    original physical current Wronskian source
      fea56c07aefea11f69174a4652f3d9c40f340e37

The slit maximum-principle continuation is mathematically coherent provided the preceding real-segment bound and the outer exp(CN) bound are used exactly as stated. After the square-root map, the harmonic measure of the outer arc is O(|zeta|); at the target radius the note has |zeta| <= beta^(-1/160), so the CN boundary cost is o(N). The corner regularization is needed and is stated. No power-law lower bound for the resulting radius is claimed.

The Jensen step is also correctly scoped. The centered partition and the undivided Wronskian product are entire, their central values are nonzero because the real Wronskian lower bound is used, and their outer-to-central logarithmic ratios are o(N). Hence the zero counts inside the half-radius disks are o(N). Cauchy then gives a common smaller radius with relative Wronskian error below 1/2, and the adjugate gives the inverse estimate. This argument does not count zeros of P or delta-hat, and it does not authorize division at a common zero.

## Scope against the original milestones

The two notes are useful bounded Wilson suppliers, but they do not close any full B08, C14, or C18 acceptance statement.

- B08: the notes do not prove an original physical Ward-numerator zero or controlled residual, a nonzero delta-hat at that witness, the required N P / delta-hat limit, endpoint signs, compatible mass/coupling trajectory, or physical engineering rescaling.
- C14: a fixed current-pair complex disk and fixed-roster sheet bound do not prove the complete physical-resolution source integrability estimate over the retained source family, near-zero/topological saturation control on the critical trajectory, or an absolute-to-signed partition-ratio bound.
- C18: neither note extracts the extensive vacuum term through the multiscale induction or proves cancellation sufficient to prevent an exponential-in-volume numerator/denominator loss for all normalized sources.

The checker assertions establish only their finite rational identities. No scientific grade, status, or score change is justified by this review.

Signed by OpenAI Codex GPT-6 /root/scope, under human operator Li Botao.
