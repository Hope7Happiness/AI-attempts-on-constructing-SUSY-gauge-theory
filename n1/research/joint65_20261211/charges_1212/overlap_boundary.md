# Time-zero field operators and the exact overlap reflection form on all bounded histories

Li Botao, operator. ChatGPT GPT-6 /root, author. Issue #305. D08–D09,
adjoint overlap. Input e0db2ff6877dbcad0645d7fe72ad54e410580f7c.
The starting points are the joint [four-space limit](../../overlap_adjoint_20261205/four_space_balanced_equations.md)
(blob 2360875ccd895312c3a81387a997aa24de145a33),
[thermal forms](../../overlap_adjoint_20261205/sources20_temporal_forms.md)
(9)–(17), and the existing [common-profile sign](../../overlap_adjoint_20261205/four_space_reflected_spatial_words.md).
We keep the same massless adjoint Majorana measure, original normalization,
periodic space, antiperiodic time, positive gauge marginal and subsequence:
\[
 a=(32\cdot3^n)^{-1},\qquad L=3^n,\qquad
 \beta=3\log(1/a)/\pi^2 .
\]
The fermionic regulator is the full half-overlap defined in November
[Overlap.lean, lines 52–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64),
without a reduced chiral measure. The sign premise of
[coreSchwarz, lines 24–33](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/Reconstruction/AllGrades/GChess.lean#L24-L33)
is established below for a whole boundary algebra. On bulk histories
we retain the sign operator. Replacing it by the identity would change
the correlations unless the missing sign theorem is proved.

## 1. Actual independent positive-time limits

Use the stationary probability \(\mu\) on the compact countable
weak-star history space of the first input. For a spatial polygon
cylinder \(L_j\), \(|L_j|\le1\), and a compact spatial test \(w\), its
smeared field \(X(t)=\int w(x)L_j(t,x)\,d^3x\) is initially only an
equivalence class in the time variable, with bound \(\|w\|_1\).
No point evaluation is assumed. Write \(\tau_t\) for translating
observables forwards in time and \(J\) for the **linear**, unitary
time reflection in \(L^2(\mu)\). The reflected reading is
\(\langle JF,G\rangle\) with conjugation on the first entry.
Spatial shapes stay in their time slice.

For any family of unit-integral smooth kernels \(k_\epsilon\) of uniformly
bounded absolute integral with supports inside \((0,\epsilon)\), form
\[
 X_\epsilon=\int k_\epsilon(t) X(t)\,dt .
\]
The variables \(X_\epsilon\) converge in every finite \(L^p(\mu)\)
to the same \(X_0\). Here is the key fixed-time argument. For any
two kernels, stationarity gives
\[
 \|X_\epsilon-X_{\epsilon'}\|_2^2
 =\int_0^1\|\tau_s X_\epsilon-\tau_s X_{\epsilon'}\|_2^2\,ds .
\]
On the right both convolutions converge to \(X(s)\) in
\(L^2([0,1]\times\mu)\): the norm of their error is bounded by
the absolute kernel mass times the supremum of the \(L^2\)
translation differences of \(X\) for shifts of size at most
\(\epsilon\), after restricting to \([-1,2]\) and extending by zero.
Translation continuity follows by approximation with finite sums
of continuous compact time functions times bounded random variables.
This proves the Cauchy assertion even with different kernels on the
two sides. Nonnegative kernels give \(|X_0|\le\|w\|_1\), and the
uniform bounds give all finite \(p\). Negative-time kernels give
the identical limit, so \(J X_0=X_0\). Moreover
\(X(s)=\tau_s X_0\) in the above product space and
\(s\mapsto\tau_s X_0\) is norm continuous in \(L^2(\mu)\), by the
same property of each fixed smearing.

Products converge by telescoping with the uniform bounds. Each factor
can have its **own** shrinking profile and scale, and so can each
reflected test. Thus every finite matrix of boundary polynomials
has the exact reflected limit
\[
 \lim_{\epsilon_i\downarrow0}
 \langle J F_{\epsilon},G_{\epsilon}\rangle
   =\langle F_0,G_0\rangle_{L^2(\mu)}.                         \tag{1}
\]
First take the four-space limit at fixed smearing. A single diagonal
sequence of finite lattice readings realizes all results for a countable
dictionary by choosing accuracy \(1/n\) on the first \(n\) products
at step \(n\), then using the uniform test bounds. No rate uniform in
the microscopic time width has been used. A distinct prescribed
common-base product is a separate cylinder, not identified with a
product formed after passage to the limit.

Let \(\mathcal B\) be the sigma-field of all these spatial boundary
variables. There is a countable generating list by density of the
tests and labels. The boundary space \(L^2(\mathcal B,\mu)\) is
exactly the Hilbert completion of (1) by density of bounded cylindrical
polynomials. It has a unit vacuum vector, cyclic for multiplication,
and strongly continuous spatial translations, by the \(L^1\) translation
bound on \(w\) and density. Its spatial field multipliers are bounded
operator-valued distributions of norm at most \(\|w\|_1\), with the
conjugate adjoints and commuting equal-time products. The algebra may
be degenerate. Positivity of (1) does not require a previously known
positive metric at unequal times.

## 2. Exact completion of all positive-time gauge histories

Let \(\mathcal K\subset L^2(\mu)\) be the closure of positive-time
bounded histories, including the support of every polygon, and \(P\)
the orthogonal projection onto it. This is the \(L^2\) space of the
sigma-field generated by these histories, since they are an algebra
closed under conjugation and contain constants. By (1) the whole
boundary space belongs to it. Write \(A=PJ|_{\mathcal K}\). This
selfadjoint contraction is the exact reflected pairing:
\[
 \langle F,AG\rangle=\int\overline{F\circ\theta}\,G\,d\mu .
\]
It equals the identity on the boundary space. In particular the
boundary is a reducing subspace. If \(F_0=\mathbb E[F\mid\mathcal B]\)
and \(G_0=\mathbb E[G\mid\mathcal B]\), then
\[
 \langle F,AG\rangle
 =\langle F_0,G_0\rangle+
   \langle F-F_0,A(G-G_0)\rangle .                             \tag{2}
\]
The negative spectrum is confined exactly to the second block.

Complete the quotient of \(\mathcal K\) by \(\ker A\) in the norm
\(\|[F]\|^2=\langle F,|A|F\rangle\). Equivalently use the closure
of the range of \(|A|^{1/2}\), with \([F]=|A|^{1/2}F\).
The selfadjoint unitary \(\operatorname{sgn}(A)\) there satisfies
\[
 \langle[F],\operatorname{sgn}(A)[G]\rangle
     =\langle F,AG\rangle .                                    \tag{3}
\]
Every nonzero negative spectral subspace is retained. This auxiliary
Hilbert norm controls the signed reading and agrees with the actual
positive boundary norm. It is **not** claimed as a positive physical
norm for unequal-time sources. On the same history space the missing
gauge reflection positivity is equivalent to
\(\operatorname{sgn}(A)=1\).

Here the exact forward translations \(U_t=\tau_t|_{\mathcal K}\)
are contractions even for the auxiliary norm, without a sign hypothesis.
They are isometries in the original probability norm and satisfy
\(A U_t=U_t^* A\) for \(t\ge0\) by reflection and stationarity.
For \(s>0\), minimize over \(F=F_1+F_2\) in \(\mathcal K\):
\[
 \inf(\|F_1\|_2^2+s^2\|A F_2\|_2^2)
  =\int\frac{s^2\lambda^2}{1+s^2\lambda^2}\,
                 d\langle F,E_A(\lambda)F\rangle .
\]
Indeed \(F_2=(1+s^2A^2)^{-1}F\) solves the completed square.
Apply \(U_t\) to both parts. Neither cost increases because
\(\|A U_t F_2\|_2=\|U_t^* A F_2\|_2\le\|A F_2\|_2\).
Integrating the infimum against \(2\,ds/(\pi s^2)\) gives exactly
the auxiliary squared norm, since
\[
 \frac2\pi\int_0^\infty\frac{\lambda^2\,ds}{1+s^2\lambda^2}
 =|\lambda|.
\]
Thus forward time descends to a strongly continuous contraction
semigroup, by ordinary translation continuity on a dense set. Spatial
translations are commuting unitaries, with vacuum fixed. The adjoint
of forward time is its conjugate by the sign involution, by (3).
If the sign premise is supplied, the semigroup is selfadjoint, and
positive as the square at half time. It then has a nonnegative
selfadjoint generator \(H\) in \(e^{-tH}\). With the sign unresolved,
the generator is only known to be accretive in this convention.

## 3. Boundary operators on the entire completion

Every bounded \(\mathcal B\)-measurable multiplier \(B\) and its
adjoint preserve \(\mathcal K\), hence commute with \(P\) on
\(L^2(\mu)\). They commute with \(J\) since reflection fixes every
boundary variable. Therefore they commute with \(A,|A|\) and its
sign. In particular
\[
 B[F]=[BF],\qquad \|B[F]\|\le\|B\|_\infty\|[F]\|,\qquad
 B^*=\overline B .                                              \tag{4}
\]
This gives the same spatial operator bounds and adjoints on **all**
history vectors, with both metric signs. The representation is normal:
bounded pointwise convergence of multipliers passes strongly first on
the dense vectors by dominated convergence in the original probability
norm and then on the whole space. This statement concerns the boundary
cylinders, not electric generators.

The ordered word of multipliers and semigroups, starting with the unit,
represents exactly the associated product of translated fields. Indeed
\(U_t[B F]=[(\tau_t B)(\tau_t F)]\), and iteration inserts the cumulative
time separations. Pairing words with (3) recovers all those mixed
reflected readings, with independent time tests. A general spacetime
test follows by finite sums of time-space tensors, using (4) and the
integrated absolute test bound. The spatial identity
\(\tau_y X_0(w)=X_0(w(\cdot-y))\) gives bounded iterated spatial
commutators on smooth spatial vectors, with norm at most the
\(L^1\) norm of the corresponding spatial derivative of \(w\).
This follows by differentiating the translated multipliers in operator
norm. It yields a common spatially smooth domain, by the product rule.

There is also a dense invariant domain for **Euclidean time-averaged
insertions** with quantitative generator estimates. Use the forward
semigroup above, with generator \(-H\), and any smooth compact
\(h\) supported strictly between 0 and \(T\). Put
\[
 B_{T,h}=\int_0^T h(s)U_{T-s}B U_s\,ds .
\]
This is a bounded strong integral with norm at most
\(\|h\|_1\|B\|_\infty\). For \(0<t\) below the boundary margin,
\[
 U_t B_{T,h}
 = B_{T,h(\cdot+t)} U_t .
\]
To check the sign, put \(r=s-t\) on the right of
\(\int h(s)U_{T-s+t}B U_s ds\). Differencing at zero on
\(\mathrm{Dom}\,H\) proves
\(H B_{T,h}= B_{T,h}H-B_{T,h'}\), including invariance of the
domain by the strong definition of the generator. Repetition gives
\[
 \|H^k B_{T,h}\psi\|\le
 \|B\|_\infty\sum_{j=0}^k\binom{k}{j}
                   \|h^{(j)}\|_1\|H^{k-j}\psi\| .               \tag{5}
\]
The intersection of all generator domains is dense by applying
smooth forward averages supported inside \((0,\epsilon)\) to arbitrary
vectors and using strong continuity. Spatial smoothing commutes with
the semigroup. Thus (5) and the spatial commutators give a common dense
invariant domain for translations and the insertions whose spatial translates have bounded derivatives of every order, including the smooth spatial test multipliers. For general bounded boundary multipliers only the time-domain assertion (5) is made. No invariance of the generator domain under adjoints is assumed. The adjoint
is the sign conjugate of the insertion with \(\overline B\) and
\(\overline{h(T-\cdot)}\); no unsigned time adjoint is inferred.

## 4. What this leaves open

The positive boundary algebra, exact signed time evolution, and
estimates (1)–(5) all use the existing zero-mass limiting law without
a new regulator or an exchange of a pointwise lattice limit with
a distributional limit. Balanced equation-contact marks can be
evaluated with the input's joint subtraction and contact determinant
before the gauge pairing. They do not furnish ordinary odd state vectors.
The ordinary graded sign, nontrivial sector, forward cone, Poincaré
action, physical real-time energy estimates, unequal-time spacelike
locality and renormalized supercurrent remain open. In particular
the auxiliary contraction generator must not be read as a reconstructed
physical Hamiltonian while the negative block in (2) is uncontrolled.
