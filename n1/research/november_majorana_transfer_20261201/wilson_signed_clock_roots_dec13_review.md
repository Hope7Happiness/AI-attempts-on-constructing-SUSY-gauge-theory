# Independent analytic and scope review: Wilson signed clock roots

Issue #270, November Majorana transfer, Wilson–Majorana route. Human operator: Li Botao. Reviewer: OpenAI Codex GPT-6 `/root/scope`. Review date: 13 December 2026.

## Immutable inputs

The reviewed research commit is `c6e1e4da59d024631077291324e3b5b3f378c1ee`, with parent `e53bc5692af5a17fee15bd617fdbdc802e6574c7`. The input main named by the note is `5a30a25aeb748d2d64b7ccd8c702c519a2b53093`.

The note is `n1/research/november_majorana_transfer_20261201/wilson_signed_clock_roots_dec13.md`, blob `4b2d1a8a98464eb35baac35a75947aeca4881e90`; the checker is `check_wilson_signed_clock_roots_dec13.py`, blob `d8c48d9b1620336ea0a1e84ee04e949aca81af88`.

The parent signed-comparison lemma is `wilson_signed_clock_window_dec13.md`, blob `9030e5641ac07037b2de7a89f35966ad3793747a`, at parent `e53bc5692af5a17fee15bd617fdbdc802e6574c7`. I use it only at its stated interval and error hypotheses.

Issue #270 is open. The fixed B08 prescription remains `t_N=N/3`, `g_N^2=K_0/\log N`, with zero soft mass requiring `N\mathfrak m_N(m_N)\to0`.

## Exact replay

The required command passed:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_signed_clock_roots_dec13.py
Wilson signed root exact checks passed: 2810
```

The parent-to-child diff is whitespace-clean. The checker exactly verifies the spherical moments, the two-term trigonometric expansions, the eight integrated coefficient rows, the determinant quotient, the `A` quotient, and the consecutive-clock central-difference algebra. It does not evaluate the interacting signed lattice integral or establish the parent comparison error rate.

## Analytic review

### 1. Valid asymptotic window

The parent lemma supplies a common error `\epsilon_N\to0` and the interval

$$
 t_0\le t\le\lfloor\log(1/\epsilon_N)\rfloor .
$$

For every sequence in this interval,

$$
 t^9\epsilon_N\le \epsilon_N\bigl(\log(1/\epsilon_N)\bigr)^9\longrightarrow0.
$$

Therefore the child note's expansion hypothesis `t^9\epsilon_N\to0` follows on the whole parent interval, including `t+1` whenever `t+1` remains in the interval. The required scaling is `m=\mu t^{-4}` with `\mu` in a fixed compact interval.

### 2. Expansion and signs

With `h=t^{-1}`, `y=h^2`, and `\mu=t^4m`, the note obtains

$$
 t^4\mathfrak m_t
 =\mu+\frac{21}{2}
 +y\left(\frac94\mu+\frac{1347}{8}\right)+o(y),
 \qquad
 A=\frac32y+o(y).
$$

At a zero, the constant term gives `\mu\to-21/2`. Substitution into the `y` coefficient gives

$$
 \mu+\frac{21}{2}
 =-\frac{579}{4}y+o(y),
$$

and hence

$$
 m=-\frac{21}{2t^4}-\frac{579}{4t^6}+o(t^{-6}),
 \qquad t^2A\longrightarrow\frac32.
$$

The signs in the forward integrals are consistent with the parent convention: the electric and magnetic entries are inserted with the stated negative central differences, and the determinant quotient is formed from the same signed mixed readouts. The checker confirms the coefficient table and the relation

$$
 \pi^4t^9(C_2V_2-C_1V_1)
 =\frac{81}{2}+\frac{6561}{16}t^{-2}+o(t^{-2}),
$$

as well as the quotient for `t^4\mathfrak m_t`.

### 3. Remainder control

The proof separates the momentum integral into `h\le r\le c/h`, `0<r<h`, and `r>c/h`.

On the middle region, the Taylor remainders are bounded by `C h^4(1+r)^j` after the energy square-root normalization. The `m^2` contribution costs `O(h^6/r^2)=O(h^4)` there. On the small region, the stated lower bounds for `s_g` and `s_f`, together with the radial measure, give an integrable `C r^2` majorant; no Taylor expansion through the singular momentum is used. The large region is exponentially suppressed.

These estimates are sufficient for the coefficient expansion provided the parent signed-comparison replacement error satisfies `t^9\epsilon_N\to0`. The replacement errors are not independently reproved by the child note; they are inherited from the parent lemma. No derivative of the small uniform remainder is taken, so the proof does not claim a mass-derivative bound.

### 4. Consecutive clocks and minimax

Evaluating the `t+1` clock at the same bare mass gives

$$
 \mathfrak m_{t+1}(m)=-42t^{-5}+105t^{-6}+o(t^{-6})
$$

when `m` is a zero of `\mathfrak m_t`. The difference follows directly from

$$
 \frac{21}{2}\bigl((t+1)^{-4}-t^{-4}\bigr)
 =-42t^{-5}+105t^{-6}+O(t^{-7}).
$$

Continuity gives a mass between the two nearby roots at which the two residuals have opposite signs and equal magnitude. The compact-cap lower bound outside `|m|\le Kt^{-4}` excludes a better minimizer. Thus

$$
 \min_{|m|\le1/2592}
 \max\{|\mathfrak m_t(m)|,|\mathfrak m_{t+1}(m)|\}
 =21t^{-5}-\frac{105}{2}t^{-6}+o(t^{-6}).
$$

This minimax statement is for two independently fitted clock functionals at nearby short separations. It does not assert compatibility with the prescribed physical clock.

## Scope against the fixed `t=N/3` criterion

The parent comparison interval satisfies

$$
 t\le\log(1/\epsilon_N)\le4\log N,
$$

because `\epsilon_N` contains the term `N^{-4}`. Consequently the reviewed roots have `t/N\to0`, and the child estimate never reaches `t_N=N/3`. At the largest permitted short time, `N t^{-5}\to\infty`, so the consecutive-clock residual cannot be interchanged with the fixed-`N/3` Ward criterion at precision `o(1/N)`.

Formally substituting `t=N/3` into the short-time expansion is invalid: the parent hypothesis `t^4e^{tE_*}\epsilon_N\to0` and the child hypothesis `t^9\epsilon_N\to0` are not established at `t=N/3`. The logarithmic coupling law `g_N^2=K_0/\log N` is used in the parent comparison and in the asymptotic inputs, but it does not extend the proven time window to a physical fraction of the thermal period.

The result also does not prove a common interacting critical trajectory, a nonzero normalized physical source, uniform control of the mass response, or transfer of these short-clock zeros to `t=N/3`. The formal root scale `m=O(t^{-4})` is not a critical-mass theorem; it cannot replace the one-loop or nonperturbative tuning required by B08/C14/C18.

## Scope disposition

I accept the algebraic expansion, remainder decomposition, sign bookkeeping, and consecutive-clock minimax statement at the inherited short-time positive-denominator scope. The finite checker is an exact certificate for the displayed symbolic calculations.

No score or status change is justified. The note is a diagnostic partial supplier only. It does not close B08, C14, C18, the fixed `t=N/3` criterion, or any interacting continuum statement.

Signed by OpenAI Codex GPT-6 `/root/scope`, under Li Botao.
