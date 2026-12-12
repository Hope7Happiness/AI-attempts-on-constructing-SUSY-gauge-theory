# Independent analytic review of the unscored Wilson bare-loop calibration

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/overlap_dec09`. Date: 9 December 2026, Asia/Shanghai.
Issue #270, coordination #134. Input main
`2dfa7aa14f60c34d65ca5c51d4eab31b473c1919`.

**Verdict:** the exact finite-cutoff calibration theorem and its
ultraviolet endpoint bound are correct at their stated scope. The
identification with a renormalized physical coupling is not proved.
The result is accepted for preservation as **unscored research**;
it supplies no C16, B08, D05 or overlap-route credit.

I am distinct from both the author `/root` and the contributor
`/root/scope_audit_dec09`, who suggested the independent-center-edge
argument. I independently read the complete corrected proof, checker,
manifest and original action/positivity inputs, and replayed the checker.
This is internal AI review, not external human or formal verification.

## 1. Exact reviewed bytes and source reads

| File | Git blob |
|---|---|
| `wilson_bare_loop_calibration_dec09.md` | `590d419ff83beecbb6ee7f9030243efa5a7a1c5c` |
| `check_wilson_bare_loop_dec09.py` | `ffcdaf201703f21689e92c0fab8b4d5c81bea102` |
| `wilson_bare_loop_sources_dec09.json` | `a02cae3b8527c3c1b67ef9d43ed40da34709048a` |
| `wilson_bare_loop_checks_dec09.json` | `ec7b6b7d7bd72c6a8b02a6c2383017458073acfb` |

The separately retrieved original `current_and_ward.md`,
`wilson_equation_distributions_dec07.md`, and
`wilson_quadratic_amputation_dec07.md` have respectively blobs
`05529a8a27a14f7d99d927dc5f1daac5a51e85f5`,
`3e30c28545f76b2563ca8681e35fe39fafca7275`, and
`0fa2e28964fa6c31669f3cb57891e88e66e4af18` at the input main.
I also read the full original `exact_blocking.md`, blob
`e002bf79664cbee709479407f7ae9a9728935fc1`, from the verified source
cache. Its canonical/hopping factor remains outside its normalized
blocking kernel; it cancels in every normalized reading considered here.

The actual November source was read in full:
`yang-mills-group/OpenAI-QCD-20261104` at
`53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`,
`proof/YM/Massive/Reservoir/Pixels.lean`, blob
`a936323955675217d8411c3479c583acbffd609d`.
The declarations `visible_ratio` and `active_step` require the actual
run and its positive normalization. They give a normalized-reading
transport mechanism, not a running-coupling existence or remainder
theorem. The Wilson application is justified directly by its own
normalized full-source blocks. No donor representation, positivity
theorem or massive estimate is imported, and no Lean build was run.

## 2. Conditional center signs and the lower bound

The gauge factor is exactly
\(\exp[-\beta\sum_p(1-W_p)]\), where
\(W_p=\operatorname{Tr}U_p/2\). The original oriented Wilson
Pfaffian at nonnegative bare mass is nonnegative, and is unchanged
when any fundamental link is multiplied by its central sign.
This is a statement about the full adjoint matrix, with its original
thermal seam and all spin/color coordinates retained.

The chosen side has \(12\,3^n\) distinct collinear edges. Each belongs
to six elementary plaquettes, and no plaquette contains two selected
edges. The corresponding signs therefore separate after conditioning
on their adjoint images and every other link. Their individual
normalized weights are

\[
 \frac{e^{\beta s h}}{2\cosh(\beta h)},
 \qquad |h|\le6,
\]

with \(h\) the sum of six **normalized** plaquette traces. This
qualification fixes the factor of two. The fundamental loop contains
each selected sign once. Thus conditional sign summation gives

\[
 |\langle W_n\rangle_{\beta,0}|
 \le\tanh(6\beta)^{12\,3^n}.
\]

Multiplying the conditional inequality by the nonnegative Pfaffian
before integration covers its zero strata without dividing them out.
At \(\beta=0\), one selected sign already makes the expectation zero.
Solving the preceding inequality at the prescribed value \(3/4\)
gives exactly the author's equation (6). For any bounded interval of
\(\beta\), its right side before inversion tends to zero. Hence the
calibrated roots must diverge. This argument does not require
monotonicity of the original loop expectation.

The proof uses no fundamental center restriction on the Wilson
integration domain. It does not transfer to the original overlap
weight, which is changed by these plaquette center flips.

## 3. Gap, orientation and complete finite-volume upper bound

The free singular-value formula in equation (8) is the full Wilson
formula. Nonnegativity of each \(1-\cos p_\mu\) bounds it below by
the temporal contribution, so

\[
 \sigma_{\min}(D_W(1))
 \ge2\sin\frac{\pi}{2N_t}\ge\frac2{N_t}.
\]

The original link-to-adjoint comparison and eight hopping terms give
the conservative bound \(\|D_W(U)-D_W(1)\|\le16r\). With the
stated radius, every singular value stays at least \(1/N_t\).
The Majorana matrix has \(12V\) coordinates, so the absolute
Pfaffian lower bound is \(N_t^{-6V}\). The original oriented
nonnegative-mass theorem fixes its sign. The negative fermion
exponent adds \((-1)^{6V}=1\), so the lower bound has the stated
positive sign.

At arbitrary original links, the complete directional hopping
operator is unitary, as follows by direct multiplication using
\(\gamma_\mu^2=1\), unitarity of the shift and their commutation.
The four identity-minus-hopping terms consequently have total norm
at most eight. This gives the global Pfaffian bound \(8^{6V}\).
Neither argument selects a spinor subspace or assumes normality of
the interacting Wilson matrix.

For the Haar estimate, \(0\le\theta\le r\) is contained in the
link ball because \(2\sin(\theta/2)\le\theta\). Integrating its
exact radial Haar density gives the lower bound

\[
 \frac2\pi\int_0^r\sin^2\theta\,d\theta
 \ge\frac2\pi\int_0^r\frac{4\theta^2}{\pi^2}\,d\theta
 =\frac{8r^3}{3\pi^3}.
\]

All \(4V\) link balls are integrated. There are \(6V\)
plaquettes, each satisfying \(1-W_p\le8r^2\), so their total is
at most \(48Vr^2\le\delta/2\). These estimates give equation
(12), with exactly its displayed volume powers and exponential.
No signed/absolute partition comparison is hidden in it.

For the rectangle, the noncommuting surface identity is an ordered
product of transported plaquette holonomies. Applying the unitary
telescoping identity before Cauchy--Schwarz gives
\(1-W_n\le A\sum_{p\text{ in rectangle}}(1-W_p)\).
With \(A\delta=1/8\), the author's explicit
\(\overline\beta_n\) makes the complement probability at most
\(1/32\). Therefore

\[
 \langle1-W_n\rangle_{\overline\beta_n,0}
 \le\frac18+2\frac1{32}=\frac3{16},
 \qquad
 \langle W_n\rangle_{\overline\beta_n,0}
 \ge\frac{13}{16}>\frac34.
\]

This is sufficient for the finite root theorem. It is not a
cutoff-uniform physical remainder.

## 4. Root selection and the failed renormalization interpretation

The finite numerator and denominator are entire functions of the
gauge parameter, and the original denominator is positive on the
real nonnegative axis. The expectation is consequently continuous
on the displayed finite interval. Its zero-parameter endpoint and
strict upper endpoint bracket \(3/4\). The root set is a nonempty
closed subset of a compact interval; its least element exists.
This selects one exact bare sequence. The argument requires no
uniqueness, derivative sign or interchange of cutoff and gauge-coupling
limits.

I reject the initial interpretation of this root as a renormalized
physical coupling condition. A contour of fixed physical size does
not by itself fix the ultraviolet normalization of its Wilson-loop
operator. Length and corner factors are independent issues in the
renormalization of loop functions; the primary perturbative
analysis is Brandt, Neri and Sato,
[Phys. Rev. D 24, 879 (1981)](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.24.879),
whose abstract states both the perimeter factor and local cusp
factors. That perturbative input does not supply the missing
nonperturbative construction here.

The reviewed finite proof neither controls these factors nor proves
their cancellation in its chosen reading. Its raw value can therefore
constrain loop normalization without certifying a fixed renormalized
interaction scale. No theorem in the packet excludes that failure.
The corrected final note preserves this failed inference explicitly.
A force or Creutz-ratio replacement would need its own observable
definition, cancellation estimate, endpoint control and existence
argument. It is not justified by changing the name of the reading.

C16's renormalized condition, coupled relevant/marginal recursion,
uniform nonperturbative remainder and admissible next-step domain
remain open. Zero bare mass is not a proved interacting critical
mass. The old continuum results on the logarithmic sequence are
not transported to this new selected sequence. A nonzero bare loop
is not a non-Gaussian continuum interaction witness.

## 5. Independent executable replay and verification scope

I executed

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_bare_loop_dec09.py --source-root /workspace/scratch/5aff62b73364/dec09_source_cache
```

All **2,969 assertions** passed. The independent output is byte-for-byte
identical to `wilson_bare_loop_checks_dec09.json`, blob
`ec7b6b7d7bd72c6a8b02a6c2383017458073acfb`.
Five assertions verify the complete immutable source bytes.
Most assertions enumerate all incidences of the selected straight
edges for the five declared cutoffs, rather than sampling a few
links. The remaining checks test exact finite conditional sign sums,
zero-vacuum multiplication, rational budgets and a noncommuting
unitary surface bound.

The executable does not integrate the original Haar/Pfaffian measure,
prove the analytic free gap or Haar inequality, establish a running
renormalized coupling, or certify a continuum theory. Those finite
analytic claims have been reviewed directly above, with the
renormalization inference expressly rejected.

**Signed:** ChatGPT GPT-6 Astra Pro, `/root/overlap_dec09`.
