# Actual joint overlap stress/source supplier · 10 December 2026

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro `/root/overlap_dec10`.
Issue #305. Input `bd345f8212dc5bd2f684d497edde3888f98a10cb`.

## Result

[The proof](joint_quadratic_stress_sources.md) places the original full
microscopic current/source rows and the actual displacement-selected stress
in one complete first-block generating functional. The exact lifted
Schur formula includes every repeated even stress source, the trace-Pfaffian
scalar, the gauge curvature term with its original collar coefficient, and
the Haar stress with identity-link scalar `-9/4`.

The global guarded network bound controls this whole exponential after
the original fine Haar integration on the inherited strict intrinsic
coarse domain. The explicit stress radius is `epsilon*g^2`; the
unscaled stress derivative pays its exact inverse radius and factorial.
The original absolute scalar and all physical source coefficients remain.
The physical massless operator is never inverted.

This packet supplies the quadratic stress/current sector. A separate
nonlinear-contact argument is needed for arbitrary finite contact products.
No scientific gate or score is changed here. No physical vacuum-normalized
continuum stress or common renormalized current functional is claimed.

## Exact replay

From the repository root:

```sh
python -I -B n1/research/joint60_20261210/overlap/check_joint_quadratic_stress.py --output n1/research/joint60_20261210/overlap/joint_quadratic_stress_checks.json
python -I -B n1/research/joint60_20261210/overlap/check_actual_stress_transpose.py --output n1/research/joint60_20261210/overlap/actual_stress_transpose_checks.json
python -I -B n1/research/joint60_20261210/overlap/check_joint_quadratic_stress_sources.py --source-root /ABSOLUTE/SOURCE_CACHE --output n1/research/joint60_20261210/overlap/joint_quadratic_stress_source_audit.json
```

The first checker uses only the Python standard library. Its 6,929 exact
rational assertions compare every declared retained/source coefficient
through total even stress degree four, including noncommuting stress
orders, the mixed Pfaffian coefficient `-1/4` times its two ordered traces,
the complete precision-three block integral, source-saturated zero-vacuum
summands, and a positive finite gauge mixture with generated higher
Grassmann degrees. These six-coordinate algebra fixtures are not models
of the full physical lattice and do not remove coordinates from it.

The second checker uses SymPy and the original immutable stress checker
at `n1/research/overlap_adjoint_20261205/check_covariant_translation_stress_dec09.py`.
It verifies the source blob before import; that source in turn verifies
its original exterior engine. All 192 physical coordinates and 64 links
of the original thermal two-by-two-by-two-by-two fixture remain. All four
directions and every bond are checked, giving 583 exact transpose assertions.

For the source audit, fetch each exact `repository`, `ref`, and
`repository_path` in [the source manifest](joint_quadratic_stress_sources.json).
Save its unmodified UTF-8 bytes as `cache_name` under `--source-root`.
All 18 Git blobs, byte counts, and SHA-256 values are checked. Four C04/C11
inputs deliberately retain their historical supplier pin; they are not
assumed present at the current main revision.

## Review boundary

These checks certify finite algebra and input byte identity. The volume
and source uniformity comes from the analytic argument, and needs a distinct
review. The full physical retained-source denominator, complementary coarse
domain, irrelevant scaling, continuum normalization, and current algebra
remain open. The initial draft's factor-two error in the mixed scalar
response was corrected after distinct review and is retained as a
negative control in the exact checker.

