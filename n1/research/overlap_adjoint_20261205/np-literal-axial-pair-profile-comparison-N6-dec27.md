# Bare axial charged-pair profile comparison and N6 exact finite sum

Independent /root/947_breaking_scope, Dec27 UTC. Prior exact N4 actual pair note np-literal-overlap-axial-mixing-finite-charged-pair-dec27.md (all source pins, signs, literal overlap Hessian, field-order Wick). npcoef np-literal-overlap-axial-mixing-bare-loop-dec27.md, 944math np-literal-overlap-axial-mixing-independent-audit-dec27.md for conditional soft-log/profile extension. Same 947local Hessian file SHA256 b7cc719ee3565bad4549e8de01c3248a235de88d3f20f63941e1a300b85dec22. No grade or repository writes. Purely formal bare Gaussian around identity with torons deleted, not actual full regulator weak limit.

## 1. Exact profile dependence, not a topological invariant

Centered finite Ward I_F=−j_A(dF), ⟨I_FW⟩+⟨δ_FW⟩=⟨ν(F)W⟩. For W=B_+(x)B_−(y), centered δ_F B±=±2F B± in the original Ward normalization; thus δ_FW=2(F(x)−F(y))W. For arbitrary F′−F zero at x,y the exact relation is Δ⟨ν(F)W⟩=⟨I_{F′−F}W⟩, not Δ=0. For smooth f,g smear, require F and F′ identically one/zero on their respective supports; then same contact 2W for every lattice cutoff. With fixed smooth continuum neighborhoods margin, ΔF=0 near sources; the same-line local UV mixing log cancels in variation because free axial contact vanishes; remaining separated kernels have finite power count under accepted 944math bare supplier. Distinct lines generally nonzero finite contribution. Exact identity already holds at fixed cutoff even if profile only equal at point sources, as tested below. The test discrete F values do not prove smooth fixed support asymptotic.

## 2. Orbital symmetry reduction with half-period pair

All AP spin on cubic periodic gauge lattice N even. x=0, y=(N/2)e4. Consider unit Fourier coefficient Fhat_{−P}=1, P temporal harmonic with odd index, possibly also spatial momentum. Each direct summand in k,l=P−k includes both ν Hessian orders, same-line S″, distinct-line S′S′. Proper spatial permutations that preserve P keep chirality and q tensor sign; improper spatial signed permutations swap P+/P− in pair and sign of q. Restoring ordered pair by translation y uses periodic bilinear fields, exchange of even bilinears gives no sign, and total Fourier phase exp(iP·y)=−1. Thus paired sign product +. Reciprocal shifts of k or l in midpoint convention give component signs on both Q and W″ which cancel. This proves each full scalar k summand unchanged within signed-spatial orbit preserving P; same/distinct separately since reflection/translation preserve same-line classification. Use sorted absolute values of k components on P-zero spatial axes, multiply by exact orbit cardinality. Verify direct samples (every 13th orbit) independent of representative. Time inversion may flip P_t, spatial inversion may flip P_s, but again chirality exchange plus half translation gives same complete unit Fourier coefficient. N4 mixed P has 96 orbit representatives; N6 time P has 120 instead of 1296 (6 temporal ×20 sorted triples of absolute spatial components 0..3). No claim for even P or arbitrary unequal support geometry.

## 3. Actual N4 alternative profile

Original F=(1+cos(2πz4/N))/2. Let F′=F+¼(cos(2πz1/N)−1)cos(2πz4/N)=½+¼(1+cos(2πz1/N))cos(2πz4/N), still bounded [0,1], F′(x)=1,F′(y)=0. Constant q mode exactly zero. Previous N4 time unit Fourier coefficient C_t=4×5.1852063298309754e−8=2.074082531932390e−7. New mixed P=(π/2,0,0,π/2) unit Fhat:
same 8.81317903e−8; distinct 1.20380614e−8; total C_m=1.0016985168166105e−7+4.2580190e−24i; ratio alone C_m/W0=2.311808820897927e−5. Direct orbit residual6.20721e−25, Q Ward1.23797e−17.
Four mixed +/- spatial/time modes equal by aforementioned symmetry. Δ numerator=(C_m−C_t)/4=−2.6809600377894486e−8. F′ numerator7.6894526218725e−8, W0=.004332964334081665 gives **ratio .00001774640183716678** vs original .000023933759569843934; Δ ratio−.000006187357732677149. Genuine finite profile dependence despite identical local Ward contact. All values refer to g⁴ coefficient, not physical g.

## 4. Actual N6 time-profile pair sum

N6, separation y=3e4, F=(1+cos(πz4/3))/2. Unit Fhat +P=(0,0,0,π/3), 120 orbit reps.
same 2.38948920e−7−6.07435449e−23i;
distinct 3.42622256e−8−1.07992459e−23i;
total 2.732111454915647e−7−7.154279086232047e−23i;
W0=.0004590814282473737−4.76872e−21i.
Ward residual6.95115e−18; independent orbit check2.00438e−25. By exact ±P equality, Fhat=1/4 each, constant zero, F pair normalized ratio **+.0002975628381816681**. Distinct-line fraction ~12.54%. Compare N4 +.000023933759569843934. Coarse point/cos slope (N6−N4)/ln1.5=.0006748523439872147 vs conditional asymptotic smooth bare log slope 3 C_A²/(32π⁴)=.0038497433455066264 (SU2). DO NOT estimate asymptotic coefficient from these two small point source lattices, and no physical running or native Q action claimed. N6 sign agrees; absolute values still regulator-dependent.

## 5. Actual fixed smooth physical extrapolation protocol

Choose physical torus side L held fixed and disjoint fixed smooth profiles f,g with compact supports around separate x,y. Keep margin δ>0 independent of a=L/N. Choose two fixed smooth periodic plateau profiles F,F′, both 1 near f, both 0 near g, ΔF support disjoint from neighborhoods. At cutoff use their actual samples. For B_phys=a^-3 Braw, B_phys(f)=a Σ f(x) Braw(x). Exact f,g smearing of two translation Fourier kernels with outgoing shifts K,L is
a² Σ_{p,q} fhat_{q−p−K} ghat_{p−q−L} tr(P+ M(p,K) P− N(q,L))
(up to the same spin/color factor as point pair), with normalized discrete profile fhat_r=V^-1 Σ f(x)e^(−irx). Derivation: two kernels carry 1/V each, phases e^{i(p+K)x−ipy} and e^{i(q+L)y−iqx}, sums over x,y each give V times Fourier coefficient; a² is the physical smearing factor, cancels in normalized pair. For direct q convolution use 1/2 Wick factor and q profile Fhat, all odd signs as N4 proof. Keep full source lattice and exact shifts before any low Fourier truncation. Smooth profile Fourier sequences decay faster than powers; a controlled truncation requires the uniform finite mode bound from bare power counting, not merely dropping numerically small coefficients.

Measure R_N(F)=g^-4 connected q(F) pair coefficient / W0(f,g) with same prescription and gauge normalization. Compare R_{2N}(F)−R_N(F) divided by log2 and R_N(F′)−R_N(F). Under accepted bare local mixing supplier, first should approach +3 C_A²/(32π⁴), second should stay finite (no short-contact log; compare differences of finite remainder as diagnostic), agreeing exact Ward with I_ΔF. Keep same-line, seagull and distinct-line separate. Perform N=8,16,... with matched physical profiles and controlled truncation. No claim from point/cos N4,N6. Native interacting RG matching of ν and axial source separately still needed.

## 6. Reproduction code, both completed sums

Run OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python. Numerical floating contraction, no interval proof. Uses exact stencil sign derivative formula as previous note, caching D1 within representative.
The full reproducible orbit checker is `check_overlap_axial_pair_profile_N6.py` beside this memo.

Signed independently. Results do not establish native axial endpoint or NP supersymmetry correction.