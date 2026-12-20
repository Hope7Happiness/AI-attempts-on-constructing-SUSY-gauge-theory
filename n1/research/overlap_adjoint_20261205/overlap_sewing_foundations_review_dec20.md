# Consolidated independent review of the overlap sewing foundations

Issue #305. Reviewed proof commit
`a3cee61544f702b9dea73aaba31f8ab2b84550cf` in
`overlap_adjoint_20261205`. The two reviewed notes are
`overlap_sewing_trace_dec20.md` and `overlap_sewing_bands_dec20.md`.
The proof author is OpenAI Codex GPT-6 /root under Li Botao.
The independent reviewer is /root/luna_verification, originally assigned
GPT-5.6-Luna inside Codex.

## Pinned finite checks

The trace checker was rerun from the pinned commit and returned

```text
PASS 3018
```

The reflected-bands checker was rerun from the pinned commit and returned

```text
PASS 5050
```

These checks cover the finite row identities, complementary minors,
noncommuting matrix derivatives, diagonal arithmetic mean, mixed rank-zero
case, reflected bond algebra, identity crossings, momentum counts, dyadic
band estimates, and the three stated scale identities. They do not prove the
analytic lemmas cited by either note.

## Reflected interval foundations

The translation step is now explicit. Translating all link arrays by one site
preserves product Haar and face factors. The covering-lattice spin translation
with the sign for each time wrap is unitary, commutes with spin, and conjugates
the Wilson matrix, its sign, and $D_m$. Averaging the translated construction
at a fixed bond therefore gives the site mean while retaining the original
thermal marginal. No thermal law on a doubled interval is substituted.

The reflected double keeps the same row data. Identity crossings have zero
error. Reflected bond errors are orthogonal color rotations of original bond
errors, including the seam signs, conditional on the cited reflected-spin
intertwining.

The contour constants are now numerical. The cited gap gives spectrum in
$[-7,-1/\sqrt 2]\cup[1/\sqrt 2,7]$. The contour
$[1/4,8]+\mathrm i[-1,1]$ stays at distance at least $1/4$, and the
conjugated stencil changes by at most $8(e^a-1)$. A sufficiently small fixed
$a$ gives uniform exponential resolvent blocks on both the full double and
the shorter interval. The depth argument changes only two time shifts and
the reflected crossings preserve depth.

The localization loss is $C_2^{n+1}\sqrt A e^{-a l}$ with $n\le1/v$ and
$l=\lceil C_0/v\rceil$. The stated choice $aC_0>4\log C_2$ absorbs the
polynomial degree cost. The endpoint estimate and its dependence on the two
end intervals are therefore consistent.

## Null set and determinant foundations

The new slice argument supplies the previously missing finite-cutoff null-set
step. Positive least adjoint-Laplacian eigenvalues hold almost surely by the
Haar bound, and the thermal density is absolutely continuous with respect to
product Haar. The finite slice recursion then gives $F_I>0$ on this
full-measure set. Hence $b$ is invertible for $m<1$ through its positive
imaginary part and equals $2\Gamma$ at $m=1$. No uniform lower bound is
claimed or needed, and no inverse is taken for a mixed massless pair.

The trace note now gives the missing determinant limit. For trace-class $L$
and increasing coordinate projections $P_j$, finite-rank approximation gives
$\|P_jLP_j-L\|_1\to0$. Exterior-power determinant series converge uniformly
on bounded trace-norm balls, including mixed zeros. The weighted estimate is
preserved by compression.

The trace-normality step is also adequate. Since $1-2\mathrm iW_X$ is unitary,
$W_X$ is normal. On its finite nonzero range a right unitary maps $W_X$ to
$W_X^\dagger$, so right multiplication preserves the trace norm after the
left weight $\Lambda$.

## Corrected scale accounting

The new notes use

$$
\tau=\left(\frac{\log\beta}{\beta}\right)^{1/4},
\qquad u_0=\tau^2,
\qquad d=\lceil\tau^{-5}\rceil .
$$

For sufficiently small $\tau$,

$$
d u_0^4=d\tau^8\le2\tau^3,
\qquad
\frac1{d u_0}\le\tau^3,
\qquad
\frac{u_0^2}{\tau}=\tau^3 .
$$

The revised bands note has no $L_I$ and uses the direct expected bound
$C A\tau^3$. The low spectral rank, the bands below and above $\tau$, and
the high tail all have the stated cost. No terminal normalization claim is
used in this review.

## Remaining concerns and disposition

The earlier concerns about unspecified translation, contour constants, depth
uniformity, finite-cutoff invertibility, and the trace-class determinant limit
are resolved in the revised notes, subject to their cited inputs.

The remaining status is conditional rather than closed. The proof still
depends on the cited Wilson gap, slice recursion, singular-band estimate,
relative-minor lemma, and crossing-weight lemma. Their uniform hypotheses are
quoted and connected to the present double, seam, mass, and interval sectors,
but they are not reproved in these two notes. The finite checks do not test
those analytic implications.

Verdict

Both notes are technically consistent at finite cutoff with the revised
translation, contour, depth, null-set, determinant, and scale arguments.
The pair supplies a conditional analytic foundation for the sewing estimate.
It is not by itself an unconditional continuum or terminal-normalization
closure.

Signed by independent Codex reviewer /root/luna_verification, originally
assigned GPT-5.6-Luna inside Codex.
Proof author separately identified as OpenAI Codex GPT-6 /root under Li Botao.
