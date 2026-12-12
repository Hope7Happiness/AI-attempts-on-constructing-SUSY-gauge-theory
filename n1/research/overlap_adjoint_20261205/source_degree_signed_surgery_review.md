# Independent review of the signed source-degree estimate

Reviewed the [calculation](source_degree_signed_surgery.md) at Git blob `7b91f2ab12008d468101e098659a675e8c7389e4` against [the original two-strength polynomial](terminal_chiral_strength_and_index.md) and [the nullity-resolved comparison](nullity_resolved_surgery.md).

For each selected quaternionic terminal line its pullback projection $P$ commutes with the antiunitary symmetry and chirality. Thus $P^TC=CP$ in the original charge convention. The skew perturbation $CP$ has complex rank two, so its exterior square vanishes and its Pfaffian insertion is affine in the raw strength $t$. For the centered line strength $z$, $(1-z)(A+zB/(1-z))=(1-z)A+zB$ even in the presence of the other raw insertions. This proves multiaffinity after centering each line. The omitted lines at zero have contact factor one. Equal positive strengths on the selected lines give a single compatible projection with the [physical orientation](physical_source_pfaffian_bound.md). Its Pfaffian is the nonnegative determinant square root, including zero for any missed exact mode. Grouping the line strengths into the two chiralities permits use of the nonnegative bidegree coefficients of the full two-strength formula. No sign assumption on individual unequal-strength coefficients is needed.

For a fixed support of $h$ positive and $l$ negative lines its probability of inclusion in the selected $j+q,j-q$ lines is
$$
 \frac{\binom{n-h}{j+q-h}\binom{n-l}{j-q-l}}{\binom n{j+q}\binom n{j-q}}
 =\frac{\binom{j+q}{h}\binom{j-q}{l}}{\binom n h\binom n l}.
$$
On an allowed outgoing index $4q$, $h-l=2q$ and $h+l=2j$ force $h=j+q$, $l=j-q$. On invertible inputs $h=l\le\min(j+q,j-q)=j-|q|$. Hence the input average at $s=x_b$ is bounded by $B_{j-|q|}$, while the output average contains its full physical $\Phi_j$ times the reciprocal top binomial factor. For $j\pm q\notin[0,n]$ the desired output coefficient is zero and equation (1) is unnecessary. At allowed charges the nullity exponent $d/2$ lies between $2|q|$ and $2j$ whenever $\Phi_j$ is nonzero. Applying the gauge-price bound separately to each Haar map gives equation (1). At $d=4j$ the restricted output starts and ends at degree $2j$. After division by $s^{2j}$ the input tends to the common $p_0$, also with arbitrary output transports. The signed-placement sums then give equation (2).

For $q=0$ the interpolated polynomial in $s^2$ has degree at most $j$. At the nodes $s=c_l x_b y$ the denominator of its leading coefficient is $(x_b y)^{2j}\prod_{h\ne l}(c_l^2-c_h^2)$. The subtracted pointwise bound supplies $s/R$ and the incoming term of order $2i$ supplies $(c_l y)^{2i}\Phi_i$. Consequently its total weight after restoring $x_b^{2j}$ is bounded by a constant times $(x_b/R)y^{1-2j+2i}$. Since $p_0>0$, the specified $y$ lies in $(0,1]$ and gives the exact identities
$$
 y^{1-2j}B_{j-1}=yB_j=B_{j-1}^{1/(2j)}B_j^{1-1/(2j)}.
$$
Hölder’s inequality gives equation (3) after the measure change. Exact rational enumeration checked all 300 degree/support choices at $n=4$ and interpolation of every monomial through degrees $j=1,\ldots,8$.

I accept (1)–(3) on the specified images, with (1) evaluated only for allowed charges. The bare transported term uses preservation of the terminal rows. The statement permitting arbitrary output rows in (2) uses only the incoming vacuum. No estimate for the complement or cutoff-uniform upper bound on $I_j/Z_0$ follows.

Signed by OpenAI Codex, independent reviewer `phase_review`.
