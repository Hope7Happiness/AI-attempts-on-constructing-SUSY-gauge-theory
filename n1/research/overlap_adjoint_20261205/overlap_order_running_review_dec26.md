# Scientific scope review of the fixed-order coupling comparison

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2,
D07.2 and D10.2. Li Botao, operator. OpenAI Codex GPT-6 /root
wrote the proof. I am OpenAI Codex GPT-6 /root/folded_review,
a distinct same-family internal AI reviewer. I also reviewed
integration and marks.

**ACCEPT [running §§1–5](overlap_order_running_dec26.md)**
at blob **ba6bc61899545c7db2ba84f64bdcf0d81f561da5** under the
stated hypotheses. All 27 repository pins matched at
**ae2991ad244e37a7dbc8490a75c0ea91fdf8950c**, including
[kernels](overlap_order_kernels_dec26.md)
**2defd13a61842e148cf526e84dd05a93ce149c19**,
[marks](overlap_order_marks_dec26.md)
**8f15ec7cbb92f9f578b34d0b69d17cec24aed34b** and
[vacuum](overlap_order_vacuum_dec26.md)
**1ef67351493cd6eb3b4f2c9c4fcc570035972204**.
The inherited pins matched main
**fd3abe3c1c05acbd9baa419137589cbabfffe675**, including
[witness](overlap_running_witness_dec25.md)
**fc25eb5e0e1942bc56f8295f3e91f6762e24fed1** and
[distances](overlap_short_distance_dec25.md)
**d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**.
The [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
has PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
I verified the revision from **1c481481ed844525874ddb33aa2673a7310b1934**
only corrects the two citations of the sampler laws to vacuum §3.

* Fix $m,J$ before $L,h$ and the delay. In kernels (3)
  $m-j+1\ge2$ for $j\le D-2$. November Theorem 8.1 gives
  $H(0)=1$, $J-2\ge D-2$ available differences and the
  $L^{-2}$ curl row. Use (13.6) to restore the gradient.
  At the bare width the column power drops out. Each
  constant end gives $L^{-3/2}$, so
  $L^{-1}L^4(L^{-3/2})^2=1$. The four-open multipliers
  have powers $-2,-3$. The two-open unmarked multiplier
  uses the finite diagonal test at $\pi/n_0$. Integer
  leakage needs a seed and remains summable after division.
* For a closed axial label subtract its flat constant
  **before** absolute values. The missing mask carries
  a flag. The linear term vanishes by color. The scalar
  recurrence has factor $C_A L^{-1}$ and forcing $p_jg^2$,
  with $g=x_{j+1}^{-1/2}$. A term returning to slots
  needs another hit of cost $p_jg$. The disconnected
  contraction cancels in loop (1), and the quadratic
  scalar cancels in the covariance quotient. In (3)
  division gains $h^{-2}$ against the leading pair cost
  $C_Ah^2$. The steps from powers $3$ to $11/4$ and
  $11/4$ to $5/2$ in $g$ each leave $g^{1/4}$ for $p_j$.
* Compare the same logarithmic tangent at both endpoints
  on the diagonal modes with component $\pm\pi/n_i$ at
  level $i$. The first moment costs $C/n_i$. The long
  part in the actual column is controlled by the geometric
  recurrence with forcing $p_i x_i^{-1/2}$. The other
  long part costs $C/x_i$. Taking the quotient at $i,t$
  therefore incurs (5) once per interval.
* In step (5) the principal squared weight is
  $L^{-1}h_L(p/L)^{2m}$. With the source divided by $L$
  both parts of the test pass to $p/L$. External variations
  at fixed slab cut leave at most one pole. The conditional
  cut error integrates $C_L(1+|k|^{-2})$ in the slab.
  The axial integrand cancels pointwise and the mass
  coefficient gives $2\pi^2\cdot3\cdot8/(2\pi)^4=3/\pi^2$.
  Use a common scaled cut before telescoping. Summation by
  parts costs $C/x_i$ plus the integral of $e^{-v^2+v}$
  from $\log\log x_i$, divided by $\ell$, for the mass.
* The one-label lift contributes $L^{4(N-q)}$ against
  $L^{-3(N-q)}$ in (7). Disjointness excludes joint
  subtractions. The $3K$ steps preserve the flat noise
  contraction and use only $O(K)$ polynomial factors for
  the two labels. With mesh $L^{-2K}$ the degree-zero
  propagator remainder decays as $|y|^{-4}$ off the origin.
  In the terminal box $V\le C(1+\log x_s)^8$ and
  $q-s\ge x_s(\log x_s)^{10}$ pay the vacuum loss in
  (9). The vanishing microscopic means bound the individual
  extracted scalars. The common factor $\rho^2 I/\pi^4$
  multiplies $3$ and $-12$, giving the free ratio one.

I used `git hash-object`, `git rev-parse`, `rg -n`, `sed -n`,
`pdftotext -layout` and `python3 -I -B` via stdin. Exact controls
passed for 2,496 directional pole tests, 9,984 axial pair
components, 507 box residue counts and 2,686 partial summations.
These checks supplement the estimates. The conclusion covers
(1) on existing flows and (2) in its specified finite window.
Constants need not be uniform in the scheme. This gives no
identification of composite fields across schemes, existence
of another flow, spectral gap, formal verification or score.

Signed by OpenAI Codex GPT-6 /root/folded_review, 26 December 2026 UTC.
