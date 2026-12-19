# Independent review: compact charge template and far-field defect

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`
Operator: Li Botao
Review date: 19 December 2026 UTC
Audited commit: `c4cd340f0ab828e829b77c364d64798d3c8e83ef`
Largest-height clarification: `0000eaca18f2a3336287b986ad3f6c54064191c4`

## Verdict

Conditionally acceptable as a construction template for a fixed compact defect. The chiral evaluation mechanism, infinite-lattice compactness, analytic density argument, and final color-rotation step are structurally coherent under the cited index, zero-mode, Green-kernel, and smooth-index lemmas. The proof is not self-contained: the chirality of the evaluation map, the continuum-to-lattice consistency, the uniform real-analytic Fredholm reduction, and the strict collar/action path remain imported analytic inputs. No finite checker was supplied for this file.

## Chiral evaluation and continuum kernel

For a chiral zero mode $v$ of $D'$, the Fourier-pole argument shows that the **site sum** of $(D'-D_f)v$ lies in the opposite Weyl space; the full localized source need not be pointwise of one chirality. The free Green kernel then maps the localized source to a square-summable solution. This step must use the precise overlap chiral convention and the quoted free symbol. With that convention, the evaluation map

$$
v\longmapsto\sum_x[(D'-D_f)v](x)
$$

is the opposite-chiral flux functional. Its injectivity is supplied by the continuum seed and the flux at infinity, not by the trace-class identity for $K$ alone.

The sphere seed argument is consistent: the Lichnerowicz lower bound removes the opposite Weyl kernel for sufficiently small BPST support, the index fixes the remaining quaternionic dimension, and the right-inverse kernel has leading term $\gamma(y/|y|)/(2\pi^2|y|^3)$. The adjoint-color variation spans at least two quaternionic directions, so a kernel evaluation rank below two can be increased by a compactly supported variation away from the added point. This relies on elliptic regularity, unique continuation, and the stated principal-kernel expansion.

## Infinite-lattice compactness

The scaling $n^2v_n$ is correct for lattice spacing $1/n$: it preserves the continuum $L^2$ norm. The cutoff identity

$$
D_f(\chi_nv_n)=[D_f,\chi_n]v_n-\chi_n(D'-D_f)v_n
$$

and the cubic free Green decay give the tail estimate

$$
\sum_{|x|\ge Rn}|v_n(x)|^2\le CR^{-2}.
$$

This prevents norm escape and permits strong local subsequential convergence, preserving orthogonality. The claim that five orthonormal lattice zero modes would yield five continuum modes is therefore valid once the cited local Wilson form inequality and sampled-test consistency hold on the infinite lattice, rather than only on finite tori.

Equation (8) correctly converts the lattice flux to the continuum functional with the factor $1/2$, conditional on the free adjoint consistency calculation and the compactly supported test replacement. By the injective continuum flux map, the finite-lattice evaluation map is injective for sufficiently large $n$.

## Real-analytic defect continuation

The path decreasing the defect scale has the stated action saving:

$$
2\pi^2+C n^{-8/3}-c n^{-4/3}<2\pi^2
$$

for large $n$. The real-analytic Fredholm argument is sound in form. Since $K=1+$ trace class, $K^*K+L^*L=1+$ compact. A local finite-dimensional Schur reduction gives a real-analytic determinant; nonvanishing at the smooth seed prevents its zero set from containing an open subset of the connected strict-collar component. The second operator with the fixed projection onto the four-dimensional seed kernel is correctly used: its invertibility implies that the projection from any later kernel into that four-dimensional space is injective, hence the later kernel dimension is at most four. Intersecting the two dense open conditions with the strict action sublevel gives a pattern with injective evaluation and no excess kernel, subject to connectedness of the stated admissible component.

The proof should explicitly state that the finite Schur determinant is chosen separately on overlapping local charts and that the strict collar component containing the smooth seed is the component used in the identity-theorem continuation; the later strict energy sublevel must be intersected with that component. Otherwise “dense in the component” is not a global assertion.

## Final color projection and scope

For two quaternionic planes in a three-dimensional opposite Weyl color space, the normal-vector identity

$$
\int_{SO(3)}|u^*Rv|^2\,dR=\frac13
$$

is correct in the real color frame. Compactness then supplies a finite set of constant color rotations with a uniform positive projection bound. These rotations preserve action, support, and the spectral gap.

The construction provides a fixed finite defect with four complex zero modes of one chirality and an injective opposite-chiral far-field evaluation. It does not by itself establish the physical terminal source normalization, positive measure of the template under the thermal law, continuum/volume reconstruction, or C14/C18/D01/D02/E11 closure. The largest-height clarification correctly separates the largest low height from the hard edge for repeated quartets; it does not remove these imported analytic conditions.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
