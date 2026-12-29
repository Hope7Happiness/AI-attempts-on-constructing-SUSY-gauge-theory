# Transfer of actual physical high coercivity from measured means to native column, restricted low-spectrum only

30 Dec research author 600. Addendum to exact measured-direct-Q versus native four-box comparison 7767B. Use actual same finite H=D†D, normalized N=b^{1/2}S, measured Q=canonical direct path mean. Q is coisometric, N contraction. This derives a sufficient true Hilbert-space condition without global S−Q op smallness. No physical-scale assumption supplied.

## 1. Low-spectrum norm detection from measured high and extension

Suppose actual original measured high estimate H|ker Q≥c b^-2 in quadratic form and actual extension R with QR=I, ||R||≤C_R, ||H^{1/2}R||≤C_R/b (precise same hypotheses of prior stopped cumulative Schur lemma at t=0). For u in E_t=1_[0,t²](H), w=u−R Q u lies in ker Q. Thus
 ||w||≤b/c^{1/2} ||H^{1/2}w||
       ≤(bt/√c)||u||+(C_R/√c)||Qu||.
Adding ||RQu|| gives
 (1−bt/√c)||u|| ≤ C_R(1+1/√c)||Qu||.
Choose t=√c/(2b) or smaller, so ||Q E_t u||≥q_* ||E_t u|| with q_*=[2 C_R(1+1/√c)]^-1. This does not rely on Q commuting with H. In particular the low subspace dimension is no bigger than Q rank.

## 2. Transfer to actual native column using only low error

If ε_t=||(N−Q) E_t||≤q_*/2, then ||N u||≥q_*/2||u|| for u∈ran E_t. For arbitrary v∈ker N, let u=E_t v, h=(1−E_t)v. Since N u=−N h, contraction gives ||h||≥q_*/2||u||. Orthogonality of spectral projections implies
 ||D v||² = ||D u||²+||D h||²≥ t²||h||²
            ≥ t² q_*²/(4+q_*²)||v||² .
This gives high bound for ker N at O(b^-2) if t=κ/b fixed small κ. It holds including exact H zero modes (all in E_t, and N detects them). No inverses or comparison on high subspace. Native N need not be coisometric; this bound alone is high on its kernel, not construction of augmented lift or native coarse Wilson kernel.

From actual same-gauge estimate (4) of prior note, choose κ sufficiently small compared with q_*/C, and it suffices that
 C b ||W^{1/2}E_{κ/b}||+||Ω_b E_{κ/b}|| ≤ q_*/4
(with constants enlarged, and actual Q high+extension as above). This is an exact restricted spectral criterion, potentially weaker than global plaquette/graph regularity; no requirement physical low operator E_t commutes with W or Ω_b. If only marked positive trace estimate is available, since op ≤HS the same criterion follows from actual traces tr(E_t W E_t), tr(E_t Ω_b² E_t) bounded by constants b^-2 and 1 respectively; but those traces need control in the actual normalized history law, not unmarked rank or native auxiliary noise.

Conversely there is a precise diagnostic if ker N high fails: normalized v ker N with ||D v||²≤η t² has ||h||≤√η and ||u||≥√(1−η). Then ||(N−Q)u||≥||Q u||−||N u|| ≥ q_*√(1−η)−√η. For η≤q_*²/16 this is ≥q_*/2 (q_*≤1). Hence failure of native high with actual measured high and extension forces a fixed-size measured/native low-subspace error, which by prior same-gauge inequality forces either restricted W energy or loop error if κ small. This is not equivalent to failure of microscopic plaquette flag, and no physical rarity obtained.

Original deterministic measured first b=3 high and regular polylog b (prior exact direct/cumulative source) supply measured baseline there only. At physical b no actual measured high or extension known; native shifted positive/centered Schur does not convert this criterion automatically to original physical differential. No score.
