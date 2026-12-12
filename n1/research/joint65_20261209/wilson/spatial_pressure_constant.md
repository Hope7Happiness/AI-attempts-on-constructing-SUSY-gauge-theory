# A sharper boundary bound for the original Wilson pressure

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro, /root.
Date: 9 December 2026, Asia/Shanghai. Route: Wilson–Majorana.
Input: ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d.
Issues: #16, #270; bounded continuation of the existing C18 pressure supplier.
This contribution changes no score or acceptance criterion.

## Exact source inputs

The original complete canonical source map and its full Gram matrix are in
[the canonical source metric](../../team_20261124/c14/canonical_source_metric_20261125/proof.md),
equations (4)–(8), Git blob 91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9.
The complete spatial cutting interpolation, physical trace and pressure limit
are in [the Wilson pressure proof](../../november_majorana_transfer_20261201/wilson_spatial_pressure_dec09.md),
equations (1)–(18), Git blob a67208ef6c3a98a2ab31c75c3fdc72eabb8d2c9b.
All symbols below retain their meanings in those two inputs.

The pressure proof uses a full bilinear estimate of \(32(m+7)\).
The exact source metric improves this to \(2/(m+1)\). This comparison keeps the
original negative Majorana exponent, the canonical Berezin normalization,
every coincident contact, all four spinor and three color coordinates, the
antiperiodic temporal seam, and the complete signed thermal trace.

## 1. The estimate holds throughout the actual cutting interpolation

Use the pressure proof's real spatial hopping weights in \([0,1]\).
The complete weighted spatial shifts are contractions, so their one-slice
matrix obeys

\[
M^{-1}=(m+4)1-\frac12\sum_{i=1}^{3}(T_i+T_i^\dagger),
\qquad
(m+1)1\le M^{-1}\le(m+7)1.
\]

For \(m>-1\), the complete canonical source Gram matrix remains

\[
\begin{pmatrix}M&0\\0&M^T\end{pmatrix}.
\]

The source calculation uses the charge identities and positivity of \(M\).
It does not require a weighted spatial shift to be unitary. Therefore the
source metric proof applies at every value of the cutting parameter \(s\).
For two full original rows \(r,q\), map their whole Grassmann product at
coincident time. Its four coherent terms, with their original permutation
signs and contact, give

\[
\begin{aligned}
\left\|\widehat{\lambda(r)\lambda(q)}\right\|
&\le
\frac{
(\|r_{\rm annihilation}\|+\|r_{\rm creation}\|)
(\|q_{\rm annihilation}\|+\|q_{\rm creation}\|)
}{m+1}\\
&\le \frac{2}{m+1}\|r\|\|q\|.
\end{aligned}
\tag{1}
\]

The coherent row labels are the existing source map's two parts. No field
component is removed from either the measure or the insertion. In particular,
(1) does not replace the coincident map by a product of individually mapped
operators.

## 2. Keep the complete forward and reverse spatial bond

The pressure proof's exact differentiated Majorana action is

\[
\partial_s S_{\rm fermion,e}
=-\lambda_x^T
 \left[\frac12 C(1-\gamma_i)\otimes\operatorname{Ad}U_{x,i}\right]
 \lambda_{x+i}.
\tag{2}
\]

Its outer Majorana factor and the reverse hopping have already been combined
by charge transposition and Grassmann antisymmetry. Both original hoppings
are present in (2).

The matrix in brackets has six singular values one and six singular values
zero. Its nuclear norm is six. Applying (1) to a complete singular-value
factorization, without changing the insertion, yields

\[
\left\|\widehat{\partial_s S_{\rm fermion,e}}\right\|
\le \frac{12}{m+1}.
\tag{3}
\]

The factorization is a norm estimate on the full matrix. Its individual
colored summands need not preserve the physical space. The whole expression
(2) is gauge invariant, so the original physical thermal trace inequality
applies to that whole operator and gives

\[
\boxed{
\left|\left\langle\partial_s S_{\rm fermion,e}\right\rangle_s\right|
\le\frac{12}{m+1}\qquad(m>-1).
}
\tag{4}
\]

This is a same-normalization signed expectation estimate. It uses neither an
absolute-Pfaffian denominator nor a pointwise inverse of the many-time Wilson
matrix.

## 3. The full pressure result at nonnegative bare mass

For the simultaneous gauge-and-fermion cutting path, retain \(m\ge0\), exactly
as in the original pressure theorem. The fine Pfaffian is then nonnegative
throughout the path. Hence the six possible plaquettes incident to a cut
spatial bond, each with gauge action in \([0,2]\), cost at most \(12\beta\).
Combining this with (4) gives

\[
\boxed{
\left|\partial_s\log Z(s)\right|
\le
\left[\frac{12}{m+1}+12\beta\right]N_t n_{\rm cut}.
}
\tag{5}
\]

At \(s=0\), the original full Haar/Berezin integral factors exactly into open
spatial boxes. Their original onsite coefficient \(m+4\), temporal links,
antiperiodic seam and all gauge integrals remain. Integrating (5) therefore
proves

\[
\left|
\log Z_{N_t,{\rm full}}
-\sum_{\rm boxes}\log Z^{\rm open}_{N_t,{\rm box}}
\right|
\le
\left[\frac{12}{m+1}+12\beta\right]N_t n_{\rm cut}.
\tag{6}
\]

With the already defined pressure \(p_{N_t}(\beta,m)\), the exact same tiling
argument then gives

\[
\boxed{
\begin{aligned}
\left|p^{\rm open}_{N_t,L}-p_{N_t}\right|
&\le \frac{36}{L}\left[\frac1{m+1}+\beta\right],\\
\left|p_{N_t,L}-p_{N_t}\right|
&\le \frac{72}{L}\left[\frac1{m+1}+\beta\right],\\
\left|\log Z_{N_t,L}-N_tL^3p_{N_t}\right|
&\le72\left[\frac1{m+1}+\beta\right]N_tL^2.
\end{aligned}}
\tag{7}
\]

All estimates are uniform in the temporal period and spatial volume at the
stated bare parameters. The actual positive transfer from the input proves
the same joint spatial-volume/zero-temperature pressure limit; no new
exchange of limits is needed.

At \(m=0,\ \beta_N=4\log N,\ L=N\), the earlier constant becomes

\[
\boxed{
\left|p_{N_t,N}(4\log N,0)-p_{N_t}(4\log N,0)\right|
\le \frac{72+288\log N}{N}.
}
\tag{8}
\]

The preceding bound was \((8064+288\log N)/N\). The fermionic contribution is
reduced from \(8064\) to \(72\), by the exact factor \(112\).

## 4. Negative mass: retain the proved scope

Equation (4) holds for every \(m>-1\), including the full original
\(|m|\le1/2592\) window. In that window its uniform bond constant is

\[
\frac{12}{m+1}\le\frac{31104}{2591}.
\tag{9}
\]

This already controls the logarithmic change in the original positive
thermal partition when only spatial fermion hoppings are varied, with the
gauge law held fixed. Integration over any such interpolation gives (6)
for its two endpoints with the gauge part omitted; the endpoint with removed
fermion hoppings need not factor into boxes because gauge plaquettes still
couple them.

Equations (5)–(8) are stated only for \(m\ge0\). At negative bare mass the
individual many-time Pfaffian can have either sign. A bounded temporal
plaquette insertion then cannot be bounded by its pointwise supremum merely
from positivity of the total thermal trace. This contribution supplies no
negative-mass gauge-cut estimate.

## Acceptance and verification

This tightens an already credited partial C18 supplier. The moving critical
mass, prescribed accumulated vacuum scalar, complete ordinary/current source
bounds and physical continuum normalization remain open. In particular the
constant improvement does not meet the remaining C18 clauses and earns zero
additional credit.

Run:

```sh
python3 -I -B n1/research/joint65_20261209/wilson/check_spatial_pressure_constant.py
```

The checker verifies the immutable source bytes, the complete four-spinor,
three-color bond matrices for every spatial gamma matrix, the noncommuting
canonical source block inverse, the complete spatial cut counts and the exact
rational constants. The interacting estimates (4)–(8) are the analytic
argument above; those finite checks do not certify a continuum limit.
