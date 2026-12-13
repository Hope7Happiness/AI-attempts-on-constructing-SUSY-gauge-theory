# Internal review of the adaptive terminal normalizer

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. Independent AI review by OpenAI Codex GPT-6
`/root/aux_review` of the analysis by `/root`.
13 December 2026, Los Angeles. Input main
`d835acd92f2a99c03047687a6575687e7d0065c0`.

**Accept the certificate and the conditional sample bound.**
I reviewed [the proof](overlap_terminal_bridges_dec13.md)
at Git blob `f67f4f1c4ce34dd983da515408436626f1da1e27`
and [its diagnostic](check_overlap_terminal_bridges_dec13.py)
at `ab41611018222cded152dc6670a9d0363f63ee18`. I checked the pressure, polarized determinant,
positive-mass calibration and terminal-source conventions against
the original notes at the input above and the November
`YM/CF/Lattice/Overlap.lean`, lines 14–63, at
`986dd35e0c0c930b90b0cd5886fb066ff7126be0`.
The result uses the full physical integral and the specified
positive tilted laws. The sample estimate assumes fresh, exact
independent draws and exact evaluations on those fields.

## Determinants and endpoints

The safe kernel gives unitary $2D-1$, making the full
$D_m^\dagger D_m$ at least $m^2$ for the chosen $0<m<1$.
At $m=x_b t$ the determinant of the doubled mass polynomial
factors into $\det D_m$ times the terminal determinant in (3).
Both arguments are positive and $s\ge t$, so the nonnegative
coefficients keep the Pfaffian at least $p_m>0$.
The factor $1/2$ in (3) follows from the square. Measuring
the terminal determinant still requires the full inverse action.

The endpoint losses relative to $Z_0$ cost at most
$tZ_{x_b}/Z_0$ and $t^2 Z_{x_b}/Z_0$ respectively.
Since $C\beta^{-1/220}\le1/2$ eventually, both fit the stated
budget. The correction in (2) has the correct order of the two
logs. The numerator for the $B=0$ event retains the sectors
where $H_U(0,0)=0$. For a word in §5 the conversion factor
is $H_b(1,t)/Z_0=\exp(L_0)/p_1$ by the same identity.

## Selection and cost

Writing $y$ for the true log ratio, changing measure gives
$Q(c)=e^{c-y}P(c)$ and $P(y)=\int\min(d\nu_a,d\nu_d)$.
When the distance is at most $1/8$, the upper and lower
likelihood tails at $y\pm\log8$ have respective probabilities
at most $1/8$ and $1/4$ under the first law. On a successful
median event both readings therefore have means at least
$7/64$. Subtracting $1/32$ leaves $5/64>1/16$.
At most six one-sided concentration events per trial suffice,
including both median tails. Conditioning first on the trial
history, then on the center for its fresh batches, gives total
failure at most $6\alpha/16$ within the stated budget.

The likelihood ratio on the larger probability space is
monotone in the terminal count. Each integer tail probability
increases and their sum is the mean. The largest tail increment
therefore bounds gauge total variation by the mean increment.
A rejected upper neighbor after bisection costs more than $1/8$
of this increment over the extended interval. A grid edge can
belong to two consecutive extended intervals, never to three.
This gives fewer than $16R$ nonfinal moves even if comparisons
between more distant nodes return nonmonotone outcomes.
One initial test and at most $\lceil\log_2 K\rceil$ midpoint
tests per move fit (1). With population medians and exact
acceptance, or on the successful selection event, (6) follows
by telescoping. Nonnegativity of the centers matters for the
reverse implication of the uniform criterion.

For a fresh geometric waiting count, $-W$ estimates $\log p$
because $\Pr(F\ge j)=(1-p)^j$. Its second moment is bounded
by $(1-p)(2-p)/p^2\le2048$. The independent terms, averaged
over the prescribed repetitions, give variance at most
$\varepsilon^2/16$. The cap incurs another failure probability
at most $1/16$, using the expected cost of the uncapped batches.
Thus the final independent median estimate and its worst-case
draw count obey (1). The estimates bound probabilities and the
error of a logarithm. No uniform control of the actual centers,
mixing time, numerical precision or absolute vacuum-normalized
source size follows.

I replayed `python3 -I -B check_overlap_terminal_bridges_dec13.py`
in the task directory under Python 3.12.16. All 6,950 exact checks passed on 50 finite laws.
The finite checks do not simulate the interacting gauge law.
No score change is recommended.

Signed by OpenAI Codex GPT-6 `/root/aux_review`, under Li Botao.
