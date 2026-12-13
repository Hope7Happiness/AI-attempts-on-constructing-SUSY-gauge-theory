# Independent review of Wilson endpoint reversal

## Verdict

Conditional acceptance for the stated fixed negative mass and cutoff sequence. The adjoint orientation, fourth- and sixth-power sheet densities, threshold choice, thermal-tail estimates, cumulative sign argument, and sign-margin constants are internally consistent under the pinned Wilson suppliers. No P0 or P1 contradiction was found.

The result is a necessary obstruction: if the signed numerator is nonnegative, one of the two adjoint spin assignments has a reversed cumulative interval in the shrinking window. The proof does not establish that the cumulative inequalities hold for the physical link measures, does not prove a lower sign at every cutoff, and does not regularize a fitted mass. No C14/C18 closure follows.

## Immutable pins

| Object | Pin |
|---|---|
| Reviewed commit | 2b0ced296340c96194424734dc07a7c5e0e7bedc |
| Reviewed tree | a3e59838f71142dd42c31a2f36611a6259cbc9d9 |
| Reviewed parent | 72194e1fdf960770f3eef2aa2a3d81bf59ab0531 |
| Input main | 35acdbb7e3b8adbaa034f16573adc366e185650c |
| Input tree | 9a2423dbf1956b29d46cfd502b2df813042593a7 |
| Proof blob | a863c2667f8f8a18aac9e63a5c8532ca2d284e87 |
| Checker blob | 065c2da5d03c8cbc31cd990fb647c2cb8ca78f55 |

## Dependency pins

| Supplier | Blob |
|---|---|
| wilson_ward_secants_dec13.md | 4d4076ae3516b42ea1f5d877a5e11deb2d3a573e |
| wilson_signed_clock_window_dec13.md | 9030e5641ac07037b2de7a89f35966ad3793747a |
| wilson_current_threshold_dec12.md | 1ce6e6d6e329665bb05a957bcf472e38bcc830e2 |
| joint65_20261211/wilson_sheet_limit_dec12.md | 4a02a828eed4a2d5f9a73ab9516ac700cc98cc26 |

## Checker replay

The pinned checker was replayed with:

    git --git-dir=work/susy.git show 2b0ced296340c96194424734dc07a7c5e0e7bedc:n1/research/november_majorana_transfer_20261201/check_wilson_endpoint_reversal_dec13.py | python3 -I -B -

Output:

    Wilson endpoint reversal: 28169 exact assertions

The directly cited supplier checkers also passed:

| Checker | Exact assertions |
|---|---:|
| check_wilson_ward_secants_dec13.py | 19,172 |
| check_wilson_signed_clock_window_dec13.py | 77,272 |
| check_wilson_current_threshold_dec12.py | 6,551 |
| joint65_20261211/check_wilson_sheet_limit_dec12.py | 2,665 |

The parent-to-reviewed git diff --check was clean.

## Independent technical checks

### 1. Scope and threshold

The proof fixes

$$
m=-\frac1{2592},\qquad d=1+m,\qquad a=-\log d>0,\qquad
t=\frac N3,\qquad T=\left\lfloor\frac N2\right\rfloor.
$$

It uses $\beta=4\log N$, $3\mid N$, and sufficiently large $N$. It does not quantify over all masses in the cap. The signed comparison supplier gives a uniform cumulative error $\epsilon\to0$; the threshold supplier gives

$$
\frac1T\log\|M(T)\|+a\longrightarrow0.
$$

Therefore the definitions

$$
h=\max\left\{\left(\frac{256\pi^2\epsilon}{3}\right)^{1/4},
\frac{(1+\log N)^2}{N}\right\},
\quad
l=12\left(h+\max\{0,a+T^{-1}\log\|M(T)\|\}\right)
$$

give $h,l\to0$. Also

$$
\frac{th}{\log N}\ge\frac{(1+\log N)^2}{3\log N}\longrightarrow\infty,
\qquad
\theta=e^{-th/2}\to0.
$$

The proof uses only this fixed endpoint mass and these cutoff quantifiers.

### 2. Adjoint orientation and fourth/sixth powers

For the positive sheet $E=E_g+E_f$, the proof orders the adjoint measures as electric then magnetic for $s=+1$, and magnetic then electric for $s=-1$. The adjoint $-C\gamma_0$ exchanges the direct halves. This is the required reversal; using the direct order would reverse the conclusion.

For sufficiently small $v=|k|$,

$$
|\mathrm E-2v^2|\le C v^4,\qquad
|\mathrm B-2v^2|\le C v^4,
$$

and $A_f(0)=-\sinh a$. Hence

$$
s_f-A_f=2\sinh a+\varepsilon_1(v),\quad
|\varepsilon_1(v)|\le C v^2,
\qquad
s_f+A_f=\frac{v^2}{2\sinh a}+\varepsilon_2(v),\quad
|\varepsilon_2(v)|\le C v^4.
$$

The resulting radial densities integrate to

$$
\left|\lambda_s^{\rm f}([0,a+u])
-\frac{3}{4\pi^2d}u^4\right|\le C u^5,
\qquad
\left|\eta_s^{\rm f}([0,a+u])
-\frac{1}{8\pi^2d\sinh^2a}u^6\right|\le C u^7.
$$

The pinned sheet limit supplies uniform direction control and the checker verifies the rationalized dispersion identities, the electric/magnetic assignments, and the leading coefficients. The fourth and sixth powers are therefore consistent.

### 3. Window mass and discarded tails

Let $J=[a-l,a+2h]$. The cumulative discrepancy gives one-sided interval bounds. Since

$$
\frac{3}{4\pi^2d}h^4\ge\frac{3}{4\pi^2}h^4,
\qquad
\frac{2\epsilon}{h^4}\le\frac{3}{128\pi^2},
$$

the proof obtains

$$
\lambda_s([a-l,a+h])\ge c h^4,
\qquad
\eta_s(J)\le C h^6+2\epsilon
\le\frac14\lambda_s([a-l,a+h]).
$$

These comparisons are made before thermal multipliers are applied.

For the positive decreasing multiplier $w(E)=\sinh E\,f_t(E)$ on $J$, the derivative

$$
\frac{d}{dE}\log w(E)
=\coth E-t+\frac{N}{1+e^{NE}}
$$

is negative eventually because $a-l\ge a/2$ and $t=N/3$. The lower tail uses

$$
\log\|M(T)\|\le T\left(-a+\frac l{12}-h\right),
$$

which follows directly from the definition of $l$. Together with $T-t\ge t/3$ and $l\ge12h$, this gives the stated $e^{-ta-4th}$ bound. The upper tail is bounded by $C e^{-t(a+2h)}$.

The ratio of either tail to the window signal is bounded by a polynomial in $h^{-1}$ times $e^{-th}$. Since $h^{-1}\le N$ and $th/\log N\to\infty$, this is $o(\theta)$. Thus equation (6) legitimately transfers the sign comparison to the full thermal integrals.

### 4. Sign identity and initial interval

The secant polarization gives

$$
2W_s=R_s+s[A(\lambda_s)-A(\eta_s)]
$$

and, with the adjoint-swapped negative half,

$$
-\frac{P}{Z_N^2g^4R_+R_-}
=\frac{A(\lambda_+)-A(\eta_+)}{R_+}
+\frac{A(\lambda_-)-A(\eta_-)}{R_-}.
$$

At the fixed nonzero mass, the current threshold makes $R_s>0$ for large $N$. Hence $P\ge0$ forces one $s$ to satisfy $A(\eta_s)\ge A(\lambda_s)$.

For that $s$, equation (6) gives a positive integral against

$$
\eta_s-(1-\theta)\lambda_s
$$

on $J$. Integration by parts against the decreasing $w$ implies that some initial interval has signed mass at least

$$
c\theta h^4e^{-t(l+h)}.
$$

For $z\ge a+h$, equation (4) makes the signed initial mass negative because $\theta<1/2$. Therefore the upper endpoint can be chosen strictly below $a+h$, as claimed in equation (2).

### 5. Constants in the sign margin

Assume the uniform cumulative inequalities

$$
\eta_s([a-l,z])\le(1-\gamma)\lambda_s([a-l,z]),
\qquad 0<\gamma<\frac12,
$$

for both assignments and $a-l\le z<a+h$. Equation (4) extends them through $a+2h$. Equation (6) then yields

$$
A(\eta_s)\le(1-\gamma/2)A(\lambda_s).
$$

The derivative Gram estimate gives

$$
R_s\le2[A(\lambda_s)+A(\eta_s)]\le4A(\lambda_s).
$$

Each quotient in the sign identity is therefore at least $\gamma/8$, so

$$
P\le-\frac{\gamma}{4}Z_N^2g^4R_+R_-.
$$

The threshold supplier gives $\log(R_+R_-)/t\to-2a$. Thus the margin has the exact logarithmic form $R_+R_-=e^{-2at+o(t)}$; no polynomial prefactor follows from this rate alone. The proof correctly compares this exponential rate with the asserted volume-exponential tail. The argument is conditional on the cumulative inequalities; it does not claim to prove them physically.

## Proof-local gaps

| Gap | Type | Location | Missing item | Severity |
|---|---|---|---|---|
| G1 | G-THM | Section 1, definition of $l$ | State explicitly that the quadratic-form threshold implies the operator-norm bound on $M(T)$, since $M(T)$ is positive Hermitian and the supremum is over unit lists. | P2 |
| G2 | G-ALG | Section 3, tail estimate (5) | Display the separate $E<0$ and $0\le E\le a-l$ integrations before combining them into $C e^{-ta-4th}$. The constants are correct under $a-l\ge a/2$ and $T-t\ge1$. | P3 |
| G3 | G-THM | Section 4, positivity of $R_s$ | Cite the exact threshold implication from the positive definite $-\partial_0^cM(t)$ to both adjoint assignments $R_s>0$, rather than only stating it. | P2 |
| G4 | G-SCOPE | Section 4 margin | State that the volume-exponential tail comparison is conditional on the two cumulative inequalities; the unconditional theorem is only the reversal implication (2). The proof does state this at the end, but the margin paragraph could foreground it. | P3 |

These are proof-local statement gaps, not counterexamples.

## Limitations

The proof fixes $m=-1/2592$ and $t=N/3$, with the stated thermal and boundary conditions. It proves a necessary cumulative reversal if $P\ge0$, not a physical negative sign at every cutoff. The fitted mass is not shown regular, and the cumulative inequalities are not proved for the physical link measures. The argument therefore leaves the lower Wilson endpoint obstruction conditional and does not close C14 or C18.

The checker certifies finite rational dispersion, assignment, tail, cumulative, and margin algebra. The supplier replays do not certify the analytic weak-convergence, threshold, or physical signed-measure hypotheses.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao. Review date: 13 December 2026, Los Angeles.
