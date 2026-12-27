# One exchange-symmetric stress prescription on the retained polynomial hierarchy

Adjoint overlap, [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), E15.2 and E16.2. Shaoyang Guo (guoshaoyang-pku) with GPT-6.3 Astra. The proof uses the selected physical input at 0d9f05203b3f9541830535dd9acb488aef6368af. The [source manifest](Sources.tsv) also matches the integration tree fd51be19139e4eccc88401304d7f292a406dc87c. All claims below are implications of the specified inputs.

## 1. Claim and dependencies

Fix the selected interacting massless adjoint Majorana overlap state, periodic SU(2) links, all four spin axes antiperiodic, trivial center background, the original saturated coefficients and common vacuum denominator. Keep all upstream hypotheses, including the selected coupling, common schedule, cutoff limit at fixed period followed by the selected period limit, and the $e=0$ assumptions wherever used. Work entirely **after** those limits. Neither a subsequence nor a new measure will be chosen below.

Take the centered filtered representatives $U$ of Orders §2, including labels with profile derivatives. The identity is treated separately. Use the ten symmetric representatives **in this same $U$** of the centered stress class, as in [Transport §1](../overlap_joint_stress_transport_dec27.md), lines 43–55. Normalize by Symmetric (1). Write a compactly supported source as $J=(h,j)$, where $h$ couples to $\Theta$ by full matrix contraction on symmetric tensors and $j$ runs over a filtered invariant complement. A source has only finitely many labels at a time. The following assertion is coefficientwise in arbitrary finite lists, with no assertion of a radius of convergence.

**Theorem 1.** There is one graded symmetric, translation invariant local change of the completed products on $U$, identity on singletons, with inverse of the same filtered type. For every permitted exterior $W$ let $F_W(J)$ be its moment series in these products, with $W$ kept fixed. The exterior may also be evaluated in the new products by first expanding that exterior in the original ones, as in §7. Then
$$
                         X_v F_W(J)=0.                              \tag{1}
$$
Here $X_v$ is the **prescribed**, generally nonlinear transformation in §2. It is the same for every number and placement of stress insertions. All displayed active positions and the compact vector test $v$ must have positive separation from the local supports and observation reads of $W$ as in Contacts §1, including the original read margins. Coincidences within the active polynomial list are unrestricted. Internal local coincidences in $W$ are allowed. The identity is one of tested distributions, including joint tests. No rotation of a measured exterior is required. This includes the empty exterior. For the precise measured exterior see [Equations Lemma 2(b)](../overlap_schedule_field_equations_dec26.md) and [Reflection §5](../overlap_schedule_reflection_dec26.md).

Here the auxiliary part of $W$ consists of the centered observations at finitely many fixed levels with bounded jointly Borel coefficients of Equations Lemma 2(b). All original read margins are imposed. Any reexpansion of $W$ acts on its polynomial slots only. An extension to a more general measured word under Equations (15b) would require the corresponding transfer separately.

The changes from the original $T$ on a nonempty block $B$ use at most
$$
        \Delta_{\rm out}+\text{total test derivative order}
               \le b(B):=4+\sum_{i\in B}(\Delta_i-4),                \tag{2}
$$
with a number of top zero allowed. Derivatives already inside a chosen label are counted in its top. On the right of (2) a bounded top for each individual input suffices. A block output can have larger top than any one input. The construction is compatible under increasing these bounds. It preserves charge, reflected reversal, fermion parity, rigid spin covariance in polynomial pairings and strict-margin reflection positivity where available. The changes **after** passing to the covariant presentation need only act on blocks with at least one stress. One can also start with any additional equivariant change on matter-only blocks as specified in §3.

**Purpose.** Symmetric §4, lines 245–261, gives the precise distinction between a symmetric tensor at one distinguished divergence and a common change of product. Subtracting the displayed one-leg solution in every slot would require an integrability argument. We give such an argument for (1), with the tensor-density and spin terms of §2 included. The raw products keep their old numerical values under inverse translation of the prescription. We do not assert that their higher contact coefficients vanish in the old coordinates. Nor do we require new products involving a derivative *label* to equal derivatives of the new products with the lower label substituted. Profile derivatives in the input $T$ always act before restrictions. This distinction is essential in a quotient with equations of motion.

All subsequent arguments use the following analytic premises. The manifest gives each filename relative to the parent directory, followed by the Git blob and SHA-256 of its bytes.

* Contacts, [full_action_contacts_dec26](../overlap_full_action_contacts_dec26.md) §1 (1)–(2) and §2, gives the one-null identity, arbitrary remaining polynomial list and separated exteriors, with the stated normal order bound and detection by separated polynomial probes.
* Orders, [full_action_orders_dec26](../overlap_full_action_orders_dec26.md) §§1–3 (3)–(4), gives the centered nested splitting, normal derivative convention, and reduction from original labels. The full list of original labels can still be evaluated by first applying this reduction, then the inverse change on representatives.
* Angular and Covariance, [full_action_angular_dec26](../overlap_full_action_angular_dec26.md) §1 and [full_action_covariance_dec26](../overlap_full_action_covariance_dec26.md) (1), §§2–4, give the filtered spin action, the covariant presentation $T^\circ=T\widehat Z$, and the rigid shell action. Symmetric, [joint_stress_symmetric_dec27](../overlap_joint_stress_symmetric_dec27.md) (1)–(2), gives both the translation and the spin terms also in the presence of the specified exterior. In particular the centered divergence of the symmetric stress is a separated null of top at most five, by the empty-list identity and the derivative convention.
* Inverse, [dimension_four_inverse_dec27](../overlap_dimension_four_inverse_dec27.md) §1, lines 65–135, gives independence of the stress classes modulo the six bilinears and their 24 independent gradients and identifies the old and common coordinates. See also [conserved_currents_dec26](../overlap_conserved_currents_dec26.md), proof of Corollary 2. This independence uses the interacting theory.

For the divergence in the original $T$, test the empty active spectator list against mutually separated polynomial probes. The change to $T^\circ$ is the identity on the singleton, so the summed profile derivative is a centered separated null. It has top at most five by [Contacts §1](../overlap_full_action_contacts_dec26.md), lines 57–75, and [Symmetry §1](../overlap_schedule_symmetry_dec26.md), lines 58–73. For the gradient independence used in §6.2 see [Conserved currents](../overlap_conserved_currents_dec26.md), lines 186–191 and 631–639, transferred by [Older fields](../overlap_schedule_older_fields_dec26.md), lines 346–361 and 468–476. For the stress trace in the separate choice of stress summand use [Ward numbers](../overlap_ward_numbers_dec26.md), lines 743–754, as in Inverse §1. These uses concern centered singleton classes.

Use the quotient spin action on the chosen lifts. Choose successive invariant complements of the filtered pieces in the quotient for $j$, keeping the stress summand at top four. It is disjoint from the lower filtration. Average a positive Hermitian form over the compact linear symmetries. For a normalizing antilinear reflection $\theta$ replace that form by
$$
 \tfrac12\big(\langle x,y\rangle+\overline{\langle\theta x,\theta y\rangle}\big).
$$
Equivalently average real forms over the group with scalar phases adjoined, as in Inverse. The stress class intertwines the tensor reflection by [Freedom](../overlap_joint_stress_freedom_dec27.md), lines 69–83, since reflection of the separated translation law has the same normalized flux. Lift by the nested finite-symmetry sections of Orders, including charge and reflected conjugations. The continuous spin action on $U$ is transported from the quotient. This does not require the raw coefficients to intertwine continuous spin.

For a coordinate reflection $R$ with antilinear label action $\theta$, put $S_{ab}=R_{a\mu}R_{b\nu}\theta\Theta_{\mu\nu}$ in the quotient. Conjugate [Symmetry (2)](../overlap_schedule_symmetry_dec26.md) on reflected separated probes. The derivative of the reflected plateau contracts one $R$ and the derivative on the translated label contracts the other. The stress is even and moving the reversed exterior back gives the same sign on both sides. Thus $S$ has the original translation flux on the full separated family. It is symmetric and conserved, and $R$ normalizes the proper signed group. Freedom then gives $S=\Theta$.

**Why specify the lift?** Inverse lines 126–129 allows prescribed vectors equivariant only modulo nulls. Such vectors need not lie in *any* invariant complement. For example the lift $(1,1)$ modulo the second axis and its reflection $(1,-1)$ already span the plane. When starting from another lift use Orders (4) and Inverse §2 to transport it first, keeping all incident contacts of the null difference. There is no substitution of separated equalities inside a coincident product.

## 2. Fixed source law

For $A^a{}_b=\partial_b v^a$, put $K(v)=(A+A^t)/2$, $g=1-2h$ and let $e=g^{1/2}$ be the formal symmetric square root at $1$. Let $\rho$ act on the coefficient basis that inserts the corresponding fields. A rotation taking axis $a$ toward $b$ acts by $\Sigma_{ab}$ of Symmetric. Set
$$
\begin{split}
 eS_v+S_ve&=Ae-eA^t,\\
 X_v h&=K(v)+v\cdot\partial h-Ah-hA^t,\\
 X_v j&=v\cdot\partial j+(\operatorname{div} v)j-\rho(S_v)j .
\end{split}                                                         \tag{3}
$$
The first equation determines a skew matrix recursively since at degree zero the map on the unknown is twice the identity. For a rigid vector field $A^t=-A$ it gives $S_v=A$ exactly, and at $h=0$ it gives $(A-A^t)/2$. Hence on a rigid plateau the spin contribution in $X_v j$ cancels precisely the positive spin term of Symmetric (1). The transformation of $h$ on such a plateau also has the inverse action on its two tensor indices. The divergence of a rigid field vanishes. For general $v$ the linear $h$ term is fixed by the contravariant inverse metric law, with **no** density term on $h$.

On functions of sources one has
$$
             [X_v,X_w]=-X_{[v,w]},\qquad
             [v,w]=v\cdot\partial w-w\cdot\partial v .               \tag{4}
$$
Indeed pull back the contravariant columns of $e$ and then restore the symmetric frame by a right orthogonal transformation. The variation of the restored frame is $v\cdot\partial e-Ae+eS_v$, symmetric precisely by (3). Its square varies by the contravariant Lie derivative. A density in the restored frame gets the Jacobian and the inverse restoring transformation, giving the last line of (3). Under successive pullbacks uniqueness of the restored frame gives multiplication of the right transformations with the intervening argument pullback. Lift them near the identity for half-integer spin. This proves the composition law formally. The sign in (4) follows also by differentiating $X_w h$ along $X_v$, which yields $\mathcal L_w(K(v)+\mathcal L_v h)$. Parameters are fixed when differentiating. All transformations in (3) are even.

## 3. A calculus of local changes with an exterior held fixed

Work with product tests first. Put an independent parameter on the left of each polarized input, square-zero commuting for an even slot and exterior for an odd one. Odd parameters anticommute with odd fields. An ordered monomial with $m$ odd slots acquires $(-1)^{m(m-1)/2}$ in pulling the parameters to the left, and the same factor converts back. The combined insertions are even. Scalar changes have even total Grassmann parity, also when $W$ is odd. This convention implements the graded shuffles of Orders. Equivalently all displayed series use symmetric polarization with $1/n!$ before extracting the multilinear coefficient.

Write
$$
 M_W(J)=\omega(T(\exp J) W),\qquad
 F_W(J)=\exp(s(J))\,M_W(B(J)),\qquad
 B(J)=J+O(J^2),\quad s(J)=O(J^2).                                    \tag{5}
$$
$B$ uses field outputs, $s$ integrated numbers. Both use local differential polynomials with constant coefficient arrays and (2). In particular all differentiated test inputs to a block occur at its common point. A normal derivative of a joint test becomes a linear combination of derivatives of the individual profiles there. Conversely one recovers the joint-test operation by the chain rule.

Start with $T^\circ$ on lists with initial multiplicity one, using $Z$ of Covariance. On such lists its partition expansion provides a pair $(B,s)$ as in (5), by taking the individual field and number blocks. This uses only that the underlying $T$ does not depend on the resulting multiplicities. It does **not** assume that a $Z$ block on integer multiplicities is independent of them. Subsequent changes below are compositions of ordinary source series (5), with the complete test derivatives on the substituted profiles. Whenever a new argument of $T^\circ$ occurs in (5) by composition it is an ordinary fresh source. One does not rerun the old weighted reduction with inherited colors on such an argument. No uniqueness of the presentation (5) is claimed. Total profile derivatives can be incorporated into derivative labels, and integrated total derivatives vanish. Composition need not preserve a purely normal form, which is why §4 reduces the marked output again.

More generally one may first substitute an equivariant, filtration-preserving local change on the matter sources (with an optional stress output) and an integrated invariant scalar, identity to first order. Preserve all discrete symmetries including reflected reversal. Composition with $(B,s)$ by a change $(C,t)$ gives $(B\circ C,t+s\circ C)$. The inequality (2) is preserved by
$$
 4+\sum_{D\in\pi}(b(D)-4)=b(\textstyle\bigcup_{D\in\pi}D)
$$
and Leibniz's rule. Ordinary recursive inversion by arity therefore works in the identical class. The inverses here are inverses of **changes on representatives**, not inverses of the separated-null projection. Numerical blocks are never extra field arguments.

We record two properties preserved by every such equivariant substitution, also those with stress inputs used later.

1. Simultaneous rigid rotations of all polynomial arguments leave the vacuum moments invariant. For general $W$, $X_v F_W$ vanishes when $v$ is a single rigid motion near all active source supports and has allowed compact support away from $W$. Indeed the constant source variation $\Theta(K(v))$ is supported in the transition region. It cannot enter a nonsingleton block with any source on the plateau. The remaining source variations there are the rigid action, which differentiates the substitution equivariantly, including the derivatives of all profiles. The integrated scalar has zero rigid variation. Apply Symmetric (1) on the ordinary $T^\circ$ lists with the transition insertion. All its symmetric-contact terms vanish, and its first two terms cancel the variations (3). At degree zero use the vanishing divergence with empty list. This argument needs no identity for the motion of $W$.
2. On words separated across a reflection plane each block belongs wholly to one side. On the reflected side a local map $C$ is conjugated as
$$
 (\Theta C)(O_1,\ldots,O_k)=
    \Theta\big(C(\Theta O_k,\ldots,\Theta O_1)\big)
$$
with the corresponding reflected profiles and tensor indices. Here the physical reflection is involutive on the indicated labels, with its parity factors included. See [Plane](../overlap_gram_plane_dec25.md), lines 76–90, and [Reflection](../overlap_schedule_reflection_dec26.md), lines 762–801. In input order the reversal of $m$ odd slots contributes $(-1)^{m(m-1)/2}$. Equivalently use an antilinear anti-automorphism on the Grassmann parameters. Equivariant changes, including the scalar factors, thus give a congruence of the old reflection Gram forms. Locality of the inverse yields equality of their ranges on finite words. This statement only applies where the initial forms and margins exist.

For the whole ordered list use [Reflection (14)](../overlap_schedule_reflection_dec26.md), lines 851–882, in addition to the within-label conversion (13). In the time frame the antilinearity in [Plane §2](../overlap_gram_plane_dec25.md), lines 67–94, gives $\Theta_p^2 a^\dagger(v)=\mathrm i^2 a^\dagger(R^2v)=a^\dagger(v)$, and likewise on $a(v)$. The extra phase $\mathrm i^{k\bmod 2}$ in (3) cancels against its conjugate on a second reflection. Reversal across two groups of $m,n$ odd inputs costs $(-1)^{mn}$, also the sign of reversing their collapsed outputs. A numerical output is even. Thus for the induced change $L$ on finite words the new form on $v,w$ is the old form on $Lv,Lw$, with the same strict margins. See [Covariance §4](../overlap_full_action_covariance_dec26.md), lines 316–340.

## 4. Reduction to one output without an extra collision estimate

**Lemma 2.** Suppose a presentation (5) has been chosen. For every coefficient of $e^{-s}X_v F_W$ there is an expansion as a sum over a nonempty subset $A$ of the input positions joined to $v$. The joined block has **one** centered output in $U$ or one integrated number. The other positions have exactly the ordinary moment expansion for $M_W(B)$ on their own list. The joined coefficients are universal in $W$, can be written on normal derivatives, and have
$$
          \Delta_{\rm out}+k\le b(A)+1,                              \tag{6}
$$
where $k$ counts all normal derivatives on the $v,A$ list. At source degree zero the result vanishes. If all Ward identities below degree $n$ hold, the degree-$n$ residual for $X_v F_W$ consists solely of the full joined block, including its numerical part.

*Proof.* Differentiate (5) before taking any diagonal restrictions. Denote the vector in (3) by $X_vJ$ and let $H_v=(K(v),0)$. The expansion to use is
$$
 D M_W(B)[H_v]+D M_W(B)[D B(J)[X_vJ]-H_v]+
                     (D s(J)[X_vJ])M_W(B).                          \tag{7}
$$
In the first term the stress contraction is the **summed** centered divergence on $v$, with the test-integration sign. Apply Contacts (1) to that null of top five in the original $T$, with the actual remaining $B$ outputs. It gives a nonempty set of incident blocks and (6) by composition. No divergence of one unsummed component was assumed null. The other two terms have one distinguished block by construction. Inserting $H_v$ costs one derivative and replaces a weight-four argument. Every other term of (3) uses one derivative and any additional powers of $h$ have zero excess weight. Thus (6) holds in all terms. There is no term linear in the change $s$ at the empty list.

For a final or intermediate marked set $A$ adjoin position $0$ of the parameter. Before any reduction fix the following rule on **every** such set. In the original test coordinates use
$$
  D_{0,A}=\sum_{i\in\{0\}\cup A}\partial_i,\qquad
  d_i^{0,A}=\partial_i-\frac{D_{0,A}}{1+|A|}.
$$
The sum of the $d_i^{0,A}$ vanishes. Use their polynomial algebra modulo that one vector relation, or drop $d_0^{0,A}$ for coordinates. These are symmetric unit-multiplicity normal directions. At each call to Contacts (1) use its own marked-point anchor before expressing the resulting differential operator back in the displayed convention. Derivatives introduced by the chain rule touch only incident labels and their tests.

On restriction to the diagonal, $D_{0,A}$ differentiates the whole marked profile. On an integrated number it gives zero. In the original $T$, for any remaining slots, the true profile label obeys
$$
 \overline O(u;\partial^\gamma g)=\overline O(u e_\gamma;g),
 \qquad [u e_\gamma]=(-1)^{|\gamma|}P^\gamma[u].
$$
The first equality uses the positive profile convention. The sign in the second is integration by parts for the derivative of a field class $[u]$. For $|\gamma|>0$ the one-point mean is zero. When $u e_\gamma=\tilde u+n$ in the chosen section and null complement, the two subtracted means therefore sum to zero even when they are not separately zero. The same splitting of centered insertions at order zero uses linearity of centering.

Use Contacts again on the centered null part with the unused $B$ blocks. It vanishes or joins at least one more block. Convert to the indicated normal directions at each new set, including the tangential derivatives resulting from previous mergers. At most the original number of slots can be consumed. Moving a derivative to the label costs at most its former order, and each union uses the identical excess-weight sum above. This proves (6). A change of normal convention on a proper subset followed only by projection to $U$ could discard a further null contact with an unused block. We never perform such a projection.

For the factorization in the lemma, fix the final marked set $A$. A history consists of its initial marked block or the initial divergence, the feeding $B$ blocks, successive incident subsets, and the choices in the derivative and null splits. These choices are independent of the partition of the unconsumed complement. Conversely any history on $A$ gives a term for every partition on the complement, by choosing exactly the indicated incident subsets in (1) of Contacts. No unmarked output merges except through its explicit $B$ block. A history ending in a number integrates the common coordinate, with no further use of this number as a field. This proves the asserted ordinary complement factor, with the polarization shuffles of §3. The shuffle sign factors because the parity of each collapsed field equals the sum of incident parities. An integrated number has even total parity.

On a compact subset of the allowed test region one covers by product boxes obeying the exterior separation and read margins, then uses a partition of unity and compact tensor approximation on slightly larger admissible boxes. The fixed finite derivative orders and distributional continuity give the joint version. This also permits nonconvex supports with holes containing exterior positions. At no point is a full contact theorem for *new* products assumed. In detail the polarized variation is a finite sum of terms. For each nonempty group of profiles used in a nonconstant component of (3), apply the displayed derivatives, contract the label indices, identify their positions with that of the parameter, and pair the resulting test with the corresponding coefficient of (5). For the constant component just insert the differentiated parameter as a fresh slot. Each step is a continuous test map on its compact product box. Thus this procedure defines the left side of (7) on joint tests and proves the same identities by density before we use detection.

Lastly, at degree one and then successively at each lower degree, vanishing of the Ward distribution implies vanishing of the corresponding whole marked coefficient after smaller coefficients vanish. For this implication use a common-coordinate test $g(y)$ times a polynomial in dual normal coordinates $u$ with a smooth compact cutoff equal to one near $u=0$ and supported within the separation margins, and use the empty exterior for numbers and separated local probes for centered coefficients. Contacts §2 and the chosen complement give literal zero. This reasoning uses arbitrary genuinely separated probes and never divides by $\omega(W)$ or assumes vacuum uniqueness. Multiplication back by $e^s$ does not affect the first nonzero coefficient. This proves Lemma 2.

## 5. The compatibility equations

Assume that all lower source degrees in (1) are solved. Set $\ell=n+1\ge2$. Fix an ordered list of $\ell$ labels including $r\ge1$ stress slots. For each such slot $i$ let $A_i$ be the degree-$n$ residual with that slot the vector parameter instead of a stress. It has a free vector index at $i$, symmetric pairs at other stress slots, the given remaining labels, and coefficients in centered separated classes or numbers. Use ordinary derivative symbols $p_i$ (no Fourier factors of $\mathrm i$). For an output class let $P$ be its distributional spacetime derivative, acting as zero on numerical outputs. The classes form a filtered vector space with commuting operators $P_a$ of filtration shift at most one. Differentiation preserves separated zeros because one may differentiate the profiles inside the original separation margins. On the last remaining joined block use
$$
                   p_1+\cdots+p_\ell=-P.                            \tag{8}
$$
This is an equality of actions on the coefficient, from integration by parts. More precisely, the resulting module is the polynomial space in any $\ell-1$ momenta with coefficients in the separated quotient and the constants. To eliminate a chosen momentum substitute minus the sum of the others and $P$. The inverse on normal jets follows by prescribing jets at the common point with that slot as anchor. Equivalently use the invertible shear from other profiles' derivatives to differences and total translation, then the detection in Lemma 2. No independence of powers of $P$ on the field space is needed. When a coefficient lift is put back in a product, any derivative discrepancy due to a separated null will be handled by §4 at the next orders.

Write $d_i$ for contraction of a symmetric pair with $p_i$ on either index. For $\ell$ fixed, let $b=b(\{1,\ldots,\ell\})$, using a stress top four also at $i$. The residuals obey
$$
 \begin{array}{ll}
   \Delta_{\rm out}+\deg A_i\le b+1,\\
   d_j A_i=d_i A_j & (i\ne j\text{ stress legs}),\\
   A_i|_{p_i=0}=0,\qquad
   \partial_{p_i^a}(A_i)_b|_{p_i=0}=
                 \partial_{p_i^b}(A_i)_a|_{p_i=0}.                  \tag{9}
 \end{array}
$$
In the last line eliminate a different momentum before differentiating. The label $b$ on a component is an index. The first line is termwise in the filtration. For the second, extract degree $\ell-2$ in (4) applied to $F_W$. All terms vanish by induction except the two constant variations inserting $K(v)$ and $K(w)$ into the first unsolved degree. Polarizing with disjoint *indices* allows overlapping supports and gives exactly the two contractions, with no extra two since the tensor pairs are symmetric. In particular this works at $\ell=2$. In the last line use translations and then rotations on a rigid plateau as in §3. For a translation only the constant jet survives. It is zero by detection. For a rotation the factor linear in the common position multiplying that constant is therefore zero as well. The remaining antisymmetric first jet vanishes. The support of the compact transition can always be put away from any fixed separated detector. These moment conditions survive subtraction of every $d_i U$ with $U$ symmetric at that leg. Changing the eliminated slot shears the other momenta. The extra term in the first derivative in that change is a derivative in spectator momenta of the constant restriction, already zero. This explains why the constant condition precedes the skew test.

Use a spectator as anchor and prescribe its common-coordinate profile and the other spectator jets first. On a plateau $v(y)=t+Ay$ the parameter contributes only $t+Ay$ times the constant restriction and $A$ times the first derivative in its momentum. Detection for translations first makes the constant restriction zero in that anchor, so it also vanishes on multiplication of the test by $Ay$. Testing all skew $A$ gives the second moment condition. In the bracket argument the two parameter slots are distinguished by polarization, with no support separation between them.

The coefficient equations are equivariant for rigid spin rotations. Indeed rotate all tests and the detecting **polynomial** exterior together, using the separated single slots of the latter. The source law is natural under rigid rotations and the covariant prescription is equivariant. Detect the resulting equality including the numerical terms with $W=1$. The same argument applies to the other symmetries of §3. No use of a continuous rotation of a measurement graph is made here.

## 6. A simultaneous right inverse

We prove that (9) suffices for a common coefficient $U$ with
$$
                   d_iU=A_i\quad(1\le i\le r),
                   \qquad \Delta_{\rm out}+\deg U\le b.              \tag{10}
$$
Temporarily permute the stress positions to the front, using the graded permutation of §3.

### 6.1 Independent momenta

For one independent $p$, the degree-one part of $A$ has a symmetric coefficient by (9). Use it as the constant solution. For the homogeneous part of degree $k\ge2$ take
$$
 (R A)_{ab}=\frac{\partial_a A_b+\partial_b A_a}{k-1}
           -\frac{\partial_a\partial_b(p\cdot A)}{k(k-1)},
          \qquad\partial_a=\partial/\partial p^a.                    \tag{11}
$$
Euler's formula gives $p^a(R A)_{ab}=A_b$. This lowers degree by one and commutes with contractions in the other independent variables. If there is a matter slot, eliminate its momentum in (8). Solve the legs in order. At each step subtract *all* divergences of the new solution from the current residuals. By (9) the next residual is transverse to every solved leg. Thus (11) or its degree-one version preserves all solved equations. The remaining moment conditions still hold. This proves (10) for every mixed list without a dimension cutoff, even with arbitrarily many distinct high labels.

For pure stresses use the last momentum as dependent and solve the first $r-1$. A symmetric tensor transverse at an independent leg has degree at least two there. Indeed its constant coefficient is zero and its linear coefficient would be symmetric in the pair and antisymmetric on exchanging the contracted index with the momentum index, forcing zero by cycling. Thus the last residual has degree at least $2(r-1)$ in the independent variables, while $b+1=5$. It vanishes for $r\ge4$. Every centered output has top at least three, so its part vanishes already for $r\ge3$. We treat the pair field part and the numerical pair and triple separately. The scalar and centered parts are stable under (8), since the derivative of a centered field is centered. At each subtraction the first $r-1$ divergences increase the total degree by one. The last is the sum of such terms and a $P$ action, which instead raises the output filtration by at most one. Thus all residuals stay in the stated budget. In particular a field part needs $2(r-1)+3\le5$. Cutting by output top is valid after passage to the independent momenta, since contraction on an independent leg operates only on the tensor and polynomial variables.

### 6.2 Two stresses, field part

Put $p=p_1,\ q=-p-P$. The residual is necessarily
$$
         (A'_2)_{ab|c}(p)=\sum_\alpha Q^\alpha_{ab|c}(p) O_\alpha,
                \qquad p_a Q^\alpha_{ab|c}=0,                      \tag{12}
$$
with $Q^\alpha$ homogeneous quadratic and $O_\alpha$ in the six independent top-three bilinears. All lower degrees were killed by transversality. Reexpress (12) using $q$ as independent, so $p=-q-P$. The rotation condition in (9) gives
$$
       \sum_\alpha(\partial_iQ^\alpha_{ab|c}-
                     \partial_c Q^\alpha_{ab|i})(P)O_\alpha=0 .
$$

The remaining homogeneous quadratic satisfies $Q(-q-P)=Q(P)+q_i(\partial_i Q)(P)+Q(q)$ with $P$ acting on its centered coefficients. Hence only first derivatives of the six bilinears enter the skew test. No use of the constant term $Q(P)$ or of second-gradient independence is required.
The 24 independent gradients in §1 imply that the linear polynomial in parentheses vanishes for each $\alpha$. Fix $\alpha$ and put $B_{ab}=p_cQ_{ab|c}/3$. Euler and this zero curl give $\partial_c B_{ab}=Q_{ab|c}$. Transversality gives $p_aB_{ab}=0$. Differentiate in $p_c$ and use transversality again to obtain $B_{cb}=0$. Thus (12) vanishes. No assumed independence of *second* derivatives is involved.

### 6.3 Two and three stresses, numerical part

Here $P=0$. Inversion on four-space is a proper rotation, so a one-divergence residual has odd ordinary degree $k=1,3,5$. Use the **original** permuted residuals of (9), before sequential subtraction. For $r=2$, [Rigidity §2](Rigidity.md) gives a common exchange-symmetric primitive by the stabilizer of one momentum. The dimensions of its kernel at orders $0,2,4$ are $0,1,2$. For $r=3$, [Triple](Triple.md) applies to exactly the last two lines of (9), including the two rigid moments. Its four connecting maps carry no sign on exchanging two completed pairs of maps. The numerical obstruction vanishes under proper signed axes. A direct construction is given in [TripleConstruction §4](TripleConstruction.md). For uniqueness at this arity use [Rigidity §1](Rigidity.md) with $d=4,r=3$. These proofs give (10) and the needed kernels without a rank assumption.

### 6.4 Simultaneous equivariance and filtration

For the mixed case one can make (11) independent of arbitrary order by averaging over the choices of matter anchor and orders of the stress slots. For pure pairs in the field part average over the first slot. For the finite numerical systems choose an invariant complement of the kernel. Equivalently average a linear right inverse over the compact group and the finite symmetries, using conjugation of **both** input and output under antilinear maps. Each equation is linear on a fixed residual and invariant under these actions. Include the graded permutation and reflected reversal of §3. This yields a single multilinear solution on each list. Conversion between anchor choices using (8) costs no more than the power replaced. All formulas on field coefficients are linear, with the same operations on the filtration inclusions, and numerical pure-stress equations have fixed tops.

For **each** possible eliminated position $k$ express the common solution in the other momenta, then lift the coefficients using the nested sections. Denote the resulting differential-polynomial lift by $\widehat U^{[k]}$. Use the actual average
$$
                     \widehat U=\ell^{-1}\sum_{k=1}^\ell\widehat U^{[k]} .
$$
Permutations and reflected reversals move the anchor. The family of lifts intertwines these transformations with their corresponding permutations of $k$, so its average is equivariant on actual profiles. Equivalently average the lifted map as well over the finite symmetries. Each lift represents the same (10) with a singleton output in the separated quotient. Equality there says nothing about changing lifts in higher coincident products. The reduction in §4 is repeated on the updated prescription, so any additional incident terms enter at their correct arities.

## 7. Induction and freedom

At arity $\ell$ split a lifted solution of (10) into its field and integrated number parts $U^{\rm f},U^{\rm s}$. On all lists impose the homogeneous source substitution
$$
        C(J)=J-U^{\rm f}(J^\ell)/\ell!,\qquad
        t(J)=-U^{\rm s}(J^\ell)/\ell!,\qquad
        F_W^{\rm new}=e^{t} F_W(C).                                  \tag{13}
$$
Take zero on lists without a stress. A derivative of the degree-$\ell$ correction can first affect degree $\ell-1$, through $K(v)$ alone. Its contribution there is exactly $-d_i U$ paired as one singleton, including the negative scalar contribution multiplied by $\omega(W)$. In polarization the $\ell$ choices of the constant variation cancel the factorial ratio. Equation (10) cancels the entire residual. Lower identities hold for all the same $W$ since $W$ was fixed throughout. If $W$ itself is reexpressed by the new prescription, first expand the exterior at its fixed finite degree. A local merger cannot cross the gap. Each resulting exterior, including the empty exterior from numerical blocks, is already covered by the lower identities. This explains why changing all stress blocks at a given arity does not spoil any lower identity even beside internally coincident exterior insertions.

For $\ell=2$ the base is the empty-list divergence. Properties 1–2 in §3 and the local class (5) are preserved under (13). Lemma 2 thus applies again to the **updated** product. The recursion stabilizes at each fixed degree, uses finite sums there and solves (1). This proves Theorem 1.

**Corollary 3 (freedom at the first differing arity).** Compare two choices with identical previous coefficients and the same matter-only prescription. On a mixed list with $r$ stress slots their first difference, after conversion to the detected single output, is transverse in each of the $r$ momenta. With one matter momentum eliminated it therefore has degree at least $2r$ and every coefficient belongs to $\mathcal Q_{\le b-2r}$, where $\mathcal Q$ is the separated filtered space with numbers included. Thus the projection to $\mathcal Q/\mathcal Q_{<d}$ is zero if $2r>b-d$. Conversely a symmetric invariant transverse change in that budget is allowed at this step and extends to later arities by the same recursion. Invariance here includes antilinear reflected reversal. The same assertion applies to the pure numerical pair directions below. This assertion is modulo lifts invisible at this arity.

For clarity the mixed kernel can be parametrized by a curvature in each stress leg. For a symmetric transverse $V_{ab}$ of homogeneous degree $m\ge2$ in one independent momentum put
$$
 H_{a i b j}=
 \frac{\partial_i\partial_j V_{ab}-\partial_a\partial_j V_{ib}
       -\partial_i\partial_b V_{aj}+\partial_a\partial_b V_{ij}}
      {m(m+1)}.                                                       \tag{14}
$$
It has the algebraic curvature symmetries by commuting derivatives. Twice using $p_a V_{ab}=0$ and Euler gives $p_i p_j H_{a i b j}=V_{ab}$, with numerator contributions $m(m-1),m-1,m-1,2$. The operations commute for different independent momenta, proving the asserted parametrization by repeated double contractions. There is no assertion of uniqueness of the potentials.

For pure stresses there is no detected field freedom, since a transverse pair needs degree two but the field budget in (2) is at most one. There are three complex numerical directions at a pair before real conditions, one at order two and two at order four. For triples the five-column shear argument gives zero kernel up to degree four. The three pair directions can be chosen with real coefficients in the metric tensor basis. For reflected real products the freedom there is $\mathbb R^3$. For $r\ge4$ the independent-leg bound $2(r-1)>4$ suffices. This conclusion concerns first differences at **fixed full lower products**, including mixed ones. Pure-sector higher contacts may depend on lower choices.

## 8. Scope

Equation (1) is a statement on the given selected state for the retained polynomial representatives, with full local collisions and the specified separated exteriors. It includes symmetrized multiple stress insertions, the nonlinear spin terms at every finite degree, and an inverse prescription via (5) and Orders. It does not identify a new bare lattice stress, vary a measurement graph, give a cutoff-uniform change, fix a regulator-independent scalar, supply a convergent gravitational functional, or give the supersymmetry Ward identity without its own consistency analysis. In particular no statement about a separate dressed breaking term follows from a combined divergence. The one-stress comparison modulo $h^2$ in [dimension_four_stress_dec27](../overlap_dimension_four_stress_dec27.md) is not by itself a higher-order comparison. The present theorem does not impose equality to a preassigned one-stress scheme at *nonrigid* test profiles. No ledger or grade transition is inferred.

## 9. Checks

From this directory run

    python3 -I -B -W error check_sources.py --history
    python3 -I -B -W error check_frame.py
    python3 -I -B -W error check_triple.py
    python3 -I -B -W error check_rigidity.py

Omit the history option in a source archive. The source check passed on both stated revisions. On Python 3.10.12 with SymPy 1.14.0 the frame check passed, with six sign or term mutations rejected. It tests the formal frame through degree four, the bracket through degree three, and the exact profile derivative discrepancy. The [triple construction](TripleConstruction.md) and [kernel calculation](Rigidity.md) give their own controls. These finite checks do not establish the analytic hypotheses.
