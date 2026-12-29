# Actual measured Q low-space detection without assumed measured high gap

30 Dec research author 600. Further exact companion to measured-direct-Q vs native four-box note (7767B, independent ACCEPT). Original canonical direct measured path mean Q, original same actual microscopic H=D†D and eabdc56e95619b72c8ac73711bea90fe9a2a365f Eq(3). This removes the need to ASSUME measured high baseline in the restricted low-spectral transfer, replacing it by an explicit second loop multiplier. No physical-scale smallness proved.

## 1. Exact measured row variance identity

Use same partition into b^4 disjoint centered cubic cells K_R, Q_R u=b^-2 Σ_{x∈K_R} T_Rx u(x), T_Rx direct coordinate-order transport from x back to root, unitary. Q coisometric. Elementary variance identity for paired uniform independent x,y in K_R:
 ||u||²−||Qu||² = (b^4/2) Σ_R E_{x,y} ||T_Rx u(x)−T_Ry u(y)||². (1)
For coordinate-order path from x to y entirely inside K_R let T_xy transport y to x. Insert T_Rx T_xy u(y) in this difference:
 ||T_Rx u(x)−T_Ry u(y)||²
   ≤2||u(x)−T_xy u(y)||² +2 ω_Q(x,y)²||u(y)||²,
 ω_Q=||T_Rx T_xy−T_Ry||≤2.
This actual loop composed on same endpoints is gauge invariant with root and endpoint unitaries, and bounded by C b² times largest elementary chord within cell. Proof as earlier: at most Cb signed steps, adjacent distinct axis commutations, then cancel inverse consecutive steps. All vertices inside C b neighborhood, AP same lift. Define Ω_Q(y)² = E_{x∈K_R(y)} ω_Q(x,y)², so multiplication by Ω_Q² is the exact second term after b^4 Σ_R E_y. It is local and ≤4. No requirement tiny chord.

## 2. Uniform pair-path gradient cost: no root bottleneck

The path x→y changes each coordinate once in fixed order (monotone along it). Transport factors preserve norms. Telescoping along at most 4(b−1) edges, squared difference ≤4b times sum of actual squared covariant differences at traversed edges. In the μ segment, all other coordinates take their appropriate x or y values, jointly independent uniform on b^3 cross-section. Hence for any fixed positive μ edge in K_R, probability it is traversed (in either direction) ≤b^-3. This holds because cross-section must exactly match; conditional on it, probability that interval between xμ,yμ covers edge ≤1. Thus
 b^4 E_{x,y} ||u(x)−T_xy u(y)||²
   ≤4 b² Σ_{internal edges e∈K_R} ||Δ_e u||².
Summing cells, internal edge sum ≤ full actual covariant gradient, with AP winding not in internal nonwinding cells. Together with (1),
  ||u||²−||Qu||² ≤ C b² ⟨u,L_cov u⟩+||Ω_Q u||².        (2)
No phase kernel, no inverse, no earlier high or extension assumption. Exact original local form yields for every u
  ||u||²−||Qu||² ≤ C b²(14||Du||²+||W^{1/2}u||²)+||Ω_Q u||². (3)
For actual low E_t, this is uniform ||Qu||²≥(1−C b²(14t²+||W½E_t||²)−||Ω_Q E_t||²)||u||². Thus if actual restricted W and loop terms small and t=κ/b sufficiently small, Q detects all actual low modes, including exact kernels. It simultaneously gives H high on ker Q by the exact spectral decomposition argument of prior companion.

## 3. Native detection from two explicit actual loops and W

Use earlier direct-vs-fourbox exact ||(N−Q)u||≤C b(14||Du||²+||W½u||²)^½+||Ω_b u||, N=√b S contraction. Combining (3) on E_t gives
 ||N u||/||u|| ≥ sqrt(1−C b²(14t²+||W½ E_t||²)−||Ω_Q E_t||²)
                         −C b(14t²+||W½ E_t||²)^½−||Ω_b E_t||.
In particular choose t=κ/b and fixed small constants c_W,c_loop (dependent only known C) such that
  b ||W½ E_t||≤c_W,  ||Ω_Q E_t||+||Ω_b E_t||≤c_loop.
Then N|E_t≥1/2, and for arbitrary v∈ker N decomposition v=E_t v+(1−E_t)v proves ||D v||²≥t²/5||v||². Indeed ||h||≥||u||/2 gives ||h||²≥||v||²/5. Similarly measured Q has analogous high. This proof does not assume measured high baseline, only explicit actual projected W and loop smallness. No stable right inverse R or coarse Schur/kinetic correspondence obtained.

Both loop multipliers are gauge-invariant actual local functions, norm ≤2. In regular original regime b²δ≪1 uniform over relevant buffers gives b||W½E_t||≤C b√δ and loop ≤C b²δ. For actual physical-scale b, the sufficient smallness is genuinely nontrivial. Can use positive trace sufficient conditions weighted same actual normalized measure, e.g. Markov bound for failure using b² tr(E_t W)+tr(E_t(Ω_Q²+Ω_b²)); nothing in original D01 fixed unmarked kinetic rank or fresh native column concentration makes these small. No actual physical-scale high or unrestricted low inverse control. No grade.
