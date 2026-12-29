# Full nonlinear native column on the actual raw law: joint root concentration and per-history good-source operator bound

30 Dec working ledger, research author 600. Exact addendum to independently accepted D01-original-native-column-reference-cancellation-and-full-nonlinear-raw-noise-600-dec30.md 13277B. Original Stationary be6db9289afcec35ad04616a858153b785a437dd §1 smooth path column; Bands f7332454fb005e30cec2a97a8cb97eaced2631b5 §1; actual normalized raw independent SU2 product 265c7140270a61cba0e0b2a38e40562fea48cd65 and exact earlier-history append e2478a7f62a69a6f949020f901f73ab198a0e28b. This does NOT use weak plaquette/regular graph at the predictor base, unlike frozen linear graph estimates. It is actual **literal fine-argument native source-column** concentration on arbitrary original raw histories. No measured Q replacement, no native physical high gap, no score.

## 1. Actual raw SU(2) Lipschitz sub-Gaussian lemma for full nonlinear functions

Condition on original earlier history F, including predictor Q and any predictor tags. Independent raw innovations Y_b with exactly normalized density exp[−B(1−cosθ)], B=βκ≥1, σ²=1/B. Earlier full nonlinear note established P(θ>r)≤C exp(−cB r²), θ principal radial angle, so E θ^{2m}≤C (cB)^−m m!. Bi-invariant fundamental chord distance d(Y,Y')≤C(θ(Y)+θ(Y')); two independent copies therefore E d(Y,Y')^{2m}≤C C_1^m σ^{2m} m!, using (u+v)^{2m}≤2^{2m−1}(u^{2m}+v^{2m}). For ANY real Lipschitz f on this actual raw group, Lip≤d_f in original chord metric, symmetrization by independent copy and Jensen gives
 E exp[t(f(Y)−Ef(Y))]≤E exp[t(f(Y)−f(Y'))].
The difference distribution is symmetric by swapping copies (no oddness assumption on f) and its 2m moment bounded by d_f^{2m} times above. Since m!/(2m)!≤1/m!, same even-series summation as prior exact Lie-log proof yields
   E exp[t(f(Y)−Ef(Y))]≤exp(C σ² d_f² t²).                (1)
This is exact nonlinear one-bond mgf, no Gaussian approximation, no conditioning on any good event.

For any real function H(Y_1,…,Y_M) of independent appended raw bonds, with deterministic-earlier partial Lipschitz constants d_b (replace bond b alone in chord metric), use ordinary finite Doob martingale over bonds. Its increment at b conditionally on already sampled bonds is g_b(Y_b)−E g_b(Y_b), where g_b averages all later raw bonds and retains Lipschitz≤d_b. Apply (1) conditionally and iterate:
 E exp[t(H−E H) |F]≤exp(C σ² t² Σ_b d_b²).                 (2)
All raw functions bounded on finite compact product; no issue of measurable unbounded log. Original F-measurable physical p0 or fixed absolute raw word weight does not bias conditional product. This is exact actual forward noise law, not reverse fitted fine conditional distribution.

## 2. Literal smooth column row norm has total squared sensitivity O(1)

Use exactly same smooth weights p=p_L^{*4}, w_z=L^{3/2}p(z), Σ_z w_z²≤L^-1; each coordinate-order path from coarse root R to fine offset x is simple lifted length |z|_1≤8(L−1), actual adjoint transports and AP sign. Actual native S_RX(U) is w_z times average of these path transports. Let ar S=E[S(U)|F] as previous note, and define full nonlinear real scalar row
   F_R(Y)=||S_R(U)−ar S_R||_{HS}.
This is NOT a frozen linear approximation. Earlier exact path orthogonality variance yielded E F_R²≤Cσ² and E F_R≤Cσ, uniformly earlier predictor and actual volume (no earlier regular assumption). For given root/endpoint write p_{R,x}(b) for fraction of averaged coordinate-order paths containing the actual unoriented raw bond b. Original common lift and minimum side ensure simple distinct bond within a path. Even if local orientation inverse, replacing Y_b by Y'_b changes path transport at most C d(Y_b,Y'_b) by unitary telescoping and Lipschitz adjoint representation; weights and path choices fixed independent Y. Thus
 ||S_{Rx}(Y)−S_{Rx}(Y^{(b)})||_{HS}
     ≤C w_z p_{R,x}(b) d(Y_b,Y'_b).
Frobenius row square over x and triangle norm imply partial Lipschitz of F_R bounded by
 d_{Rb}=[C Σ_x w_z² p_{R,x}(b)²]^{1/2}.
These constants deterministic, independent of any gauge link or noise. Since 0≤p≤1 and Σ_b p_{R,x}(b)=average path length ≤C L, one gets
   Σ_b d_{Rb}² ≤C Σ_x w_z² L ≤C.                         (3)
The support of these sensitivities is within fixed radius C L fine steps of R (native compact column paths). Hence for roots R,R' with coarse separation >C' the supports are disjoint; in general Cauchy gives Σ_b d_Rb d_R'b≤C. A fixed root has only O(1) other coarse root supports overlapping, independent L and volume. The reverse/column case could similarly use O(1) roots per fine x, but row estimate suffices below.

## 3. Joint nonlinear row norm events on prescribed distinct roots

For any k pairwise distinct coarse roots R_i, H(Y)=Σ_i t_i F_{R_i}(Y) has coordinate Lipschitz ≤Σ_i |t_i| d_{R_i b}. By finite support overlap and (3),
 Σ_b (Σ_i |t_i| d_{R_i b})²≤C Σ_i t_i²
using Gram row/column sums. Thus (2) implies
 E exp[Σ_i t_i(F_{R_i}−E(F_{R_i}|F)) |F]≤exp(Cσ²Σ_i t_i²).
Choose t_i=u/(2Cσ²)>0 and Chernoff:
 P(∀i F_{R_i}>C_0 σ+u |F)≤exp(−c k u²/σ²),               (4)
where C_0 from earlier exact conditional mean. This is actual joint **full nonlinear column row norm** concentration, not only the linear fresh coefficient, no independence of rows assumed. Compared to previous linear graph joint bound, no output Y witness union or regular predictor assumption is necessary because native source columns have compact deterministic support and unitary path values. It does not need a graph compression inverse at all.

Predictor column S0=S(Q_s) itself differs from ar S by row bias ≤C σ² sqrt L in prior exact mean formula ρ^{|z|}; hence
 P(∀i ||S_{R_i}(U)−S0_{R_i}||HS > C_0 σ+C_1 σ² sqrt L+u |F)
   ≤exp(−c k u²/σ²).                                      (5)
All constants independent earlier gauge/predictor, N and L consistent with original fixed native geometry; fitted wave e^{z/2} fixed earlier simply multiplies both thresholds. No full unintegrated graph/source density normalization enters.

## 4. Actual pointwise good-source operator estimate

Use original scale S_{x_s} and threshold τ_s=C_0σ+C_1σ²sqrt L+A σ S_{x_s}. Define precisely measurable bad native column roots B_s(U,Q_s) where actual literal row difference exceeds τ_s; good complement G_s. By (5) joint specified distinct bad-root cost e^{-c A² S_{x_s}² k} conditional on arbitrary earlier F. Deterministic on EVERY current raw field (no probability needed),
   ||P_{G_s}(S(U)−S0)|| ≤ C τ_s.                         (6)
Indeed row R acts only on fine offsets within fixed C L radius. For any fine u,
 ||[P_G(S−S0)u]_R||≤τ_s ||1_{support_R} u|| by row HS norm. Sum over R good; each fine site belongs to at most C different row supports, so bound C τ_s²||u||². For bad roots no need regularity; ||P_B(S−S0)||≤||S||+||S0||≤2 L^-1/2. This is an exact actual per-history good-source operator comparison to predictor column, with arbitrary bad rows explicitly retained. In original large x_s and fixed L, τ_s→0; relative to native L^-1/2 scale, require L^{1/2}τ_s small, eventually true. It is not a comparison of predictor column with measured physical Q or of actual full covariance with native reference graph.

By (5) conditional falling-factorial and connected cluster bounds as prior actual Sites/linear-jet rare notes: at coarse volume V_s large and ho_s=exp(−c' S_{x_s}²), choose k∼A' log V_s/S_{x_s}² (at least1; require ho_s V_s≫k for factorial). Then bad-root volume >ho_s V_s or connected component size≥k has conditional probability ≤V_s^-K for prescribed K by increasing A'. Volume entropy cancels in factorial, lattice animal count V_s C^k for clusters. At small/terminal volume use ordinary union, no blanket a_N-rapid claim. Conditional bounds uniform F, so multiplying any earlier physical p0 or fixed |W_I(U_N)| and integrating on original history preserves same probabilities/word-weighted estimates. Original fixed raw Sites(8) can pay polynomial x_N unmarked bound; arbitrary adaptive rows depending on this new Y still require coordinate expansion or actual mixed source. The retained bad set is itself a concrete physical history observable for **native column comparison**, not a claim all physical coarse failures are of this type.

## 5. Exact inherited full-source stability and residual

From previous exact C_S composition, at a step with prior F-measurable coefficient and literal native column, no propagation of pure coarse-reference graph jet is an independent physical correction. On all good rows actual S close to predictor S0 by (6), both baseline contractions L^-1/2; for any degree n the exact telescoping exterior difference in surviving good subspace satisfies
 ||∧^n(P_G S)−∧^n(P_G S0)|| ≤ n (L^-1/2)^{n−1} C τ_s.
This uses same P_G for both (may depend on actual Y but pointwise bound). Degree n entries with bad roots remain original actual retained source, no claim their physical weighted low norm paid. Full actual ∧^n S inherits deterministic L^-n/2 contraction independently of noise (previous proof). This creates a genuine per-history regular/noisy source-column estimate beyond a merely annealed linear graph jet; it does not itself establish cumulative actual physical H_K Schur high/extension or unconditionally control normalized divided K at very low spectral heights. Native predictor-vs-actual smooth source difference may help those bridges only with further actual matching and marked row estimates. No grade.
