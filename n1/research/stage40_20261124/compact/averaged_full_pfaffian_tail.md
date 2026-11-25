# A normalized full-Pfaffian tail for the actual averaged compact law

**24 November 2026. Wilson–Majorana, first actual averaged block, identity
coarse links. All 244 nonforest links and every retained Majorana degree.**

Author: GPT-6 Astra Pro, compact-complement agent. Human operator: Li Botao.
Task: [Issue 27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27).

This extends the previous 240-link constrained-fiber result to the actual
81-path normalized averaged kernel. The full compact integral is unchanged;
no small-field restriction is imposed in defining its probability measure.

## 1. The exact law and its positive fine factor

The complete fine matrix and oriented positive Pfaffian are

\[
 L=D_W(m)+Q^\dagger Q,\qquad
 \mathcal W_f(U,m)=\frac{\operatorname{Pf}(CL)}{\operatorname{Pf}C}>0,
 \qquad |m|\le\frac1{2592}.
 \tag{1}
\]

The coisometry \(Q\) is constant in the exact forest coordinates.
The all-compact proof in
[gap_and_locality.md](../../stage30_20261124/wilson/fine/gap_and_locality.md)
uses the full fine Wilson matrix and cell tree paths; it does not require
the four last links to be fixed. Thus its inverse bound 2592, the
positive oriented Pfaffian, and all physical coarse zero modes remain
valid on the present 244-link domain.

Write \(V_g(1,U)\) for the complete normalized kernel energy (4) of
[averaged_compact_coercivity.md](averaged_compact_coercivity.md). The exact
positive **lifted** law at identity retained coarse links has density

\[
 d\mu_{\mathrm{av}}(U)=
 \frac{e^{-[S_W(U)+\sum V_g(1,U)]/g^2}\mathcal W_f(U,m)\,dH(U)}
 {\displaystyle\int e^{-[S_W(U)+\sum V_g(1,U)]/g^2}
                                      \mathcal W_f(U,m)\,dH(U)}.
 \tag{2}
\]

The factor \(K_0^{4V_c}\) cancels exactly between numerator and denominator.
This is the same law obtained by inserting every original normalized
averaged kernel before the fine Majorana integration. It is not the
source-free physical gauge law after the retained Majorana integration.
The latter has its additional complete factor
\(\operatorname{Pf}(CD')/\operatorname{Pf}C\) in both integrals.

## 2. Uniform energy bounds including the complete determinant

Use the constant \(A_2\) defined explicitly in equation (7) of
[all_compact_pfaffian_hessian.md](../../stage35_followup_20261124/compact/all_compact_pfaffian_hessian.md).
Its link derivative proof counts at most four link anchors per fine site,
so it includes the four newly integrated last links without a change of
constant. The full logarithmic ratio

\[
 F(u)=\log\frac{\mathcal W_f(e^u,m)}{\mathcal W_f(1,m)}
 \tag{3}
\]

obeys \(F(0)=0\), \(\nabla F(0)=0\), and
\(|F(u)|\le A_2\sum_e|u_e|^2/2\). The vanishing first derivative uses
the complete color-scalar vacuum inverse and the traceless adjoint color
generator. It does not assume that the full matrix is a scalar in spinor
or position variables.

Rescale every principal link logarithm by \(u_e=g\phi_e\). In the domain

\[
 0<g\le1,\qquad g^2\le\frac1{1704\pi^2A_2},
 \tag{4}
\]

the exact scaled energy in (2), after its vacuum constant is removed,
satisfies

\[
\begin{split}
 U_g(\phi)
 &=\frac{S_W(e^{g\phi})+\sum V_g(1,e^{g\phi})}{g^2}-F(g\phi),\\
 \boxed{\frac1{3408\pi^2}\sum_e|\phi_e|^2
 &\le U_g(\phi)
 \le\left(12+\frac1{18}+\frac1{3408\pi^2}\right)
                                            \sum_e|\phi_e|^2.}
 \tag{5}
\end{split}
\]

This follows from the actual averaged coercivity, not from replacing
the kernel denominator by its value at identity. It holds when any
set of cell variables is retained and all other nonforest links are
set to identity, using the same complete fine torus and fine matrix.

Each cell contains 244 three-dimensional variables, hence 732 real
coordinates. After canceling the constant factor \(g^{732V_c}\), its
product reference measure is

\[
 d\mu_g(\phi_x)=\prod_{e\ {\rm in\ cell}\ x}
 \frac1{16\pi^2}
 \left(\frac{\sin(g|\phi_e|/2)}{g|\phi_e|/2}\right)^2
 \mathbf1_{g|\phi_e|\le2\pi}\,d^3\phi_e.
 \tag{6}
\]

For every \(s>0\), its Gaussian moment is bounded by
\([ (16\pi^2)^{-1}(\pi/s)^{3/2}]^{244}\).
On the cube of side two in its 732 coordinates, the density per link
is at least \(1/(4\pi^4)\). With
\(C=12+1/18+1/(3408\pi^2)\), the restricted normalization per cell is
at least \((2/\pi^4)^{244}e^{-732C}\). All these constants are common
to the volume, coupling domain (4), and mass interval (1).

## 3. Regularity of the exact normalized kernel without a false Hessian claim

At a canceled arithmetic path average the second derivatives of the
logarithmic normalizer need not have a coupling-independent pointwise
bound in the scaled variables. No such assertion is required here.

In forest gauge each kernel depends only on the nonforest links in
the two neighboring cells of its coarse edge. Its relative energy is
nonnegative and vanishes when those links are identity. Equation (15)
of the coercivity note gives, for one kernel,

\[
 0\le\frac{V_g(1,e^{g\phi})}{g^2}
 \le\frac3{2\cdot81}\sum_r
             \sum_{e\ {\rm on\ the\ three\!\!\!-link\ segment}}
                                                       |\phi_e|^2.
 \tag{7}
\]

A fine link occurs at most three times in that sum. If its two cells
are divided between disjoint cell sets, apply (7) once to their joint
configuration and once to each separated configuration. The absolute
interaction difference of that kernel is at most
\((|\phi_x|^2+|\phi_y|^2)/9\). At most two directed edges join the
same two different cells on a small periodic torus. Hence the decreasing
finite-range kernel \(4\mathbf1_{r\le1}\) is a conservative bound in
the convention \(\tfrac12\Psi(r)(|\phi_x|^2+|\phi_y|^2)\).

The Wilson part has the existing mixed Hessian bound
\(24\mathbf1_{r\le1}\) in the same convention. For the full Pfaffian,
put \(\lambda=1/(512\cdot2592)\) as in its Hessian proof. The
cell-to-cell bound is 244 times the complete link bound. A sufficient
positive decreasing regularity kernel for the whole energy (5) is

\[
 \boxed{\Psi(r)=
 \left(28e^{6\lambda}+749568\cdot2592^2e^{20\lambda}\right)
                                                    e^{-6\lambda r}.}
 \tag{8}
\]

Here \(749568=244\cdot3072\); the fine initial-vertex separation is
at least three times the coarse maximum-coordinate distance minus eight.
The scaled Pfaffian factor \(g^2\) is bounded by one. Thus for disjoint
cell sets \(J,K\), with other links held at identity,

\[
 |U_g(\phi_{J\cup K})-U_g(\phi_J)-U_g(\phi_K)|
 \le\frac12\sum_{x\in J}\sum_{y\in K}
        \Psi(\operatorname{dist}_\infty(x,y))
                                (|\phi_x|^2+|\phi_y|^2).
 \tag{9}
\]

The kernel is summable in four dimensions. The normalizer is therefore
handled by its actual compact finite-range energy rather than by a
uniform derivative estimate that fails near a canceled path average.

## 4. Actual averaged-law marginal and simultaneous tails

The external analytic input is D. Ruelle, *Probability Estimates for
Continuous Spin Systems*, Communications in Mathematical Physics **50**
(1976), 189–194, [author-hosted primary text](https://www.ihes.fr/~ruelle/PUBLICATIONS/%5B47%5D.pdf),
Theorem 2.2. Its assumptions are translation invariance, a quadratic
superstability estimate, a summable interaction regularity bound, Gaussian
moments of the product reference measure, and a bounded-region lower
normalization. Equations (5)–(9) supply common constants for each assumption.
The previously recorded periodic-volume adaptation in
[ruelle_probability_application.md](../../stage35_followup_20261124/compact/ruelle_probability_application.md),
Section 2, uses only periodic ball cardinalities and the same regularity
kernel. It applies with the present 732-coordinate cells. The spin
structure stays in the same fine matrix during the argument.

Using the marginal Gaussian coefficient \(1/(6816\pi^2)\), the theorem
gives a finite common constant \(\delta_{\rm av}\) such that, for every
specified set \(K\) of coarse cells, its density relative to (6) obeys

\[
 \boxed{\rho_K(\phi_K)
 \le\exp\!\left[\delta_{\rm av}|K|
                   -\frac1{6816\pi^2}\sum_{x\in K}|\phi_x|^2\right].}
 \tag{10}
\]

This is an existence constant of the stated theorem for explicitly
bounded inputs, not a numerically evaluated threshold. It is uniform
in finite volume, allowed mass, and the coupling domain (4).

For \(k\) specified different nonforest links, the event \(|u_e|\ge r\)
on each of them forces the relevant cell square sum to be at least
\(kr^2/g^2\). Use half of (10) for that event and integrate its other
half. The exact one-link Gaussian integral is

\[
 \frac1{16\pi^2}\int_{\mathbb R^3}
          e^{-|\phi|^2/(13632\pi^2)}d^3\phi
                  =6816\sqrt{213}\,\pi^{5/2}.
 \tag{11}
\]

Define the finite common bound
\(B_{\rm av}=\max\{1,e^{\delta_{\rm av}}
(6816\sqrt{213}\,\pi^{5/2})^{244}\}\). Since at most \(k\) cells
contain those links, the actual complete lifted law satisfies

\[
 \boxed{\mu_{\rm av}(|u_e|\ge r\text{ on all }k\text{ specified links})
 \le B_{\rm av}^{k}\exp\!\left[-\frac{kr^2}{13632\pi^2g^2}\right].}
 \tag{12}
\]

No collar condition, small-field restriction, or factor exponential
in the exterior volume is present. Fundamental center configurations,
canceled path averages, all spinor and color entries, and the complete
fine Pfaffian remain in this law.

## 5. Every retained coefficient and local relative source norm

The exact retained matrix is
\(D'=3-3QL^{-1}Q^\dagger\), with \(\|D'\|\le6\) on the same full
compact domain. Consequently every specified degree \(2s\) alternating
coefficient with complete retained rows \(v_1,\ldots,v_{2s}\), weighted
by the event in (12), has absolute expectation bounded by

\[
 6^s\prod_{j=1}^{2s}\|v_j\|\,
 B_{\rm av}^{k}e^{-kr^2/(13632\pi^2g^2)}.
 \tag{13}
\]

At a zero mode this uses the entire Gaussian coefficient polynomial;
it never divides by a physical coarse eigenvalue.

For a stronger relative all-degree statement, change a set \(I\) of
links to identity and keep its actual exterior fixed. Factor the full
reference retained Gaussian at that same exterior. The matrix rank and
norm proof in
[local_fermion_comparison.md](../../stage35_20261124/quartic/local_fermion_comparison.md)
uses a changed nonforest link and constant \(Q\); it is unchanged when
the link is one of the four last links. At retained radius two, the
complete relative polynomial has norm at most \(e^{192|I|}\).
For specified original fine source rows, with weighted row budget
\(A_F=\sum_j\rho_j\sup_U\|F_j(U)\|_2\), the additional factor is
\(\exp(288\sqrt3 A_F+2592A_F^2)\).

Disintegrate (2) over the actual exterior marginal before taking the
conditional integral. Multiplying the deterministic relative norm
bound by the actual conditional probability and then integrating over
that same exterior proves

\[
\begin{split}
 &\int d\mu_{\rm av,exterior}\,
  \|\text{complete relative conditional excursion polynomial}\|_2\\
 &\quad\le
 e^{288\sqrt3 A_F+2592A_F^2}
 (e^{192}B_{\rm av})^{|I|}
                    e^{-|I|r^2/(13632\pi^2g^2)}.
 \tag{14}
\end{split}
\]

The exterior-dependent reference Gaussian stays inside this exterior
integration. It is not replaced by a deterministic global Gaussian.
Equation (14) is an integrated conditional norm, not an arbitrary-exterior
conditional supremum or the norm of the integrated connected logarithm.

## 6. Correct spatial counting for the new map

The degree-63 link graph from the old thin-edge decomposition is not the
support graph of the present averaged kernel. Instead join coarse cells
at maximum-coordinate distance one. Its degree is at most 80, and it
contains every finite-range Wilson or averaged-kernel support. Call a
cell bad when at least one of its 244 nonforest links satisfies
\(|u_e|\ge r\). A union over one witnessing link in each of \(k\) cells
and (12) gives

\[
 \mu_{\rm av}(\text{every cell in }K\text{ is bad})
 \le\left[244B_{\rm av}e^{-r^2/(13632\pi^2g^2)}\right]^{|K|}.
 \tag{15}
\]

Replacing every link of these cells by identity changes at most
\(244|K|\) links, so the complete relative source norm costs at most
\(e^{46848|K|}\), because \(192\cdot244=46848\). For a nonnegative
root support weight \(a\), set

\[
 p=244B_{\rm av}\exp\!\left[a+46848-\frac{r^2}{13632\pi^2g^2}\right].
 \tag{16}
\]

The deterministic depth-first spanning-tree count is at most
\(80^{2(k-1)}\) connected \(k\)-cell sets containing a specified root.
Thus, when \(80^2p<1\), the rooted sum of these integrated conditional
relative norms is at most

\[
 \boxed{e^{288\sqrt3 A_F+2592A_F^2}\frac{p}{1-80^2p}.}
 \tag{17}
\]

The exponential fine-Pfaffian dependencies still require their complete
connected-support representation. Equation (17) counts actual bad-cell
events with a source envelope; it does not claim that they are independent
polymers or that their probabilities factor into activities.

## 7. Scale arithmetic and the exact remaining gap

At the good radius \(r=g^{7/8}\), the negative exponent in (16) is
exactly \(-g^{-1/4}/(13632\pi^2)\). If a repeated family were to retain
all proved constants and satisfy \(g_n^2\le K/n\), then with
\(c=K^{-1/8}/(13632\pi^2)\) its summation would use

\[
 \sum_{n=N}^{\infty}e^{-c n^{1/8}}
 \le e^{-cN^{1/8}}
 \left[1+\frac{40320}{c^8}
             \sum_{j=0}^{7}\frac{(cN^{1/8})^j}{j!}\right].
 \tag{18}
\]

This is an exact integral comparison after seven integrations by parts.
It supplies compatible scale arithmetic for this tail, conditional on
the displayed repeated-family hypotheses. It does not prove that the
interacting blocked family has those hypotheses.

The new result is the transfer of full compact normalized marginal
control to the **actual averaged kernel**. Curved coarse normalization,
all-background fine and retained source control, relative connected
complement activities, a physical coarse-Pfaffian normalization estimate,
and actual interacting scale accumulation remain unproved here. C12
therefore remains partial.
