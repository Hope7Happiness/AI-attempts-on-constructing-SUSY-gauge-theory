# Interacting soft-mass response and the physical tuning trajectory

**24 November 2026 (Pacific user date). Human operator: Li Botao. Author: GPT-6 Astra Pro,
mass/extraction agent. Task: stage45-physical-closure-20261124,
[Issue 72](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/72).**

The live issue was read before editing: it is open and assigned to
`lbotao399-stack`. This work owns only
`n1/research/stage45_20261124/mass/`. The input is canonical commit
`a573a6a4aab8412655530317e6e4fae2dac7e617`, tree
`c938d6df1f4907cc62a864e23e037947d3389358`. No score or shared ledger is
changed here. The route is ordinary Wilson gauge plus one adjoint
Wilson Majorana field, with the original thermal spin structure.

## Frozen objective and the first missing estimate

B08 requires a gauge-invariant renormalization condition for zero soft
gluino mass, existence of its interacting bare trajectory, additive
tuning control, and membership of that trajectory in the required
locality and physical-source domain. An interacting first-step zero is
insufficient unless its physical interpretation and transport are proved.
The complete C13 extraction and C12 admitted-input component retain
all source contacts and higher fermion degrees; they do not themselves
prove actual next-input membership or a physical mass trajectory.

The first missing mass estimate is uniform transversality of a specified
physical-resolution Ward condition with respect to the original bare
mass, together with a signed physical-source normalization on its entire
tuning interval. Bounds must be uniform in the cutoff, volume and number
of actual blocking steps. The derivative is a connected insertion of
the complete transported original scalar mass operator. It is not the
derivative of a selected quadratic reference alone.

## Concurrent evidence checked before selecting new work

All entries below are open pull-request evidence, not silently imported
canonical results.

| Source | Exact head | Relevant result and limit |
|---|---|---|
| PR 53 | `e4cb1f45343b6a95ae3d01983605a93c6eb9eaae` | A unique interacting first-step signed thermal mass root, volume-uniform quadratic and mass-derivative estimates, finite-volume separated Ward roots, and critical-size signed normalization. It leaves the physical interacting trajectory open. |
| PR 61 | `7a44ebc9390f7c99a4be9e8adf090a20d219eef2` | A small signed sufficient source window and spectral-tail bounds. It does not identify the critical mass. |
| PR 64 | `88f1891ae032b842649df4456ab73ad47d77da05` | The formal Wilson one-loop critical coefficient is strictly below minus nine twentieths; its magnitude exceeds the stated small sufficient window. No nonperturbative trajectory follows. |
| PR 66 | `ecf4bf18270a3bc73b8352c063baa08c694e0895` | Odd-source suppression and a local scalar description on a noncritical signed interval. This cannot be used as a massless physical trajectory. |

In PR 53 the files actually read include `one_step_mass.md`,
`c13_mass_bridge.md`, `exact_running_mass_kernels.md`, and
`signed_window/critical_mass_anchored_normalization.md` together with
`critical_mass_ward_gram_lower.md`. Its first-step root already includes
the full normalized lifted-Pfaffian mass covariance. Repeating that
derivation is not a new B08 result. Its critical-size sign estimate is
still extensive:

\[
 \log\frac{Z_{\rm abs}(m)}{Z_m}
 \le C_M N^4\beta^{-3/2}(1+\log\beta)^2,
 \qquad |m|\le M/\beta,\quad \beta=4\log N/K.
\]

The constants and notation in this display are those of that exact
source. It does not imply a cutoff-uniform normalization of the first
unsaturated physical singular pair.

Issue 69 separately owns the exact signed free transport, endpoint
precision and lifted gaps in `critical_closure_20261125/`; none of those
files is edited here. Issue 62/PR 64 owns the one-loop reproduction.

## New calculation and independent review plan

1. Derive the exact complete mass-response transport and connected
   derivative hierarchy from the existing normalized kernels. Retain
   every scalar and Grassmann coefficient and all original Ward contacts.
2. Test whether the existing real-mass admitted-input bounds alone imply
   mass transversality. An explicit local mass-dependent input tests
   this proposed inference without changing the physical Wilson claim.
3. Analyze a local reflected-forest auxiliary kernel that preserves the
   complete physical integral and removes the extra reflection-odd mass
   channels. A single global forest label must first pass a locality
   check; its higher connected coefficients cannot be dropped.
4. Give an explicit backward mass recursion only with all derivative and
   domain hypotheses stated. The actual interacting hypotheses remain
   the work to be proved, not an assumption earning B08 credit.

Every bounded theorem and obstruction will be separately identified.
The grouped free-mean theorem is reviewed independently in this
directory. Research acceptance requires a second agent's scope review;
no result here is represented as external human refereeing.
