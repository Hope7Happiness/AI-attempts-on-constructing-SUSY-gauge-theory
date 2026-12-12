# A single separated Euclidean test for strong Wilson vacuum charge convergence

Li Botao, operator. ChatGPT GPT-6 /root. Issue #270, Wilson–Majorana
F02 and F10, with F03 and F05 interfaces. Input e0db2ff6877dbcad0645d7fe72ad54e410580f7c
and the accompanying [localized-current theorem](../wilson_1212/README.md),
in particular (1), (2), (8) and (11). That theorem uses the full
Majorana Gram construction with the hypotheses of November
[coreSchwarz](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/Reconstruction/AllGrades/GChess.lean#L24-L33).
We use its actual positive-energy Hilbert space, fixed \(a>0\), same
mass and coupling domain, order of limits, real-time adjoints and
original separated, normalized Berezin readings. No Ward restoration,
Lorentz invariance, uniqueness of the ground state, or spectral gap is
assumed. The time window grows proportionally to the spatial radius.
Fixed-width time smearing is outside the equivalence.

## 1. Statement

Keep the spatial profile \(\chi_R\) and the time profile \(h\) of (1).
Set \(h_R(t)=R^{-1}h(t/R)\). Let \(d=\lceil R/a\rceil\ge3\).
Use \(A=\exp(-aH)\) and the full spatial marked step
\(M_{\alpha,R}\) in (11), with spatial coefficients \(\chi_R(ax)\)
for \(S_{0,\alpha}\). Define the directly measurable nonnegative sum
\[
 L(R)=\frac1{g^2 a}\sum_{\alpha=1}^4
 \langle\Omega,M_{\alpha,R}^{\dagger} A^{d-1} M_{\alpha,R}\Omega\rangle .
 \tag{1}
\]
It involves just **one Euclidean separation per radius**. Its coefficient
contains the temporal clover, its adjoint sign, and the original
gauge-integrated thermal normalization before the limits. Use dyadic
radii \(R=2^j a\) in (1) if desired.

The following four statements are equivalent at the stated positive
spacing, on the actual selected infinite-volume representation.

1. Each \(Q_{\alpha,R}(h_R)\Omega\) converges strongly as \(R\to\infty\).
   It suffices here to require convergence on the dyadic sequence.
2. \(L(2^j a)\to0\).
3. For the joint energy and spatial-translation spectral measure \(\nu\)
   of the four **single-site** vectors \(S_{0,\alpha}(0)\Omega\)
   (sum of diagonal measures), with spatial phase \(\theta\) in
   \([-\pi,\pi)^3\) per fine step,
   \[
   \lim_{s\downarrow0}s^{-6}
   \nu\{aE\le s,\ |\theta|_\infty\le s\}=0.                    \tag{2}
   \]
4. All these charge vectors and componentwise adjoints tend to zero
   in every graph norm \(\|(1+aH)^r\cdot\|\). This holds at **all**
   radii tending to infinity, for every fixed smooth compact spatial
   profile scaled by \(R\), and every smooth compact time profile
   dilated by \(R\). In particular there is independence of these
   auxiliary profiles on the vacuum.

The criterion tests the actual soft spectral weight rather than a
postulated mass gap. Its vanishing on the full signed interval and critical trajectory is open. The separate [nonnegative-mass proof](../wilson_1212/vacuum_zero.md) supplies this limit for 0 ≤ m ≤ 1/2592. In particular
(1) is an equivalence, not a claim of supersymmetric vacuum selection.

## 2. Exact formulas and necessity

The common joint measure exists by the commuting time generator and
spatial translations in the localized-current theorem. Each site vector
is an actual finite-norm centered vector by (8) at input energy zero.
For every finitely supported complex spatial row \(w\), (8) implies
\[
 \int\Big|\sum_x w_x e^{i x\cdot\theta}\Big|^2\,d\nu(E,\theta)
 \le C\sum_x |w_x|^2 .
 \tag{3}
\]
In particular there is no atom in its spatial marginal. At any fixed
phase choose \(w\) on an \(n^3\) cube equal to the cancelling phase
divided by \(n^3\). The squared transform there is one while the
right side is \(C/n^3\). This argument includes degenerate vacuum sectors.

Put \(b=R/a\), \(W_b(\theta)=\sum_x\chi_1(x/b)e^{ix\cdot\theta}\).
By the original centered insertion and (11),
\[
\begin{aligned}
 g^2a L(R)&=\int |W_b(\theta)|^2 e^{-d a E}\,d\nu,\\
 g^2a \sum_\alpha\|(1+aH)^rQ_{\alpha,R}(h_R)\Omega\|^2
 &=\int |W_b(\theta)|^2(1+aE)^{2r}
       \left|\int h(t)e^{itb aE}\,dt\right|^2d\nu .
\end{aligned}                                                  \tag{4}
\]
In the first line the two half-steps change \(d-1\) to \(d\).
The second line uses only evolution from the zero-energy vector and
the same spatial translations. These expressions are spectral
identities for transfer, with no replacement of the lattice action.

For any smooth compact profile and integer \(l>0\), summing the
\(l\)-th lattice difference in the coordinate of largest phase gives
\[
 |W_b(\theta)|\le C_l b^3(1+b|\theta|_\infty)^{-l},\qquad b\ge1 .
 \tag{5}
\]
Indeed the trivial absolute sum is bounded by \(C b^3\). The difference
is an integral of the \(l\)-th derivative over \(l\) intervals of length
\(1/b\). Its support contains at most \(C_l b^3\) sites and its
multiplier has modulus \(|2\sin(\theta_i/2)|^l\ge(2|\theta_i|/\pi)^l\).
Combining the two bounds proves (5).

For the nonnegative reference profile and \(|\theta|_\infty\le1/(8b)\)
every nonzero term has \(|x\cdot\theta|\le 2\sqrt3/8<1\). Its real
part is at least half its weight. The cube
\(|x|_\infty\le b/2\) lies in the plateau and contains at least
\(b^3/8\) sites. Therefore \(|W_b|\ge b^3/16\).
For \(aE\le 1/(8b)\), \(e^{-d aE}\ge e^{-1/4}>1/2\).
For the reference \(h\) of unit integral supported on \([-1,1]\),
the real part of the time integral is at least \(1/2\) there.
Thus either **vanishing** in (4) forces (2), using monotonicity
between consecutive dyadic thresholds (the sixth powers cost at most
\(2^6\)).

Strong convergence in item 1 forces that vanishing. Project the vectors
onto \(|\theta|_\infty\ge\epsilon\) for fixed positive \(\epsilon\).
Equation (5) with \(l=4\) and finiteness of \(\nu\) shows that the
projection tends to zero. A strong limit would therefore be supported
on \(\theta=0\), yet every vector has zero projection there by (3).
Hence the only possible strong limit is zero. This also proves that
bounded subsequences are weakly null by the same projection split.

## 3. Sufficiency, including borderline slow decay

Write \(u=\max(aE,|\theta|_\infty)\). For every \(k>6\) the integrands
of (4), excluding the measure, are bounded by
\(C_{k,r} b^6(1+bu)^{-k}\). Use (5), and either the exponential factor
or integration by parts more than \(r+k\) times in the smooth time
test. The graph weight satisfies \(1+aE\le1+baE\).
On \(u\le b^{-1}\) the integral is bounded by
\(C_{k,r} b^6\nu(u\le b^{-1})\). On the shell
\(2^{j-1}/b<u\le2^j/b\), \(j\ge1\), it is bounded by
\[
 C_{k,r}2^k 2^{-(k-6)j}
 \frac{\nu(u\le 2^j/b)}{(2^j/b)^6}.
\]
The quotient is uniformly bounded by (2) near zero and by total mass
elsewhere. Each fixed-shell quotient tends to zero. The geometric series
is summable, proving both vanishing statements without a power-law
margin in (2). The four componentwise adjoints are covered by the
same sum and conjugated smearing by the Majorana relation in §2 of the
localized-current theorem. Conversely the reference test is among these
profiles. This proves all implications.

For example, \(\nu(u\le s)\le C s^{6+\delta}\) at small \(s\), for
any \(\delta>0\), gives a squared graph-norm bound \(C' b^{-\delta}\)
by taking \(k>6+\delta\). A bound by \(C s^6\) alone does not imply
convergence. For a sharpness check, take an auxiliary positive measure
on \(|\theta|_\infty\le1\), with \(aE=|\theta|_\infty\) and density
\(|\theta|_\infty^3 d^3\theta\). It satisfies (3) by the bounded density,
and for \(0<s\le1\) has
\(\nu(u\le s)=\int_0^s24v^5\,dv=4s^6\). The lower bound above prevents
strong convergence even though the charge vectors are bounded by the
same geometric argument. This is a spectral counterexample to using
only (3) and the borderline bound. It is not a Wilson field configuration.

## 4. Two consequences and the operator gap

First, there is an unconditional stability statement on the full
\(\mathcal D_\infty\) of the companion theorem. In the same smearing,
apply a total of \(l\) spatial forward differences to the weight and
\(q\) physical time derivatives to \(h_R\). Then (2) of that theorem
bounds the graph norm on a fixed vector by
\[
 C_{a,g,r,\psi,l,q}\, b^{3/2-l-q}.
\]
The spatial square sum is at most \(C_l b^{3-2l}\) by the derivative
integral used in (5). The time norms cost \(R^{-q}\|h^{(q)}\|_1\)
and \(a^{r+3}R^{-q-r-3}\|h^{(q+r+3)}\|_1\). Thus every such term
of total derivative order at least two disappears strongly on this
domain, also with any fixed local graph-continuous operation on the
left. This does **not** dispose of a single spatial flux derivative.

Second, suppose a genuinely local continuum reconstruction eventually
supplies a common invariant domain of local field words on the vacuum,
with every word bounded by some polynomial energy graph norm and
all time derivatives obeying such bounds. Assume the corresponding
vacuum charge vectors vanish in every graph norm as in item 4.
Assume the renormalized current is conserved as an operator distribution
and graded local on this domain. Choose time support \(|t|\le cR\)
with fixed \(c<1\) and unit integral, and the spatial plateau of radius
\(R\). For a fixed local word \(F\) of parity \(|F|\), the graded
commutator with the smeared charge is then independent of the cutoff
and the time test at sufficiently large radius:

- To compare two time profiles at the same radius, their difference
  has a smooth compact primitive. Integrate by parts and use conservation.
  The remaining spatial derivative of the cutoff is supported at
  \(|x|\ge R\). Its entire time support is spacelike to the bounded
  support of the word for sufficiently large \(R\), so its graded
  commutator vanishes.
- Choose a common fixed short time profile before comparing spatial
  profiles. Their difference is supported outside the smaller plateau,
  and the same spacelike argument applies. Fixed translations of the
  charge tests leave this conclusion unchanged.

Consequently on \(F\Omega\) the difference from the stabilized
commutator acting on \(\Omega\) is exactly
\((-1)^{|F|} F Q_R\Omega\), which tends to zero by the graph bound.
For output energy derivatives, commute each power of \(H\) through
\(F\), using the assumed time-derivative bounds. If the stabilized
commutators are local words on the same domain, products converge in
successive limits there. A common-radius product would require its
own uniform estimate. This conditional argument neither assumes nor
proves microcausality at fixed lattice spacing. The original Wilson
estimate (2) above is for the vacuum at fixed \(a\). It gives no
uniform bound under refinement. An independent positive reconstruction
would be needed for overlap. No gate completion or stress-energy
normalization is claimed.
