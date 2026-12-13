# The full massless overlap error in terms of a low-mark probability

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4d413d93ca41d08c62a32c84c171d4df2f80897e**.

## 1. Undivided polynomial in the original vacuum units

Use the thermal adjoint half overlap $D$, $N=32\cdot3^i$,
$V=N^4$, $\beta/\log N$ in a fixed compact positive interval,
periodic links and spatial spin, antiperiodic time spin,
original smooth gauge weight $d\mu_\beta$ and charge $C$.
Keep independent odd tags $\eta,\zeta$ in
[the local spurion integral (1)–(4)](local_mass_spurion_full_sources.md)
**f147a4b3a61fe622be2d04e432dcf75577bb3149** at mass zero,
with real weight $w\ge0$,

$$
 \Phi=\frac{1}{\operatorname{Pf}(-C)}
      \int d\lambda\,d\chi\,
        \exp\left(\tfrac12\lambda^T CD\lambda
           -\tfrac12\chi^T C\chi+w\eta^T\lambda+w\zeta^T\chi\right).
$$

Write $p_t=\operatorname{Pf}(C[D+t(1-D)])$ and
$Z_t=\int p_t\,d\mu_\beta$. The vacuum $p_0$ may vanish.
For $A=\mathrm{chir}\,D$ with spin chirality $\mathrm{chir}$,
use $K=F A_{\rm f}^{-1}F^\dagger$ from the real color
resolution and **massless** free thermal inverse of
[all ranks (1),(5)](overlap_all_rank_inverse_dec13.md)
**225d9ac643890565229223ee7e157bb6db3b8901**. Put

$$
 \begin{aligned}
 B'&=\tfrac12 w^2(\eta^T K\,\mathrm{chir}\, C^{-1}\eta
                               -\zeta^T C^{-1}\zeta),\\
 {\cal E}&=\frac1{Z_0}\int\|\Phi-p_0\exp B'\|_1\,d\mu_\beta ,
 \qquad \|G\|_1^2=\sum_{I\ {\rm increasing\ tag\ sets}}|G_I|^2 .
 \end{aligned}
$$

All $24V$ tags occur. This coefficient norm equals the
supremum of the same norm after all complex rectangular
substitutions of operator norm at most one, field by field.
Indeed every exterior power of such a map is contractive
by singular value decomposition, and identity is allowed.

For $v_i$ the squared singular values of $D$ once per
quartet let

$$
 t=\frac{w^2}{\sqrt{1+w^4}},\qquad Vw^4\le C_0,\qquad
 h=\beta^{-1/2},\qquad q=\frac{\log\beta}{\sqrt\beta}.
$$

Take the original sea with probability density $p_t/Z_t$
against $d\mu_\beta$. Given the links, mark each quartet
independently with probability
$t^2(1-v_i)/(v_i+t^2(1-v_i))$ as in
[logarithmic cost §1](overlap_logarithmic_cost_dec13.md)
**fab3712802ffa5f5e131a1cf3d86986ab8e60672**.
For positive $t$ the conditional probability of no
mark with $v_i\le h^2$ is

$$
    \rho=\prod_{\substack{i\ {\rm quartets}\\v_i\le h^2}}
                \frac{v_i}{v_i+t^2(1-v_i)} .
$$

At $t=0$ take no marks and $\rho=1$. Write
$\mathbb E_t$ for the expectation and $z=Z_t/Z_0$.
With $\alpha_N=V^{-1}\sum_{i\ {\rm free\ quartets}}
(1-v_{i,\rm f})/v_{i,\rm f}$ at the same spin seam,
we prove

$$
 \boxed{\begin{aligned}
 \frac1{Z_0}\int\|\Phi\|_1\,d\mu_\beta
        &=(1+w^4)^{6V} z,\\
 \left|{\cal E}-(1+w^4)^{6V} z\,\mathbb E_t\sqrt{1-\rho^2}\right|
        &\le C q,\\
 \frac1{Z_0}\int\left|p_t\rho-e^{V\alpha_N t^2}p_0\right|\,d\mu_\beta
        &\le C q^2 .
 \end{aligned}}                                                       \tag{1}
$$

Constants depend only on $C_0$ and the coupling interval.
The second line gives an absolute error independent of $z$.
In particular,

$$
 \boxed{\displaystyle
 {\cal E}\longrightarrow0
 \quad\Longleftrightarrow\quad
 \Pr_t(\text{at least one low mark})\longrightarrow0
 \quad\Longleftrightarrow\quad
                   z-e^{V\alpha_N t^2}\longrightarrow0 .}            \tag{2}
$$

## 2. Orthogonal separation including singular fields

For invertible $D$ the $\lambda$ covariance is
$D^{-1}C^{-1}$ and the independent $\chi$ covariance
is $-C^{-1}$. By the skew-pair calculation of
[exterior marks §2](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**, every
singular pair of size $a$ in the unweighted covariance
contributes $(1+w^4a^2)^{1/2}$ to the exterior norm.
There are two pairs of size $1/\sqrt{v_i}$ per
quartet and $6V$ auxiliary pairs of size one.
Multiplying by $p_0=\prod_{i\ {\rm quartets}}v_i$ gives

$$
 \|\Phi\|_1
    =(1+w^4)^{3V}\prod_{i\ {\rm quartets}}(v_i+w^4)
    =(1+w^4)^{6V}p_t .                                              \tag{3}
$$

The last equality uses the full quartet identity
$p_t=\prod_{i\ {\rm quartets}}[v_i+t^2(1-v_i)]$.

Let $\Pi_h$ be the orthogonal spectral projection of
$|D|$ through $h$ and $\Pi_>=1-\Pi_h$. It commutes
with $D$ and $\mathrm{chir}$, and $\Pi_h^T C=C\Pi_h$
by [massless visibility §2](overlap_massless_visibility_dec13.md)
**ca086e01f04d37a84e73e96fae2f9d41ccf9fd98**.
Write $\Phi_>$ for $\Phi$ at $\Pi_>^T\eta,\zeta$.
This is an orthogonal projection in coefficient space
keeping the component with no low $\lambda$ slot in
the adapted orthonormal basis. Thus

$$
 \begin{aligned}
 \Phi_>&=p_0\exp B_>,\\
 B_>&=\tfrac12 w^2
       (\eta^T\Pi_>D^{-1}C^{-1}\eta-\zeta^TC^{-1}\zeta),\\
 \|\Phi-\Phi_>\|_1^2&=\|\Phi\|_1^2-\|\Phi_>\|_1^2,\qquad
 \|\Phi_>\|_1=\|\Phi\|_1(1+w^4)^{-d}\rho ,                          \tag{4}
 \end{aligned}
$$

where $d$ counts the low quartets. The inverse acts
only on the high subspace. Indeed
$\Pi_>D^{-1}C^{-1}\Pi_>^T=\Pi_>D^{-1}C^{-1}$,
and each low quartet removed from the norm supplies
$v_i/(v_i+w^4)$, exactly its factor in $\rho$
divided by $1+w^4$.

For singular $D$ take
$D_\theta=(1+e^{\mathrm i\theta}(2D-1))/2$
at real angles tending to zero off the finite set of
singular phases modulo $2\pi$, holding $\Pi_h$ fixed.
It commutes with $D_\theta$, and charge transpose
still holds. The high inverse converges on its range,
so the first line of (4) follows by polynomial continuity
with $p_0=0$. At these angles the modulus of the
Pfaffian times the physical Gaussian norm equals
$\det(D_\theta^\dagger D_\theta+w^4 1)^{1/4}$,
by pairing the singular values of the charge-skew
matrix. This needs no persistence of the quartet
grouping at nonzero angle. Its limit gives (3) with
all saturated terms. For $w>0$ a zero forces $\rho=0$.
For $w=0$ both polynomials in (4) equal the vacuum.
This proves (3)–(4) on the full gauge space.

## 3. The high quartet product

Use the common event of
[threshold erasure §§2–3](overlap_threshold_erasure_dec13.md)
**8cbc9b166efa367fa3b6457ab8f4e26425ef2850**, with failure
probability at most $e^{-V\sigma}$ at both $0$ and $t$,
$\sigma=1/[\beta(\log\beta)^2]$. On this event, for
$u_0=\sqrt{\log\beta/\beta}$ we have $d\le CV u_0^4$
and for $a_i=(1-v_i)/v_i$ above $h^2$,

$$
 \left|\frac1V\sum_{\substack{i\ {\rm quartets}\\v_i>h^2}}
                        a_i-\alpha_N\right|\le C q^2,\qquad
 \sum_{\substack{i\ {\rm quartets}\\v_i>h^2}} a_i^2
                                       \le CV(\log\beta)^2 .
$$

The identity $p_t\rho=p_0\prod_{v_i>h^2,\ {\rm quartets}}
(1+t^2a_i)$ holds even at a forced zero. The logarithm
of the product differs from $V\alpha_N t^2$ by at most
$C(V t^2 q^2+V t^4(\log\beta)^2)\le C' q^2$ by
$0\le y-\log(1+y)\le y^2/2$ at $y\ge0$.
Here $Vt^2\le C_0$ and $\alpha_N$ is bounded.
By [coefficient laws (3)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**, the Lipschitz
first correction and the free odds bound,

$$
  0\le\log z\le CV(t^2+t/\beta+\beta^{-221/220})=o(V\sigma).
$$

Thus the exceptional integrals of $p_t$ and $p_0$
divided by $Z_0$ together cost at most $2e^{-V\sigma/2}$
eventually. This proves the last line of (1).
In particular $z\mathbb E_t\rho\le C$ even if $z$ is large.

## 4. The high Gaussian and the absolute error

Threshold erasure §2 verifies the fourth moment on
this event. The proof of all ranks (1) and its band
sum in §4 therefore apply unchanged. Above $u_0$
use (5) of all ranks multiplied by $F^\dagger$.
The squared Hilbert–Schmidt cost of $K$ on the
remaining rows is at most $CV u_0^2$ by (1) there.
On $h<|D|\le u_0$ the remaining true inverse costs
at most $CV u_0^4/h^2=CV q^2$ by the count. Therefore

$$
     V^{-1}\|\Pi_>A^{-1}-K\|_{\rm HS}^2
                \le C[u_0^2\log(2/u_0)+q^2]\le C' q^2 .
$$

With the original spin and charge factors and
$w^2\sqrt V\le\sqrt{C_0}$, we get
$\|B_>-B'\|_1\le C q$. Also $\|B'\|_1\le C$
on every field by [spread exterior §2](overlap_spread_exterior_dec13.md)
**91a0515ce69ca5dcd91d6e96d913c84edc490992**,
whose diagonal estimate uses just the free count
and the nonzero thermal grid gap, also at zero mass.
Consequently spread (6) bounds
$\|\exp B_>-\exp B'\|_1\le C q$ on the event.
Off the event use $\|\Phi_>\|_1\le\|\Phi\|_1$
and (3) before integration. By §3 this yields

$$
          \frac1{Z_0}\int\|\Phi_>-p_0\exp B'\|_1\,d\mu_\beta
                                \le C q .                            \tag{5}
$$

By the reverse triangle inequality we may thus replace
the difference defining $\mathcal E$ by $\Phi-\Phi_>$
with error at most $C q$. By (3)–(4) its integrated
norm is exactly
$(1+w^4)^{6V} z\,\mathbb E_t\sqrt{1-(1+w^4)^{-2d}\rho^2}$.
On the event the difference of this square root and
$\sqrt{1-\rho^2}$ is nonnegative and bounded by

$$
       \rho\sqrt{1-(1+w^4)^{-2d}}
                    \le \rho\sqrt{2d w^4}\le C u_0^2\rho .
$$

Use $z\mathbb E_t\rho\le C$ and the exceptional
estimate of §3. This proves (1). Finally set
$r=1-\mathbb E_t\rho$. Then

$$
       r\le\mathbb E_t\sqrt{1-\rho^2}\le\sqrt{2r},
 \qquad |z(1-r)-e^{V\alpha_N t^2}|\le C q^2 .
$$

Since $z\ge1$, $r\to0$ is equivalent to the last
limit in (2), and implies bounded $z$. The error
bounds prove both directions of (2).

The event in (2) includes marks forced by exact zeros.
These results give no automatic upper bound for $z$
at every $Vw^4\le C_0$. The actual terminal substitution
has a different operator norm.

[Exact checks](check_overlap_massless_exterior_dec13.py)
test the full undivided norm, singular sectors,
orthogonal separation and low-mark formula.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
