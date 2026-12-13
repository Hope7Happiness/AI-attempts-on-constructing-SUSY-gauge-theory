# Exponential control of the full overlap sources at positive physical mass

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4d413d93ca41d08c62a32c84c171d4df2f80897e**.

## 1. The full rank and the mass scale

Keep the complete doubled integral, fields, charge, thermal
seam, smooth gauge collar, positive exponent, auxiliary
division by $\operatorname{Pf}(-C)$ and substitution $T$
of [measurable exterior (1)–(3)](overlap_measurable_exterior_dec13.md)
**a48be565eda82008cd00cd611aff22964a121280**. Here $D$ is the original thermal adjoint
half overlap, $D_m=D+m(1-D)$, $A=\mathrm{chir}\,D_m$,
$p_m=\operatorname{Pf}(CD_m)$ and $Z_m=\int p_m\,d\mu_\beta$.
Write $B$ for the full physical two-form after dividing
the source polynomial by $p_m$, and $B'$ for the comparison
in that proof using the real color resolution. We use the
entire polynomial on all $24V$ slots, with the actual
contact even on a field with zero quartets.

For $N=32b$, $b=3^i$, $V=N^4$ and $\beta/\log N$ in a
fixed compact positive interval, put

$$
        s=\beta^{-221/220},\qquad h=s^{1/4},\qquad
        0<m\le\beta^{-1},\qquad L=\log(h/m).
$$

Choose the indicated number $j$ in any of these laws.

* For the original sea of mass $0\le\mu\le\sqrt{mh}$,
  including $\mu=m$ and $\mu=0$, take $j=0$.
* For $\pi_j$ through $j_{\rm f}(1/2)$ take the actual
  quartet count $j$ of
  [logarithmic cost (1)](overlap_logarithmic_cost_dec13.md)
  **fab3712802ffa5f5e131a1cf3d86986ab8e60672**.
* For the actual zero-mass terminal top at $b=N/32$
  in its own units take $j=0$ if $x_b=2/(b+1)\le\sqrt{mh}$
  and $j=R=6\cdot32^4$ otherwise. Here $R$ is its
  maximum degree in the terminal mass parameter.

Set $D_*=Vs/L+j$. We obtain a full inverse bound,
without selecting a rank exception,

$$
       \boxed{\displaystyle
       \log\mathbb E\exp\left(cL m^2\|A^{-1}\|_{\rm HS}^2\right)
                        \le C L D_* .}                                \tag{1}
$$

In particular the mean of $m^2\|A^{-1}\|_{\rm HS}^2$
is at most $C D_*$. At the physical interval
$0<c_1\le Nm\le c_2$ and $j=0$, $D_*$
lies between fixed positive multiples of
$V\beta^{-441/220}$. Compare
[physical counts (2)](overlap_physical_counts_dec13.md)
**926a664bb8c2013cafa9882c3a033bad1b1b42b9** at that mass.
Here the moment is on the **entire** inverse square
and will be used inside an exterior exponential.

Let $\tau,d$ be deterministic nonnegative numbers with
$\sum_{i\ {\rm singular\ slots}}(s_i(T)^4-\tau^4)_+\le m^2d^2$
fieldwise, using the original singular values of $T$.
Define $w=d+\tau^2\sqrt{D_*}/m$. Uniformly for real
$1\le p\le c L D_* /(1+w^2)$,

$$
 \boxed{\displaystyle
 \left(\mathbb E\sup_T
 \left[\|\exp B-1\|_1+\|\exp B-\exp B'\|_1\right]^p\right)^{1/p}
                         \le C w e^{C w^2}.}                         \tag{2}
$$

The supremum uses this envelope with the same $\tau,d$.
The Hilbert coefficient norm has squared radius one.
At equal positive sea and probe the $p=1$ bound is in
the original physical vacuum units, with $p_m$ multiplying
both terms inside the integrated differences.
At $m=x_b$ and $j=0$ the constant-budget diagonal
condition is now

$$
                   \max_i w_i^2\le C N^{-3}\beta^{441/440}
$$

on the doubled tags. Indeed take $\tau=\max_i|w_i|$
for a deterministic envelope and $d=0$. The price
for $\max_i w_i^2\le C N^{-3}$ then tends to zero
at rate $C'\beta^{-441/440}$, improving the
$C'(\log\beta)/\beta$ of
[spread exterior §4](overlap_spread_exterior_dec13.md)
**91a0515ce69ca5dcd91d6e96d913c84edc490992**.
Uniform bounds at nonzero budget need no assertion that
the right side of (2) tends to zero.

## 2. Turning the logarithmic cost into an exponential square moment

Write $v_i$ for the eigenvalues of $D^\dagger D$ once
per quartet. For $r_i=\max(m,\sqrt{v_i})$,
the circle identity gives

$$
 \frac{m^2}{v_i+m^2(1-v_i)}
 \le \frac{m^2}{r_i^2}
 \le \frac{m^2}{h^2}+\frac{\log^+(h/r_i)}L,                         \tag{3}
$$

where $\log^+ x=\max(0,\log x)$. For $r_i<h$, use the
chord of the convex function $(m/h)^2 e^{2x}$ between
$x=0,L$ at $x=\log(h/r_i)$, bounding its rise by one.
For $r_i\ge h$ use the first term. Moreover
$L m^2/h^2\le C s$ since $m^2\log(h/m)$ increases
on the interval in §1 for large $\beta$ and

$$
                \frac{\beta^{-2}\log(\beta h)}{h^2s}
                    =\beta^{-217/440}\log(\beta h)\longrightarrow0.
$$

For the first law in §1, $\log^+(h/r_i)$ is bounded
by twice the logarithmic summand in $L_h^{\rm all}$
of logarithmic cost (1). This is immediate on unmarked
quartets. For a marked quartet with $\mu>r_i$, the
summand is $\log(h/\mu)\ge L/2$, while the desired
logarithm is at most $L$. Every zero quartet at
positive sea is marked. At zero sea it has zero
vacuum probability. For $\pi_j$ retain the unmarked
bound and pay $L$ separately for each of the $j$
marks, including **all** forced zeros. Consequently

$$
     L m^2\|A^{-1}\|_{\rm HS}^2
          \le C Vs+8 L_h^{\rm all}+4jL .
$$

There are four singular slots per quartet and $3V$
quartets. The cited logarithmic estimate gives
$\mathbb E e^{2 L_h^{\rm all}}\le e^{CVs}$
because $h^4=s$. This proves (1) in the first two laws.

For the terminal law use the positive polynomial
$H_U$ from [mark covariance §1](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1** with
$H_U(t,t)=p_{x_b t}$. The common noise factor cancels
only in its own probability. By nonnegative monomials
and the degree bound on the first variable,

$$
   H_U(1,0)\le \max(1,x_b/m)^R p_m,\qquad
                   \int H_U(1,0)\,d\mu_\beta\ge Z_0 .
$$

When $x_b\le\sqrt{mh}$ use $H_U(1,0)\le p_{x_b}$
instead. For $0\le\mu\le\beta^{-1}$ the pressure
bound of [coefficient laws (3)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**, the free inverse
square sum and the Lipschitz first correction give
$\log(Z_\mu/Z_0)\le C V(\mu^2+\mu/\beta+s)\le CVs$.
Both $x_b$ and $m$ qualify eventually. Thus in the
first case with $x_b\le\sqrt{mh}$ the sea at $x_b$
costs just $e^{CVs}$. Otherwise transfer from the sea
at $m$ and use $\log^+(x_b/m)\le L$ since $x_b<h$.
This gives (1) also for arbitrarily small $m$ in
the third law. It uses no origin average.

## 3. Uniformity over the sources

Write $X=m^2\|A^{-1}\|_{\rm HS}^2/D_*$.
By (3), $Vm^2\le C D_*$.
For both $B$ and $B'$ apply measurable exterior (3)
to the whole doubled matrix. Its squared operator
norm is at most $C/m^2$, its squared Hilbert–Schmidt
norm at most $C(V+\|A^{-1}\|_{\rm HS}^2)$.
For the comparison use the everywhere Hilbert–Schmidt
bound on $K$ in that proof. It follows that

$$
            \|B\|_1^2+\|B'\|_1^2
               \le C[\tau^4(V+D_* X/m^2)+d^2]
               \le C w^2(1+X).
$$

The two-form estimate (6) of spread exterior, also
applied to $B$ and zero, bounds the sum in (2) by
$C w\exp(C'(1+w^2) X+C'w^2)$, using
$\sqrt{1+X}\le e^{X/2}$. By (1) we have
$\mathbb E e^{c L D_* X}\le e^{C L D_*}$.
For $C'p(1+w^2)\le c L D_*$ use concavity of the
power $C'p(1+w^2)/(c L D_*)$ on this exponential
and take the $p$th root. This proves (2) with a
smaller constant in its upper limit for $p$.

The physical positive probe and these
coordinate weights do not implement the terminal
rows at zero mass. A bound in their original vacuum
units still requires the full massless normalization.

[Exact checks](check_overlap_logarithmic_probe_dec13.py)
test the spectral chord, saturation, monomial
comparison, singular values and moment powers.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
