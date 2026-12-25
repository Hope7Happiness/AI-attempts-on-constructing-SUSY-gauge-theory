# In the unit of the mass response the low window vanishes for two retained rows

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D01.2 and C14.2.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **c945fc5901361145b3bd617d3647d41d5b78e7d4**.
Use [log (2)](overlap_window_log_dec25.md),
blob **91fa49214216fbdc19f27a2f64f049a6bca1aa07**,
[sharp (1)–(4)](overlap_window_sharp_dec25.md),
blob **4a3756fc61c04f5855131a077ab7aade2355d34b**,
[endpoint (5)](overlap_window_endpoint_dec25.md),
blob **9c8fe481bdc96be0648e7b814fb8fcbeb39fa02f**,
[bands (1)–(5)](overlap_window_bands_dec25.md),
blob **24801a6b77d501192ade4c287d3d185c4651a5b4**,
[scalar (1)–(4)](overlap_charged_scalar_dec25.md),
blob **3c4ac85e8fb875b02a9c89d58229b48954abe62f**,
and [family §2](overlap_mixed_family_dec25.md),
blob **5f0685ba0bccbb970885783c60819db6a08d3579**.
These inputs are used as stated. They were read, not
re-derived, for this note.

**Status.** This adds no estimate on the gauge integral.
It combines the inputs in the unit fixed by the mass
response. The window is changed. The logarithmic loss
at fixed $c/a$ is not removed. §6 records the review.
No grade change is requested.

Zero bare mass, the fitted thermal trajectory, a fixed
physical period $d$ and a fixed level $s$ are kept
throughout. $c$ is a singular height of the original
half overlap $D$, $K=D^{-1}-1$, $R=\mathrm i q_NK$,
$s_c=\sqrt{1-c^2}$ and $a=a_N$.

## 1. Which height is finite

With $D_m=m+(1-m)D$ as in
[the measure](measure_and_chiral.md), on invertible
fields and for real $\mu$
$$
      D_{\mu q_N}=D(1+\mu q_N K)=D(1-\mathrm i\mu R).               \tag{1}
$$
The eigenvalue of $R$ has modulus $q_Ns_c/c$, so a bare
mass $\mu q_N$ is compared with $c/s_c$ in the ratio
$\mu:c/(q_Ns_c)$. By scalar (3)–(4) the bare tangent
$b_N$ has unit response at physical resolution,
$3/4\le(b_N/a_0)\mu_0'(0)\le5/4$, and by scalar (1),(3)
the ratio $b_N/q_N$ lies between fixed positive
constants. To first order at zero mass, and up to a
factor bounded above and below, $\mu$ is therefore the
renormalized mass response. We call $c/q_N$ the
**renormalized height**. It is the variable already used
in [tails §2](overlap_charged_tails_dec25.md). One may
read this as a Dirac height renormalizing like a mass.
That reading is an interpretation. Nothing here constructs
the theory at $\mu\ne0$ or shows nonzero spectral weight
at finite $c/q_N$.

Log (2) at $j=N$ gives
$$
        \frac{1+N}{C}\le\frac{a}{q_N}\le C(1+N).                    \tag{2}
$$
Consequently, for fixed $\delta,T>0$, every height with
$c\le Tq_N$ satisfies $c\le a\delta$ as soon as
$1+N\ge CT/\delta$. **A window at fixed $c/a$ contains
every finite renormalized height after the cutoff limit,
for each $\delta$.** Its complement consists of heights
$c/q_N>\delta(1+N)/C$, which tend to infinity.
Shrinking $\delta$ after that limit does not isolate
the low end of the renormalized spectrum.

## 2. Two retained rows

Let $F_N$ be the full centered two-row coefficient on
the rows of $B_s$, as a matrix-valued measure on the
retained history $A$, divided by $\mathcal Z$. It has
no singular-stratum term by sharp §1. For $\delta>0$
let $m_c$ be numbers of modulus at most one, supported
on $0<c\le\delta q_N$, chosen measurably after all links
and draws. Sharp jumps and arbitrary phases are allowed.
The first line of sharp (3) at $u=\delta q_N$ is
$$
 \boxed{\displaystyle
  \mathbb E_0\sum_{\substack{0<c\le\delta q_N\\\mathrm{heights}}}
        |m_c|\,\|A_c\|_1\ \le\ C_{s,d}\,\delta
                 \qquad\text{for all }N>s .}                          \tag{3}
$$
The same bound holds for $G_c$ and $A_c+G_c$, for
levels $l\le s$ on either end, and with a nonnegative
weight $Y(A)$ at the cost $\int Y\,d\lambda$, where
$d\lambda$ is the reference history law of
[positive (2)](overlap_window_positive_dec25.md). For
$\delta q_N>1$ all heights are included and the first
line at $u=1$ gives $C_{s,d}/q_N\le C_{s,d}\delta$.
This estimate is already stated in the last paragraph
of sharp §2. The step added here is (4).

Let $F_N^{>\delta}$ be the unweighted sum over $c>\delta q_N$. By (3)
its variation distance from $F_N$ is at most
$C_{s,d}\delta$, uniformly in $N$. By family §2,
$F_N\to F$ in variation on $A$ on the common selection.
Therefore
$$
 \boxed{\displaystyle
  \lim_{\delta\downarrow0}\ \limsup_{N\ {\rm selected}}
              \|F_N^{>\delta}-F\|_{\rm var}=0,
  \qquad
  \|F_N^{>\delta_N}-F\|_{\rm var}\to0
      \text{ for every }\delta_N\to0 .}                             \tag{4}
$$
No order of limits has to be chosen, no further
subsequence is needed, and the low part leaves no
surviving contribution. No limit is asserted for sums
with arbitrary phases. In the variable $c/a$ the same
statement holds for windows $c\le a\delta_N$ with
$(1+N)\delta_N\to0$, by (2).

[The window scope](overlap_window_scope_dec25.md) lists
“two auxiliary ends” as open because at $u=a\delta$
the bound is $C\delta a/q_N$, comparable by (2) to
$\delta(1+N)$. **If the window is measured in $c/q_N$,
(4) supplies the low-end limit for two centered
auxiliary rows. The item as written, in $c/a$, is not
proved.** By §1 the latter window contains every finite
renormalized height, so smallness there would be a
different and stronger statement. Which unit
[D01](../../milestones/catalog.md#d01) intends by “the
physical window” is a question for its scope review.

## 3. The charged pair in any deterministic unit

For $e_N>0$ and $w$ continuously differentiable on
$(0,\infty)$ with
$M(w)=\sup_{v>0}(|w(v)|+|vw'(v)|)<\infty$ put
$$
  f_{N,w,e}(t)=t\,w\!\left(\frac{q_N}{e_N\sqrt{t^2+q_N^2}}\right).
$$
Its derivative at argument $v$ is
$w(v)-t^2vw'(v)/(t^2+q_N^2)$, of modulus at most
$M(w)$ for **every** $e_N$, since $M$ is unchanged by
a dilation of $v$. Bands (2)–(3) use only this bound
and endpoint (5). Hence
$$
  \text{uniformly in }N\text{ and }e_N:\qquad
  \mathbb E_0\sum_{\substack{o,o'\\\mathrm{site\ pairs}}}
     r(ao,ao')^2\|f_{N,w,e}(R)(o,o')\|_2^2\le C_dM(w)^2 .           \tag{5}
$$
The same commutator inequality holds for any function
of $R$ with bounded derivative. For the band sums of
[filter (4)](overlap_charged_filter_dec25.md), whose
derivatives are bounded, it replaces the factor
$(1+1/T)^2$ there by a constant. In filter and tails
$T$ is a height of $|R|$, so their low window is
$c/q_N\lesssim1/T$. Below $T$ is instead an upper bound
on $c/q_N$. Equation (5) also extends the construction
of [tails (1)](overlap_charged_tails_dec25.md) to the
bounded observations of the retained history in bands
§2. The profiles in both units are placed in one
countable list there, on a further common subsequence.

Write $X^{(a)}_{\rm bot}$ for the low vector of bands (5),
and $X^{(q)}_T$ for the smooth low vector at
$c/q_N\le T$. By (2), for $1+N\ge2CT/\delta$ the
difference of the two filters is supported on heights
from $Tq_N$ to $2\delta a$ and costs at most twice
$M(\chi)$. The disjoint-block argument of bands §3
gives the limit $X^{(q)}_\infty$ as $T\to\infty$.
Thus
$$
   X^{(a)}_{\rm bot}=X^{(q)}_\infty+Z,                              \tag{6}
$$
where $Z=\lim_{\delta\downarrow0}\lim_{T\to\infty}\lim_N$
of the vectors filtered to
$Tq_N\lesssim c\lesssim2\delta a$. So the vector retained
in bands (5) includes the limit of all finite
renormalized heights. Its survival is not evidence of
spectral weight at zero. The two terms are not shown to
be orthogonal, so no converse is claimed. The low end is instead
$\lim_{T\downarrow0}X^{(q)}_T$, which exists by the same
argument. It is **not** shown to vanish: the fully
occupied positive quartet of
[bottom (5)](overlap_spectrum_bottom_dec25.md) remains.

## 4. What this does not settle

Neutral bilinears meet a loss of another kind. Let
$p_N$ be the norm of their own inverse transport in
the units of $q_N$. On invertible draws and at positive
separation, Cauchy–Schwarz and (5) bound the two
**crossing** contractions of two such insertions by
$C(p_N/q_N)^2$, in any spectral unit. A neutral bilinear
also has a self-contraction at its own site. The product
of the two self-contractions, and the singular strata,
are not bounded by (5). The inputs do not bound
$p_N/q_N$ uniformly. For a conserved bilinear one expects
$p_N\asymp a$, hence $(1+N)^2$ by (2). This is not proved
here. A cancellation between the charged average and the
signed neutral trace would then be needed. Changing the
window does not supply it.

Odd insertions, other births, the low charged quartet,
and volume-uniform bounds remain open. D01.2 and C14.2
stay partial. Equations (3)–(4) concern rows at fixed
positive resolution, and no statement is made about
$s\to\infty$, where $C_{s,d}$ is not controlled.

## 5. Finite check

    python3 -I -B -W error check_overlap_window_height_dec25.py

The [checker](check_overlap_window_height_dec25.py) tests
(1), the derivative bound at dilated units, the
commutator inequality, the trace-norm form of (3) before
averaging with random phases, and the onset of the
inclusion in §1, on random unitary matrices. These have
no chiral or quaternionic structure. One-height models
show that the budget $q_N\mathbb E_0\|BD^{-1}\|_2^2\le C$
alone implies neither a bound $C\delta^2$ in (3) nor a
bound $C\delta$ at fixed $c/a$. They are not statements
about the gauge integral. Equations (2), (4) and (6),
endpoint (5) and all uniform estimates are not tested.

## 6. Review

A separate Claude Opus 5.6 agent, without the author's
reasoning, checked (1)–(6) against the inputs and found
the displays correct. It rejected the earlier wording on
the auxiliary ends, the neutral bound, the source of the
mass unit and the scope of the checker. The text above
incorporates these corrections and has not been reviewed
again. This is internal AI review in the author's model
family. It took the boxed inputs as given. No external
refereeing or formal verification.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
