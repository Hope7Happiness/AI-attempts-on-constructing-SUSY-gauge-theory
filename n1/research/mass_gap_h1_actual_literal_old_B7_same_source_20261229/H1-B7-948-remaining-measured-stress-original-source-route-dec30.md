# Original stress source route for measured B7 reference, not yet closed

Actual pinned local conserved-current flux source is Algebra `overlap_supercharge_algebra_dec25.md` blob 5d6e73239bb2937d3225e85794f27910c7446791, §1 Fluxes (2): for local separated product E inside K, cutoff f=1 near K and zero near W, conserved current flux independent of shape and acts as derivation; Thm5 Eq38 rotation flux M_{rho sigma} acts by orbital x derivative plus actual Sigma_{rho sigma} on M; Eq39 extends by charge commutators. Stress `overlap_stress_generators_dec26.md` §1 Eqs(3),(4), Theorem1 confirms same Theta normalization on local multiplet and commutator; Rotations blob85f13a2f3805d247d5966581607b14f31523f1a6 §1 Eq(2) and Theorem1 whole-word Ward, common mean zero when e=0. Do not confuse whole-word Ward (all insertions) with actual one-center shell cutoff. Need source registration of arbitrary V from Symmetry/Expansion: flux rotation on all composite-field labels via actual compact covariance and local rotation action, not merely algebra M low basis or global charge limit. For shell central y at origin, orbital x derivative term vanishes; true one-center cutoff f_s(x)=f(x/s) is identically1 near center and0 near actual independent external word W for sufficiently small s. Hence ordinary current flux is exactly independent of s in literal physical read, not just convergent, on each fixed actual separated probe. D4Bridge.PhysicalRotationFlux gives spin block factor iκ times physical FZ stress, SpinNormalization verifies all three blocks with same normalization; remaining exact Wick contraction (r factors already strict) must compare left Cartan spin stress flux with linear combination of real M currents and compute common nonzero scalar c. Prior WickMetric947 strict2 gives dual pairing A·X=id and A eps⊗eps A^T=−2I, with no conjugation. This is the route for full all-centre eventual stress source. Scope caveat: field generation/covariance all V and exact local composite Ward, same actual FZ tensor phase and selected fibre carry through. No claim completed.

04:12 finite contraction check (exact SymPy rational complex): order spin slots (00,01,10,11), define A=[[i,0,0,1],[0,1,-i,0],[0,1,i,0],[i,0,0,-1]], X=[[-i,0,0,1],[0,1,i,0],[0,1,-i,0],[-i,0,0,-1]]/2; these are actual WickPartial/WickCoordinate matrices. M=diag(1/2,1/2,-1/2,-1/2). E=eps⊗eps as above, AᵀX=I and AᵀEA=−2I. Additional cartan velocity β=Aᵀ M X equals [[0,0,0,i/2],[0,0,i/2,0],[0,-i/2,0,0],[-i/2,0,0,0]]. Since stress symmetric, exact D4 spinStressFlux contraction has form ∑_{a,b,c} (D_a f) E_{a,b} U_{c,b} (M X)_c, including c=(i,1) second terms by symmetry. If physical normalized spin stress U=A Θ Aᵀ in actual Wick phase, this equals −2 Σμν β_μ Θ_{μν} ∂ν f = i flux(M_03+M_12) in real plane convention ξ_{ρσ}=xρ∂σ−xσ∂ρ. This is finite algebra only; identify exact same compact spin generator and actual physical stress tensor normalization before claiming c (orientation and iκ factors precisely matter). No assertion of original all-centre Ward yet.
04:14 correction of actual all-dimension stress Ward supplier: Symmetry `overlap_schedule_symmetry_dec26.md` blob 3d37f7dc1b91786a7556e9a66f32785911267f97 §1 Thm1 Eq(2) for every cumulative Q_barw, all compact profiles g and all separated W is exactly local flux m_{ρσ} centered V -> centered Sigma V − centered V(L_{ρσ}g)+c(V;g) ω(W). Eq(1) defines physical Theta rotation with f=1 near selected center and support away from remaining factors; Lemma1(a) proves shape independence from conservation/symmetry, Thm2(a) at e=0 gives c=0. This supplies actual all-V, not merely multiplet extension, before sector/point registration. To disintegrate, translate compact finite separated words including shell and target into positive time by common translation. Test the difference of actual flux and local sigma/derivative word with all reflected negative-time words: arbitrary original separated W in Thm1 gives zero; reflected words test densely, hence difference is zero as vector in original Hilbert space. All compact positive-time word vectors are direct integrals via Sectors Thm3(4) Sharp times and same bounded heat construction, so equality of vectors gives equality almost everywhere. Finite sets of rational profile/word shapes and countable dense family over countably many labels and compact rational support regions ensure one conull fibre simultaneously; local continuity of matrix readings in profiles via original Energy/Operators, same support reserve, extends to required shell f_s and target compact approximants, exterior word profiles. Take target profile→point at origin while f_s fixed and equal 1 near it: derivative-test term vanishes in limit because L_{ρσ} is linear vector field vanishing at x=0 (distribution Lδ_0=0, trace zero), or by exact derivative/integration with the smooth separated form. Thus exact eventual original Euclidean all-centre shell stress Ward at every small radius, under the true common-to-selected positive-word/point chart identification, same phase and coefficient matrix. Unit center separate (flux zero because f_s encloses no insertion, conservation and zero/stationary vacuum stress). No new arbitrary stress hypothesis needed mathematically except these source conditions and finite stress normalization. This note is a candidate mathematical supplier for nativePhysicalReferenceShell stress; requires independent review and actual typing; not a completed frozen gate.
Lean strict1 author exact finite velocity PASS:
```text
824105cc01054e70941dc1b632dda0f34e0f2dee3592823c8da040c07ecac672  lean-audit/drafts/b7_group_author/XuGap/NativeOriginalB7WickVelocity948.lean
940 lean-audit/drafts/b7_group_author/XuGap/NativeOriginalB7WickVelocity948.lean
import XuGap.NativeOriginalB7WickMetric947
import XuGap.LeftCartan

noncomputable section
open scoped BigOperators ComplexConjugate
namespace XuGap.NativeOriginalB7WickCartan947

/-- Cartesian velocity obtained by contracting the actual left Cartan
on the physical Wick derivative-coordinate dual pair. -/
def wickVelocity (μ ν : Fin 4) : ℂ :=
  ∑ a : SpinSlot, wickA a μ * leftEigen a.1 * wickX a ν

theorem wickVelocity_read (μ ν : Fin 4) :
    wickVelocity μ ν =
      if (μ=0 ∧ ν=3) ∨ (μ=1 ∧ ν=2) then Complex.I/2
      else if (μ=3 ∧ ν=0) ∨ (μ=2 ∧ ν=1) then -Complex.I/2
      else 0 := by
  fin_cases μ <;> fin_cases ν <;>
    simp [wickVelocity,wickA,wickX,pauliEntry,wickPhase,leftEigen,entryWeight,
      Fintype.sum_prod_type,Fin.sum_univ_two,Complex.inv_I] <;>
    norm_num <;> ring_nf

#print axioms XuGap.NativeOriginalB7WickCartan947.wickVelocity_read
end XuGap.NativeOriginalB7WickCartan947

```

04:16 scope refinement: old nativePhysicalReferenceShell uses original common P₀/A₀, as in NativeOriginalFreeSpectator947, not an independently selected-sector Euclidean probe family. Consequently actual Symmetry Eq2 common stress Ward and point limit suffice directly on those original probes; separate a.e. disintegration argument above is only needed if choosing a different selected-sector Euclidean A₀ (which we are not doing). Actual common-to-selected label fidelity (u13 identity augmented UV Gram) and same generator/tb identification register common shell rotation as action on selected physical V, no measure transfer required for common shell itself. This simplifies the precise old target.