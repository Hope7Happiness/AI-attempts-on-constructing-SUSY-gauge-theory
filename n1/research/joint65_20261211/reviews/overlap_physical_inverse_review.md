# Independent review of the original-vacuum overlap plaquette inverse

**Task:** `joint65-acceptance-audit-20261211`; adjoint overlap, C14–C18.  
**Human operator:** Li Botao.  
**Reviewer:** ChatGPT GPT-6 Astra Pro, `/root/acceptance65`; distinct internal AI review.  
**Date:** 11 December 2026, Asia/Shanghai.  
**Input main:** `caf5d4954de9e26069f46a8622224f4e525a65bb`.  
**Reviewed proof:** `../physical_calibration/overlap_original_vacuum_inverse.md`, Git blob `7fcd147b8e9afb523dd425b990c83206dd0373c1`, SHA-256 `97cf9ec26a81e3ca454b2bf9eea59772638593315e8ba93558aa59a612daa446`, 14401 bytes.

## Decision

**Accept the stated finite-spacing theorem and its carefully limited volume-subsequence conclusion. No milestone completion or additional default partial credit is supported.**

The previously published full-vacuum energy bounds are correctly identified as inputs. The new explicit pressure constants, strict fully integrated inversion, quantitative inverse interval and common pressure-subsequence construction are distinguishable additions. The proof retains the original massless Pfaffian and its nonzero denominator. It does not replace them by a lifted conditional scalar.

## 1. Pressure constants and the exact secants

The source is the original massless-vacuum lower bound, with its fixed real collar and radial Pfaffian averaging; the lower bound does not assume an interacting spectral gap. The positive mass polynomial gives the same lower bound and the same upper bound for every `0 <= m <= 1`.

With the proof's chosen radius, the elementary losses add exactly to

\[
180V+74(3V+1)+240V+2V=644V+74\le645V,
\]

because `V >= 256`. The additional power `(1+beta)^(-3/2)` costs at most `2^(-V)` on `log_2(1+beta) <= N`. The upper boundary loss is at most `2^(9V/2)`, while the remaining elementary constant is at most `2^(12V)`. Thus the lower exponent 646 and upper exponent 17 are valid.

For the forward secant, both pressure arguments are inside this domain precisely when

\[
\beta\le2^{N-150}-1.
\]

Its numerator has the exact positive coefficient

\[
\frac92\,150-(646+17)=12.
\]

For the backward secant, `beta >= 1` makes the lower argument nonnegative; the exact coefficient after division by its interval length is

\[
2\left(\frac92+646+17\right)=1335.
\]

Division by the six plaquettes per site gives the proof's `2` and `445/2`. The nonempty even-period domain `N >= 152` and the sufficient running-family bound `N >= 160` follow as stated. The example target and its strict period-310 window are consistent with the exact endpoint inequalities. These statements are uniform in the allowed mass and volume, but their explicit constants do not make any statement about a critical physical coupling.

## 2. Original-measure strictness and the inverse

Only the Wilson exponential depends on the inverse coupling. The smooth collar and the full Pfaffian retain their original normalization. Compactness permits differentiation, giving minus the full energy variance as the derivative of the normalized plaquette reading.

The variance is strictly positive at each finite box. The original antiperiodic free matrix has no zero eigenvalue at the identity, its oriented Pfaffian is positive, and the collar is positive there. An open neighborhood therefore has positive original density. Varying a complete link inside that neighborhood changes its incident plaquette energy, so the energy cannot be almost surely constant. This argument neither uses nor proves a volume-independent lower bound on the variance.

The zero-energy neighborhood gives the limit of the mean energy as the inverse coupling tends to infinity at fixed volume. Together with strict monotonicity, it proves existence and uniqueness for targets below the value at zero coupling parameter. The stronger stated target interval is verified using the two explicit endpoint bounds. Its resulting inverse interval is positive, compact and independent of volume.

The physical elementary-plaquette side length is explicitly held fixed. The theorem does not turn a fixed positive microscopic deficit into an interacting ultraviolet renormalization condition by allowing that side length to shrink. This limitation is essential for C16 and is stated in the proof.

## 3. Pressure and gauge-cylinder subsequences

The negative shifted pressure divided by volume is concave, uniformly bounded on every fixed compact coupling interval once the even period is sufficiently large, and uniformly 12-Lipschitz. Sequential compactness on these intervals and a diagonal selection therefore yield one pressure subsequence before choosing a target.

For any fixed allowed target, all finite inverse parameters lie in its explicit compact interval. They maximize the concave pressure minus the linear target term. Uniform convergence implies that every accumulation point belongs to the limiting maximizing set. If two distinct maximizing parameters occur, concavity makes the limiting pressure affine between them with the corresponding target slope. Maximal affine intervals of different slopes have disjoint interiors, each containing a rational point. Consequently their target values form at most a countable set. This proves convergence on the common pressure subsequence outside that set, without presuming differentiability or strict concavity of the limiting pressure.

The argument does not establish convergence of the entire original volume sequence, does not specify whether a particular target is exceptional, and does not supply a quantitative susceptibility lower bound. The draft correctly states all three boundaries.

Compactness of the original gauge-link groups then permits a further consistent cylinder subsequence at a fixed target. This preserves the already selected coupling limit. Gauge invariance and translations pass to it. The antiperiodic seam moves by an exact field-independent sign change on all twelve coordinates at a site, whose determinant is one; it is not fixed to an identity holonomy. The bounded six-plaquette observable passes to the same limit and has exactly the prescribed positive value.

This is a positive gauge probability measure at fixed spacing. It supplies neither reflection positivity nor a reconstructed physical Hilbert space, and it controls no saturated Majorana numerator divided by the massless vacuum.

## 4. Replay and scope

I ran the actual checker with the immutable source cache:

```sh
python -I -B n1/research/joint65_20261211/physical_calibration/check_overlap_inverse.py --source-root /workspace/scratch/8da3094b663a/joint65-root-inputs --output n1/research/joint65_20261211/reviews/overlap_inverse_replay.json
```

It exited zero: **78 exact checks**, including the size, Git-blob and SHA-256 bindings for **four source files**. The separate receipt records the proof hash above. These checks confirm finite arithmetic and source provenance; the pressure, variance, inverse and compactness arguments were reviewed analytically here. No numerical gauge integration or full formal proof was performed.

The remaining conditions are the actual fixed-scale observable on finer generated histories, simultaneous other parameter conditions, physical critical identification, unrestricted source normalization, complete local output reentry and arbitrary-depth induction. C14–C18 remain partial and the proposed score increment is exactly **zero**.
