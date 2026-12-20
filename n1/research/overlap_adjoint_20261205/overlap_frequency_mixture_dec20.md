# A loss below one time slice in the full massless normalization

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **636eb0ba69d9adade88a89735a2345bf0ca535f5**.
Use the [frequency conventions](overlap_frequency_gauge_dec20.md)
and [thermal bounds](overlap_frequency_pressure_dec20.md) at
**27f9e88f2236f5fc7bf08937c7319d79e1fe7f54**.

Use [comparison of ends (1)–(3)](overlap_frequency_ends_dec20.md)
and [relative determinant (1)–(2)](overlap_frequency_relative_dec20.md)
at **2f3df8df4c7f0b3a50b2b5a7c68aebb6269e2818**.
Let $A=N^3$, $\tau=\beta^{-1/15}$ and $d=\lceil\tau^{-2}\rceil$.
Keep $\beta\le N$ above a sufficiently large absolute constant,
even spatial side $N$, and even thermal time period $n=2k$
with $k\ge2d+2$. Use all original links, the smooth gauge
factors, the antiperiodic temporal spin and the positive
single adjoint Majorana power. At every
$t\ge C_1 n(1+\log N)$,
$$
 \boxed{\displaystyle
       0\le\log\frac{\widehat Z_{n,e^{-t}}}{\widehat Z_{n,0}}
                        \le C A\tau(1+\log(1/\tau)).}               \tag{1}
$$
In particular the unshifted ratio is identical. The proof
keeps the gauge product on the cuts in the two integrals
with its **same** normalization.

## 1. An exact nonnegative splitting of the crossing weights

Use the endpoint gauge rotation of [link §1](overlap_cut_observation_dec19.md)
to set both arrays of crossing links to identity. The internal
Haar coordinates on the two halves $X,Y$ are still integrated
independently before inserting the weights. Pull the second
half back by reflection. For each of the $6A$ tangential
link positions on the two cuts, let $U,V$ be its two
corresponding spatial links. Its shifted crossing weight is
$w(UV^{-1})e^{-\beta\|U-V\|^2/2}$ up to conjugation or
inversion. Identify a fundamental link with its unit real
quaternion, so the chord here is Euclidean distance in
$\mathbb R^4$. Use one auxiliary $G\in SU(2)$ with probability
Haar measure and $y\in\mathbb R^4$ with measure
$(2\beta/\pi)^2\,d^4 y$ per position. With the original bump
$f$ of [gauge weight §1](gauge_weight.md), the factor equals
$$
 \int f(U^{-1}G)e^{-\beta\|U-y\|^2}
       f(V^{-1}G)e^{-\beta\|V-y\|^2}\,
                       dG\,(2\beta/\pi)^2\,d^4 y .                 \tag{2}
$$
The Haar identity uses centrality and inversion invariance
as in gauge weight §2. The two squared distances sum to
$2\|y-(U+V)/2\|^2+\|U-V\|^2/2$, giving (2) exactly.
Conditional on $U,V$, the mean of $\|y-(U+V)/2\|^2$ is
$1/\beta$. The density of $G$ is not used beyond (2) and
positivity. For fixed $G$, any two positive factors of $f$
give a strictly positive convolution between their two
links by continuity on a neighborhood of $G$. Thus **all**
crossings are admitted for any pair drawn from the resulting
positive half support.

Write $\xi$ for all the auxiliary variables, $d\xi$ for the
product of the indicated measures and $F_\xi(X)$ for the
product of the first factors in (2), one per end position.
Let $\widehat w_X$ be the internal shifted product. At any
mass $v$ the full integral is exactly
$$
 \widehat Z_{n,v}=\int
       F_\xi(X) F_\xi(Y)\widehat w_X\widehat w_Y p_{XY,v}
                                                     \,dX\,dY\,d\xi .
                                                                    \tag{3}
$$
In particular the auxiliary integrations do not replace
the fermion determinant by the product on two doubles.

## 2. A common set of halves

Fix $m=e^{-t}$. At fixed $\xi$ impose on each half $X$
the following conditions for a constant $L$ chosen below:
$$
 \begin{aligned}
 S_X&\le L n(1+\log N),\qquad h_{X,m}\le L A,\\
 L(X,d)+\sum_{I\ {\rm pieces}}\|W_{I,m}\|_1&\le L A,\\
 \beta\sum_{\substack{f\\\mathrm{internal\ faces\
                         of\ the\ two\ short\ ends}}} E_f
                          &\le L A d,\qquad
 \beta\sum_{\substack{e\\\mathrm{outer\ spatial\ positions}}}
                          \|U_e-y_e\|^2\le L A .
 \end{aligned}                                                       \tag{4}
$$
Here $h_{X,m}=\|\Lambda W_{X,m}\|_1$ and the pieces and
loss are those of [trim (1)](overlap_frequency_trim_dec20.md)
at mass $m$. Always use the positive internal support and
$F_\xi(X)>0$, omitting only null contributions. The two
intervals of length $d$ at the ends of $X$ are the short ends.

For large fixed $L$, imposing (4) on both halves retains
at least half of (3) at mass $m$. Indeed all the conditions
except the last are gauge invariant. Their expectations are
bounded by the same right sides with an absolute constant in
place of $L$. Use [offsets (1)](overlap_frequency_offsets_dec20.md)
and [frequency pressure (1) and §3](overlap_frequency_pressure_dec20.md),
which bounds the expected join loss on the two cuts in (4)
uniformly in $d$. For the internal faces the total energy
expectation of offsets §1 is at most $C n A/\beta$.
Temporal translation bounds its restriction to $2d$ layers by
$C d A/\beta$, since the internal faces have their bases there.
It also bounds the $6A$ crossing faces by $C A/\beta$ in sum.
After the endpoint rotation their deficits equal
$\|U_e-V_e\|^2/2$. By the conditional Gaussian identity in
§1 the last expectation in (4) for either side is at most
$6A+\frac{\beta}4\mathbb E_{n,m}\sum_e\|U_e-V_e\|^2\le C A$,
summing over the same positions. Apply Markov and a union
bound to the two halves. No other support condition is needed.

Any two halves in this set at the same $\xi$ have
$\sum_e\|U_e-V_e\|^2\le4 L A/\beta$. By comparison of ends
(3) they satisfy the hypotheses of relative determinant (1)
at mass $m$ with a fixed constant depending on $L$.
They also satisfy them at zero mass. To verify the latter
claim, on (4) the inverse estimate [link (3)](overlap_cut_observation_dec19.md)
gives
$$
       \|b_{X,0}^{-1}\|,\ \|b_{X,m}^{-1}\|
                          \le e^{C_L n(1+\log N)}
$$
by the imaginary part, for $m\le1/2$. Using
$\|b_{X,m}-b_{X,0}\|\le2m$, the determinant formula of
frequency gauge §1 and [frequency mass §2](overlap_frequency_mass_dec20.md),
$$
 \begin{aligned}
 0\le\log(p_{XX,m}/p_{XX,0})
       &\le C k A m e^{C_L n(1+\log N)},\\
 \|\Lambda(W_{X,m}-W_{X,0})\|_1
       &\le C A m e^{2 C_L n(1+\log N)}.
 \end{aligned}                                                       \tag{5}
$$
For the first use the trace norm of the perturbation of
identity on the $12k A$ slots. For the second use the exact
two-inverse difference there and the Hilbert–Schmidt
bounds $C\sqrt A$ on $\Lambda T_X^\dagger$ and $T_X$.
Choose $C_1$ after $L$ so both right sides are at most
one for the entire range of $N,n$. Since $A\tau\ge1$,
the differences are absorbed by the budgets in relative
determinant (1), and the Wilson symbols are mass independent.

## 3. The same conditional weight in both integrals

At each $\xi$ write
$$
        d\nu_\xi(X)=\mathbf1_{\{(4)\}}F_\xi(X)
                        \widehat w_X\sqrt{p_{XX,m}}\,dX
$$
on the stated positive support. This is finite. Skip empty
fibers. The pointwise upper inequality of relative determinant
(2) and the retained half of (3) give
$$
       \tfrac12\widehat Z_{n,m}
                    \le e^{C_L A\tau}\int\nu_\xi(1)^2\,d\xi .
$$
At mass zero restrict (3) to the very same set. Divide each
half density by its mass-$m$ square root of the doubled
Pfaffian and restore the mass-zero square root.
Their product ratio is at least $e^{-1}$ by (5).
Apply the integrated lower inequality of relative determinant
(2) at zero with probability $\nu_\xi/\nu_\xi(1)$, to get
$$
       \widehat Z_{n,0}\ge
          e^{-1-C_L A\tau(1+\log(1/\tau))}
                                   \int\nu_\xi(1)^2\,d\xi .
$$
Tonelli applies to the original nonnegative integrals.
The latter inequality in particular gives finiteness of the
common integral. No choice of symbol class or of a reference
member needs to be measurable in $\xi$, since the inner
integral inequality holds for every such probability.
This proves (1) by cancellation and the circle inequality.
Mixed configurations with zero vacuum contribute through the
original mass-$m$ side. No inverse on such a configuration
is used.

The [finite checks](check_overlap_frequency_mixture_dec20.py)
include the four-coordinate Gaussian, Haar convolution,
independent halves before the determinant, zero mixed weights
and the change of doubled density.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
