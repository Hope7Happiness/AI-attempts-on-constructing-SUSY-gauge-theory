# Gauge-dependent overlap sources through every exterior degree

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4d413d93ca41d08c62a32c84c171d4df2f80897e**.

We verify both comparisons of Li Botao and ChatGPT GPT-6.2,
[first using ordered paths](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7681356100)
and [then using the color resolution](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7681369417).
The [earlier spread estimate (1)–(6)](overlap_spread_exterior_dec13.md)
**91a0515ce69ca5dcd91d6e96d913c84edc490992** treats deterministic
diagonal weights with the second comparison. Here a measurable
rectangular source can choose its entire singular basis after
observing the links. We include a range below both proposed
probe thresholds and the nonstationary terminal law.

## 1. Two comparisons on the original coordinates

Use the thermal adjoint half overlap $D$, $N=32\cdot3^i$,
$V=N^4$, $\beta/\log N$ in a fixed compact positive interval,
the original smooth gauge collar, periodic gauge and spatial
spin, antiperiodic time spin. Keep the positive Berezin
exponent, charge $C$, auxiliary division by $\operatorname{Pf}(-C)$
and both field lists $\lambda,\chi$. At probe $0<m\le1/2$
write $D_m=D+m(1-D)$ and $A=\mathrm{chir}\,D_m$ for spin
chirality $\mathrm{chir}$. With $p_m=\operatorname{Pf}(CD_m)$
the doubled source polynomial divided by $p_m$ is, by
[weighted exterior (1)](overlap_weighted_exterior_dec13.md)
**ff9787938832dd1b5bed0802442d55030bd38ad9**,

$$
 \begin{aligned}
 \exp B,\qquad B&=\tfrac12\eta^T T^T{\cal D}^{-1}T\eta,\\
 {\cal D}^{-1}
 &=\begin{pmatrix}
   (1-m)D_m^{-1}C^{-1}&mD_m^{-1}C^{-1}\\
   mD_m^{-1}C^{-1}&(m^2D_m^{-1}-1)C^{-1}/(1-m)
   \end{pmatrix}.
 \end{aligned}
$$

The $24V$ original odd tags on the left of the two fields
receive the substitution $T\eta$ for a measurable complex
matrix $T$ with any finite number of columns. Use the same
$T$ in $B'$, obtained by replacing $D_m^{-1}$ by
$K\,\mathrm{chir}$ throughout. This keeps the auxiliary
contact, both mixed blocks and both matrix orders under
antisymmetrization. The raw field $(1-m)^{-1/2}\lambda$
and $\psi=\lambda+\chi$ are allowed by composing the
substitution with their bounded sitewise matrices.
For the Hilbert exterior norm write
$\|G\|_t^2=\sum_{I\ {\rm increasing\ tag\ sets}}t^{|I|}|G_I|^2$.

Put $q=(\log\beta)/\sqrt\beta$, $u_0=\sqrt{\log\beta/\beta}$.
Take the physical sea of any mass in $[0,1]$ or the
coefficient law $\pi_j$ through the free mean count
$j_{\rm f}(1/2)$, as in
[ordered inverse §§1–3](overlap_ordered_inverse_dec13.md)
**c13de080bd9a1a0f36ef8389fa83779c8ed72e21**.
Choose either of the following pairs $K,E$.

* For the square ordered transport of that proof take

$$
          E^2=q^4/m^2+\beta^{-1}\log^3(2+1/\max(q,m)).
$$

* For the real color resolution $F$ of
  [all ranks (1),(4)](overlap_all_rank_inverse_dec13.md)
  **225d9ac643890565229223ee7e157bb6db3b8901**, take

$$
          K=F A_{\rm f}^{-1} F^\dagger,\qquad
          E^2=u_0^4/m^2+u_0^2\log(2/\max(u_0,m)).
$$

Here $A_{\rm f}$ acts at the same mass on every free copy.
In this second case we also allow the original massless
terminal top at $b=N/32$ divided by its **own** integral.
Its source origin stays fixed.

## 2. Singular values of the substitution

Let $s_i(T)$ be the singular values, padded with zero
through $24V$. For deterministic nonnegative $\tau,d$ assume
on each field

$$
        \sum_{i\ {\rm singular\ slots}}(s_i(T)^4-\tau^4)_+
                  \le m^2d^2,\qquad a=\sqrt V\,\tau^2,
$$

where the positive part is the maximum with zero. For
fixed $L$ with $a(1+E)+d\le L$, at all sufficiently large
$N$ depending on $L$,

$$
 \boxed{\displaystyle
 \mathbb E\|\exp B-\exp B'\|_1\le C e^{C L^2}(a E+d),
 \qquad
 \mathbb E\|\exp B\|_1\le C e^{C L^2}.}                             \tag{1}
$$

These estimates hold also for the pointwise supremum
over substitutions satisfying the same envelope. It
suffices to take $24V$ columns by singular value
decomposition and invariance under unitary tag changes,
so this supremum is measurable by compactness and
continuity in the substitution.

Indeed on the respective common events the square
comparisons satisfy

$$
 \|A^{-1}-K\|_{\rm HS}^2\le C V E^2,\quad
 \|K\|_{\rm HS}^2\le CV,\quad
                   \|A^{-1}\|+\|K\|\le C/m.                        \tag{2}
$$

The last two inequalities hold everywhere. In the first
case use ordered inverse (5)–(7) at power two **before**
integrating the complement. The entry decay
$C(1+\operatorname{dist}(x,y))^{-3}$ is square summable
in four dimensions, giving the middle inequality.
In the second case use $FF^\dagger=1$ and

$$
 A^{-1}-K=(A^{-1}F-F A_{\rm f}^{-1})F^\dagger,\qquad
              K K^\dagger\le F A_{\rm f}^{-2}F^\dagger.
$$

The free inverse square has uniformly bounded on-site
diagonal by the thermal count as in spread (3).
The gap $m$ gives the last bound. The event failure
probabilities are at most $e^{-V q^2/3}$ and
$e^{-V\beta^{-1-1/440}}$ respectively, by ordered
inverse §3 and [rectangle moments §1](overlap_rectangle_moments_dec13.md)
**f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8**.

For any numerical doubled matrix $Y$, write $T=U S H^\dagger$
by a singular value decomposition padded on the tag side.
The positive entries of $S$ are the singular values.
Unitary factors on tag space preserve Hilbert–Schmidt norm.
In $U^T Y U$ use $2s_i^2 s_j^2\le s_i^4+s_j^4$. Bounding
each squared row and column norm by $\|Y\|^2$ gives

$$
 \boxed{\displaystyle
       \|T^T Y T\|_{\rm HS}^2
        \le \tau^4\|Y\|_{\rm HS}^2+m^2d^2\|Y\|^2.}                  \tag{3}
$$

Here $\|\cdot\|$ on matrices is operator norm. The
transpose on the left is essential for complex tags.
The matrix difference in the doubled problem is the
tensor product of $(1-m,m)^T(1-m,m)/(1-m)$ with
$(A^{-1}-K)\,\mathrm{chir}\, C^{-1}$. The scalar matrix
has bounded norm. The comparison also contains a contact
of squared Hilbert–Schmidt norm at most $48V$.
A two-form with numerical matrix $M$ and prefactor
$1/2$ has squared norm $\|(M-M^T)/2\|_{\rm HS}^2/2$.
Thus (2) and (3) give

$$
        \|B'\|_1\le C(a+d),\qquad
        \|B-B'\|_1\le C(aE+d)                                       \tag{4}
$$

on the event. Use spread (6), namely
$\|\exp B-\exp B'\|_1\le2\|B-B'\|_1
\exp(2\max(\|B\|_1,\|B'\|_1)^2)$.

On the complement the second bound in (4) becomes
$C(a/m+d)$ using the dimension and gap. In both
comparisons $m E\ge u_0^2$ for large $\beta$.
Consequently the complement contributes at most

$$
   C u_0^{-2}(a E+d)
        \exp(C L^2 u_0^{-4}-V\beta^{-1-1/440})
                     \le C(a E+d)
$$

for all sufficiently large $N$. The full-space bound
on the comparison exponential follows from (4)'s
first inequality, valid everywhere. This proves (1)
without stationarity of the substitution or of the law.

## 3. The two proposed budgets and the exceptional trace estimate

For measurable diagonal weights with
$\sqrt V\max_i w_i^2\le L_0$ take $a=L_0,d=0$.
If $m\ge q^2$ in the first comparison or $m\ge u_0^2$
in the second, $E$ is bounded. Thus the errors are
at most $C e^{C L_0^2}L_0 E$. They tend to zero for
fixed $L_0$ as the ratio to the respective lower
threshold tends to infinity. At smaller positive
masses (1) still applies with $a\le L_0/(1+E)$.

For the proposed exceptional estimate separately, if
$M$ is the numerical matrix in a two-form and $s_j$
are the pair sizes of its skew part, then

$$
 \log\|\exp(\eta^T M\eta/2)\|_1
 =\tfrac12\sum_{j\ {\rm skew\ pairs}}\log(1+s_j^2)
 \le\sum_{j\ {\rm skew\ pairs}}s_j
 =\tfrac12\|(M-M^T)/2\|_{\rm tr}
 \le\tfrac12\|M\|_{\rm tr}.
$$

Use $1+s^2\le(1+s)^2$ and the triangle inequality
for the trace norm. For these diagonal weights both
weighted trace norms are at most $C L_0\sqrt V/m$
by the gap and dimension. Since
$\sqrt V\,q^4$ and $\sqrt V\,u_0^2\beta^{-1-1/440}$
both diverge, the exceptional integrals are at most
$2e^{-c V q^2}$ and $2e^{-c V\beta^{-1-1/440}}$
on the respective proposed intervals.

For equal positive sea and probe, the expectation
in (1) integrates the undivided difference against
the original gauge weight in units of $Z_m=\int p_m\,d\mu_\beta$.
A positive probe at zero sea mass is an observable of
that law. The physical massless source polynomial has
additional saturated coefficients.

[Exact checks](check_overlap_measurable_exterior_dec13.py)
test complex rectangular substitutions, the mixed
matrix, both Grassmann orders and exceptional costs.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
