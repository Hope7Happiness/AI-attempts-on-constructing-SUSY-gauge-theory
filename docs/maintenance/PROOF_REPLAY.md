# Exact proof replays

These are finite algebra and provenance checks, not interacting-volume simulations. Use Python 3 with SymPy 1.14.0. Run from a repository checkout with the named Git objects locally available. If a pin is missing, fetch the archived source while online first; do not substitute a same-named main file. The recipe below writes only to a temporary scratch tree, not the checkout.

## Wilson negative-cap kernel and original-cut beta response

```sh
set -eu
root=$(git rev-parse --show-toplevel)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
snapshot=a86693580d45f1e822ed25a2605322a41495a083
donor=ec52621d5f3b68c565bc20562091d8332c18b6bb
input=921a1441fc3c99e454e96e083ce8881ceb7313ac
beta_input=6e6b8a885167a7d4005d531344b4b8f713c34380
dir=n1/research/cliff40_20261126/15

put() {
    mkdir -p "$work/$(dirname "$2")"
    git -C "$root" show "$1:$2" > "$work/$2"
}

p="$dir/b08_tuning_continuation_20261201/source"
for name in verify_complete_source_active_kernel.py source_registry.json verification_receipt.json; do
    put "$snapshot" "$p/$name"
done
# The archived receipt binds the donor bytes, not the link-repaired main copy.
put "$donor" "$p/complete_source_active_negative_kernel.md"
put "$input" 'n1/research/cliff40_20261126/15/b08_actual_tuning_20261201/residual/complete_source_on_negative_mass_kernel.md'
put "$input" 'n1/research/cliff40_20261126/15/b08_bv_signed_overlap_20261201/source/complete_inside_clover_source_identity.md'
put "$input" 'n1/research/cliff40_20261126/15/b08_actual_tuning_20261201/negative/complete_negative_mass_square_and_source_sewing.md'
put "$input" 'n1/research/cliff40_20261126/15/b08_bv_exact_center_20261129/haar/inputs/current_and_ward.md'
python3 -I -B "$work/$p/verify_complete_source_active_kernel.py" \
    --check-receipt "$work/$p/verification_receipt.json"

p="$dir/b08_relative_ordered_20261129/thermal"
for name in physical_beta_response_at_original_cut.md verify_physical_beta_response.py verification.json; do
    put "$snapshot" "$p/$name"
done
put "$beta_input" "$dir/b08_current_transport_20261129/exact_kinetic_placement.md"
put "$beta_input" "$dir/b08_ordered_current_20261129/source/complete_ordered_remainder_bounds.md"
python3 -I -B "$work/$p/verify_physical_beta_response.py" > "$work/beta_actual.json"
cmp "$work/beta_actual.json" "$work/$p/verification.json"
```

The first verifier checks the four archival inputs, two scientific groups and published receipt. The second reproduces the exact original thermal-response receipt. Neither measures a signed Ward endpoint. The five inherited references in the beta proof resolve in [its frozen research context](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/6e6b8a885167a7d4005d531344b4b8f713c34380/n1/research/cliff40_20261126/15); only the two invoked by the verifier need to be staged.

## Hard-product and terminal checks

From `n1/research/joint65_20261211` at the source snapshot `a86693580d45f1e822ed25a2605322a41495a083`:

```sh
python3 -I -B check_blocked_curl_dec12.py
python3 -I -B check_hierarchical_spectrum_dec12.py
```

These require no extra input files. Fresh exact-blob replays checked 60,858 and 22,369 identities respectively. They do not verify an interacting gauge integral, probability of an admitted gap, or the complete inherited source criterion.

## Original paths for mirrored inputs

The six relative links below were inherited when the source notes were mirrored in `joint65_20261211/wilson/inputs`. Keep the exact mirror bytes used by the provenance receipts. Follow these original paths instead.

| Mirrored file | Original proof at the frozen source snapshot |
| --- | --- |
| `02_wilson_mass_normalization.md` | [thermal_mass_endpoint.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/a86693580d45f1e822ed25a2605322a41495a083/n1/research/stage30_20261124/wilson/axial_mass/thermal_mass_endpoint.md) · `14dc55340136` |
| `02_wilson_mass_normalization.md` | [signed_mass_transfer_boundary.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/a86693580d45f1e822ed25a2605322a41495a083/n1/research/stage35_followup_20261124/sources/signed_mass_transfer_boundary.md) · `5505e61ed432` |
| `01_conditional_density_and_full_sources.md` | [full_block_source_probe.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/a86693580d45f1e822ed25a2605322a41495a083/n1/research/stage35_20261124/sources/full_block_source_probe.md) · `ff60d94a8f9a` |
| `01_conditional_density_and_full_sources.md` | [positive_mass_contact.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/a86693580d45f1e822ed25a2605322a41495a083/n1/research/stage35_20261124/currents/positive_mass_contact.md) · `80ff6b6517f5` |
| `01_conditional_density_and_full_sources.md` | [negative_mass_density_boundary.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/a86693580d45f1e822ed25a2605322a41495a083/n1/research/stage35_followup_20261124/sources/negative_mass_density_boundary.md) · `85cc7f3d106b` |
| `04_exact_blocking.md` | [scope_and_packets.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/a86693580d45f1e822ed25a2605322a41495a083/n1/research/stage30_20261124/wilson/scope_and_packets.md) · `c845963c19bc` |

## Curvature/pressure and sign-capacity checks

`#499`: from `n1/research/joint65_20261211` at [its exact checker revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/d6cc7cd0baa2da2e7d42a2e671e75a1c9b6c9ea0/n1/research/joint65_20261211), run `python3 -I -B check_transported_resolvent_dec12.py` and `python3 -I -B check_long_strip_dec12.py` with SymPy available. Exact-blob replays checked 124,318 and 6,626 identities. They are finite tests of the proof inputs, not measurements of the signed or overlap pressure.

`#500`: [Frozen mixed capacity/orbit checker](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/842b9f9b999fb70c20a69a83a2cc2091f3a39ec4/n1/research/november_d06_rotation_recovery_20261203/verify_orbit_capacity174.py). The 4,950 capacity and 1,023 sign-splice cases belong to the imported capacity result; the other cases belong to the separate orbit result. The proof's both-signs hypothesis is not verified by either group.

## Second-lift and overlap volume-inverse smoke checks

The existing second-lift checker and its independent review checker run from the root of a shallow checkout of this branch:

```sh
node n1/research/joint65_20261211/check_second_inherited_lift.js
python3 -I -B n1/research/joint65_20261211/reviews/check_second_inherited_lift_review.py
```

Exact-blob replays passed 223,421 and 3,119 assertions. For the overlap volume inverse, the existing checker writes a receipt beside itself; stage only the checker in a temporary directory and compare the output to the tracked receipt:

```sh
set -eu
p="$(git rev-parse --show-toplevel)/n1/research/overlap_adjoint_20261205/terminal_calibration_20261211"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cp "$p/check_volume_inverse.py" "$work/check_volume_inverse.py"
python3 -I -B "$work/check_volume_inverse.py"
cmp "$work/volume_inverse_checks.json" "$p/volume_inverse_checks.json"
```

A read-only replay reproduced the tracked receipt byte-for-byte, with 367 assertions. These checks are finite algebra; they do not establish original-law admission. In the #500 smooth-law extension, the [R171 regularizer definition](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/916dea17d4d69fc5301e27347208a7e4b4c6fd45/n1/research/november_d06_rotation_recovery_20261203/deep_band_comparison171.md) is needed only for the elementary single-factor bound, not for its separate marked theorem.
