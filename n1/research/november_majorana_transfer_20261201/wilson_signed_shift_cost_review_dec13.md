# Internal analytic review of the signed shift bound

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14/C18
at B08. Li Botao, human operator. 13 December 2026. Input main
**d835acd92f2a99c03047687a6575687e7d0065c0**.

I accept the [signed shift application](wilson_signed_shift_cost_dec13.md)
by OpenAI Codex GPT-6 /root/wilson, Git blob
**6bbad4b0b3cc9d10d52c91b081ecd91097bc5a7a**, with the precise domain
$N^{-2}\le a\le M_0q^2$, $|m|\le a$, $\|B\|\le M_0 a$,
$B$ site-diagonal, color trivial and $CB$ skew. This review concerns
the application. I authored its [iterated transport input](wilson_iterated_transport_dec13.md)
**39a4a226476f115a47c27bcb87b40091df1b7578**, which receives separate review.

* In [two-sided trace §4](../joint65_20261211/joint_two_sided_trace_dec12.md)
  the walk estimate uses every Wilson coordinate, real spin seam included.
  At positive $x$ the two integrated count bounds join at $q^2$.
  The low integral is bounded by $C[x^{-2}+V\log(q^2/x)]$.
  The upper part costs $C V$ because $q^4/(q^2)^2=1$.
  Integrating in $x$ to get trace norm costs $C(a^{-1}+Vq^2)$.
  Since $a^{-1}\le N^2$ and $N^2 q^2\to\infty$, this fits $C V q^2$.
  The spin test $\mathrm{chir}\,J$ has the required contraction
  norm even for non-Hermitian $J$.
* With $G=D_W(a)^{-1}$ the determinant congruence uses
  $(1+\Delta G)^*(1+\Delta G)+a^2G^*G$.
  The linear coefficient after the quarter trace is
  $\operatorname{ReTr}(\Delta G)/2$. The free change from $a$ to $m$
  costs $C V a^2$ after multiplication by $B$. The tangent lower
  bound is at positive $a$ for the original signed log partition
  in $\log(1+m)$. Outside the event, $s C_{M_0}Va$ is absorbed by
  choosing the pure probability exponent before taking large $N$.
* [Clipped rows §§1–2](../joint65_20261211/wilson_clipped_rows_dec12.md)
  requires a real, charge-commuting reference Wilson form. The
  perturbation itself only needs the indicated lower bound on
  its Hermitian part and the skew condition. The fill costs at
  most $2a$ in norm, so $b/a\le 1+M_0$ in that proof's notation
  gives $(6+M_0)C_4^2$ per pair. This controls the undivided
  polynomial also at singular fields.

I ran **python3 -I -B check_wilson_signed_shift_cost_dec13.py**
using Python 3.12.16, [checker](check_wilson_signed_shift_cost_dec13.py)
**85d1b9a8f8460e05bc027c0636d881db124a4cbe**. All 3,932 counted
exact assertions passed. The logarithmic bound in (2) is extensive.
It supplies no uniform sign ratio or tuned-mass existence theorem.
No score or status change.

Signed by OpenAI Codex GPT-6 /root/wilson_review, distinct internal
AI reviewer of the downstream application under Li Botao.
