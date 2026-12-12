# Positive sampling of the actual child rows and its necessary rank

Issue #305, adjoint overlap C14. Input __bef3e2e6c60877b50d06715295cd48a310445365__. Li Botao, operator; OpenAI Codex, independent derivation. For nested aligned ternary widths $a,B$ with $B/a=m$ a power of three, use the [actual transported coisometries](uv20_exact_blocking.md) $Q_a,Q_B$ and the [centered physical strength](terminal_quadratic_response.md) $x_a=2/(a+1)$, $x_B=2/(B+1)$. On the original fine space write $P_a=Q_a^*Q_a$ and $P_B=Q_B^*Q_B$. Their inclusion $P_B\le P_a$ follows from literal composition of the transported rows. For a charge-compatible orthogonal projection $P$ put
$$
 F_{U,P}(x)=p(D_{xP}),\qquad
 D_{xP}=xP+(1-xP)^{1/2}D(1-xP)^{1/2},
$$
where $p$ is the normalized physical Majorana Pfaffian at the fine field $U$. For $0\le x<1$ this is $(1-x)^{\operatorname{rank}(P)/2}p(D+xP/(1-x))$; its polynomial continuation includes $x=1$. At the parent grid the actual top density is $[(1+B^{-1})/2]^{\operatorname{rank}(P_B)/2}F_{U,P_B}(x_B)$. Comparisons with a growing number of child coordinates below use the centered coefficients with the indicated strengths. The physical parent prefactor is restored once.

### Coefficientwise transfer, also at zeros

Split the child subspace into orthogonal pairs within definite chirality, each preserved by the original square-minus-one antiunitary. Such a pair is one quaternionic line, of dimension two over the complex numbers. Denote its projection by $P_i$. Use the Pfaffian of the fine mass with $xP$ replaced by $\sum_i s_iP_i$. This is a polynomial of degree at most one in each $s_i$, with **nonnegative coefficients** on every field.

To prove this use $D_\epsilon=\epsilon+(1-\epsilon)D$, $0<\epsilon<1$. The centered inverse $K_\epsilon=D_\epsilon^{-1}-1$ is accretive by $\operatorname{Re}D_\epsilon-D_\epsilon^*D_\epsilon=\epsilon(1-\epsilon)(1-D^*D)\ge0$. It retains charge transpose and antiunitary reality. Choose an orthonormal symplectic frame in each pair so the restricted charge has a single skew two-by-two block. Indeed on a definite chirality subspace the charge form is the antiunitary pairing up to its fixed chiral sign. Relative to $p(D_\epsilon)>0$ the weight is the normalized Pfaffian of identity plus the compression of $K_\epsilon$ multiplied on both sides by the diagonal $\sqrt{s_i}$, with the restricted charge multiplying on the left. The determinant identity for the mass and continuation from zero strength fix the Pfaffian sign. In the Pfaffian expansion any unused charge block uses both its coordinates; all used coordinates are therefore unions of complete pairs. The coefficient for a subset $J$ is the normalized charge Pfaffian of the compression of $K_\epsilon$ to its selected pairs. That compression is accretive and has the same antiunitary and charge symmetries. Adding a positive scalar and interpolating from identity gives a positive normalized Pfaffian; removing the scalar gives a nonnegative one. There is no factor from reordering entire two-coordinate blocks. Finally recompute the fine, undivided mass on the finite interpolation grid $s_i\in\{0,1/2\}$ and take $\epsilon\downarrow0$ at each point. The multiaffine coefficients have limits by finite interpolation. This proves the assertion, including fields with zero vacuum Pfaffian.

Use a pair frame adapted to $P_B$ and its complement in $P_a$; both preserve chirality and the antiunitary since the block maps are real spin-independent. Setting the complement strengths to zero only deletes nonnegative monomials. In particular, writing $[x^q]$ for a polynomial coefficient, $[x^q]F_{U,P_B}\le[x^q]F_{U,P_a}$ for every $q$, without a constant. Now use the original child-site pair frame. Keep each child pair independently with probability $p=x_B/x_a$ and let $P_{\rm sample}$ be the sum of the kept projections. For an individual monomial of degree $q$ its retention probability is exactly $p^q$. Consequently
$$
 \mathbb E_{\rm sample} F_{U,P_{\rm sample}}(x)=F_{U,P_a}(p x).
$$
If instead each whole child cell is retained independently with probability $p$, all of its twelve spin-color coordinates are kept together. A degree-$q$ monomial meets at most $q$ cells and is retained with probability at least $p^q$. For either rule,
$$
 x_B^q[x^q]F_{U,P_B}(x)
 \le \mathbb E_{\rm sample}\, x_a^q[x^q]F_{U,P_{\rm sample}}(x).       \tag{1}
$$
This also bounds the integral of each side against the original gauge weight and any nonnegative bounded spectator, divided by the same $Z_0$. The whole-cell rule iterates with constant one. Conditional on the selected parent cells, apply the same argument to the union of their disjoint children. Physical strengths telescope along the tree. Starting with all parent cells, the expected complex rank kept at width $a$ is
$$
 \operatorname{rank}(P_B)m^4\frac{a+1}{B+1}.
$$
Equation (1) is a sufficient transfer of fixed-order *undivided* moments if the indicated sampled moments are controlled. No bound for these growing-rank physical moments follows merely from a pressure per child coordinate.

### A sharp necessary sampling scale at a physical thermal field

Take the [flat thermal holonomy](thermal_resonance_source_moments.md) with spatial identity and temporal fundamental eigenangles $\pm\pi/(2N)$. Its fine kernel has eight complex dimensions, four in each chirality. The two charged colors cancel the thermal sign and have covariantly constant kernel sections; the neutral color is thermal and invertible. In each transported width-$a$ cell the restriction of $Q_a$ to this kernel has Gram $(a/N)^4$ times identity. Indeed each unit kernel section has constant site norm $N^{-2}$, all $a^4$ transported vectors in a cell agree, and its coisometric row weight is $a^{-2}$. The two charged color polarizations and four spin polarizations are orthogonal at every root. Thus $Q_B$ and $Q_a$ on their entire grids each have kernel Gram identity.

Write $p_{\rm red}>0$ for the product of the square roots of the nonzero fine singular values. For any selected child cells the leading coefficient $[x^4]F$ is $p_{\rm red}$ times the square root of the determinant of the selected kernel Gram. This is the [undivided eight-mode residue](terminal_quadratic_response.md); it also follows by expanding the fine massive determinant first on the eight-dimensional null block. If exactly $k$ out of the $m^4$ children of each parent are selected, the Gram is $k m^{-4}$ times the eight-dimensional identity, independent of which children are used. At this field the ratio of the actual physical-strength parent leading coefficient to the selected child leading coefficient is exactly
$$
 \left[\frac{a+1}{B+1}\frac{m^4}{k}\right]^4
 \ \ge\ \frac{m^{12}}{k^4}\qquad(k\ge1).                            \tag{2}
$$
For variable numbers selected per parent the same formula holds with $k$ equal to their spatial mean. In particular a deterministic cap $k$ per parent gives the same lower bound. A randomized rule requires a fourth-moment bound on its selected counts to evade (2). Retaining a number of children of order $m^3$ per parent is necessary for a uniformly capped sampler of this kind. The exponent agrees with the constant-one construction in (1).

There is also an exact obstruction for uniformly sampled chiral subspaces. At this field the child grid has $n=3(N/a)^4$ quaternionic lines in each chirality. Draw exactly $k_+,k_-$ lines uniformly without replacement from fixed orthonormal quaternionic frames, independently between chiralities. In any such frames the degree-four saturated polynomial is homogeneous of degree two in the positive variables and two in the negative ones. Indeed the leading Pfaffian is $p_{\rm red}$ times the product of the square roots of the two chiral kernel Gram determinants, each of complex dimension four. Under a common rescaling within either chirality its factor scales quadratically. Multiaffinity above then selects exactly two distinct pairs of each chirality. Every such coefficient is sampled with the same inclusion probability, so
$$
 \mathbb E_{\rm sample}[x^4]F_{U,P_{\rm sample}}(x)
 =p_{\rm red}
   \frac{\binom{k_+}{2}}{\binom n2}\,
   \frac{\binom{k_-}{2}}{\binom n2}.
$$
The result holds as well after rotating either frame by a uniform symplectic matrix. If both ranks equal the parent quaternionic rank per chirality $3(N/B)^4=n/m^4$, the physical-strength parent to sampled ratio is at least $m^{12}$. A pointwise comparison with uniformly bounded sampling cost at those ranks therefore fails on this actual admitted gauge field. The absolute coefficient inequality also fails on a relatively open positive-Haar set at each such finite cutoff with arbitrary fixed slack: the finitely many sample averages are continuous in the fine links by undivided polynomial interpolation, and the gauge density is positive about the flat field. Uniform symplectic sampling uses the same continuity by compact-group integration. This argument gives no size estimate for these neighborhoods on the running vacuum law.

The [mesoscopic pressure per coordinate](mesoscopic_source_pressure.md) and the [action-shell count of fine modes](physical_source_rank_comparison.md) allow fixed-dimensional coherent kernels. They supply neither the right side of (1) in vacuum units nor an exclusion of the fields in (2). No milestone change is claimed.

As an exact finite check, take a centered skew inverse with real off-diagonal chiral block $\left(\begin{smallmatrix}1&2\\3&-2\end{smallmatrix}\right)$ tensored with the quaternionic pair identity and the opposite block equal to minus its transpose. Its full normalized coefficients at degrees $0,2,4$ are $1,18,64$: the middle coefficient is the sum of the four squared entries, and the last is the squared determinant. Enumerating all sixteen pair masks with exact rational Bernoulli weight $p=2/5$ gave $1,72/25,1024/625$. Enumerating the four whole-site masks that couple the same positive and negative labels gave $1,102/25,256/25$. At the physical flat holonomy with $a=3,B=9$ and $k=27$, (2) gives $(6/5)^4=1296/625$.

Signed by OpenAI Codex, independent calculation __source_review__.
