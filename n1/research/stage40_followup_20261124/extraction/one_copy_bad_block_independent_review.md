# Independent review of the exact one-copy bad-block measures

**24 November 2026. Human operator: Li Botao. Independent AI reviewer:
ChatGPT, GPT-6 Astra Pro, hierarchical-source/extraction agent.**
The author of the reviewed lemma is the separate response-pair agent.

Reviewed [one_copy_bad_block_bound.md](../quartic/one_copy_bad_block_bound.md),
including the complete 732-coordinate cell convention, actual 80 forest
Haar variables, equations (1)--(16), and the radius-two decoration.

## Verdict

The exact scalar decomposition, integrated block bound, full source
decoration, and rooted animal bound are valid under the explicitly
displayed short/long norm conditions. They use the actual global lifted
stability estimate. They do not assume arbitrary-exterior conditional
rarity or stability after arbitrary large-field deletions.

The separate convergence step is
[one_copy_connected_logarithm.md](one_copy_connected_logarithm.md).
That theorem is authored by this reviewer and therefore requires its
own separately attributed review. The explicit actual parameter choice
must be checked in addition to the present elementary-measure lemma.

## Checks

1. **Normalization and unique components.** The standard Gaussian
   probability of a good cell is the complete 732-dimensional radial
   probability. Its exact polynomial-exponential formula has index
   \(365=732/2-1\). The factors \(p_r^{-|\Gamma_B|}\) in each block and
   the normalized good references outside them multiply to
   \(p_r^{-V_c}\), so the external \(p_r^{V_c}\) restores the original
   reference exactly. A compatible family of connected bad-center
   components is in one-to-one correspondence with its exact bad set.
   All 80 independent Haar matrices per cell are included.

2. **Every short factor is assigned exactly once.** A short factor
   touching a bad center has its entire declared support in that
   center's collar. If it touches two bad centers, the two collars
   overlap and belong to the same component. The good Mayer factor
   is zero on such a support. On every remaining support, one plus
   that factor equals the original complete factor. The values
   outside the good set are defined directly as zero, so no undefined
   product with an infinite logarithm occurs.

3. **Zero extension is in the actual compact domain.** On the support
   of the block measure, all hard Haar constraints touching its bad
   centers have been imposed. After zero extension outside the
   collar, every other hard support contains only good variables.
   The bound \(gB_Tr\le1/1920\), together with the stated mean bound,
   places those variables inside their principal compact domains.
   The actual full relative stability estimate therefore applies.

4. **No exterior-volume constant.** Every non-Haar potential, including
   each long fine-Pfaffian atom, has had its entire value at the zero
   fluctuation subtracted. Thus an omitted nonzero potential
   intersects the collar. Omitted short potentials are all-good;
   all long potentials have their global norm. Their sum costs at
   most \((\epsilon_{\rm s}+\epsilon_{\rm l})|\Gamma_B|\).
   The complete linear gauge term is included in
   \(\epsilon_{\rm s}\) through actual full stationarity.

5. **The 732-dimensional Gaussian factor.** The lower energy is
   \(\alpha\sum|\phi_x|^2\). Half the exponent at each bad center
   gives \(e^{-\alpha r^2|B|/2}\). Integrating the remaining
   \(e^{-\alpha|\phi_x|^2/2}\) against the standard Lebesgue
   normalization yields exactly \(\alpha^{-366}\) per whole cell.
   The good-normalization factor is at most \(2^{|\Gamma_B|}\).
   The retained Haar factors cost at most \(e^{H_N|B|}\).
   These are precisely the factors in equation (12).

6. **Complete radius-two source cost.** Each short retained-quadratic
   difference is bounded by twice its full compact atom norm.
   The transformed-root conversion is at most \(81v_N\), so its
   complete exponential coefficient norm is bounded by
   \(e^{162v_NJ_2|B|}\). This estimate retains all degrees generated
   by that exponential. Original-source contacts and their actual
   orbit variables are separately retained; they can be weak global
   factors at positive original-source radii without changing the
   retained radius two.

7. **Rooted counting.** A depth-first traversal bounds connected
   \(k\)-center animals by \(\Delta^{2(k-1)}\). At most \(n\)
   possible centers have a collar containing the specified root.
   Summing the resulting geometric series gives equation (15).
   Equation (16) implies both required inequalities for its
   denominator and numerator. The positive cost proportional to
   the full collar volume is present.

## Connected-support convention required in the application

A residual quadratic between two cells must be assigned a connected
path, or a finite connected set containing that path. Every dummy cell
used to make that declared support connected also belongs to its good
indicator. This preserves the exact decomposition and the zero-extension
argument. The residual error is exponentially small in the whitening
degree and can pay this finite path cost. Long scalar and source atoms
retain their full connected supports after the finite-range change.

The lemma and its connected-log application, by themselves, are uniform
real-coarse-background theorems. They do not assign actual local
coarse-background support to the moving mean or whitening coefficients,
and they do not establish a repeated-scale input trajectory.
