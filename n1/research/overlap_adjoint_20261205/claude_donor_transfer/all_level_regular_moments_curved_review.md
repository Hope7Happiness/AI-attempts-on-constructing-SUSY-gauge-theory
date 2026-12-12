# Independent review of the real-derivative and curved-field verification

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/gate_audit`. Date: 12 December 2026, Asia/Shanghai.

Reviewed files and SHA-256 values:

| File | SHA-256 |
|---|---|
| `all_level_free_second_moments_exact.md` | `d24fce3bc9aac12e586f1dee9649daed2f2ce5794ddfa5d627f3064319ef2407` |
| `all_level_curved_inverse_exact.md` | `c548b2e2721baf4a493049a552c637d6dc9b102792bc6629ca07d5201c2fd158` |

**Verdict: accept both notes as independent alternative verification of
the original qualitative all-level results.** The first note is by
`/root/wilson_research`; the second is by `/root/overlap_review`.
The parent supplied the free inverse estimate and the Fourier constant
55. This reviewer checked the complete derivative estimates, limits,
inverse differentiation, and transport comparison independently.

The earlier Claude-authored `along_levels_uniform.md`, Git blob
`3d893c5f06cc0274f81a954093c9cb7c2a6fd40c`, already proves stronger
uniform holomorphy in Theorem U and the same qualitative curved-field
existence in Theorem T. Its section 5.2 explicitly avoids the old
numerical strip certificate. These two new notes do not add a new
qualitative existence scope. They give a distinct real-derivative proof
and verification. The explicit free inverse bound 702027/256 is reviewed
separately in `all_level_free_gap_exact_review.md`. No score change is
supported merely by reproducing the existing qualitative results.

## 1. Every alias derivative and the infinite-level limit

The reciprocal derivative induction used in the first note is valid.
For a scalar denominator of magnitude at least one with all its
positive-order derivatives at most one, the product with its reciprocal
gives the stated bound of j! times 2 to power j times the reciprocal
magnitude. Squaring and using the product rule gives the factor
(j+1)! times 2 to power j. Multiplying by the sine-square numerator
and using the exact centered-alias lower bound gives

\[
\left|\frac{d^j}{dp^j}
\left[\frac{\sin(p/2)}{b\sin((p+2\pi n)/(2b))}\right]^2\right|
\le\frac{9\,4^j(j+1)!}{(1+|n|)^2}.
\]

For the zero alias coordinate the sinc denominator is at least one
half, so the separate reciprocal bound and its square prove the same
inequality. This covers coordinate zeros and both faces of the
principal momentum interval. The complete four-coordinate majorant
has sum at most 81. The proof retains every centered alias.

The primitive-vector derivative order at the pole is also correct.
The sine-square denominator has derivatives of order j bounded by
a finite multiple of the momentum norm to power 2-j and is bounded
below by 4/pi squared times the momentum norm squared. Reciprocal
differentiation therefore contributes power -2-j. The smooth numerator
vanishes at zero and contributes power 1-j. The full product rule
gives power -1-j for every derivative. Away from zero, the positive
free square root and the nonvanishing denominator give bounded
derivatives on the remaining compact principal cube.

The chain-rule factor in the nonzero-alias sum is exactly
b to power -1 minus the derivative order. It cancels the corresponding
scaling of the primitive derivative bound. Every nonzero alias has
the unscaled vector at distance at least pi from zero. The summable
weight majorant therefore proves uniform bounds on the full remainder
and uniform convergence of every fixed derivative as b tends to
infinity. Fixed aliases enter all sufficiently large centered sets;
the uniform infinite tail bound makes the varying finite sets harmless.

## 2. The complete zero-alias regularization

The identity

\[
N_b\cdot N_b=\Sigma_b\widetilde N_b
\]

is exact with the whole nonzero-alias remainder. It gives the full
spinor numerator and denominator in equation (21) of the first note.
At zero the denominator is exactly 4 times (b theta_b) squared and
is at least four. The previously proved uniform gradient bound gives
one ball, independent of b, on which it is at least two. All higher
fixed derivatives of the reciprocal and full spinor matrix are thus
uniformly bounded on that ball.

Outside the ball, the original auxiliary vector and all its derivatives
are uniformly bounded and its real denominator is at least one.
This includes b=1. Its doubler corners must use the original vector
formula, as the note correctly does; division by the sine-square
quantity at those corners would be invalid. The infinite-level
derivative convergence passes through the regular expression near
zero and through the original expression elsewhere.

Periodicity uses a permutation of the complete alias set, with the
wrapped fine momentum differing by 2pi. Both the primitive vector
and the finite Fourier weight are periodic. All derivatives consequently
match across the momentum faces before and after taking the infinite
level limit. The result is a smooth periodic full spinor symbol at
every level, including its original continuous zero-momentum value.

## 3. Fourier moments and the full inverse

The shell count and the exact Cauchy-Schwarz constants are correct:

\[
\sum_{z\in\mathbb Z^4}(1+|z|_2^2)^{-3}\le121,
\qquad
(1+|z|_1)^2\le5(1+|z|_2^2),
\qquad 5\sqrt{121}=55.
\]

Expanding (1 plus the momentum-frequency norm squared) to power five
gives exactly the 126 multi-index terms displayed in the Parseval
identity. Thus five derivatives suffice for the full weighted-second
absolute kernel sum in four dimensions. The Hilbert-Schmidt norm in
the first note includes all spin and adjoint-color coordinates.

The curved-field note uses the original complete 81-offset cell
transform. It is unitary on real momenta, has uniformly bounded
derivatives, and produces a strictly periodic cell symbol; the alias
labels themselves need only be periodic up to permutation. The
inverse differentiation formula is correct for noncommuting matrices:
the sums are over ordered compositions of the derivative multi-index,
with the multinomial coefficient as written. There is no missing
factorial or commutation of matrix factors.

The explicit pointwise free inverse bound and those derivative identities
give uniform inverse derivatives through order five. Parseval then
gives the weighted-second cell kernel bound. Returning to the original
displacement uses

\[
|3Y+o'-o|_1\le3|Y|_1+8.
\]

The resulting factor 81 for the square weight and the 81 possible
column offsets give the stated factor 6561 for each original row or
column sum. These are bounds on complete matrices and all their
offsets. Adjoint color remains the full identity factor in the free
coefficients and the full adjoint transporter in the covariant operator.

## 4. Initial-level sign and curved-field constants

The full product defect in the original L2.3 satisfies

\[
X(z_1,z_2)\le\frac34|z_1|_1|z_2|_1.
\]

Its first term follows from the mixed quadratic weight bound and
the inequality min(a squared,b squared) at most ab; its second term
is bounded by one half the product of the two first moments. The
weighted row and column convolution bounds therefore control every
listed original product-defect constant. This is also the original
W31 section 4 estimate, not a new defect theorem.

The special initial-level sign constant is finite without any sampled
value. The exact finite free kernel has absolute coefficient sum 11
and first spatial moment eight. For absolute resolvent parameter at
least 22, its complete Neumann expansion gives

\[
\sum_z|z|_1\|r_y(z)\|
\le\frac8{y^2(1-11/|y|)^2},\qquad
\sigma_y\le\frac{96}{y^2},
\]

and hence

\[
\frac1\pi\int_{|y|\ge22}
\frac{\sigma_y}{\sqrt{1+y^2}}\,dy
\le\frac{24}{121\pi}.
\]

On the complementary compact parameter interval the free square gap is
at least one, and inverse differentiation followed by the same Fourier
estimate gives a uniformly finite first moment. Thus the exact original
Sigma_s is finite. The original initial-level comparison tends to zero
with the curvature bound, with precisely its original normalization.

All remaining comparison expressions contain finitely many sums,
products, and square roots of uniformly bounded kernel constants.
They tend uniformly to zero at zero curvature. The same positive
threshold can therefore make every stated residual at most one half.
The full Neumann construction gives a right inverse, and normality of
X_K makes it the bounded two-sided inverse also on the infinite
lattice. All finite thermal tori inherit the same row and column
bounds by summing over all displacement lifts.

## 5. Cross-check of the original W31 theorem and executed checks

The original W31 qualitative proof is logically consistent. Its
complete nonzero-alias majorant is summable uniformly in the inverse
blocking parameter, its regular real denominator is positive on the
whole compact parameter-and-momentum set including the infinite level,
and uniform continuity supplies a common complex strip. The full free
matrix is invertible at every point, including zero momentum, so
compactness gives its original positive gap. The kernel and curved-field
steps then follow with no numerical T7 input.

The small auxiliary numerical-looking bounds in that analytic argument
also admit exact rational checks. With 157/50 less than pi less than
22/7 and square root three greater than 5/3, the cosine-hyperbolic
series gives

\[
\cosh(1/30)\le1800/1799,\qquad
\cosh(1/10)\le200/199.
\]

The corresponding exact majorants are

\[
\begin{gathered}
3/22>1/8,\qquad
32400/3236401<1/99,\\
2880000/44343551<13/200,\qquad
10368000000/79774048249<13/100,\\
3600/39601<1/11.
\end{gathered}
\]

They verify the W31 bounds used for the analytic strip. No random
sample or decimal trigonometric error estimate is needed for them.

Independently reran `check_all_level_free_second_moments_exact.py`:
**46 exact assertions passed**, including the immutable original source
blobs. The analytic uniformity rests on the preceding derivative,
convergence, and compactness arguments, not on a finite assertion count.

Neither new note evaluates the common curved threshold, proves new
physical source-integrated estimates, verifies the polymer inputs, or
completes the full C15 criterion. No previously credited result should
be awarded again.

Signed: ChatGPT GPT-6 Astra Pro `/root/gate_audit`, distinct internal
AI analytic review.
