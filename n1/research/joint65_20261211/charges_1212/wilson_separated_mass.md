# A separated mixed Wilson witness on every open bare-mass interval

Li Botao, operator. ChatGPT GPT-6, /root, author. Issues #270 and #134.
Wilson–Majorana D05, input e0db2ff6877dbcad0645d7fe72ad54e410580f7c.
This is a finite-regulator theorem. It gives a complete Wick comparator
and a nonzero leading coefficient in the **full** gauge integral. The
critical mass could be among the exceptional roots.

## 1. Observable and exact statement

Use [the Wilson conventions](../../stage30_20261124/wilson/ward/current_and_ward.md),
(1)–(3), blob 05529a8a27a14f7d99d927dc5f1daac5a51e85f5, and the
[physical thermal transfer](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/source_transfer_theorem.md),
(19)–(23) and §6, blob 75324f1cb1179284b54652d2eb2dc8f16e2087a5.
Keep one adjoint Majorana field, all twelve coordinates per site,
periodic space, antiperiodic time, real compact links and the canonical
oriented measure. Use the unit thermal torus, even side \(N\ge 12\),
\(V=N^4\), \(a=1/N\), any fixed \(\beta>0\) at each cutoff, in particular
\(N=36\cdot3^j,\ \beta=4\log N\).

Take two smooth nonnegative time tests \(f,h\), each positive on a
nonempty interval, supported inside two disjoint closed subintervals
of the open unit period. Take the same smooth nonnegative spatial test
\(w\) positive on an open set. Fix the tests before refinement.
At each site \(x\) let
\[
 B_x=-\tfrac12\lambda_x^T C\lambda_x,\qquad
 A_x=\sum_{p\ni x}\operatorname{Tr}_{\rm ad} U_p .
\]
The sum contains the 24 incident elementary squares once each, with
\(\operatorname{Tr}_{\rm ad} U=(\operatorname{tr}_{\bf2}U)^2-1\).
The first insertion differentiates the original mass in the exponent.
No gluino enters the second. Define the two finite readings
\[
 B(f)=\sum_x f(ax_0)w(a\mathbf x) B_x,\qquad
 A(h)=\sum_y h(ay_0)w(a\mathbf y) A_y .
\]
All constant identity subtractions on either side cancel. Any prescribed
nonzero multiplicative factors simply multiply the answer. We evaluate the
original sources without choosing continuum composite normalizations.

Write \(Z\) for the original canonical \(\lambda\) integral with
\(d\lambda/\operatorname{Pf}(C)\), and \(Z[B],Z[A],Z[BA]\)
for its three undivided insertions. With the hopping partition convention
in (3), all four quantities, after converting the insertion rows to the
same physical fields, carry the common factor
\((2\kappa)^{6V}=(m+4)^{-6V}\). Thus the hopping numerator is
\((m+4)^{-12V}P\), and the normalized covariance is identical.
The local derivative acts on the canonical mass term alone. For sufficiently fine \(N\), the polynomial
\[
 P(m)=Z[BA]Z-Z[B]Z[A]
\]
has degree **exactly \(12V-5\)** and leading coefficient
\[
 -\frac{Z_{\rm gauge}^2}{2}\,
 \operatorname{Cov}_{\rm gauge}(A(f),A(h))<0.                 \tag{1}
\]
Here the pure gauge coefficient uses the same Wilson action with no
fermionic integrand. The measured answer always uses the original
\(P(m)/Z(m)^2\). It differs from the complete Wick value for all but
at most \(12V-5\) real masses in the transfer domain \(m>-1\).
In particular this holds on the existing \(|m|\le 1/2592\) except at
finitely many points. The proof does not extrapolate a heavy-mass inequality
into the small-mass regime.

For an even joint Gaussian state of elementary gluons and gluinos, the
mixed odd-even two-point block vanishes by parity. In the pairing expansion
of \(\lambda_i\lambda_j\) times **any** bosonic monomial the only surviving
terms pair \(i,j\) together and pair the entire bosonic word internally.
Thus the result is exactly the product of the two expectations. Equivalently
the joint generating functional factors, which extends the statement to
bounded gauge functions, including ordered compact holonomies. The same
conclusion holds even for an arbitrary independent boson law. It uses
the fermionic two-point function and the gauge one-point reading fixed
separately and allows all bosonic self contractions. Any scalar contact
subtraction in the fixed bilinear leaves zero connected prediction.
A mixture of background-dependent gluino covariances need not factor and
is precisely outside this comparator. No inference from gauge-averaged
vanishing of an open color line is used. A continuum prescription mixing
these insertions across species would need its own comparison.

## 2. The exact coefficient

The November input is [Minors.lean, restricted and minor_value, lines 49–80](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Finite/Minors.lean#L49-L80),
blob e3caab7b7ef4d3595fdde518894ede48c0d3bd41. Its complementary
determinant concerns a Dirac pair. Here each inserted Majorana monomial
kills all terms reusing its coordinates by exterior nilpotence. In the
remaining exponential, the top coefficient on the complement of \(2k\)
coordinates is its oriented complementary Pfaffian, with the ordering sign
of those coordinates and degree at most \(6V-k\) in \(m\). This proof
includes singular fields. In particular \(Z\) has degree \(6V\) with
leading coefficient \(Z_{\rm gauge}\) because \(6V\) is even and the
charge form is divided out in the original orientation.

For coefficient extraction only, put \(z=m+4\) and write \(D_W=z-H\)
with \(H\) the hopping sum in the cited (2). Its norm is at most eight.
For real \(z>8\) the undivided Pfaffian differentiated at the single
onsite entry has ratio
\[
 \tfrac12\operatorname{tr}_{s,c}(D_W^{-1})_{xx}
 =\sum_{r\ge0}\frac{\operatorname{tr}_{s,c}(H^r)_{xx}}{2z^{r+1}}.
\]
The uniform convergent series can be used inside the finite Haar integral.
There is no term of odd length by bipartiteness. Length two vanishes by
\((1-\gamma_\mu)(1+\gamma_\mu)=0\). At length four a returning path
without a cyclic reversal has to be a plaquette. With \(u,v\) its two
signed, distinct Clifford directions, its trace is
\[
 \frac1{16}\operatorname{tr}_s
 [(1-u-v+uv)(1+u+v+uv)]
 =\frac4{16}(1-1-1-1)=-\frac12 .
\]
Here \(u^2=v^2=1,\ vu=-uv,\ uvuv=-1\), and the nonscalar traces vanish.
The two orientations based at \(x\) have the same real adjoint character.
The temporal seam is crossed an even number of times on these squares.
Hence the ratio equals
\[
 6/z-A_x/(2z^5)+\sum_{r\ge6}
       \operatorname{tr}_{s,c}(H^r)_{xx}/(2z^{r+1}).
\]
The \(6/z\) term is constant in the links and cancels identically in
the covariance with \(A(h)\), even with the full mass-dependent weight.
The next term times the two leading Pfaffians gives (1), with no
higher power possible. The identity for polynomial coefficients now
holds without any invertibility or large-mass requirement on the
mass at which the polynomial will be read.

## 3. Strict positivity at separated times, including the electric leaves

In the pure gauge coefficient use the spatial gauge-invariant Hilbert
space and transfer \(T=M K M\), \(M=\sqrt v\) the positive square root
of the spatial weight and \(K\) the convolution (19) of the thermal
transfer cited above. This representation follows also by integrating
the remaining temporal holonomies to project the trace onto invariant
vectors. The spatial weight has bounded inverse at each finite cutoff.
Every irreducible eigenvalue of the one-link convolution is positive:
in the series for the exponential of \(\beta\operatorname{tr}_{\bf2}U/2\),
the \(n\)-th power of the fundamental character contains highest weight
\(n\) once, and all tensor multiplicities are nonnegative. The common
constant in the gauge weight is positive. Thus \(K,T\) are injective,
and \(T\) is positive trace class.

One spatially weighted slice of \(A\) comprises a multiplication \(X\)
by the spatial adjoint plaquettes, each weighted by the sum of \(w\) at
its four corners, and two temporal contributions. On a time step each
temporal plaquette based on a spatial link carries the sum of \(w\) at
its two spatial endpoints on the specified slice. Let \(K_e\) multiply
the **kernel** of \(K\) by the sum of those weighted adjoint characters
of relative links on that step. The marks for the incoming and outgoing
steps give the same operator by character inversion. Like \(K\), it
is real selfadjoint, preserves the gauge-invariant subspace and is a
convolution diagonal in link representations. Put \(E=M K_e M\).
The two-step insertion with center slice \(t\) is exactly
\[
 J=T X T+ E T+T E .                                          \tag{2}
\]
This includes all electric terms without a reflection sign assumption on
individual plaquettes. All operators in (2) are bounded, and \(J=J^*\).

If \(J=cT^2\), multiplying on the outside by \(M^{-1}\) gives
\[
 K v (X-c) K+K_e v K + K v K_e=0.
\]
For invariant finite representation vectors \(u_1,u_2\), take matrix
elements between \(K^{-1}u_1,K^{-1}u_2\). These inverses are only used
on finite sums. Writing \(L=K_e K^{-1}\) on that domain gives
\[
 \langle u_1,v(X-c)u_2\rangle+
 \langle L u_1,v u_2\rangle+\langle u_1,v L u_2\rangle=0.       \tag{3}
\]
For an eigenvector \(u\) of \(L\) of eigenvalue \(l\), (3) implies
\(2|l|\le \|X-c\|_\infty\) since \(\langle u,v u\rangle>0\).
The finite representation subspaces span densely and diagonalize \(L\),
so it extends boundedly. Now (3) says
\(vD+Dv=0\) for \(D=L+(X-c)/2\), since \(v,X\) commute.
Differentiating \(e^{-sv}D e^{-sv}\) gives zero. Its norm tends to
zero since \(v\) has a positive minimum. Thus \(D=0\). The constant
function is an eigenvector of \(L\), so \(X\) would be constant.
At identity links \(X\) attains its maximum. Varying a single link on
a positively weighted spatial square to a noncentral value strictly
reduces that maximum, since every weight is nonnegative. Both readings
extend to open sets by continuity. This contradiction proves
\(J-cT^2\ne0\) for every real \(c\).

Choose \(c=\operatorname{Tr}(J T^{N-2})/\operatorname{Tr}T^N\).
For two slice centers separated by \(d\) with both gaps at least three,
the covariance is
\[
 \frac{\operatorname{Tr}[(J-cT^2)T^{d-2}(J-cT^2)T^{N-d-2}]}
      {\operatorname{Tr} T^N}
 =
 \frac{\sum_{i,j}t_j^{d-2}t_i^{N-d-2}
       |\langle i,(J-cT^2)j\rangle|^2}{\sum_i t_i^N}>0,
\]
where \(t_i>0\) are the eigenvalues on the physical subspace.
Every term is nonnegative and some entry is nonzero. For the two fixed
tests every sampled pair with positive weights eventually satisfies
these gap conditions and at least one pair occurs. The weighted sum is
strictly positive, proving (1).

## 4. Quantifiers at small mass

Let \(d=12V-5\), and let \([u,u+\ell]\) be any positive-length interval
inside the stated transfer domain. At the \(d+1\) predetermined grid
points \(u+j\ell/d\), the \(d\)-th forward difference of \(P\) is
\(d!(\ell/d)^d\) times (1), since each differencing lowers degree by
one and multiplies the highest coefficient by the old degree times
the step. The sum of absolute binomial weights is \(2^d\). Thus
\[
 \max_{0\le j\le d}
 \left|\operatorname{Cov}_{u+j\ell/d}(B(f),A(h))\right|
 \ge
 \frac{d!(\ell/d)^d Z_{\rm gauge}^2
              \operatorname{Cov}_{\rm gauge}(A(f),A(h))}
 {2^{d+1}\max_{0\le j\le d}Z(u+j\ell/d)^2}>0 .
\]
Thermal positivity gives every denominator in this statement, including
at negative mass. For a countable refinement and fixed tests, a single
fractional position in prescribed nondegenerate mass intervals works at
every sufficiently fine cutoff outside a countable exceptional set, by
taking the union of the finite root sets pulled back to the unit interval.

This does not license moving the physical Ward root. No estimate here
excludes an exceptional root at \(m=0\) or the tuned mass, supplies a
uniform lower bound in physical units, or proves interacting continuum
convergence. D04 and C16 retain their former scope. The test addresses
the finite Wick and separation clauses of D05 only.
