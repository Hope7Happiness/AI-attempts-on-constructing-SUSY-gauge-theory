# The simultaneous momentum constraint in a native XuGap block

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
· [XuGap](../mass_gap_formal_20261227/COMPLETION.md)
· [H1 and U1 diagnostics](../mass_gap_h1_u1_progress_20261228/SCORE.md)

For a nonzero block from input window $k$ to output window $j$ there
is **one** frequency $\xi$ at which the Fourier transform of the
Schwartz test is nonzero. Set $z=-2\pi\xi$ and write $z=(t,s)$ for
the actual time and space projections. Then

$$
d=|t-(j-k)|<2,\qquad \|s\|+d<j+k+4. \tag{1}
$$

The same $\xi$ satisfies both strict inequalities. This excludes
blocks which survive the two separate tests $d<2$ and
$\|s\|<j+k+4$. For example, for $j=4,k=1$ take a small Fourier
neighborhood of $t=4,\|s\|=17/2$ in the $z$ variables. Both separate
tests hold there, yet the sum is near $19/2>9$ and the entire block
is zero at every scale. The frequency sign is fixed by the outgoing
wave, the incoming inverse wave and the Fourier convention in Lean.

[The existing temporal result](../mass_gap_h1_D1_actual_global_temporal_window_20261229/README.md)
already supplies the H1.D1 high column. The extension here treats
**all** pairs of windows, simultaneous space and time support,
the exact cone geometry, and the two different one-sided time support
conditions. It also gives an independent path from the original
Schwartz integral to the short-test theorem. No repeat grade is claimed.

## Which operator is tested

Take the joint spectrum $S$, an arbitrary positive sequence $E_i$ and
the [coherent polynomially bounded array](../mass_gap_h1_native_point_transfer_20261228/RawBlocks.lean)
$D_{lmi}$. Write $P_c$ for the actual energy cut. The output screen is
$P_{(j+2)E_i}-P_{jE_i}$ for $j>0$, and $P_{2E_i}$ for $j=0$.
The input screen uses $k$ in the same convention. Thus the first
window retains the zero-energy atom. Between these screens is the
integral of $f(x)$ times $D_{j+2,k+2,i}$ translated by $x/E_i$,
with the original two exterior projections. This is exactly
`nativeWindowData` of `blocks` via `native_screen` and `sample_window`.

At the physical specialization $0<E_i\le1$ the array is
$E_i^{-5}$ times the point form of one field component on its two
actual cuts, at the origin. The bound used is
[FifthBound](../mass_gap_h1_native_point_transfer_20261228/FieldPair.lean)
and its [rectangular consequence](../mass_gap_h1_native_point_transfer_20261228/Rectangles.lean).
No asymptotic condition on the sequence or density of spectral values
is needed for (1).

## Proof and sharpness

1. [SlabMesh](SlabMesh.lean) approximates both screened translation
   waves in norm at each displacement by finite sums of phases. The
   approximants are contractions. Their tags belong to
   $W_j=\{(a,p):j\le a\le j+2,\ \|p\|\le a\}$ on output and to $-W_k$
   on input. Raising a mesh tag's time up to the lower face can only
   decrease its distance to a spectral point in the window. This
   changes no spectral projection. In particular the closed faces
   are constraints on **tags**.
2. [HighWindows](HighWindows.lean) evaluates every term of a finite
   two-sided sandwich. If $\widehat f(-(u-v)/(2\pi))$ vanishes for
   all $u\in W_j,v\in W_k$, each integral vanishes. Domination by
   $|f(x)|\,\|D_{j+2,k+2,i}\|$ passes to the actual sandwich.
   A surviving block therefore requires a point of the nonzero set,
   even when the spectrum has atoms. No independent choice of one
   spatial and one temporal frequency is made.
3. [TransferGeometry](TransferGeometry.lean) proves both directions
   of the formula for $W_j-W_k$, using the **weak** inequalities
   of (1). Given such $z$, the largest allowed sum of the two
   energies is $A=j+k+4-d$. Take $a=(A+t)/2$, $b=(A-t)/2$.
   They are in their windows, $A>0$, and the spatial vectors
   $(a/A)s,-(b/A)s$ have norms at most $a,b$. Conversely the
   triangle inequality and the four faces give the same budget.
   To get strict inequalities, move $z$ slightly toward
   $(j-k,0)$. This multiplies both costs by a factor just below
   one, preserving Fourier nonvanishing by continuity.
   Sharpness here describes the geometric envelope. An allowed
   frequency need not occur in the spectrum or couple to this field.

### One-sided and two-sided bandwidth

If every nonzero Fourier value has $\xi_0\ge l$, then $j\ge k+J$
forces a zero block for any natural $J>2-2\pi l$. An upper bound
$\xi_0\le r$ gives the reverse zero region $k\ge j+J$ for
$J>2+2\pi r$. Compact time projection supplies both, uniformly in $i$.
For a two-sided interval $[l,r]$ the physical
`point_strip` theorem also excludes equality at either threshold,
by (1). The spatial Fourier support can be unbounded. The ordinary Schwartz
test with no such restriction still has the rapid row bounds.

## Back to the physical component

[NativeColumn](NativeColumn.lean) proves translation covariance with
$E_i^{-1}$ on the original integral. For an array with growth exponent
$p$, one continuous nonnegative cost $P(f)$ vanishing at zero bounds
the $j,0$ column by $P(f)(1+j)^p/(1+j)^{p+2}$ uniformly in $i$.
Along with exact high zeros, linearity and rapid estimates this supplies
the inputs to the
[original Eq. (13) cone approximation](../mass_gap_h1_native_cone_density_20261228/ActualNativeConeApproxFrom13.lean).

[PhysicalWindows](PhysicalWindows.lean) applies this to a single component
with its actual bound. Given an ultrafilter, a fixed smooth vector in
the unit energy cut, any Schwartz $g$, and $\eta,\epsilon>0$, there
exists a test $f$ supported in $|x_0|+\|\mathbf x\|<\eta$ with action
within $\epsilon$ on that vector. The approximating rectangular
operators are identified with the compact smears of that same field
using the original $E_i^{-1}f(E_i x)$ normalization. The test may depend
on the vector. This gives neither operator-norm density nor a lattice
construction of the continuum sector or its fifth-power bound.

## Reproduction

Use a Git checkout containing
[the pinned input](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/d05df492f67d3f354eee861cb3ddd762a8294c18)
and prepare the [official Lean project](../mass_gap_formal_20261227/)
with its locked packages and mathlib objects. From this directory run

```sh
python3 -I -B -W error verify.py --sources-only
python3 -I -B -W error verify.py --jobs 2
```

[verify.py](verify.py) reads the two historical source tables without
running their Python programs, checks the actual Git blobs, and builds
only the transitive import closure under a fresh root with Lean 4.19.0
`--trust=0`. The optional `--out` must name a new directory. No existing
project object files are used in a full run. The expected counts are
491 modules, 2,158 distinct axiom reports, and all 31 public declarations
in these five files checked again from one import. Unexpected diagnostics,
report mismatches or dependencies outside `propext`, `Classical.choice`
and `Quot.sound` fail the check. The source-only command checks the graph
and report manifest without running the kernel.

Human operator Li Botao. Proof, implementation and internal checks by
OpenAI Codex GPT-6 /root, 29 December 2026. Independent scope review
remains separate.
