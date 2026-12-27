# First ideal rooted conditional W4 axial Ward graph: explicit Fourier diagnostic

Research-only; no score, no remote writes. This is one generation from literal bare M=1 into L-width smooth comparison, with exact linear conditional covariance, not the complete bare Gaussian and not the stationary infinite-depth actual physical current. Small L=3,J=6,κ=1, coarse period2 (fine6), patch side55, all four AP spin and periodic gauge. This small period is not the full November admissible physical patch; all linear paths are periodized with their lifted labels as algebraic auxiliary diagnostic, not a claimed actual RG history. κ is chosen numerical model stiffness, not claimed user's fitted κ. The bare opposite comparison in np-axial-W4-bare-continuum-rational-certificate-dec27.md remains valid.

Sources pinned November PDF blob693327be07b624cd7c98344da10f6c6bab533fbb §7.1 smoothing w and patch; §8.3 Fourier filter; (8.35) rooted frame derivative, (8.37) tree Hessian; Stationary be6db9289afcec35ad04616a858153b785a437dd; Bands f7332454fb005e30cec2a97a8cb97eaced2631b5 Eq(1) smooth comparison fourfold box θ=1/L, (2)–(5) occupied projections; Chain(2),(4) exact source substitution; Loop adfd5193f2963937adb8c996f1ea587c3362ee59 Eq(2),(4). Literal sign H and C1 conventions from preceding np-axial-W4-Ward-P3-bare-contraction-dec27.md; pure Fock B·½E(C)² sign independently exact-root-checked.

## 1. Actual ideal rooted conditional Gaussian, in finite alias cells

Set L=3, fine residue r∈{−1,0,1}⁴, n=L⁴. For each coarse periodic gauge momentum p in principal cube, k_l=(p+2πl)/L, l same centered residue set. Fourier link-start d_i(k)=e^{ik_i}−1. Fine canonically normalized Wilson Hessian per color K(k)=hat k² I−d(k)d(k)†. Gauge smooth weight w has J=6 powers of centered L-box, B_D(u)=sin(Du/2)/(D sin(u/2)), D odd, q1 one-step line filter f_i(k)=∏ B_L(k_j)^J ·Σ_{s=0}^{L−1}e^{isk_i}. November(8.35) rooted correction ψ_y=ḣ_wt(root)=ḣ_unif(root)−E_w ḣ_unif(x), with ḣ_unif(x)=−E_{uniform patch u,order π} I_{xu}(a). Let U_i=B_patch(k_i), W_i=B_L(k_i)^J. For bond ν, averaging an order π yields

 ψ_ν(k)=mean_π [−(U_ν−1)/d_ν ∏_{i before ν} U_i + (U_ν−W_ν)/d_ν ∏_{i before ν}U_i ∏_{i after ν}W_i].

At d_ν=0 the two numerators have removable zero and derivative zero because centered distributions. This follows by factorizing straight coordinate path sums from x to u. Patch side (2J+6)L=54 rounded to odd55 as allowed linear formula. Q_r(k_l)=diag(f_i(k_l))+d(p)ψ(k_l). Test Q_r(k_l)d(k_l)=d(p) exactly in convention; observed residuals below. This is actual rooted derivative, not using centered Feynman covariance without coarse-root correction.

Counting cell U_{r,l}=L^-2 e^{ik_l·r} unitary, U_4=U⊗I4. Residue covariance matrix by K_res=U4 diag(K(k_l)) U4†; Q_res=[concat_l Q_r(k_l)]U4†/L² (fine counting normalization). Tree links deleted in each cell: for each non-root r choose first nonzero coordinate μ and parent r−sign(rμ)eμ, remove corresponding positive-link residue. Alternative reverse tree chooses last nonzero coordinate. Hess_slice=(K_res+κ Q_res†Q_res)|active, exact unmasked linear conditional covariance C_res=Hess_slice^-1 padded, C_alias=U4† C_res U4. Includes gauge harmonics p=0, unlike bare full Gaussian zero-mode deletion. Gauge fields expanded in canonical T=iσ/2 basis, U=e^(g B_a a_can) with g²=4/β; coefficient per g² here corresponds to 1/4 donor unit-norm coefficient per β^-1.

## 2. Conditional first graph via exact centered source alias formula

Fine input width M=1 literal overlap H(k), D(k), K_f(k)=D^-1−1, all AP spin modes if external coarse q is allowed AP. Smooth spin column with coordinate path average from root to fine x, weights w4=B_L^4 product, factor L²/√L gives normalized alias amplitude S0(k)=w4(k)/√L. K_c(q)=L^-1Σ_r w4(k_r)^2 K_f(k_r), k_r=(q+2πr)/L. D_c=(I+K_c)^-1, P_c=Γ(D_c−P_-). Code independently checks Hermiticity/projection in all q used; matches exact Bands smooth four-box relation.

For gauge alias ℓ and incoming fine spin alias k define W_i(z)=B_L(z)^4. The first adjoint transport along root-to-fine x coordinate paths gives derivative moment

 M_ν(k,ℓ)=[W_ν(kν+ℓν)−W_ν(kν)]/dν(ℓ) · mean_π [∏_{i before ν} W_i(ki+ℓi) ∏_{i after ν} W_i(ki)].

At ℓν=0 use W'_ν(kν)/i. Root orientation sign fixed by same gauge gradient identity below. In normalized gauge alias cell amplitude α_ℓ, physical Fourier gauge wave coefficient is α_ℓ/L², so each spin source variation has L^-3 combined power (spin endpoints together L^-1). With k'=k+ℓ, fine δK=−D(k')^-1 ΓδΠ(k',k)D(k)^-1. Literal sign first derivative δΠ=(E_−^out V E_+^in+E_+^out V E_−^in)/(ω_out+ω_in), V=Γ[γνcos(kν+ℓν/2)−i sin(kν+ℓν/2)]e^(−iℓν/2) to convert midpoint to link-start. Color generator stripped throughout. Then exact derivative of centered coarse K via Chain exterior source substitution is

 δK_c(q',q;ℓ,ν) = L^-3 Σ_r [
    w4(k') w4(k) δK_f(k',k)
    + Mν(k,ℓ) w4(k) K_f(k)
    − w4(k') conj Mν(k',−ℓ) K_f(k') ].

Right derivative minus from skew color generator under transpose/adjoint. q'=q+Lℓ mod2π. Stationary first graph C_lν(q',q)=(1−P_c(q')) Γ[−D_c(q')δK_c D_c(q)]P_c(q), valid real gauge derivative by pure-wedge projector relation, extended linearly to Fourier complex directions. Equivalent general graph map (1−P_c)P_-δK_c P_+P_c avoids complex-phase pairing assumptions. Code checks fine gauge gradient row Σν dν(ℓ)C_lν independent of alias l (root gauge action); thus root-fixed tree slice choices should yield identical contracted result.

## 3. W4 Ward read and results

At coarse reference B_−(q)=−i P_c(q) ∂_μ P_c(q)(1−P_c(q)), B_+(q)=B_-†. Derivative computed by central d=10^-5 for this diagnostic. Exact Fock double contraction minus, color Σ B_a²=−C_A, and primitive W4 from ½ E C₁² give

 R(q)/g²= C_A V_c^-1 Σ_p Σ_{i,j} C_back,i(q,q+p;−ℓ_i) B_−(q+p) C_fwd,j(q+p,q;ℓ_j) (C_alias(p))_{j,i},

where i,j combine gauge alias and bond direction. Contract full conditional covariance, not only diagonal elements. Projection Frobenius ⟨B_+,R⟩/⟨B_+,B_+⟩. p loops include all coarse periodic gauge modes. All same-code exact matrix identities checked on each p, floating-point diagnostic.

N_c=2, allowed AP q=(π/2)^4: projection +0.000549796519721449 (imag −2.58e−15), spin residual 1.48193e−5, minimum H_slice eigen0.020378920164138614, max Q_r/graph root-gradient error8.99e−16. This positive sign is far from zero-momentum P3 and not comparable to p=0 bare rigorous negative.

N_c=2, analytic Bloch continuation q=(.01)^4 (NOT allowed finite AP mode; auxiliary cover soft reader): projection −0.05794557270366909, spin residual8.08797e−6, gauge-root error≤1.18e−14. Reverse coordinate-tree slice independently projection −0.05794557270366912, same residual, Hess min0.020378920164137847: agreement3e−17. Hence sign changes with external q; bare full negative ~−.0136 cannot be transferred to conditional even in magnitude. Further q=.001 and N_c4 computations ongoing. No actual admitted finite-period interpretation for these small linear diagnostics, no stationary coefficient or physical NLO.

## 4. Exact runnable code used

Uses donor gamma/spec helper file check_overlap_q_hessian.py SHA256 b7cc719ee3565bad4549e8de01c3248a235de88d3f20f63941e1a300b85dec22. Python NumPy, OPENBLAS_NUM_THREADS=1, argv coarse size, optional q component, optional 'reverse' tree. Includes all rooted filter and path moments, tree-slice covariance and graph checks. Not interval certified. No repo writes.

The reproducible one-generation ideal checker is `check_axial_W4_ideal_one_generation.py`.

## 5. Further test results and exact coarse harmonic effect

N_c=2 analytic q=.001 all components: projection −0.05793400094517882, spin residual8.0836e−8 (versus q=.01 residual8.088e−6), Hess minimum0.0203789202, root gradient residual1.17e−13. N_c=4/fine12 q=.01 all components: projection −0.005488514684847308, residual1.75190e−6, Hess minimum0.020327673003459605, root residual1.17587e−14; all 256 coarse p blocks checked. Strong finite-volume difference, not extrapolation. For Nc2 q=.001 isolate p=0: projection −0.06250011111069378, unscaled Vc×value −1.0000017777711006. Other p sum +0.004566110165514965. Nc4 total versus soft harmonic −1/256 suggests remaining −.0015823 but q=.01 exact harmonic contribution not separately measured there.

Exact harmonic soft limit explanation. At coarse p=0, Q_r has only principal alias because f1(nonprincipal)=0 by box zeros and q′ψ=0. The tree slice quotient removes gradients, and physical constant fine-mode normalized alias α/L² maps to coarse gauge wave α/L; noise Hessian κ/L² gives covariance L²/κ for α, independent of transverse nonprincipal modes. Root-gradient Ward check ensures tree slice choice does not alter this observable. All nonprincipal ℓ at p=0 have one of incoming/outgoing fine spin aliases away zero; source map derivatives analytic, stationary gauge δK has at most one external soft pole, two external coarse inverse factors force graph C1(q→0)=0. For principal uniform commuting gauge mode (linear Cartan), gauge covariance on cover shifts all momenta by fine gauge field, or coarse wave L×fine; stationary curvature graph jets vanish on locally flat uniform mode and Bands derivative ∂P_H(0)=iΓγ/2 for smooth Mθ_M=1. Thus stripped color graph Cν=P_+γν P_-/(2L), B_- =−P_-γμ P_+/2. Σν γνγμγν=−2γμ. Multiply by color Casimir and covariance L²/κ, unscaled p0 R=+C_A P_+γμP_-/(4κ). Projection on B_+=−P_+γμP_-/2 gives exactly −C_A/(2κ); SU2 κ1 −1, multiply Vc^-1 for finite period. This applies to the first primitive ideal generation at any smooth input width under the pinned analytic gauge jets, before four-open propagation over ages. It is a finite-volume removable contribution in the ideal BZ limit, not actual toron integration. Numerical check above independently recovers it. Code pzero diagnostic variation simply prints the term before summing, as in below line (base complete checker unchanged):

 term=2*np.einsum('ji,iab,bc,jcd->ad',cov,back,Bq,fwd,optimize=True)/Nc**4
 if idxp==0: print('pzero projection',np.vdot(B0,term)/np.vdot(B0,B0),'unscaled',Nc**4*np.vdot(B0,term)/np.vdot(B0,B0))
 R+=term

