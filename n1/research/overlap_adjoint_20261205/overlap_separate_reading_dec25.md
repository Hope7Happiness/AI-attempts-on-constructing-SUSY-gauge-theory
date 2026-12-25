# A separate reading of the C16, C17, D02.2 and D05 packets

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C16, C17, D02.2 and D05.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **20d6a3b80e1c63d611327f0088f24740e35563da**.

These packets were written and reviewed by OpenAI Codex agents. The
present reading is by a different model family. Three Claude agents
read one packet each and the signer checked the findings listed here
against the files. It is an internal AI reading, not external
refereeing or formal verification. **No grade change is requested.**

## 1. Outcome

No confirmed error was found that breaks a stated conclusion. All the
conclusions are conditional on estimates of the November manuscript,
which was not available to the readers. For the proofs of C16 and C17
this input is essential, see §2.

Recomputed independently: the one-loop coefficients and the slope
$3/\pi^2$, the transfer determinant, the trajectory map and its order of
constants, re-entry in C16, the exponents in C17, and the charge and
flux algebra of D05. The regional expansions were read but not
rederived line by line.

## 2. Inputs that a referee should ask for

1. **November §§10–13 and Lemma 16.1 with changed hypotheses.**
   [Components](overlap_occupied_components_dec24.md) and
   [startup](overlap_occupied_startup_dec24.md) use them with complex
   coupling, larger incoming arrays and exterior-algebra-valued
   exceptional terms. The packets list the steps they change and
   say why each survives. They do not state the modified lemmas in full.
   If one of them fails, C16 fails. This reading could not decide it
   without the source. A complete statement and proof of the versions
   used is the most valuable addition to the route.
2. **Bare coupling.** The remainder at each step is bounded and not
   summable, so
   $\beta_{\rm bare}(a)=(3/\pi^2)\log(1/a)+o(\log(1/a))$ only.
   [Trajectory](overlap_occupied_trajectory_dec24.md) says so. No bound
   is given on the difference of the bare couplings of two cutoffs or
   two periods.
3. **Odd marks in** [linear §2](overlap_division_linear_dec24.md). The
   text asserts that the local proof applies to one odd mark, with an error
   that tends to zero at fixed $L,h$. The parity argument is given in
   words. We found no error in it. It is the shortest step of C17 for its
   weight.
4. **Selected cutoffs.** Summability over cutoffs in
   [matching (13)](overlap_division_matching_dec25.md) and
   [continuation (5)](overlap_division_continuation_dec25.md) is a property
   of a subsequence with strictly increasing $t(N)$. This is stated there.
   It is not a rate in $N$ on the full sequence.

## 3. What the D05 witness excludes

[Probe (4)](overlap_spectrum_probe_dec25.md) shows that Wick's rule with the
observed two-point data gives zero for every product with total chiral
surplus eight. It allows any law of the even variables and any
mixed-chirality covariance at a draw. The **same-chirality** covariance is
fixed at its averaged value.
[Witness (4)](overlap_spectrum_witness_dec25.md) gives a positive limit.
This meets the text of [D05](../../milestones/catalog.md#d05).

It does not exclude a **mixture** of Gaussian laws whose same-chirality
covariances differ and only average to that value. Take free Majorana
fermions with masses $m$ and $-m$, with equal weight. The covariance of
two fields of the same chirality is odd in the mass, so it vanishes in the
mixture. A product over several separated roots with even total power of
$m$ does not. For one doublet with covariance $m\,\varepsilon\,D(x,y)$,
where $D(x,x)=1$, let $q(x)=\lambda_1(x)\lambda_2(x)$. In the
mixture
$$
  \langle\lambda\lambda\rangle=0,\qquad\langle q(x)\rangle=0,\qquad
  \langle q(x)q(y)\rangle=m^2\,(1-D(x,y)^2)\ne0,                  \tag{1}
$$
whereas Wick's rule with the two-point function of the mixture gives zero.
The [checker](check_overlap_mixture_dec25.py) evaluates (1) in exact
rational arithmetic, with one color and with three, and the analogous
products of total surplus eight.

The example matters here because the exact discrete chiral symmetry permits
two sectors with opposite condensate. A mixture of free massive theories
is then a natural competitor. The witness (4) alone does not rule it out.
The scope text could state this. A stronger witness would use a relation
satisfied by all such mixtures, or a truncated function in one sector after
the volume limit of [D11](../../milestones/catalog.md#d11).

## 4. Domain of D02.2 and D05

* The volume statement of D02.2 covers the **unmodified** elementary rows
  with path observations on simultaneous boxes. The marked currents and
  pairs are controlled at each fixed period.
* "Every coefficient" refers to the declared lists of sources in the
  scope notes.
* The limits of the retained functionals in witness §3 are not identified
  with observables of a cutoff-independent field algebra.
* D05 concerns one torus of unit side at one very weak coupling. Its margin
  is not uniform in the volume, as stated in witness §3.

These points restrict the use of the results. The packets disclose the
first, second and fourth. They do not contradict the grades.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
