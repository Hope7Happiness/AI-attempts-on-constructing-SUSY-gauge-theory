# Analytic review of the finite hard-derivative test

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14, C15 and C18. Human operator Li Botao. Proof and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(3) and the exact zero-set assertion on $U$.** At fixed cutoff the derivative list and comparison constants can be chosen before prescribing any terminal products $W$.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| Input main | `160addf3f62372f35f9bef81ad3b6382faa6ed7f` | `dc9f590a7f56b5503282f32181d443908ed39dab` |
| Direct parent | `f5edfaefd6f279bb32204bfdae9c3d325815d580` | `6d3be4ee6caa7b14d478593e226f891f255fd991` |
| [Reviewed child](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/51554d4525fe24f434837b03d27c79c575288de7) | `51554d4525fe24f434837b03d27c79c575288de7` | `c8361dc9ae1955e981c5aba53ddae2711035c797` |

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_hard_jets_dec13.md` | `b7e0a41127edc8aa2d41653fb5dc53826eb0e506` |
| `check_overlap_hard_jets_dec13.py` | `9f5010fb450106d9971bf95fc0a2eaab66af71cb` |
| `overlap_fractional_fibers_dec13.md` | `bd683fe679ea957933f596c60816f7427e81fba2` |
| `overlap_coarse_index_dec13.md` | `5403640295debda217cb7ebfa168356eec46a8d5` |
| `overlap_fourth_response_dec13.md` | `4f7fa838ded65a7e19e92a4ebf1567b3e84b1313` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` |
| `../joint65_20261211/whole_coarse_haar_covariance_20261212.md` | `811434d856895a272c14a55992e59a220797a380` |

## The hard coordinates and the domain of the graph

Keep $N=32b$, $b=3^i\ge3$, $V=N^4$, finite $\beta$, the full thermal half overlap, original positive exponent, gauge collar and scalar spin seam. Each cell has 324 fine links, four solved links and 80 tree variables. The remaining $240V/81$ independent hard links give $d=3\cdot240V/81$ real coordinates. First products and original tree frames form $y$. A prescribed terminal word uses a disjoint list of $b/3$ first links, so solving one per word uses only $y$. This leaves the entire hard Haar space unchanged.

For $\rho(y)=\max_h\omega(y,h)$ the maximum exists and is continuous by compactness. The domain $U=\{\rho>0\}$ is semialgebraic for a separate reason. For any face $U_f$, the Wilson exponential is positive. The convolution is positive exactly when some unit quaternion $V'$ satisfies

$$
 240^2(2-\operatorname{Tr}V')<1,\qquad
 240^2(2-\operatorname{Tr}(U_f^{-1}V'))<1 .
$$

A strict witness gives an open set of positive Haar measure. The conditions are polynomial in real quaternion entries. Projecting out the hard links and one witness per face gives $U$ by real quantifier elimination. Its closure is semialgebraic as well. The same argument works imposing the terminal equalities first. This step requires no semialgebraicity of the weight itself.

## Polynomial differentiation and closure

In the unit quaternion coordinates conjugation is polynomial and equals inversion. Hence the reconstructed links, adjoint hops, Wilson kernel $H$ and their invariant hard derivatives are polynomial. On the gap set let $S$ be the positive square root of $H^2$, $T=S^{-1}$ and $B$ the inverse of $A\mapsto SA+AS$. In an eigenbasis of $S$ the latter map multiplies each entry by $s_i+s_j>0$. Differentiating the three equations in the direction of any hard generator $X$ gives

$$
 \begin{aligned}
 S(XS)+(XS)S&=(XH)H+H(XH),\\
 XT&=-T(XS)T,\\
 XB&=-B\big(A\mapsto(XS)A+A(XS)\big)B .
 \end{aligned}
$$

Thus $XS$ is obtained by applying $B$ to the first right hand side. No commuting assumption enters. These formulas define derivations in a finite free real polynomial ring after splitting complex entries. The graph constraints are respected by restriction. The sign matrix $HT$, the half overlap and the physical coefficients $p_{2k}$ are polynomial there.

The union of the increasing derivative ideals is an ideal. Its minimal leading monomials under divisibility form a finite set, since an infinite exponent sequence admits a coordinatewise nondecreasing subsequence in finitely many variables. Choosing one polynomial per minimal monomial suffices. Reduction strictly decreases the leading monomial and stays in the union, so a nonzero remainder is impossible. All chosen generators occur at one finite stage. At equality of two consecutive ideals the product rule makes the earlier ideal invariant under **each** $X$. This covers all ordered words despite noncommutation.

For the finite derivative column $Q$ through order $L$ this gives $XQ=A_XQ$ with polynomial matrices. One can search over length and multiplier degree by enumerating all pairs of bounds. The proof supplies no practical upper bound on $L$. The restored comparison uses quaternion words. The positive-root condition, the inverse identities and the nonnegative Euclidean norm define a unique graph over $\overline U$. Its continuity follows from the gap below, and real projection gives the asserted semialgebraicity of $J_k$.

## Uniform path control at fixed first data

On the closed support, the fundamental face bound $1/120$ gives $H^2\ge1/2$. The centered rotations fix all roots. Every straight triple becomes exactly $1,C(X,\mu),1$, so moving the other links to the centered comparison along short arcs preserves all first products. The ordered word estimates, adjoint factor two and complementary spin projections give

$$
 \|H-H(\widetilde U)\|\le 2(3+5+7+9)/120=2/5,\qquad
 \sigma_{\min}(H)\ge1/\sqrt2-2/5>3/10 .
$$

For the path's current original tree transporter $T(x)$ and target $T_*(x)$, the root-fixed site correction $T_*(x)^{-1}T(x)$ restores the target since the transporter changes by right multiplication by the inverse correction. This leaves the gap and thermal seam unchanged. The initial centered rotation cancels under restoration. Each path in hard coordinates has bounded length at fixed cutoff because each coordinate is a word of bounded length in arcs of length at most $\pi$ and constant frame factors. For $y\in\overline U$, compactness supplies a limiting closed-support completion, so the same gap holds at the comparison there.

On this uniformly gapped compact region the extended entries and all $A_X$ are bounded. In the invariant frame the path derivative of $Q$ has norm at most $C$ times hard speed times $\|Q\|$. Grönwall in both directions proves (2), including propagation of an exact zero. The same equations bound the next ordered derivatives by $C J_k$. Since $|p_{2k}|$ is bounded by the column norm and the hard Haar volume is one, $z_k\le C\rho J_k$.

## Collar and lower bound

For the bump $f=e^{-1/t}$ in its positive region, $t^{-2}e^{-\eta/t}\le2/\eta^2$ for $0<\eta<1$. The derivatives vanish at the boundary. Hölder applied inside the defining integral therefore gives

$$
 |\nabla w(U_f)|\le
 C_\eta\,w(U_f)^{1-\eta}
 \left(\int f(V')\,dV'\right)^\eta .
$$

The Wilson factor and all face weights are bounded at fixed cutoff. In each term of the product rule the undifferentiated factors supply their powers $1-\eta$ with bounded powers $\eta$ left over. This proves $|\nabla_h\omega|\le C_\eta\omega^{1-\eta}$. Regularizing by $\omega+s$ gives a uniform Lipschitz bound on its power $\eta$, hence on $\omega^\eta$. At a maximizer take $r=c_\eta\rho^\eta$ with $c_\eta$ small enough that the change is at most $(1-2^{-\eta})\rho^\eta$. Then $\omega\ge\rho/2$ on the entire ball, and one may further reduce the constant for a uniform chart radius.

For $J_k>0$, (2) gives bounded ordinary derivatives of $p_{2k}/J_k$ through $L+1$ in this translated chart. Invertible changes between the invariant and coordinate frames, including the lower-order terms in their products, bound some Taylor coefficient through $L$ away from zero. After rescaling, the coefficient norm is at least $cr^L$ for $r\le1$. The absolute integral on the unit ball is a norm on this finite polynomial space. The Taylor remainder costs at most $Cr^{L+1}$ there. The coefficient law gives $p_{2k}\ge0$ on the ball, so no cancellation is lost on returning to the physical integral. With the uniform lower Haar density,

$$
 z_k\ge c\rho J_k r^{d+L}
     \ge c_\epsilon\rho^{1+\epsilon}J_k
 \qquad \big(0<\eta<1,\ \eta(d+L)\le\epsilon\big).
$$

The last constant absorbs the finite upper bound on $\rho$, including values greater than one. This proves (1). On $U$ the persistent zeros agree exactly. Outside $U$ gauge suppression alone forces $z_k=0$. All estimates precede restriction of $y$ to fixed $W$.

For $z_0>0$, the lower estimate on $z_1$ and upper one on $z_0$ give power $2(1+\epsilon)-1=1+2\epsilon$. Interchanging the estimates gives $2-(1+\epsilon)=1-\epsilon$. This proves (3). Taking $\epsilon<1$ excludes a pole from the gauge weight alone wherever $J_0$ stays bounded below. Integrability near $J_0=0$ and the physical fourth response remain open.

## Executed checks

```sh
base=160addf3f62372f35f9bef81ad3b6382faa6ed7f
rev=51554d4525fe24f434837b03d27c79c575288de7
sub=n1/research/overlap_adjoint_20261205
git diff --check "$base" "$rev" || exit 1
for file in "$sub"/check_overlap_{hard_jets,fractional_fibers,coarse_index,fourth_response,coefficient_laws}_dec13.py
do
  git show "$rev:$file" | python3 -I -B - || exit 1
done
```

Whitespace passed. The five immutable programs passed **59,637**, **35,534**, **66,280**, **54,573** and **50,423** assertions respectively.

I independently ran **147** exact complex matrix checks including the second Sylvester-inverse derivative and repeated positive eigenvalues, **258** noncommuting quaternion derivative checks including ranks $10,35,84$ modulo $1009$ at degrees $2,4,6$, and **4,800** exact ball and bump inequalities. Restoring two rational noncommuting fields on $6^4$ at six arc positions gave **77,933** checks. Disjoint terminal solves at side 18 added **256**. These reduced grids test geometry. I did not compute the physical stabilization order or evaluate an interacting Haar integral.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026.
