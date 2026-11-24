# One-copy mixed compact blocks from the actual global stability estimate

24 November 2026. Author: GPT-6 Astra Pro, response-pair research agent.
Human operator: Li Botao. Task 27. **Reviewed elementary block theorem.**
Separately attributed AI checks are recorded in the
[compact review](../compact/one_copy_bad_block_independent_review.md)
and the [extraction review](../extraction/one_copy_bad_block_independent_review.md).

This proof supplies positive, integrated bad-block measures for an exact
one-copy expansion. It uses the already proved full lifted stability and
the finite-range invertible change of variables. It does not assume that
an arbitrary subcollection of large-field interactions is stable, and it
does not take a supremum over a rough exterior conditional probability.

The subsequent [connected grouping and all-order source theorem](../extraction/one_copy_connected_logarithm.md)
are a separate argument in the extraction packet. The present lemma gives their
elementary measures, exact normalization, and summable activity majorants.

## 1. Complete cell variables and exact shifted factors

Use the complete first averaged Wilson law and its actual stationary
coordinate \(v\). Write \(u=v+gT_N\phi\), where \(T_N\) is the positive
finite polynomial of the gauge Hessian in
[finite_range_whitening_and_actual_law.md](finite_range_whitening_and_actual_law.md).
It is used as an exact invertible change, and

\[
 T_N\ge1/\sqrt{32},\qquad \|T_N\|_{\eta}\le B_T.
\]

For this one-copy expansion, group all 244 three-vector \(\phi\) links in
one side-three cell into its complete 732-dimensional real Gaussian vector.
The 80 nonroot forest orbit matrices in that cell retain their independent
normalized Haar measures. They are part of the same cell support; none is
integrated out of an orbit-dependent source factor in advance.

The actual relative lifted action obeys

\[
 \frac{\mathcal H(v+gT_N\phi)-\mathcal H(v)}{g^2}
 \ge\alpha\sum_x|\phi_x|^2,\qquad
 \alpha=\frac{c}{32}=\frac1{981504\pi^2},                    \tag{1}
\]

on its full original compact principal-coordinate domain. Here \(\phi_x\)
is the entire 732-vector in cell \(x\).

Apart from the exact scalar constants already recorded in the finite-range
change, the probability density relative to the product standard Gaussian
has the following exact factors:

- every residual quadratic, including its diagonal singleton terms;
- every complete gauge Taylor remainder of degree at least three;
- the exact gauge linear term \(g^{-1}\mathcal S'(v)T_N\phi\);
- every fine-Pfaffian atom, with its value at \(\phi=0\) subtracted;
- every actual Haar ratio and principal-coordinate hard indicator.

All scalar factors subtracted in this list are retained in the external
normalization. In particular **every long Pfaffian atom** has been
replaced by its full difference from its value at \(v\). Its uniform
compact norm is at most twice its earlier atom norm. This makes every
non-Haar potential vanish at the zero configuration.

Separate the non-Haar potentials into finite-range short potentials and
globally small long potentials. Write them as \(\Phi_X\); their exact sum
is characterized by

\[
 \frac12\sum_x|\phi_x|^2+\sum_X\Phi_X(\phi_X)
       =\frac{\mathcal H(v+gT_N\phi)-\mathcal H(v)}{g^2}.
                                                                  \tag{2}
\]

For a Haar factor with original link \(e\), keep

\[
 h_e(\phi)=
 \frac{J(v_e+g(T_N\phi)_e)}{J(v_e)}
 \mathbf1_{|v_e+g(T_N\phi)_e|\le2\pi},\qquad
 J(w)=\left[\frac{\sin(|w|/2)}{|w|/2}\right]^2.               \tag{3}
\]

The factor depends on a fixed finite set of cells. On real fields,
\(J(w)\le1\). The actual mean satisfies \(|v_e|\le\sqrt3/1920<1\), so
\[
                  h_e(\phi)\le J(v_e)^{-1}
                           \le\pi^2/4<e                   \tag{4}
\]
whenever its hard indicator is one.

## 2. Good cells and the entire collar of each bad cell

Fix \(r>0\) and call a cell good if \(|\phi_x|\le r\).
Choose \(gB_Tr\le\min\{1/1920,s/2\}\), as in the earlier coefficient
bounds. Every short Haar indicator is then identically one when all
cells in its support are good.

Choose an integer cell radius \(D\) large enough that every short
potential support, every Haar support, and every short source support
containing a cell \(x\) is contained in the cell ball \(S_x\) of radius
\(D\). The cell distance is periodic maximum-coordinate distance; using
the larger maximum-coordinate balls only enlarges the estimates.
One may take the finite radius \(D_N\) of the earlier construction,
enlarged to cover the short source cutoff if it is different.
Put

\[
 n=(2D+1)^4,\qquad \Delta=(4D+1)^4,\qquad
 v_N=(2R_N+5)^4,\qquad H_N=244v_N .                         \tag{5}
\]

A ball has at most \(n\) cells, and the graph connecting two ball centers
whose balls overlap has degree at most \(\Delta\).
These bounds are valid for every periodic quotient.

For an exact bad set, join its centers whenever their balls overlap.
For each connected component \(B\) of bad centers, let

\[
                         \Gamma_B=\bigcup_{x\in B}S_x .
\]

Distinct components have disjoint \(\Gamma_B\). All short factors touching
a bad center have their **whole support** inside its unique \(\Gamma_B\).
Moreover \(|\Gamma_B|\le n|B|\).

Every original Haar link factor touching \(B\) has its original link
in the \(R_N+2\) neighborhood of one of those cells. There are at most
\(H_N|B|\) such factors. This is the bound used in (4); no factor
proportional to the whole exterior volume is paid.

## 3. Exact elementary block measures

Let \(\gamma_x\) be the standard Gaussian probability on \(\mathbb R^{732}\),
and

\[
 p_r=\gamma_x(|\phi_x|\le r),\qquad
 d\gamma_{r,x}=p_r^{-1}\mathbf1_{|\phi_x|\le r}\,d\gamma_x .
\]

The complete Gaussian-ball probability is exactly

\[
 p_r=1-e^{-r^2/2}\sum_{j=0}^{365}\frac{(r^2/2)^j}{j!}.
\]

This follows by the radial change \(t=|\phi_x|^2/2\) and 365 integrations
by parts; its radial density is \(t^{365}e^{-t}/365!\).

Take \(r^2\ge2928\). Since \(\mathbb E_{\gamma_x}|\phi_x|^2=732\),
Markov's inequality gives \(p_r\ge3/4\); below we use \(p_r^{-1}\le2\).

The positive measure associated with a particular nonempty connected
bad-center set \(B\), on **every** cell variable of \(\Gamma_B\), is

\[
\begin{split}
 d\nu_B={}&p_r^{-|\Gamma_B|}
 \prod_{x\in\Gamma_B}d\gamma_x(\phi_x)\,dH(\Omega_x)\\
 &\times\prod_{x\in B}\mathbf1_{|\phi_x|>r}
          \prod_{x\in\Gamma_B\setminus B}\mathbf1_{|\phi_x|\le r}\\
 &\times
  \exp\!\left[-\sum_{\substack{X\ {\rm short,\ non\!-\!Haar}\\X\cap B\ne\varnothing}}
                           \Phi_X(\phi_X)\right]
  \prod_{\substack{e\\\operatorname{supp}h_e\cap B\ne\varnothing}}h_e(\phi).
\end{split}                                                       \tag{6}
\]

The scalar law is independent of the orbit variables, but they have been
included in (6) so that source decorations may depend on them. All factors
in (6) whose support touches \(B\) are kept; none is selected or discarded
according to its sign or size.

For a short non-Haar factor and for a short Haar factor, respectively,
define the globally bounded good Mayer factors

\[
\begin{split}
 w_X^{\rm good}(\phi)&=(e^{-\Phi_X(\phi_X)}-1)
                              \prod_{x\in X}\mathbf1_{|\phi_x|\le r},\\
 w_e^{\rm good}(\phi)&=(h_e(\phi)-1)
                   \prod_{x\in\operatorname{supp}h_e}
                                      \mathbf1_{|\phi_x|\le r}.
\end{split}                                                       \tag{7}
\]

Their values are defined to be zero when the displayed good indicators
vanish; no undefined \(0\cdot\infty\) is used. On good supports the Haar
indicator is one and its logarithm is bounded. A long Pfaffian factor has
the global Mayer factor \(w_X^{\rm long}=e^{-\Phi_X}-1\).

For a fixed exact bad set, a factor in (7) equals zero if its support
touches that bad set; its full Boltzmann factor has already been included
in (6). On every other support \(1+w\) is the original factor. This proves
the exact one-copy identity for the complete relative scalar partition:

\[
\begin{split}
 Z_{\rm relative}
 =p_r^{V_c}\!
 \sum_{\substack{\{B_1,\ldots,B_k\}\\
                   \Gamma_{B_i}\ {\rm pairwise\ disjoint}}}
 \int \left[\prod_{j=1}^k d\nu_{B_j}\right]
      \left[\prod_{x\notin\cup_j\Gamma_{B_j}}
                         d\gamma_{r,x}\,dH(\Omega_x)\right]
      \prod_X(1+w_X).
\end{split}                                                       \tag{8}
\]

The empty family is included. The sum is over the unique overlap
components of the actual bad set, equivalently over compatible collections
of connected nonempty bad-center sets. Each labeled Mayer factor occurs
once. The product includes all short good and all long factors.
The factor \(p_r^{V_c}\), all Jacobians, and all previously extracted
classical/Pfaffian/Haar constants remain exact.

## 4. The integrated bound without arbitrary-exterior conditioning

Suppose the short non-Haar potentials have their complete all-good rooted
majorant, and the long potentials their complete global rooted majorant,
bounded by

\[
 \sup_x\sum_{\substack{X\ni x\\X\ {\rm short,\ non\!-\!Haar}}}
            \sup_{\rm all\ good}|\Phi_X|\le\epsilon_{\rm s},
 \qquad
 \sup_x\sum_{\substack{X\ni x\\X\ {\rm long}}}
            \sup_{\rm all\ real}|\Phi_X|\le\epsilon_{\rm l}.
                                                                  \tag{9}
\]

For the present finite-range change, the scalar linear term must be
included in \(\epsilon_{\rm s}\). Complete stationarity gives
\(\mathcal S'(v)=g^2(\log\mathcal W_f)'(v)\). The unit-direction derivative
bound is \(124416\). Thus the total linear majorant at a rooted whole cell
is at most

\[
                        244\cdot124416\,gB_Tr.              \tag{10}
\]

It tends to zero with \(g\), at the fixed radius \(r\).
The residual quadratic is also charged, including its diagonal:
its rooted cell norm is at most
\[
                   244r^2\|T_NHT_N-\mathbf1\|_\eta.
\]
Gauge remainders and short Pfaffian differences have the earlier
complete small-chart bounds, with the explicit neighborhood/root
conversion. Every long difference has twice the previous atom bound;
in particular a support cutoff \(L\) gives the sufficient cell bound
\[
                    \epsilon_{\rm l}\le162v_NJ e^{-aL}.
                                                                  \tag{11}
\]

For a configuration in the support of (6), set \(\phi=0\) outside
\(\Gamma_B\), without altering any of its values inside. Every short
Haar support touching \(B\) is retained in (6). Every other Haar support
contains only good variables, and its hard indicator equals one.
The resulting full configuration therefore lies in the original compact
domain. This justifies applying the actual global estimate (1).

Subtract (2) at this zero-extended configuration from the exponent kept
in (6). Every omitted short potential has no bad center in its support,
so its own variables are good. Every omitted nonzero potential intersects
\(\Gamma_B\), because all potentials were made zero at \(\phi=0\).
Consequently (9) bounds the omitted sum in absolute value by
\[
                    (\epsilon_{\rm s}+\epsilon_{\rm l})|\Gamma_B|.
\]
Only complete, uniformly small good factors and globally small long
factors have been removed. No statement about removing an arbitrary
large-field interaction was used.

Together with (1), (4), and the Gaussian normalization, this proves

\[
\begin{split}
 \|\nu_B\|
 &\le e^{H_N|B|}
    \left[2e^{\epsilon_{\rm s}+\epsilon_{\rm l}}\right]^{|\Gamma_B|}
 (2\pi)^{-366|\Gamma_B|}
 \int_{\substack{|\phi_x|>r\\x\in B}}
                e^{-\alpha\sum_{x\in\Gamma_B}|\phi_x|^2}\,d\phi\\
 &\le
 \boxed{e^{H_N|B|}
       [2e^{\epsilon_{\rm s}+\epsilon_{\rm l}}\alpha^{-366}]^{|\Gamma_B|}
                         e^{-\alpha r^2|B|/2}.}
\end{split}                                                       \tag{12}
\]

For the second step, use half the exponent at every bad center and
integrate the remaining Gaussian in all 732 coordinates of every cell.
Each such integral is exactly \(\alpha^{-366}\).
The orbit Haar integrals are one in this scalar estimate.

## 5. Complete Grassmann decorations at retained radius two

Let an even exterior-algebra decoration on \(\Gamma_B\) have coefficient
norm bounded by \(e^{K|B|}\), using the complete positive radii specified
by the source theorem. The total variation in that coefficient norm
then multiplies (12) by this same factor. With
\(\epsilon_{\rm s}+\epsilon_{\rm l}\le1\), define

\[
 \tau=\frac{\alpha r^2}{2}-H_N-K
             -n[\log2+1+366\log(1/\alpha)].
\]

The exact decorated elementary weight satisfies

\[
                       \|\nu_B^{\rm decorated}\|
                               \le e^{-\tau|B|}.           \tag{13}
\]

Here is a direct application that preserves retained radius two.
Extract only the \(\chi\)-quadratic at \(U(v)\), which is independent
of all orbit variables, into its exact external Gaussian factor.
For the remaining full compact source quadratic atoms, use their
actual differences from \(v\). At retained radius two, their complete
rooted coefficient bound \(J_2\) is finite by the compact source theorem.
All short atoms touching a bad center are put into the decoration.
Their full exponential has norm at most

\[
                   \exp[162v_NJ_2|B|].                     \tag{14}
\]

Indeed the compact norm of each difference is at most twice the
original norm. Rooting its transformed support at a cell costs at most
\(81v_N\) possible fine roots, so the sum of the complete difference
norms over atoms touching \(B\) is at most \(162v_NJ_2|B|\).
Even exterior coefficients form a submultiplicative algebra, hence
the exponential bound (14) retains every fermion degree.
All marked and orbit endpoints of a short atom lie in the chosen
collar; they are not removed from its declared support.

Short source differences on good supports are bounded by
\((gB_Tr/s)\) times their full compact coefficient norm.
Long source differences are globally bounded by twice their
exponentially weighted compact tail. They belong to the small Mayer
factors in (8), not to a nonlocal bad block.
The \(\Omega\)-dependent central original-source terms have their
actual independent Haar variables and can be given a small positive
original-source radius. This does not shrink the retained radius two.
Their specific coefficient accounting and the subsequent all-order
connected grouping are established in the separate extraction argument.

## 6. Rooted summation and explicit smallness threshold

For any support exponent \(b\ge0\), a connected \(k\)-center set containing
a specified center has at most \(\Delta^{2(k-1)}\) choices, by a
depth-first walk of a spanning tree. If a fixed cell belongs to
\(\Gamma_B\), one of at most \(n\) possible bad centers is within \(D\).
Use \(|\Gamma_B|\le n|B|\) in (13). With
\[
                         p_b=e^{bn-\tau},
\]
the complete rooted elementary block sum is bounded by

\[
 \boxed{
 \sup_x\sum_{B:\,\Gamma_B\ni x}
           e^{b|\Gamma_B|}\|\nu_B^{\rm decorated}\|
           \le\frac{n p_b}{1-\Delta^2p_b},
                         \qquad\Delta^2p_b<1 .}            \tag{15}
\]

For a desired elementary norm \(\varepsilon>0\), sufficient fixed
conditions are \(r^2\ge2928\), \(\epsilon_{\rm s}+\epsilon_{\rm l}\le1\),
and

\[
 \boxed{
 \frac{\alpha r^2}{2}\ge
 H_N+K+n[\log2+1+366\log(1/\alpha)]+bn
             +\log(2\Delta^2+2n/\varepsilon).}              \tag{16}
\]

Then \(p_b\le1/(2\Delta^2)\) and \(p_b\le\varepsilon/(2n)\), so (15)
is at most \(\varepsilon\).

All constants are fixed before the volume. Increasing \(r\) to meet
(16) does not force the coupling to zero identically: the short
nonlinear/source and linear factors are made small by a positive
subsequent restriction on \(g\). The residual quadratic is made small
first by increasing the degree of \(T_N\). If the short support cutoff
and collar radius grow at most linearly in \(N\), then \(n,H_N,K\)
and the right side of (16) grow at most polynomially in \(N\), with
logarithmic factors. The whitening error
\((N+2)^4q^{(N+1)/2}\) decreases exponentially, so one can choose the
degree and the fixed radius jointly before the final positive \(g\)
interval. A volume-dependent truncation or radius is unnecessary.

The lemma gives an exact mixed GOOD/rough integral with elementary
weights bounded in the full coefficient norm. Its connected all-order
grouping, symmetry extraction, and repeated-scale applicability are
separate proof steps. In particular, (15) is a genuine integrated
block measure estimate, not an asserted independent law of the actual
bad events.
