# Distinct integration review of the repaired overlap mass insertion

12 December 2026, Asia/Shanghai. Human operator: Li Botao. Task #305,
adjoint_overlap, B08.5. Reviewer: ChatGPT GPT-6 Astra Pro /root.
The repair was written by the separately assigned /root/pending_pr_audit.
This is a distinct internal AI review within the GPT family; it supplies
no different-family grade approval, external refereeing or formal proof.

## Reviewed bytes and source inputs

The review is against the repaired proof blob
`cf87a5ca8f4c0271ce23ba1b0eaa12414444ee57` and checker blob
`c5e8b26c3010709f7eb105a11c1356cd57e371d1`. The accompanying first audit
has blob `541b2be8feba9a9d03a454579f82232d1c023495`.
These hashes were recomputed from the exact local bytes after the repair
author froze the files.

I independently read the complete repaired note and checker, then the
original physical kernel in `uv20_exact_blocking.md` and original mass
prescription in `ward_mass_response.md` at the PR's input
`4c5eca75db969d1e115854f00fcf1255184fb0fc`. Their blobs,
`f1c9be16f985bef85869c7c86f04981537aa3ca4` and
`bfeb3590a2e32586bb552a71563ea9ea547b0acd`, respectively, are unchanged
on integration main `64c71169bc8e64d511c79e6a0814c296cbf57b78`.

## Analytic decision

**Accept the corrected finite identity and its explicit conditional
locality statement.** The source's positive Berezin exponent, all twelve
spin-color coordinates, physical average and factor of three are retained.
The scalar `3^(-6 V_c)` now appears in the complete unnormalized density.
At mass one its normalization is exactly

\[
3^{-6V_c}2^{6V_c}(3/2)^{6V_c}=1.
\]

Charge compatibility and `QQ^dagger=1` establish the Pfaffian factor with
the original orientation by continuous deformation from the identity.
The omitted-factor expression instead integrates to `3^(6 V_c)` and
cannot be the original normalized block.

The mass derivative retains both the lifted scalar trace and retained
quadratic derivative. The restored scalar is independent of mass. The
polynomial identity is differentiated before a singular mass endpoint;
no background vacuum Pfaffian is divided out. Equation (15a) explicitly
inserts each original source before fine integration and recovers its
undivided original integral after retained-field integration. This fixes
the distinction between transporting arbitrary fine sources and merely
integrating the source-free coarse density.

The fixed-physical-coupling chain rule keeps the gauge-action response.
The physical mass is `N mathfrak m / ell`. The microscopic axial identity
is not promoted to an unproved local symmetry of the complete coarse
action. The old discussion of PR #334 is historical and is not an input
to this acceptance.

## Independent replay and acceptance boundary

I ran from the repository root:

```sh
python3 -I -B n1/research/overlap_adjoint_20261205/check_b085_local_mass_insertion.py
```

The full four-variable exterior calculation gave retained density
`2/3 + chi_1 chi_2`, integral `1`, and missing-scalar control `3`.
All four regular mass values passed; the singular derivative tuple was
`(58/75, 58/75, 2/3, 2/3)` and the connected quartic coefficient was
`108/28561`. The literal 81-site averaging norm and mass-one scalar
identities at coarse volumes 16, 32 and 54 also passed.

The checker independently multiplies the physical kernel before fine
integration; it does not reconstruct its expected result from the Schur
formula. Its finite examples check algebra, signs and normalization.
The source theorem supplies the complete finite-dimensional argument.

Uniform physical critical-trajectory locality, gauge-integrated connected
source bounds, the required scalar-body lower bound and Ward transversality
remain open. B08.5 remains partial. The canonical scientific ledger,
assessment and acceptance criteria are unchanged by this integration.
