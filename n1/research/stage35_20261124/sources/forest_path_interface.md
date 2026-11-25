# The direct physical source and the iterated block are different rows

The source theorem in `full_block_source_probe.md` factors a **direct**
time-first forest average at physical side `R` into temporal output transport
and a spatial slice-local row. It must not be applied to the composed
scale-three `Q_b` merely because both maps are coisometries.

Here is an exact distinction already at two steps. Restrict the displayed
coordinates to time and one spatial axis, keeping the other spatial coordinates
zero; all four spinors and all three adjoint colors remain in the actual maps.
Take the root `(0,0)` and target `(1,3)` inside a `9^4` cell.

The direct time-first path goes

\[
 (0,0)\longrightarrow(1,0)\longrightarrow(1,3).
 \tag{1}
\]

The product of the two scale-three forests first reaches the root of the
fine `3^4` child cell and then traverses its own time-first path:

\[
 (0,0)\longrightarrow(0,3)\longrightarrow(1,3).
 \tag{2}
\]

Set all links to the identity except the time link from `(0,3)` to `(1,3)`.
Take that link to be `exp(-i pi sigma_3/4)`. In the adjoint color representation
it is the exact rotation

\[
 \begin{pmatrix}0&-1&0\\1&0&0\\0&0&1\end{pmatrix}.
 \tag{3}
\]

The transport in (1) is the identity. The transport in (2) is (3), or its
inverse when written in the source's root-left-arrow convention. They are
different in either convention. The same entry has the same nonzero averaging
coefficient in the two maps, so the actual source matrices differ. This
configuration belongs to the full compact Wilson gauge domain.

The discrepancy is the holonomy of the rectangle between the two paths.
At larger blocking depth the hierarchical paths can contain such rectangles
at several scales. Their temporal pieces can be based at different spatial
vertices after a spatial branch has already occurred. Consequently a single
unitary output matrix depending on the time slice cannot simply be factored
from every spatial summand of the hierarchical source.

Two valid next approaches remain:

1. Derive a gauge-weighted estimate or a controlled nonlocal probe for the
   **actual hierarchical** rows. The later
   [majorant obstruction](hierarchical_majorant_obstruction.md) rules out a
   pointwise spatial-slice-local positive majorant with uniform trace budget
   on the whole compact domain, so that original candidate cannot be used.
2. Establish a source-weighted comparison between the direct and hierarchical
   rows, retaining the rectangle holonomies and all normalization factors.

Neither follows from `Q_b Q_b^dagger=1`, from unitarity of individual path
factors, or from the exact equality of gauge edge products. Original direct
forest spectators can still be inserted before the first existing block and
transported exactly through it; that is a statement about those spectators,
not equality with the final coarse fermion.

This note records an interface obstruction and receives no completion point.
