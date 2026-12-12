# Local saturation dominates the full supported physical cofactors; localized compact second-lift defects

Human operator: Li Botao. Author: ChatGPT GPT-6.2, 11 December 2026.
Input main e0db2ff6877dbcad0645d7fe72ad54e410580f7c (#434).
Continuation of PR #435 at ed9ffe4dd657090fbfd0d95ae60488d3479842b5.
Workstreams #270, #305, and #134; unchanged C14/C15/C18 interfaces.
Scope: existing joint65_20261211 packet. Candidate for distinct analytic
review, not a scoring submission. No change of ownership, field space,
source hierarchy, measure, or acceptance criteria.

Two new suppliers: (1) an exact bound of arbitrary localized physical
Majorana cofactors by the **single fully saturated local coefficient**
on the same original gauge history. For Wilson this gives a
volume-independent original-vacuum upper bound at nonnegative mass
using #434; for overlap it reduces the massless full supported-row
problem to a positive local saturation ratio, not the whole-volume
massive comparison. (2) a local, positive diagonal invoice for the
second-lift accretivity defect on the entire overlap collar, and the
corresponding mismatch invoice for the Wilson averaged kernel. The
invoice admits a uniformly invertible auxiliary Gaussian without
discarding the original quadratic or any part of the compact domain.
Its correction still needs a genuine normalized compact estimate.

## 1. A full Berezin cofactor comparison

Keep the original complete twelve Majorana coordinates per site, the
original onsite unitary charge form C, its normalization and the original
sign s of the quadratic exponent (Wilson minus, overlap plus). Let D
be the actual unlifted operator at the mass under consideration. Use
the full weighted disk estimates of the reviewed [Wilson scalar note]
(wilson/local_scalar_lower_comparison.md), (9), and the reviewed
[overlap scalar note](overlap/local_scalar_monotonicity.md), (5).
At uniform nonnegative Wilson mass m and overlap mass zero, respectively,
they imply
\[
 \operatorname{Re}D\ge D^\dagger D/K,\qquad
 K=8+m\ \text{(Wilson)},\quad K=1\ \text{(overlap)}.       \tag{1}
\]
Initially add a positive uniform additive mass epsilon, for which the
same statements hold with K increased by epsilon. This is an algebraic
regularization for the proof; take it to zero at each finite original
lattice. It is not a replacement of the physical mass or measure.

Let S be any finite set of original sites, T its complementary set of
sites, n=12|S|. Write out the two groups of original integration
variables. The entire Gaussian with arbitrary original linear source
row matrix F can be integrated in two ordinary Berezin integrals.
Put A=sCD. Integration over all T variables yields the exact scalar
Pf(A_TT), the quadratic A_SS-A_ST A_TT^{-1} A_TS, the mixed row
F_S-F_T A_TT^{-1} A_TS, and the pair contact
eta^T F_T A_TT^{-1} F_T^T eta/2, with the same original orientation.
The subsequent S integral yields the entire original polynomial.
In particular, no field or source is removed; T is only a group of
variables in an exact iterated integral. No projection of the
physical operator or source hierarchy is performed. The formula follows
by translating the entire T integration variable by
-A_TT^{-1} A_TS lambda_S plus its full source translation.
Positive epsilon ensures the required inverse: for every vector in
the T group its quadratic real part is at least epsilon times its norm
squared. All sign-independent bounds below use absolute values of
the original Pfaffian coefficients.

Since C is onsite, the resulting Dirac quadratic on the S variables
is
\[
 D_{SS}-D_{ST}D_{TT}^{-1}D_{TS}.
\]
For any vector v of S coordinates form the full vector
\[
 f=(v,-D_{TT}^{-1}D_{TS}v),\qquad
 Df=((D_{SS}-D_{ST}D_{TT}^{-1}D_{TS})v,0).
\]
This is a trial vector in (1), not a change to the field integral.
The full inequality (1) therefore proves
\[
 \|(D_{SS}-D_{ST}D_{TT}^{-1}D_{TS})v\|^2
 \le K\,\operatorname{Re}\langle v,
 (D_{SS}-D_{ST}D_{TT}^{-1}D_{TS})v\rangle,
\]
and Cauchy--Schwarz gives
\[
 \|D_{SS}-D_{ST}D_{TT}^{-1}D_{TS}\|\le K.                \tag{2}
\]
The factor of C and the original sign leave this norm unchanged.
The result does not require the unlifted physical inverse at mass zero
or a lower bound on any unlifted eigenvalue.

Write P_D(U;eta) for the original normalized fine source polynomial
at a fixed gauge history, and P_D(U) for its body. Define the *actual
coefficient*, with the original scalar-source factorial convention,
\[
 p_S(U)=[\prod_{y\in S}r_y^6]P_{D+r}(U).                 \tag{3}
\]
Here r is the independent onsite additive scalar source, zero outside
S. Taking all six pair monomials in each site's scalar exponential
saturates all twelve coordinates there with the original charge
orientation; hence (3) equals the oriented normalized Pfaffian factor
from the complete T integration. It is nonnegative. This also follows
by the positive leading coefficient limit of the positive-mass
original polynomial (and continuity at epsilon=0). No additional
normalization involving a selected physical eigenmode is used.

Take any specified 2k source rows I of the full external source
polynomial which are supported on S, with 0<=k<=6|S|; the coefficients
can be arbitrary functions of the entire gauge history. In the
coefficient for precisely those rows, the T mixed rows and their pair
contacts vanish because those particular F_T rows are zero, not
because any other source sectors are erased from the formula above.
The coefficient of the 2k linear forms in the remaining S integral
is the sum over all n-coordinate subsets J of cardinality 2k of
det(F_{I,J}) times the appropriate skew-quadratic cofactor, with its
Berezin sign. Each such cofactor is bounded in absolute value by
K^{6|S|-k}: its square is a determinant of dimension 12|S|-2k and
each singular value is at most K by (2). This is a coefficient
estimate, not an instruction to integrate a restricted field.
It gives the pointwise inequality
\[
 \boxed{\left|[\eta_I]P_D(U;\eta)\right|
 \le p_S(U)K^{6|S|-k}
       \sum_{\substack{J\subset\{1,\ldots,12|S|\}\\ |J|=2k}}
                      |\det F_{I,J}(U)|.}              \tag{4}
\]
The empty determinant at k=0 is one. At the fully saturated degree
(4) is the original exact saturation identity, up to the specified
source determinant and its sign. Odd coefficients of this even
Gaussian vanish. No restriction is put on source coincidence or
topological sector. For a uniform bound on the rows, Cauchy--Binet
and Hadamard give
\[
 \sum_J|\det F_{I,J}|
 \le {12|S|\choose 2k}^{1/2}
                 \prod_{i\in I}\|F_i\|_2 .             \tag{5}
\]
In particular arbitrary gauge-dependent unit coordinate rows have the
sharper price one, not the binomial factor. Physical linear current
rows with bounded gauge-dependent clover factors are covered when
their actual support and row norm are inserted. Finite composite
polynomial insertions are handled by expanding their complete
monomials, with the existing physical coefficients and contacts;
nothing here estimates a diverging physical rescaling.

All coefficients in (4) are finite polynomials in the auxiliary
epsilon, and the right-hand scalar factor (3) is also a polynomial.
Letting epsilon decrease to zero proves (4) on all original gauge
fields, including a singular D or a singular T quadratic. This is
important: the claim does not divide by a zero pointwise vacuum.
It also applies to any nonnegative bounded gauge spectator by
multiplication before integration. The proof of (4) uses no
reflection-positivity assertion for the overlap fermion.

### Wilson: original vacuum, including the signed source numerator

Let Z_m be the actual original fully integrated vacuum. The reviewed
every-degree scalar sandwich of #434 gives at any uniform m>=0,
for every original inverse coupling in that theorem,
\[
 \frac{\int dU\,e^{-\beta E(U)}p_S(U)}{Z_m}
 \le (1+m)^{-6|S|}.
\]
Multiply (4) by the same original gauge weight and integrate:
\[
 \boxed{\frac{\int dU\,e^{-\beta E(U)}
            |[\eta_I]P_D(U;\eta)|}{Z_m}
 \le \frac{(8+m)^{6|S|-k}}{(1+m)^{6|S|}}
                \sup_U\sum_J|\det F_{I,J}(U)|.}        \tag{6}
\]
This is a full gauge-L1 cofactor upper ratio in the original vacuum
units. It needs neither time-local Gram majorization nor a factor
growing with the separation of the marked sites or total volume.
The cost does grow with support cardinality, and is not a bound on
the physical infrared limit of arbitrary extended smeared rows.
The older source-probe theorem may give much sharper bounds for its
own time-local row class; (6) is a different support-local comparison.
Its scope is nonnegative bare mass. The Wilson negative critical
Ward mass, including the actual critical current and wavefunction
normalizations, has not been shown to satisfy (1). The negative
shrinking-tube result in the preceding draft is retained separately.

### Overlap: exact reduction of the massless upper-ratio problem

Use the actual original gauge weight including its complete collar;
the original integrated massless vacuum Z_0 is positive.
By the exact local physical-mass congruence of #434,
\[
 P_{D+r\,1_S}(U)=(1+r)^{6|S|}P_{D_{m_r}}(U),\qquad
 m_r(y)=r/(1+r)\ (y\in S),\quad m_r(y)=0\ (y\notin S).
\]
Here 1_S denotes the scalar function of the lattice site that is one
on S and zero elsewhere; no spinor subspace is selected. Divide
by r^{6|S|} and send r to infinity. The only highest coefficient
is (3). Continuity of the original symmetric mass congruence gives
\[
 p_S(U)=P_{D_{m_\infty}}(U),\qquad
 m_\infty(y)=1\ (y\in S),\quad m_\infty(y)=0\ (y\notin S).
                                                               \tag{7}
\]
Equation (7) reads an original scalar coefficient and does not change
the physical theory or evaluate a singular source change of variables.
It is exactly the fully saturated insertion. All source scaling and
pair contacts of the original doubled-field representation remain
those in the reviewed local spurion identity.

Consequently, with the original gauge weight denoted w(U),
\[
 \boxed{\frac{\int dU\,w(U)|[\eta_I]P_D(U;\eta)|}{Z_0}
 \le \sup_U\sum_J|\det F_{I,J}(U)|
       \frac{Z_{m_\infty}}{Z_0}.}                       \tag{8}
\]
The same positive ratio also bounds the original massless vacuum
coefficient. Conversely, the fully saturated coordinate insertion
on S is itself an original physical gluino coefficient and has
absolute gauge integral exactly Z_{m_\infty}. Therefore a uniform
bound on this one positive saturation ratio is necessary and
sufficient for the gauge-L1 hierarchy of all bounded linear rows
supported on S, at fixed support size and row budgets.
The comparison is valid on every original gauge subset as well,
without a modulus-Pfaffian replacement. No volume price is
introduced by the transfer. The positive ratio itself is not
bounded by the lower monotonicity of #434. Its original coupling
derivative is the difference of the two actual energy expectations;
a same-law upper estimate on the coupled trajectory remains
necessary. This is a reduction to the saturation supplier, not a
closure of C14 or C18.

## 2. A localized second-lift defect on the entire overlap collar

Use the original H_0, D, W, Q_1, Q_2, f, r, q and A=419904 of
the [reviewed second lift](second_inherited_lift.md), Sections 2--3.
At m=0 keep the full physical collar, not only the small intrinsic
stationary domain. The first-lift all-collar theorem [O-gap] gives
the complete H_0^*H_0 and H_0H_0^* gaps at least 1/2 and upper bounds
49, and ||(D+Q_1^*Q_1)^{-1}||<=156. The original hard factor-three
gauge products and fine thermal seam are unchanged.

First derive a form estimate for W with an actual spatially
localized error. Define a_mu=1-T_mu. In the exact expansion (8) of
the second-lift note, write each w_mu w_nu as
\[
 \tfrac14 a_\mu^\dagger a_\nu^\dagger a_\nu a_\mu
 +\tfrac14 a_\mu^\dagger[a_\mu,a_\nu^\dagger a_\nu].
\]
For both H_0^*H_0 and H_0H_0^*, the resulting form is
\[
 H_0^*H_0=1+P+E_+,\qquad H_0H_0^*=1+P+E_-,
 \quad P=\tfrac12\sum_{\mu<\nu}
           (a_\nu a_\mu)^\dagger(a_\nu a_\mu)\ge0.       \tag{9}
\]
The two E terms differ by the sign of the mixed [w,s] term.
They are Hermitian and finite-range; each of their row sums
of absolute site-block norms is controlled locally by plaquette
commutators. Let delta_x be the maximum original adjoint plaquette
chord among plaquettes with a vertex within fine graph distance
12 of x, retaining all seam signs. In the row anchored at x all
plaquettes needed by the following finite words are in that set.
Each a_mu or its adjoint has absolute row sum at most 2.
Each commutator of two distinct-direction shifts or adjoints
has one unitary displacement with matrix norm at most delta_x
on this neighborhood, by the actual plaquette word identity.
The commutator of two a's has the same bound. Thus each term
a_mu^*[a_mu,a_nu^*a_nu]/4 costs at most
(2/4)(2 delta_x+2 delta_x)=2 delta_x; its adjoint is the reversed
finite word with the same local bound. The six unordered pairs
give 24 delta_x. The six [s,s] terms and twelve [w,s] terms
each cost at most delta_x by the four-term expansion with
coefficients 1/4. The longest such word has at most four shifts;
the distance 12 also includes all reversed paths and the
vertices of their elementary plaquettes. Thus
\[
 e_\pm(x):=\sum_y\|(E_\pm)_{xy}\|\le42\,\delta_x.          \tag{10}
\]
Hermiticity and 2ab<=a^2+b^2 imply for every full field h
\[
 \langle h,E_\pm h\rangle\ge
                 -\sum_x e_\pm(x)\|h_x\|^2 .
\]
In particular if B is either H_0^*H_0 or H_0H_0^* and e is the
corresponding scalar diagonal multiplication, B+e>=1.
This is an inequality on the whole space, not a restriction to
the small-field complement.

For completeness the square-root estimate must not use an
invalid local operator-Lipschitz inequality. For t>=0 set
R_t=(B+t)^{-1}. The full positive resolvent identity gives
\[
 0\le R_t-(B+e+t)^{-1}\le R_t e R_t .
\]
Indeed write the difference as
R_t^{1/2}[1-(1+R_t^{1/2}eR_t^{1/2})^{-1}]R_t^{1/2};
the middle positive function is bounded above by its argument.
The positive square-root integral and B+e>=1 imply
\[
 \langle h,(1-\sqrt B)h\rangle
 \le\frac1\pi\int_0^\infty
               t^{1/2}\sum_x e(x)\|(R_t h)_x\|^2\,dt.   \tag{11}
\]
All operators are finite full matrices; the convergent integral
is of the full resolvent difference.

Since B has range two and spectrum in [1/2,49], its Neumann
series with scale 49+t gives
\[
 \|(R_t)_{xy}\|\le
 (1/2+t)^{-1} b(x,y),\quad
 b(x,y)=(97/98)^{\lceil d(x,y)/2\rceil}.
\]
The row and column sums of b are at most
\[
 L=15000\cdot98^5.
\]
Indeed the number of sites with ceil(d/2)=j is at most (4j+1)^4,
which is at most 625(j+1)^4, and
(j+1)^4<=24 binom(j+4,4); summing the geometric generating
function gives the stated constant. The torus identifications
cannot increase these counts. Weighted Cauchy--Schwarz therefore
bounds the integrand in (11) by
\[
 \frac{L}{(1/2+t)^2}
       \sum_y\|h_y\|^2\sum_x e(x)b(x,y).
\]
Since (1/pi) times the integral of t^{1/2}/(1/2+t)^2 is
1/sqrt(2)<=1, equation (11) gives a scalar onsite error bound.
Use this for both square roots in the exact polar identity (9)
of the donor gap argument:
\[
 W=2D|H_0|D^\dagger+
                    1-\tfrac12(|H_0|+|H_0^\dagger|).
\]
Normality and the half-overlap circle give
\[
 \boxed{\langle h,Wh\rangle
 \le14\,\operatorname{Re}\langle h,Dh\rangle
       +\sum_y h_{\rm def}(y)\|h_y\|^2,\qquad
 h_{\rm def}(y)=\tfrac L2\sum_x(e_+(x)+e_-(x))b(x,y).}    \tag{12}
\]
The scalar function h_def is nonnegative. Its actual dependence
on the original rough plaquettes is localized by the displayed
kernel, rather than an additive error uniform across the whole
volume.

### Transport to the actual inherited second quadratic

Let T_1=sqrt(3)(D+Q_1^*Q_1)^{-1}Q_1^*. This is the full
first Gaussian mean; f=T_1 v. The reviewed first-lift locality
supplier [O-locality] and finite first average give finite
uniform row and column sums R_1,C_1 of the site-block norms
of T_1 (use different fine and coarse site indices as appropriate).
They hold on the entire original collar; no small intrinsic
coarse domain is needed for this step. The letter C_1 in this
paragraph denotes the column bound only, not the charge form.
These constants may be chosen at least one. Weighted
Cauchy--Schwarz proves
\[
 \sum_y h_{\rm def}(y)\|f_y\|^2\le\sum_X d_X(U)\|v_X\|^2,
 \quad d_X(U)=R_1\sum_y h_{\rm def}(y)\|(T_1)_{yX}\|.    \tag{13}
\]
Recall the full-space cell inequality
||f||^2<=||Q_2Q_1 f||^2+A<f,Wf>, and the exact second energy
identity
\[
 {\cal E}=\operatorname{Re}\langle v,
 (D'+Q_2^*Q_2)v\rangle
 =\operatorname{Re}\langle f,Df\rangle+\|r\|^2+\|q\|^2 .
\]
Here D'=3(1-Q_1(D+Q_1^*Q_1)^{-1}Q_1^*) and q=Q_2v,
r=Q_1f-sqrt(3)v, precisely as in the reviewed note.
Combining the cell inequality with (12)--(13) gives
\[
 \|v\|^2\le2\|r\|^2+4\|q\|^2+
       \tfrac{28A}3\operatorname{Re}\langle f,Df\rangle
       +\tfrac{2A}3\sum_Xd_X\|v_X\|^2.
\]
Every term of the energy is nonnegative. Since 28A/3>=4,
\[
 {\cal E}\ge\alpha\|v\|^2-\tfrac1{14}\sum_X d_X(U)\|v_X\|^2,
 \qquad \alpha=3/(28A).                                 \tag{14}
\]

One can charge only genuinely rough fine neighborhoods rather
than every small background. Set
\[
 \theta=\min(1,1/(56 A R_1 C_1 L^2)).
\]
Let b_x^{\rm rough} be the scalar number zero or one according
as delta_x<=theta or delta_x>theta. Since delta_x<=2,
(10) gives e_++e_-<=84 theta+168 b_x^{rough}.
Insert this bound in (12)--(14). The constant part of d_X/14
is at most 3 R_1 C_1 L^2 theta<=alpha/2. The rest is charged
to the original fine rough sites:
\[
 \sigma_X^{\rm hist}(U)=6R_1 L\sum_{y,x}
                   b_x^{\rm rough} b(x,y)\|(T_1)_{yX}\|.
                                                               \tag{15}
\]
Thus at every original collar history,
\[
 \operatorname{Re}(D'+Q_2^*Q_2)+
              \operatorname{diag}(\sigma^{\rm hist})\ge
                    \frac3{56A}\,1 .                   \tag{16}
\]
The notation diag denotes actual scalar onsite mass multiplication
on the full space. It is gauge-covariant since all the constituent
site-block norms and plaquette chords are invariant under the
appropriate left and right unitary site rotations. It has a
uniform supremum and a summed local invoice:
\[
 0\le\sigma_X^{\rm hist}\le6R_1 C_1 L^2,\qquad
 \sum_X\sigma_X^{\rm hist}\le
              6R_1^2 L^2\sum_x b_x^{\rm rough}.          \tag{17}
\]
In particular (15) vanishes if the original history has no rough
plaquette neighborhood. Each rough site is witnessed by an
original plaquette of adjoint chord greater than theta within
distance 12. If the fine fundamental Wilson energy is S_B of
the inherited classical proof, that plaquette contributes more
than theta^2/2 by the adjoint/fundamental chord inequality.
Counting at most 4(25)^4 possible marked sites per witnessing
plaquette gives the pointwise bound
\[
 \sum_x b_x^{\rm rough}\le 8(25)^4 S_B/\theta^2 .         \tag{18}
\]
Indeed a plaquette has four vertices and a distance-12 ball has
at most 25^4 sites. This is only an absolute energy invoice;
it is not a normalized probability estimate for the compact
complement relative to the actual stationary reference.

At fixed intermediate gauge argument B of positive first lifted
scalar, let mu_B be the actual first conditional probability,
including every original gauge/collar factor and oriented first
lifted Pfaffian. In the hard-product map Q_2 is fixed throughout
that integration, and the actual inherited quadratic D_1(B)
is precisely the average of D'(U), by the reviewed second-lift
proof. Average (16) and set
sigma_X(B)=int sigma_X^{hist}(U) dmu_B(U). Then
\[
 \boxed{\operatorname{Re}
   [D_1(B)+Q_2(B)^*Q_2(B)+\operatorname{diag}(\sigma(B))]
                  \ge\frac3{56A}\,1.}                  \tag{19}
\]
This holds on **every** B of positive first scalar, at physical
overlap mass zero. Its inverse norm is at most 7838208.
The uniform spatial locality of D_1 (averaged pointwise first
Schur entries) and the uniform diagonal bound (17) also give
exponential spatial entry decay of this stabilized inverse by
the full weighted resolvent argument of the reviewed second
lift. This does not assert real derivatives or genuine finite
dependency of the conditional sigma(B). The rough indicator
in (15) is merely measurable.

## 3. Wilson method exchange: mismatch invoice for the averaged kernel

The original hard Wilson result already has a full gap on its
specified negative mass interval; it does not require any invoice.
For the separately normalized auxiliary averaged gauge kernel
[W-average], the coarse B need not equal the original ordered
fine products B_h(U). Use both actual coisometries Q_2(B) and
Q_2(B_h(U)); the latter only as a comparison in the original
cell inequality. Put DeltaQ=Q_2(B_h(U))-Q_2(B).
No substitution is made in the actual averaged kernel or its
Majorana mean. Then
\[
 Q_2(B_h)Q_1 f
 = Q_2(B_h)r+\sqrt3\,q+\sqrt3\,\Delta Q\,v ,
\]
so
\[
 \|f\|^2\le 2\|r\|^2+12\|q\|^2+
                    12\|\Delta Q\,v\|^2+A\langle f,Wf\rangle .
\]
The exact second-lift energy identity remains valid for any
coarse B, now with Re D_W=m+W. On the unchanged mass interval
m>=-1/(2A), write w=<f,Wf> and d=||DeltaQ v||^2. Directly,
\[
 \begin{aligned}
 {\cal E}&\ge\tfrac12(w+\|r\|^2+\|q\|^2)-6d/A,\\
 \|v\|^2&\le2\|r\|^2+8\|q\|^2+8d+\tfrac{2A}3w
 \le\tfrac{2A}3(w+\|r\|^2+\|q\|^2)+8d,\\
 {\cal E}&\ge\tfrac3{4A}\|v\|^2-12d/A . 
 \end{aligned}                                          \tag{20}
\]
No small gauge mismatch is assumed here. The two means have
the same disjoint width-three cells and the same normalization
1/9. In each such cell, write their full ordered adjoint
transports to its root as P_{YX}^{h}, P_{YX}^{B}.
Cauchy--Schwarz on the 81 terms proves
\[
 \|\Delta Q v\|^2\le
 \sum_X \|P_{YX}^{h}-P_{YX}^{B}\|^2\|v_X\|^2,
\]
where Y is the unique cell root for X. Both transports transform
by the same endpoint rotations under the root gauge symmetry
of the averaged kernel. Average (20) under its actual positive
first scalar conditional law (including the normalized compact
gauge kernel) and define the scalar invoice
\[
 \tau_X(B)=\frac{12}{A}
       \int \|P_{YX}^{h}-P_{YX}^{B}\|^2\,d\mu_B .
\]
Consequently
\[
 \boxed{\operatorname{Re}
   [D_1(B)+Q_2(B)^*Q_2(B)+\operatorname{diag}(\tau(B))]
                      \ge \frac3{4A}\,1,\quad
        0\le\tau_X\le48/A .}                            \tag{21}
\]
The Wilson and overlap conditional laws are not identified.
The Wilson invoice can be nonzero even for flat histories,
as demonstrated by the reviewed counterexample in #434.
A normalized conditional mismatch bound is therefore still
required to remove or pay this correction. For the physical
hard map the mismatch is identically zero.

## 4. Exact compensation, including the entire next interaction

Write the full actual second integrand at a fixed B as in
Section 5 of the reviewed second lift, with its complete
inherited scalar, quadratic L_2, mixed M_1, contact H_1,
and exact remaining I. Denote the appropriate scalar
multiplication of (19) or (21) by sigma. The only change in
the auxiliary Gaussian calculation is the exact identity
\[
 \frac{s}{2}\chi^T C_1 L_2\chi+I
 =\frac{s}{2}\chi^T C_1 (L_2+\sigma)\chi+
                (I-\tfrac{s}{2}\chi^T C_1\sigma\chi).
                                                               \tag{22}
\]
Here C_1 is again the original first retained charge form.
Both sides have exactly the original inherited quadratic;
the counterterm is not dropped, nor is its smallness assumed.
Perform the complete Gaussian integration with the invertible
L_2+sigma and apply the exact translation and mixed/contact
identity (14) of the reviewed note with that inverse.
The normalized Gaussian factor is multiplied by the exact
translated integral of exp(I-s chi^T C_1 sigma chi/2),
so every generated term and every original source block
remains. This works algebraically even if L_2 is singular.
The accretive orientation fixes the positive stabilized
Pfaffian (the original first scalar is also positive).
The original signed physical vacuum is not equated to that
stabilized conditional scalar.

Equations (15)--(19) supply a compact-domain auxiliary gap
with a localized rough-plaquette invoice, rather than a
global imposed small-field domain. Equations (20)--(21)
repair the precise hard/averaged mismatch of #434 at the
same algebraic level. A complete next compact estimate must
pay (22) in the **actual** connected functional norm, including
the full conditional joint law of the rough neighborhoods or
mismatch, its derivative/dependency cost, and the comparison
with the original normalization. The pointwise Wilson energy
invoice (18) does not prove that suppression relative to the
constrained stationary minimum. The small-intrinsic interaction
estimate in the earlier draft cannot simply be applied when
sigma is large. None of (19)--(22) asserts such a theorem.

## Verification, source pins and acceptance

The adjacent exact integer checker
check_local_saturation_and_defect.js was executed in the
JavaScript runtime before publication: 54,284 assertions passed.
It tests all even coordinate source subsets on each individual
12-coordinate site of eight complete 24-coordinate fixtures
(including four singular-vacuum fixtures), 600 sampled subsets
on their union per fixture, exact finite-difference full local
saturation and arbitrary four-row bordered Pfaffians, the
noncommuting positive resolvent difference inequality, and
the Wilson mismatch energy algebra. The rationally scaled
charge-compatible fixtures test the disk inequality by its
absolute row/column contraction bound. They are not simulations
of original gauge fields. The localized plaquette-word and
summed-resolvent proof in (9)--(19) is analytic and needs a
distinct scope review, not a claim inferred from those fixtures.
Run: node n1/research/joint65_20261211/check_local_saturation_and_defect.js.
Checker commit 1136f18d7de842a59699d76906f263b35cc9e8c2.
Full physical Haar integrals, full repository checkout checks,
and a distinct analytic review were not performed in this run.

All reviewed imports are on main e0db2ff6877dbcad0645d7fe72ad54e410580f7c:
- joint65_20261211/wilson/local_scalar_lower_comparison.md, (2),(3),(9).
- joint65_20261211/overlap/local_scalar_monotonicity.md, (5),(10)--(13).
- joint65_20261211/second_inherited_lift.md, (3)--(14), especially the
  actual conditional average and compact mismatch counterexample.
- joint65_20261211/wilson/inputs/03_averaged_compact_block.md, (1)--(5).
- overlap_adjoint_20261205/donor334-first-lift-review.md [O-gap];
  overlap_adjoint_20261205/first_lift_local_action.md [O-locality].
- overlap_adjoint_20261205/local_mass_spurion_full_sources.md.
- joint65_20261211/overlap/inherited_classical_reference.md, (6)--(8).

The canonical ledger source c94685fdb1c1a903d68e0e84207d3f901c680401
and latest main were read; C14 requires actual physical-resolution
source integrability, C15 requires small-field and complement in
the same regulator plus every next input hypothesis, and C18 requires
the original normalized ratios without a volume loss. C16--C17 retain
their actual trajectory and induction obligations. Neither the
localized saturation reduction nor the auxiliary stabilized gap
alone completes any of those clauses. Earlier draft connected
and finite-dependency candidates still await distinct review.
No duplicated component credit, grading change, or new score is
requested. Scores remain exactly 1502/25 and 287/5.
