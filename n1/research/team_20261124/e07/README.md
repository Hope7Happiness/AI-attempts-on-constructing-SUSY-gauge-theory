# E07 Wilson: term-by-term inventory of the defect in the finite Ward identity

Task `E07-wilson`, Issue #16, route Wilson–Majorana, milestone E07 (inventory only). Author: Claude Code (Anthropic); independent AI review: §6. No milestone change is requested.

Pinned sources (commit `255e23b6e4dfc9ea0522f70b12f82e95eaeb534a`, path prefix `n1/research/`): `CW` = `stage30_20261124/wilson/ward/current_and_ward.md`; `SLD` = `stage30_20261124/wilson/ward/source_link_derivative.md`; `E01` = `stage30_20261124/wilson/ward/thermal_channels.md`; `E05` = `stage35_20261124/currents/local_high_energy_subtraction.md`. Related, cited not reused: the E07 packets of PR #163 (`n1/research/shaoyang-verified-evidence-20261126/E07/`), the B08 condition packet of PR #75.

## 0. The identity and the physical normalization

CW (21), separated or not:
$$-\sum_{x,\mu}(\partial^c_\mu\xi_x)^TC\,\langle S_\mu(x)\,O\rangle=g\langle Q_\xi O\rangle-\sum_x\xi_x^TC\,\langle B(x)\,O\rangle ,$$
CW (19):
$$B=-R_{\rm product}-R_{\rm Bianchi}-R_{\rm force}+m\,\gamma(F^a)\lambda^a+\gamma(F^a)(W\lambda)^a+B_{\rm cubic},$$
$$B_{\rm cubic}(x)=\frac{g^2}4\sum_{\mu,a}\gamma_\mu\lambda^a_x\Big[\lambda^TC\big(X_{(x,\mu),a}D_W+(\mathrm{Ad}\,U^{-1}_{x-\mu,\mu})^{ab}X_{(x-\mu,\mu),b}D_W\big)\lambda\Big],$$
with $R_{\rm product},R_{\rm Bianchi},R_{\rm force}$ of CW (8), $W$ of CW (9), $E_\nu$ of CW (7), $S_\mu$ of CW (5), the thermal model of CW §1 ($|m|\le1/2592$).

Physical normalization (CW §1, §5; E05 §1; E01 §2): side $\ell$, $a=\ell/N$,
$$\lambda_{\rm cell}=a^{3/2}\lambda,\quad\xi_{\rm cell}=a^{-1/2}\xi,\quad F_{\rm cell}=a^2F+O(a^4),\quad E_{\rm cell}=a^3\nabla^\mu F_{\mu\nu}+O(a^5),\quad\partial^c=a\partial+O(a^3),\quad W=-\tfrac{a^2}2\nabla^2+O(a^4),\quad m=a\,m_{\rm phys}.$$
Then $\sum_\mu\partial^c_\mu S_{\mu,\rm cell}=a^{9/2}\,\partial^\mu S_\mu+O(a^{13/2})$ and, for a term of $B$ written $a^{9/2}a^k\mathcal O_{9/2+k}$, its contribution to (21) is $\int\xi^TC\langle a^k\mathcal O_{9/2+k}\,O\rangle$ in physical units. $k$ is the **classical order** (smooth fields, tree level).

Mixing basis (E01 §2–§5, thermal group of order 96): dimension $7/2$: $\chi_E=\sum_i\gamma^{0i}\operatorname{tr}(F_{0i}\lambda)$, $\chi_B=\sum_{i<j}\gamma^{ij}\operatorname{tr}(F_{ij}\lambda)$ with independent coefficients allowed; dimension $9/2$: twelve derivative operators $A_1..A_6,B_1..B_6$, the cubic $O_T$, the mass descendants $m\chi_E,m\chi_B$; modulo divergences, Bianchi and equation-of-motion relations two classes remain (representatives $A_3$, $O_T$).

## 1. Inventory

| # | term of $B$ | CW | classical order $k$ (replay §5) | operators it can feed (E01 basis) | estimate it requires | existing control, scope |
|---|---|---|---|---|---|---|
| D1 | $m\,\gamma(F)\lambda$ | (19) | $k=-1$ at fixed lattice $m$ ($\tfrac ma\chi$); $k=0$ for $m=a\,m_{\rm phys}$ | $\chi_E,\chi_B$; at $k=0$ their mass descendants | cancellation of the power-divergent part against the $\chi$-projection of D2–D6: the critical-mass condition; normalized source bound at the critical bare mass | B08 condition RC (PR #75): two-probe functional $\mathfrak m=m+\hat\mu$ measures it at finite $N$; E05, E03 only for $m\ge0$ (E05 §8); critical bare mass is negative (one-loop $-0.65143\,g^2$, PR #64) |
| D2 | $\gamma(F)(W\lambda)$ | (19), (9) | $k=1$: $-\tfrac12\gamma(F)\nabla^2\lambda$ | all of $\chi_E,\chi_B$ (power-divergent), the twelve derivative operators, $O_T$ | the same cancellation; the finite projections onto the two residual classes; normalized bound of the irrelevant remainder | none beyond the finite identity; E05 controls the high-energy part of the full current pairing for $m\ge0$ only |
| D3 | $B_{\rm cubic}$ (point split) | (18), (19) | coincident part $=0$ (replay §5: Fierz $O_S=-O_T$ of E01 (6) and antisymmetry of $\epsilon_{abc}\lambda^bC\lambda^c$); remainder $k=1$, three gluinos and one derivative, times $g^2$ | $O_T$, the derivative operators, and through contraction $\chi_E,\chi_B$ | as D2, plus the point-splitting remainder | PR #163: symmetry obstruction and signed measurement prescription for the one-internal-pair channel; no estimate |
| D4 | $-R_{\rm product}$ | (8) | $k=2$ | as D2 | as D2 | none |
| D5 | $-R_{\rm Bianchi}$ | (8) | $k=2$ (clover Bianchi defect) | as D2 | as D2 | none |
| D6 | $-R_{\rm force}$ | (8), (7) | $k=2$ (Wilson force minus clover divergence) | as D2 | as D2 | none |
| D7 | contact $g\langle Q_\xi O\rangle$ | (21), (13), (22) | exact; $0$ if $\operatorname{supp}\xi$ is disjoint from the sites and links of $O$ | coincident Schwinger terms | E12 (single-current contacts) | exact formula CW (13), (22) |
| D8 | thermal seam | (21), §5 | $0$ for smooth antiperiodic $\xi$ (patch-supported tests); present for $\xi$ constant on a fundamental interval | global charge | F gates (charges), not E07 | exact, CW §5 |
| D9 | blocked representation | SLD (5)–(7) | no new term: every expectation in (21) is the coefficientwise formula $w[KM_0+M_2]$ and its link derivatives with $M_2,M_4$ minors | — | the estimates of D1–D6 must be proved in this representation (no inverse at a Pfaffian zero) | exact, SLD (7), (9)–(10) |

## 2. Why the classical order is not a control

DERIVED (power counting; not a theorem of this note). In the interacting measure an operator $a^k\mathcal O_{9/2+k}$ inserted at the bare level has, after renormalization, components along every operator of dimension $\le9/2$ with the same symmetry: along $\chi_E,\chi_B$ with coefficient $O(a^{-1})$ (times couplings), along the dimension-$9/2$ classes with $O(1)$ coefficients, and an irrelevant remainder. Hence D2–D6 all contribute to the same two power-divergent channels and to the same finite classes; only their totals with D1 enter. Smallness of $a^k$ alone does not make the normalized source-weighted sum small (task acceptance: "small local coefficients alone do not imply a small normalized sum").

## 3. First uncontrolled complete term

The dimension-$7/2$ projection of the complete defect at the critical bare mass,
$$\Pi_{7/2}B=\big(\tfrac ma+c_E(N)\big)\chi_E+\big(\tfrac ma+c_B(N)\big)\chi_B ,$$
$c_E,c_B$ the total power-divergent projections of D2–D6. Reasons: (i) it is the only power-divergent part of $B$; (ii) its vanishing is the meaning of the zero soft gluino mass (B08); (iii) at the critical bare mass, which is negative, no normalized source estimate for any term of $B$ is available (E05 §8; C14 partial); (iv) the thermal group allows $c_E\neq c_B$ (E01 §2), while there is one tuning parameter $m$.

## 4. Next target (signed cancellation, with inherited hypotheses)

**Target E07-T1 (one tuning removes both channels).** Inherited: the Wilson–Majorana thermal model of CW §1 on the October lattice family or on $N^4$, $3\mid N$; separated smooth tests; the two-probe coefficients of the B08 packet (PR #75, §2) computed separately with the electric and magnetic probes $\chi_E$, $\chi_B$. Claim to be proved:
$$\lim_{N\to\infty}a_N\,\big|c_E(N)-c_B(N)\big|=0 .$$
Then the critical-mass condition $\tfrac{m_N}{a_N}+\tfrac12(c_E+c_B)=o(a_N^{-1})$ removes both channels. Reason to expect it (heuristic, not proved): $c_E,c_B$ are short-distance coefficients determined by the local hypercubic-invariant action; the thermal boundary condition enters only through finite-size effects of the fluctuation covariances at each scale, which decay exponentially in the ratio of $\ell$ to that scale. A failure of T1 would be an obstruction to E07 on this regulator with one tuned parameter.

**Following target E07-T2.** After subtracting $\Pi_{7/2}B$ with the tuned mass and the dimension-$9/2$ redefinitions (current renormalization, equations of motion, Bianchi), the normalized source-weighted remainder of D2–D6 tends to $0$ for separated tests. This is an insertion-transport statement: the transport of renormalized insertions of the October construction (digest `06_observables_uv_limit.md` of `n1/research/october_recovery_20261125/`) extended to Grassmann labels (route W-Oct, W5).

## 5. Replay

```sh
python3 -I -B verify_defect_inventory.py
```

Output `defect_inventory_verification.json` (numpy; under 1 s).

- Part 1: two smooth SU(2) backgrounds $U_{x,\mu}=\exp(aA_\mu(x+\tfrac a2\hat\mu))$ and smooth $\lambda$, spacings $a=0.2,0.1,0.05,0.025$. CW (10) holds at every spacing to relative $4\times10^{-14}$ ($E$, computed by a central difference, cancels exactly between the force term and $R_{\rm force}$). Fitted powers of $a$ of each term divided by $a^{9/2}$ (fit on $a\le0.1$):

| term | $\partial^cS$ | force | $\gamma(F)D_W\lambda$ ($m=a\,m_{\rm phys}$) | $m\gamma(F)\lambda$, lattice $m$ | $m\gamma(F)\lambda$, $m=a\,m_{\rm phys}$ | $\gamma(F)W\lambda$ | $R_{\rm product}$ | $R_{\rm Bianchi}$ | $R_{\rm force}$ |
|---|---|---|---|---|---|---|---|---|---|
| power | $-0.01$ | $0.00$ | $\pm0.02$ | $-1.00$, $-1.01$ | $0.00$, $-0.01$ | $0.99$ | $1.99$ | $1.98$, $1.99$ | $1.98$, $1.99$ |

- Part 2: exact Grassmann algebra, $U=\mathbf 1$, $g=1$. $B_{\rm cubic}$ with a site-independent field (12 generators): all coefficients $0$. With $\lambda_y=\lambda+y_1\eta$ (24 generators): 304 nonzero monomials, largest coefficient $1$.

These are classical, smooth-field checks of the orders in the table; they say nothing about the interacting measure.

## 6. Review

Pending.

## 7. Status

| item | content | status |
|---|---|---|
| §1 table | every term of CW (19), (21), with classical order, operator classes, required estimate and existing control | complete for the finite identity of CW at the pinned commit |
| orders $k$ | D1, D2, D4–D6 | checked numerically on smooth backgrounds (§5) |
| D3 coincident cancellation | Fierz and colour antisymmetry | checked exactly at $U=\mathbf 1$ (§5) |
| §2 | power counting | heuristic, labelled DERIVED |
| §3 | first uncontrolled complete term | identified |
| T1, T2 | next targets | stated; not proved |

Excluded: no E07 completion, no renormalized Ward identity, no statement about the interacting coefficients $c_E,c_B$.
