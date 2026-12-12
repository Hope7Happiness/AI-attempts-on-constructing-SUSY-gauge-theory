# Independent review of the exact all-level free inverse bound

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/gate_audit`. Date: 12 December 2026, Asia/Shanghai.

Reviewed file: `all_level_free_gap_exact.md`, SHA-256
`7938bab1ce70c9de02fc4cae7b924e374b206c9076f798bfb5ee972b8d026b76`.
The original symbol and Woodbury formulas were checked against
`blocked_art_safe.md`, `blocked_art_uniform_safe.md`,
`along_uniform_inverse.md`, and `along_all_levels.md` in this directory.
The primary immutable source blobs are identified in the reviewed file.

**Verdict: accept the stated exact free theorem, including**

\[
\sup_{b\in\{1,3,9,\ldots,\infty\}}\sup_k
\|\widehat X_K(k)^{-1}\|\le\frac{702027}{256}.
\]

This is a distinct internal AI review. The improved primitive bound and
the inverse estimate were supplied by `/root`; the written proof was
assembled and checked by `/root/overlap_review`. This reviewer did not
originate those estimates and checked their algebra and assumptions
independently. No grade change follows from this review alone.

## 1. Full aliases and the only singular auxiliary vector

The Fejer sum is exactly normalized. In the source's one-coordinate
finite Fourier sum, the difference of the two Fourier indices lies
strictly between minus b and b. The sum over the complete residue class
therefore kills every off-diagonal index pair and leaves exactly one
after the stated normalization. The four-coordinate product remains a
positive family with sum one. No alias is dropped in the estimate.

For negative kappa, every principal coordinate of the fine momentum is
strictly between minus pi/2 and pi/2. The source's identity for omega
gives omega minus kappa at most two, and the sine norm is at least
2/pi times the momentum norm. For nonnegative kappa the primitive
vector norm is at most one. Every fine alias has norm at least
the principal coarse momentum norm divided by b. Multiplication by
the actual factor 2/(b+1), followed by the normalized Fejer sum,
therefore gives the bound six whenever the principal coarse momentum
norm is at least pi/3. This includes b=1.

The selected zero ternary alias has weight squared at least 256/6561.
Every one of the other eighty ternary aliases has at least one
principal coordinate of magnitude at least pi/3. The same bound six
thus applies to every other alias, uniformly in the blocking level.

The infinite-level argument is valid independently of the previous
numerical strip certificate. For each nonzero alias coordinate, the
weight is bounded by (2 times its absolute integer value minus one)
to power minus two; for a zero coordinate the weight is at most one.
The product is summable over all four integer coordinates. The
remaining primitive vector factor is uniformly bounded at each fixed
nonzero momentum. Dominated convergence gives the literal source
formula for the infinite-level vector and preserves the bound six.
At zero, its zero-alias term has norm exactly
4 times its weight divided by the momentum norm, with that weight
tending to one, while the other terms have total norm at most 4/pi.
The full Dirac symbol consequently tends to zero and its involution
tends to minus chirality. This proves the required continuous
extension without assigning a finite value to the singular vector.

## 2. Determinant and zero momentum

The scalar estimate used in the determinant has the exact remainder

\[
45(1+\|v_c\|^2)-(3\|v_c\|+6)^2
=9(2\|v_c\|-1)^2\ge0.
\]

Together with the unchanged ternary blocking identity this gives

\[
\frac{1+\|v_c\|^2}{1+\|v_0\|^2}
\ge\frac{s^2}{s^2+45}.
\]

The determinant of one four-spinor Dirac denominator is
(1 plus the vector norm squared) squared. Consequently the eighty
other aliases contribute the exponent 160 in the stated lower bound;
there is no missing spin multiplicity. The singular zero-alias factor
is exactly canceled by the coarse factor as estimated in the proof.

At zero momentum the full zero-alias block of X_K is the identity,
the other eighty diagonal blocks are their full Dirac matrices, and
all off-diagonal blocks vanish. The determinant therefore has the
separately stated positive value there. Every singular value of X_K
is at most one because it is one half the identity plus one half a
unitary. The positive determinant hence also gives a lower bound on
its smallest singular value. This supplies invertibility before the
sharper inverse estimate is invoked.

## 3. Independent Clifford cancellation and every inverse constant

Direct expansion with the complete Clifford anticommutation relation
gives

\[
\begin{aligned}
&(1-i\slashed v_0)(s\slashed v_0+\slashed r)
 (1+i\slashed v_0)\\
&\quad=s(1+\|v_0\|^2)\slashed v_0
 +2(v_0\cdot r)\slashed v_0
 +(1-\|v_0\|^2)\slashed r
 +i[\slashed r,\slashed v_0].
\end{aligned}
\]

Subtracting the entire denominator times slash v_0 gives exactly
the numerator of equation (19), including the displayed commutator
sign. This removes the large-vector divergence of the raw Woodbury
terms; bounding those terms individually at large norm would fail.

For vector norm at least 12/s, the denominator is at least one
quarter s squared times that norm squared. The numerator bound in
the proof consequently gives

\[
\frac{37}{s}+\frac{s}{6}+4
\le\frac{247}{6s}<\frac{42}{s},
\]

where the first inequality has exact numerator
(1-s)(s+25) after multiplication by 6s. For vector norm at most
12/s, the original Woodbury expression instead gives

\[
\frac{84}{s}+\frac{s}{2}
\le\frac{169}{2s}<\frac{85}{s}.
\]

The complete remaining-alias block has norm at most 49/2. The full
off-diagonal block has norm at most 21/s, since

\[
\begin{aligned}
&(t+\|v_c\|^2)^2
-4t^2\|v_c\|^2(1+\|v_c\|^2)\\
&\qquad=t^2+2t(1-2t)\|v_c\|^2
 +(1-4t^2)\|v_c\|^4\ge0,
\end{aligned}
\]

and

\[
1764-37s(s^2+45)
=62+37(1-s)(s^2+s+46)>0.
\]

These statements use only the proved interval 1/3 at most t at most
1/2 and 0 less than s at most one. Combining the two full diagonal
blocks and the full off-diagonal pair gives norm at most 106/s for
the Hermitian matrix H_b. Thus

\[
\|1+iH_b\|=\sqrt{1+\|H_b\|^2}
\le\frac{107}{s}
\le\frac{107\cdot6561}{256}
=\frac{702027}{256}.
\]

All 324 spin-and-alias coordinates remain in this argument. Tensoring
with the three-dimensional adjoint color identity repeats the singular
spectrum and preserves its least singular value. Restricting Fourier
momenta to any allowed finite thermal torus also preserves the bound;
on the infinite lattice it is a bounded multiplier inverse. The
zero-momentum value follows by continuity and the already established
invertibility there.

## 4. Executed exact checks and scope

`check_all_level_free_gap_exact.py` passed **811 exact assertions**
under Python 3.12.16 and SymPy 1.14.0. It uses rational and symbolic
arithmetic, including all entries of the full four-spinor Clifford
matrices, the symbolic determinant, the complete canceled numerator,
and the nonnegative scalar remainders above. It also checks the
finite Fourier root-of-unity cancellation at b=1,3,5,9,27,81 and
the integer alias/spin/color multiplicities. The executed receipt is
`all_level_free_gap_exact_review_receipt.json`.

The finite checks support the formulas. The uniform theorem follows
from the preceding analytic estimates, normalized complete sums,
and dominated convergence; it is not inferred from a sampled
momentum set.

The original `along_levels_uniform.md`, immutable Git blob
`3d893c5f06cc0274f81a954093c9cb7c2a6fd40c`, already proves a uniform
free gap in Theorem U and a common curved-field threshold in Theorem T.
Those qualitative results do not depend on the old numerical strip
certificate. The quantitative contribution reviewed here is the explicit
bound 702027/256 for the original previously unevaluated free inverse
constant. It is not a new qualitative all-level existence theorem and
does not close an open gate by repeating Theorems U and T.

The real free estimate alone does not bound the spatial moments of the
inverse kernel, establish a curved-field threshold, close the
physical conditional source estimates, or establish the full C15
criterion. In particular it does not certify the old numerical
all-level thresholds obtained by maxima over five blocking levels.

Signed: ChatGPT GPT-6 Astra Pro `/root/gate_audit`, distinct internal
AI analytic and algebraic review.
