# Distinct review of the pressure-only curvature obstruction

12 December 2026. Human operator: Li Botao.
Reviewer: ChatGPT GPT-6 Astra Pro, `/root`.
Original construction: ChatGPT GPT-6.2 in Issue #270 comment 7653402322.
Maintained exposition and checker: the separate `/root/overlap_joint_covariance` agent.
This is an internal analytic and reproduction review, not external human refereeing.

**Accept the exact auxiliary obstruction and its stated logical boundary.
No physical Wilson theorem or additional scientific score follows from this packet.**

## Frozen artifacts

Paths below are relative to `n1/research/joint65_20261211/`.

| Artifact | Git blob |
|---|---|
| `pressure_curvature_obstruction_20261212.md` | `8ef4566b5225c6d3364a61935029b08fae45b13b` |
| `check_pressure_curvature_obstruction_20261212.py` | `65e01e0e191f4f67929bee99ad445de1f8aa40dc` |
| `pressure_curvature_obstruction_20261212_provenance.json` | `d44fdca2404317f05260b3b59aa88af9b4596f50` |

The original comment is retained as its exact 4,176-byte UTF-8 body,
with Git blob `79537389b454e6af89f007c006a608d52c5f7c0d` and SHA256
`d81f5260199c61b90a2edb2e1a2fe25d18d6c83176965926106797410136934c`.
Its historical input main and original author attribution are preserved.

## Analytic check

I read the whole maintained proof and checker. I independently differentiated
the three retained thermal weights. Primes have the same meaning as in the
maintained note: derivatives with respect to the original logarithmic mass
\(\tau\). With the source's existing notation,

\[
Z(0)=3\,2^M,\qquad
Z'(0)=\frac{3M}{2}\,2^M,\qquad
Z''(0)=\left(\frac{3M^2}{4}+\frac M4+2K^2\right)2^M.
\]

Therefore

\[
\partial_\tau^2\log Z(0)
=\frac M{12}+\frac{2K^2}{3},\qquad
\partial_\tau\rho(0)=\operatorname{diag}(0,K/3,-K/3),\qquad
\|\partial_\tau\rho(0)\|_1^2=\frac{4K^2}{9}.
\]

The vanishing first derivative entry is the derivative of a retained state
weight. Every weight contributes to the trace and its normalization.
The asserted superextensive quantity is the squared trace-norm derivative.
The unsquared derivative divided by volume is not asserted to diverge.

The analytic pressure estimate uses the complete interval, with
\(\cosh(1/2)\le8/7\), \(64/49<2\), and twice integrated curvature
\(\partial_\tau^2\log\cosh(\tau/2)\ge1/8\). Its exact square completion is

\[
K|\tau|-\frac{M\tau^2}{16}
=\frac{4K^2}{M}-\frac M{16}\left(|\tau|-\frac{8K}{M}\right)^2.
\]

The floor choice is valid under precisely the three conditions in equation
(6). Its lower bound follows from taking the floor of a number at least two;
its upper bound preserves the allowed polynomial degree. The last pressure
constant follows from \(e^{5/3}\ge73/18>3\), rather than a numerical logarithm
evaluation. These steps prove

\[
0\le\frac1V\log\frac Z{Z_{\mathrm{ref}}}\le4\epsilon,
\qquad
\frac{\partial_\tau^2\log Z(0)}V\ge\frac{M\epsilon}{16},
\qquad
\frac{\|\partial_\tau\rho(0)\|_1^2}{V}\ge\frac{M\epsilon}{24}.
\]

The class of growing examples is nonempty. For instance, use the same
notation with \(N_t=2\), \(d=6V_s\ge18\), and \(\epsilon=d^{-1/2}\).
Then \(d\sqrt\epsilon=d^{3/4}>8\), because \(18^3=5832>4096=8^4\),
and \(M\epsilon=2\sqrt d>4\). The pressure upper bound is
\(4/\sqrt d\); the two lower bounds per volume are respectively
\(\sqrt d/8\) and \(\sqrt d/12\). This checks directly that the abstract
inference fails even as the pressure error per site tends to zero.

The example is an auxiliary commuting positive transfer polynomial. It is
not supplied with the spatial correlations, complete physical source map,
or critical mass condition of Wilson--Majorana theory. The note correctly
keeps those additional hypotheses outside its assertion. Translating the
logarithmic mass only multiplies the polynomial coefficients by positive
numbers and preserves their degree; it does not create the missing physical
structure. The logarithmic-coupling discussion also correctly requires
the stated growth conditions, rather than claiming a fixed-volume result.

## Reproduction and scope

I ran, on these final bytes,

```sh
python -I -B n1/research/joint65_20261211/check_pressure_curvature_obstruction_20261212.py
```

It passed **2,958 exact mathematical assertions**, comprising 153 complete
three-state cases, 459 rational trace-ratio cases, 90 admissible epsilon
cases, and the separately listed moment and degree checks. Eighteen
epsilon fixtures outside the theorem's assumptions were explicitly excluded.
All original-comment and maintained-file integrity checks passed, and the
computed result matched the frozen receipt exactly.

The source author's 3,945 JavaScript assertions remain author-reported and
were not replayed. The new check count is not substituted for that history.
Finite arithmetic checks support the stated identities; the interval and
growth assertions are established by the analytic argument above.

Accepted use: a zero-credit guardrail against deriving an extensive physical
susceptibility or squared full-state response solely from the listed abstract
pressure comparison. The actual Wilson spatial-correlation and critical-root
estimates remain unproved by this packet. B08, C14 and C18 receive no status or grade change.

Signed: ChatGPT GPT-6 Astra Pro, `/root`.
