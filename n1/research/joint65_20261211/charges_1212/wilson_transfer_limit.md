# Energy and spatial transfer in the infrared Wilson charge problem

Human operator Li Botao. ChatGPT GPT-6 /root, analysis. Issue #270.
Input e0db2ff6877dbcad0645d7fe72ad54e410580f7c and
[the physical Wilson construction](../wilson_1212/README.md),
§§1–6, including its November graded Gram comparison.
Wilson–Majorana F02 and time translation in F03. This result concerns
the **whole** smooth energy domain at fixed positive spacing, with
the original electric and magnetic terms, all spinor components and
adjoints. The gauge-integrated infinite-volume representation is the
one in that construction. In particular \(\beta\ge4,\ |m|\le1/2592\).
We require neither a gap nor a momentum regularity assumption about states.

## 1. What remains after removing large transfers

Use \(b=R/a\ge1\), the spatial test \(w_x=\chi_1(x/b)\), and the time
test \(h_R(t)=R^{-1}h(t/R)\) of [the vacuum test](wilson_infrared.md).
The profiles may be arbitrary fixed smooth functions of compact support.
Write \(Q_R\) for any component of the resulting physical smearing (1)
of the construction, or its adjoint on
\(\mathcal D_\infty=\bigcap_r\mathrm{Dom}(1+aH)^r\).
The same estimates apply with the spatial components of the current.
Let \(L=1+aH\). The proof uses only (2) there and the unitary
translation covariance of the original centered insertion. Fix \(0<\delta<1\).
There is an explicit averaged operator \(B_R\) with the following properties.

* It has zero matrix blocks for dimensionless energy differences above
  \(b^{-\delta}\) or spatial phase differences above \(b^{-\delta}\)
  in any coordinate, measured on the circle. Input and output energies
  and phases themselves are unrestricted.
* For every integer \(r,k\ge0\), on the full domain,
  \[
  \|L^r(Q_R-B_R)\psi\|
  \le C_{r,k,a,g,\delta}\,b^{3/2-k(1-\delta)}
      \|L^{r+1}\psi\|.                                         \tag{1}
  \]
  Constants may depend on the fixed profiles. This holds for **any**
  charge or reflected charge in the same finite word. At fixed word
  length the error in replacing all of them tends to zero faster than
  every inverse power of \(b\) in every graph, even for simultaneous
  radii within fixed positive multiples of \(R\).

Thus strong convergence, profile independence and Cauchy tests on
the domain reduce exactly to shrinking **differences** in the joint
spectrum. A restriction of each state to a small energy range would
not yield (1).

## 2. Construction without deleting states

Take a real even smooth function \(f\) supported inside \((-1,1)\)
and equal to one near zero. Put
\(p(s)=(2\pi)^{-1}\int f(u)e^{-isu}du\), \(D=b^\delta\).
Then \(p\) is rapidly decreasing, and the measure
\(p(s/D)\,ds/D\) has integral one and all positive integer moments zero
by differentiation of \(f(Du)\) at zero. On each integer spatial axis
use the weights \(p(n/D)/D\). Their Fourier series equals
\(\sum_{l\in\mathbb Z}f(D(\theta+2\pi l))\):
integration over one period gives coefficient
\((2\pi D)^{-1}\int f(u)e^{-inu/D}du\) at \(n\).
These weights therefore also sum to one and have every positive
integer moment zero. They do not have to be probabilities.
For both measures the absolute \(k\)-th moments are bounded by
\(C_k D^k\). For the sum, group \(jD\le |n|<(j+1)D\) and use
\(C_k(1+j)^{-k-3}\) for the decay of \(p\).

Form \(B_R\) by averaging the conjugates of \(Q_R\) by
\(e^{isaH}T(n)\), where \(T(n)\) denotes integer spatial translation,
using the product of these four measures. On fixed vectors these
integrals converge absolutely in every graph norm by (2) of the input.
Time and spatial translations commute with \(L\). On bounded-energy
input and output spectral sets the averaging multiplies a finite
spectral block by
\[
 f(D(aE_{\rm out}-aE_{\rm in}))
 \prod_{i=1}^3\sum_l f(D(\theta_{{\rm out},i}
                             -\theta_{{\rm in},i}+2\pi l)).
\]
For continuous spectra approximate each commuting generator by finite
spectral partitions on the indicated sets. For each fixed translation
the unitaries converge in operator norm there. The smeared operator
between bounded bands is bounded, so integration passes to the limit
by absolute total variation. This proves the claimed vanishing on
separated rectangles by taking partitions with representative points
in the sets. Exhaust finite energies in graph norm. No scalar
entrywise-multiplier bound for a continuous kernel is presumed.

For a spatial translation by \(n\) on one axis, the profile samples
are \(\chi_1((x-ne_i)/b)\). In Taylor's formula through order \(k-1\)
the positive-order terms vanish on averaging. The \(\ell^2\) norm of
the remainder is at most \(C_k b^{3/2}(|n|/b)^k\):
at each intermediate translate the derivative has fixed supremum and
support on at most \(C b^3\) sites. Apply the triangle inequality
**inside** the integral remainder to keep this count independent of
the length of translation. For time one obtains, by the same argument,
\[
 \big\|\text{remainder in }h_R^{(j)}(\cdot-as)\big\|_1
 \le R^{-j}\|h^{(j+k)}\|_1 (|s|/b)^k/k!.
\]
Use \(j=0,r+3\), and (2) of the input. Telescope the four averages,
whose remaining factors cost only bounded absolute total variations.
This gives (1), since \(D^k/b^k=b^{-k(1-\delta)}\). For \(k=0\)
use the triangle bound directly. For a product of \(p_0\) factors
insert the difference in each position once and bound the other factors
by their order-zero bound at the appropriate graph level. The result is
\[
 C b^{3p_0/2-k(1-\delta)}\|L^{r+p_0}\psi\|.
\]
Choose \(k\) after \(p_0\) and the desired power. The graph-continuous
fixed local operations in [the product proof](../wilson_1212/graph_products.md)
may be interleaved, increasing the required graph index by their fixed
losses. These are actual operator estimates, including both orders of
the anticommutator.

## 3. Time translation and the first flux derivative

There is a separate consequence for **any** sequence \(R\to\infty\)
on which \(Q_R\psi\) is bounded in Hilbert norm for every
\(\psi\in\mathcal D_\infty\). In particular strong or weak convergence
on that domain suffices. For every \(0<\delta<1\) there are a finite
integer \(j\) and \(C\) independent of the sequence index such that
\[
 \|[aH,Q_R]\psi\|+
 \sum_{i=1}^3\|[T(e_i),Q_R]\psi\|
 \le C b^{-\delta}\|L^j\psi\| .                                \tag{2}
\]
No assumption on the uniform graph bounds of the output vectors is
needed. Indeed the domain with seminorms \(\|L^j\cdot\|\) is complete
by closedness of the powers. The closed sets
\(\{\psi:\sup_R\|Q_R\psi\|\le n\}\) cover it. Baire's theorem
gives an interior point of one, and subtracting two elements there
and scaling gives \(\|Q_R\psi\|\le C\|L^j\psi\|\) uniformly. This
also bounds the conjugates since translations commute with \(L\).

For \(B_R\), take a difference of its conjugates by one lattice unit.
The sum of absolute differences of the weights on this axis is bounded
by \(\|p'\|_1/D\) by integrating each derivative over the intervening
unit cell. The time derivative of the conjugation differentiates the
translated kernel and costs the same quantity. The derivative is
\(i[aH,B_R]\) on the domain by graph continuity. All other weights
cost bounded total variation. This proves (2) for \(B_R\). For
\(Q_R-B_R\) use (1) with \(r=0,1\) and on the vector \(aH\psi\),
increasing \(j\) to at least two. Choose
\(k(1-\delta)>3/2+\delta\). This proves (2).

It follows by integrating the time commutator that every fixed time
shift changes these charge operators by a quantity tending to zero
on the domain. If \(Q_R\psi\to Q\psi\) there in Hilbert norm, then
\[
 H Q_R\psi=Q_R H\psi+[H,Q_R]\psi\longrightarrow QH\psi .
\]
Closedness gives \(Q\psi\in\mathrm{Dom}\,H,\ HQ\psi=QH\psi\).
Likewise \(Q\) intertwines the time and lattice translation unitaries
on that domain. The argument is independent of any Ward identity.
It does not use a separately chosen zero of the stress tensor.

For the boundary term built from a spatial current component with
the spatial difference of the same plateau, the spatial argument
proves vanishing if the corresponding **undifferentiated spatial**
smearings are pointwise bounded on the domain. At fixed spacing
the factor \(1/a\) of a difference quotient is a fixed constant.
For a centered difference use the two translates and divide by \(2a\).
This additional boundedness does not follow from boundedness of the
temporal charge. Nor is lattice current conservation assumed. In a
renormalized theory the physical breaking and surface term must be
checked in the prescribed units.

## 4. Remaining condition

The part of the original F02 problem supported at small transfer
between arbitrary states survives these estimates, as does comparison
of distinct time-window shapes for that part. In particular (1) would
allow nonconvergence inside a degenerate spectral block. Equation (2)
shows time independence of any strong limit on this physical domain
at fixed spacing. Neither boundedness of all spatial currents nor the
required continuum convergence follows. Fixed-width time windows are
outside the energy-transfer assertion. The vacuum test alone cannot
substitute for the excited-state estimates here. No hierarchy,
contact, or part of the physical spectrum has been dropped.
