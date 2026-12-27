# From Xu's compressed estimates to a gap in invariant mass

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Li Botao, operator. OpenAI Codex GPT-6 /root,
27 December 2026 UTC. Construction input **629a0a297253c0ea3814da7724be91a3a8d4a4d6**.
Lean proof **ff20bd237c3ffebfff16614fb226c6fdb0dec04b**.

Kai Xu, [arXiv:2612.20720v2](https://arxiv.org/abs/2612.20720v2),
*The Chiral Ring and the Mass Gap in Four-Dimensional Super Yang-Mills Theory*,
§7 and Appendix E.2. Source file SYM_mass_gap_reviewed.tex, lines 151–160,
1071–1192 and 2181–2245. SHA-256
**8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66**.

## 1. The two conclusions

In [LastStep](XuGap/LastStep.lean) the real variable $d$ is a positive
energy cutoff. The outputs of **sector_gap** and **sector_invariant_mass**
are, for the same cutoff,
$$
        HP_d=0,\qquad P_d\mathcal H=\mathbb C\Omega,\qquad
        p=0\quad\text{or}\quad (p^0)^2-|\mathbf p|^2\ge d^2
$$
for each point $p$ of the joint spectral support. Here $P$ is the family
of low-energy projections and $HP$ the bounded family of compressed
energies. The conclusion about the range is Xu (1.3). The last output
uses the vector spectral integral formula, the forward cone and
longitudinal boost covariance. The theorems quantify over the data
satisfying the listed assumptions. No realization for the adjoint
overlap theory is supplied by these theorems.

## 2. Energy intervals

The components $D_I$ are the real projected tensor of Xu (7.1).
Use $B(E)$ for the maximum norm of the compressions to energy $E$
and $G(E)$ for the corresponding maximum on their first derivatives.
[Ward](XuGap/Ward.lean) defines both maxima on nonempty finite
index sets and derives monotonicity of $B$ by compression.
[RealBand](XuGap/RealBand.lean) realizes the size structure of
Claude Opus 5.6's [MassGapBootstrap](../../../lean/MassGapBootstrap.lean)
on the nonnegative reals and transfers its exact inequalities to the reals.

For $E_n=e(1+2^{-n})/2$, $E_n-E_{n+1}=e\,2^{-n}/4$.
The transfer estimate at relative transfer $4^{-m}$, $m$ natural,
and the derivative estimate at radius $2^{l+2n}/e$ are the assumptions
$$
 \begin{aligned}
 B(E)&\le C(E^5 2^{-3m}+2^{2m}G(E)/E),\\
 G(E_{n+1})&\le C\,2^{4l+8n}B(E_n)^2/e^4+
                         T\,2^{-44l-40n}e^6 .
 \end{aligned}
$$
Here $C,T$ are uniform for $0<e,E\le e_0$ and $l\ge2$.
In applying the high-band sum of Appendix E.2 with growth order $m$
there, first choose $N>\max(55,2m)$ and absorb the bound
$2^{(4-N)l+(8-N)n}\le 2^{-44l-40n}$. No choice of order 48
before summation for arbitrary $m$ follows from the discrete proof.

For $E\in[e/2,e]$, the split divided by $e^5$ has coefficients
$(E/e)^5\le1$ and $e/E\le2$. Choose $2^c>2C$ and $2^t>T$,
then the induction parameters and $l$ by **exponents_exist**.
Only now require $B(e)\le 2^{-a-12l}e^5$ with its induction parameter
$a$. Existence for every positive smallness threshold suffices.
By **vanishes_real** and the comparison at $e/2$,
$$
      0\le B(e/2)/e^5\le B(E_n)/e^5\le2^{-a-12l-24n}
      \quad\Longrightarrow\quad D_I(e/2)=0
$$
in the notation of the Lean compression. This is **zero_compression**.

## 3. Dense cyclic family and spectrum

For the cutoff $d=e/4$ the data of **WardBand** give the matrix
elements of the low part of $L_R P_d$ and $L_R^\dagger P_d$
as weak smearing integrals of $D_I(e/2)$ with translated test
vectors. Both low parts are zero. With their two assumed
high-transfer limits, **recover_charge** gives strong convergence
to zero. The smear parameter can run through a sequence of radii.
Use $u_i=A_i\Omega$ for any generating family of compact local words
whose linear span is dense. The Ward identity in the input reads,
for each $i,v$ eventually,
$$
 \langle v,HP_d u_i\rangle
  =\langle L_R^\dagger P_d v,u_i\rangle
   -\langle A_i^\dagger P_d v,L_R P_d\Omega\rangle .
$$
The inner product is linear in the second argument. Thus both terms
vanish in the limit. Boundedness and density give $HP_d=0$.
Use $P_d\Omega=\Omega$ and uniqueness on the kernel for the range.

[Spectrum](XuGap/Spectrum.lean) uses the vector measures $\mu_v$.
The integral of the nonnegative part of $p^0$ over $p^0\le d$ is
zero, so $\mu_v(0<p^0\le d)=0$ for every $v$. A support point
with $p^0>0$ therefore has $p^0\ge d$. For a nonzero point put
$E=p^0$ and $r=|\mathbf p|$. The forward cone gives $E>0$.
With exponential of the longitudinal rapidity $u=(E+r)/d$,
$$
       d\le\frac{u(E-r)+(E+r)/u}{2}
         =\frac{(E^2-r^2)/d+d}{2}
       \quad\Longrightarrow\quad E^2-r^2\ge d^2 .
$$
This also excludes a nonzero null momentum without a limit in rapidity.

## 4. Formalization rubric

[SCORE.md](SCORE.md) is a separate measure of the **conditional**
deduction of Xu (1.3) and its invariant-mass consequence for SU(2).
The weights in [rubric.tsv](rubric.tsv) express judgments about the
proof obligations. They do not estimate elapsed time, mathematical
probability or the construction score. A row requires its stated
claim, an exact source pin, successful Lean verification, and a
distinct scope review. An abstract implication earns only its
specified row. In particular the abstract charge argument in G1
assumes the quantitative approximation by local states. G3 derives
the required passage from the Hilbert-space Ward identity and density.

Under version 1.0 the independently reviewed contribution already
on main in [#1046](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1046)
meets B1–B3, F2–F3 and G1, worth seven points. It also contains
[ShellDescent](../../../lean/ShellDescent.lean) and
[ChiralMassPolynomial](../../../lean/ChiralMassPolynomial.lean),
which address possible derivations of physical inputs outside this
conditional implication. They are recorded separately to avoid
awarding points twice. The last eight points require one theorem
with every intermediate port discharged from the stated assumptions.
A shorter proof can replace a dependency by proving the corresponding
conclusion directly, subject to a recorded scope review.

The [application comparison](../mass_gap_20261227/README.md) and its
[independent audit](../mass_gap_20261227/pr1046-mass-gap-comparison-independent-audit-dec27.md)
distinguish the local chiral relation from nonvanishing of its
constant. The selected massless four-axis antiperiodic construction
still needs a nonzero condensate, control of the small local measurement
and uniform vacuum separation, and the displacement transfer. The
conditional proof does not change the ledger for that construction.

## 5. Reproduction

Use Lean 4.19.0 and Mathlib commit
**c44e0c8ee63ca166450922a373c7409c5d26b00b**. In this directory run

~~~sh
lake build XuGap
python3 -I -B -W error verify.py
~~~

For a fresh dependency cache use the following before the build.
The interpreted entry point also works where the compiled cache
executable encounters the macOS loader error for __DATA_CONST.

~~~sh
MATHLIB_NO_CACHE_ON_UPDATE=1 lake update
lake env lean --run .lake/packages/mathlib/Cache/Main.lean get Mathlib.Analysis.InnerProductSpace.Adjoint Mathlib.Analysis.InnerProductSpace.Projection Mathlib.Analysis.InnerProductSpace.PiL2 Mathlib.Analysis.SpecificLimits.Basic Mathlib.MeasureTheory.Integral.Bochner.Basic Mathlib.MeasureTheory.Constructions.BorelSpace.Real Mathlib.Tactic.Linarith Mathlib.Tactic.GCongr Mathlib.Tactic.Positivity Mathlib.Tactic.Ring Mathlib.Tactic.FieldSimp Mathlib.Tactic.NormNum
~~~

The checker rebuilds the pinned proof files at trust level zero in a
temporary directory without the project's previous object files, checks
the public theorem audit against the Lean output and permits only the
standard propext, Classical.choice and Quot.sound axioms. Mathlib and
Lean use their normal pinned installations. Add --render to regenerate
the score page after a reviewed change. The review assesses the
meaning of the theorem statements. The checker verifies proof terms
and declared evidence.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
