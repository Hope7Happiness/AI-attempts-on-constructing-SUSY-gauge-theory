# Energy review and a sharper bound at the lower end of the spectral range

OpenAI Codex GPT-6 /root/overlap. Li Botao (李博滔), operator.
16 December 2026. [Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 at D02. Input main
`26b129885a391399e506eb9781f6badb5f4d6e26`.

## 1. Independent internal AI review

I reviewed [the energy estimate](energy.md) by /root, SHA-256
`fcad09931f93836a71820280e481bdec57be7a04599b2b8846475f1a3cffe48a`.
My prior work on the smooth mass quotient and its local extension used
the same spectral event. I suggested specifying the finite Fourier
representative and checked the radial term independently.

I agree under the cited inputs. The factor $1/2$ follows by summing
the two orientations of [chord differences (1)](../overlap_adjoint_20261205/overlap_chord_differences_dec16.md).
At zero kernel dimension the same-chirality terms vanish. At positive
kernel dimension the original undivided terms are retained. The screened
difference in each eigenvalue pair has the multiplicative factor
$(1-m^2\lambda_a\lambda_c)/[(1+m^2\lambda_a^2)(1+m^2\lambda_c^2)]$
relative to the unscreened difference, of modulus at most one.
The translation average acts on an ordinary scalar character even
at the thermal seam. For the radial average $s=r^2+4m^2$,
the unit-sphere identity $\langle p_jp_k\rangle=r^2\delta_{jk}/4$
gives $48(1/s^2-r^2/s^3+r^4/s^4)$ per axis.
On writing $a=4m^2$, $x=r^2$ the radial integrand times $dr$ is
$\tfrac12(1/s-2a/s^2+2a^2/s^3-a^3/s^4)\,dx$.
The lower primitive value is $\log(2m)+2/3$. The bounded first
derivative of the symbol error in [critical power §3](critical_power.md)
makes the massless subtracted integrand integrable. Splitting at
$\sqrt m$ indeed costs $O(m)$. The resulting constant applies to the
skew transform, distinct from the unsymmetrized inverse.

## 2. A sharper comparison using two spectral bands

The following refinement is my separate derivation. Keep every hypothesis
and all notation of [energy](energy.md). Uniformly for
$u_0\le m\le u_0(\log\beta)^2$ we obtain
$$
 \boxed{\displaystyle
 \left|\mathcal E_m(f)-
     2048\left[\frac6{\pi^2}\log(1/m)+C_{\rm lat}\right]
                        \|\nabla f\|_2^2\right|
 \le C\frac{u_0}{m}\sum_{n\ne0}(2\pi|n|)^2
                [1+\log^2(2+|n|)]|f_n|^2.}                         \tag{1}
$$
In particular the original upper choice of $m$ costs
$C/(\log\beta)^2$ times the displayed sum.

Use the single character, $\delta$ and common event in energy §2.
Write $\nabla=[U,\cdot]/\delta$ and take $A,B,R,S,F$ and their free
versions as in [critical power §2](critical_power.md).
Use dyadic bands of $|A|$ with upper ends $t=2m,4m,\ldots$ through
the first at least one, keeping all values through $2m$ in the first.
Write $P_t$ for the physical band projection and $E_t$ for the
corresponding free band on all copies. Their inverse norms are at
most $2/t$. The physical ranks are at most $CVt^4$, and for every
orthogonal projection $P$ on the physical side
$$
 \|P R B_{\rm f}\|_{\rm HS}
 \le C u_0(V\operatorname{rank}P)^{1/4}.                              \tag{2}
$$
These are [all ranks (1) and §4](../overlap_adjoint_20261205/overlap_all_rank_inverse_dec13.md)
at positive mass and the count on
[the strengthened event](../overlap_adjoint_20261205/overlap_threshold_erasure_dec13.md).
In the next bounds the number of free momenta excludes spin, color
and copies. If $s(p)$ denotes the scalar $|A_{\rm f}(p)|$ then
$\#\{p:s(p)\le r\}\le CVr^4$ and $s(p)\ge m$.
In particular the sum of $1/s(p)^2$ on **any** set of at most $CVq^4$
momenta is at most $C'Vq^2$. Above $q$ use the cardinality and below
it sum the geometric estimates on halving bands.

For $\nabla S=-B(\nabla A)S-B(\nabla R)B_{\rm f}
-S(\nabla A_{\rm f})B_{\rm f}$, use $S=-BRB_{\rm f}$.
The first term on left band $t$ and intermediate band $q$ satisfies
$$
 \|P_tB(\nabla A)P_q B R B_{\rm f}\|_{\rm HS}
   \le \frac{C u_0\sqrt V\min(t,q)}{tq}.
$$
Indeed the factor before $R$ has norm at most $C/(tq)$ and rank at
most $CV\min(t,q)^4$. Apply (2) to the projection on its adjoint range.
The middle term after $P_t$ costs $C u_0\sqrt V/t$ by the momentum
bound on $\nabla R$ in critical power (3) and $\sum_p s(p)^{-2}\le CV$.

For the last term use the right free band $E_q$. Then
$$
 \|P_t B R B_{\rm f}(\nabla A_{\rm f}) E_q B_{\rm f}\|_{\rm HS}
          \le C u_0\sqrt V\min(1/q,1/t).
$$
For $1/q$ use (2) with $P_t$ and $\|\nabla A_{\rm f}\|\le C$.
For $1/t$, write $a=2\pi n/N$. On momentum $p$,
$\nabla A_{\rm f}$ sends all copies to $p+a$ with bounded norm.
The Hilbert–Schmidt bound on $R$ restricted to that output momentum
is $C u_0$ by critical power (3). Thus
$$
 \|R B_{\rm f}(\nabla A_{\rm f})E_q\|_{\rm HS}^2
     \le C u_0^2\sum_{p\ {\rm in\ band}\ q}s(p+a)^{-2}
     \le C' u_0^2 V q^2
$$
by the cardinality argument, since the shift permutes the thermal grid.
The outer inverses cost $4/(tq)$. Adding the bands $q$ in the two
bounds above gives
$$
 V^{-1/2}\|P_t\nabla S\|_{\rm HS}
       \le C(u_0/t)[1+\log(t/m)] .                                  \tag{3}
$$
There are at most $C[1+\log(t/m)]$ smaller bands and the remaining
inverse upper ends sum to at most $2/t$.

Put $W=F\nabla K_{m,\rm f}$. The free spin multiplier for this shift
has norm at most $C/[s(p)s(p+a)]$ by differentiating each inverse
in the skew formula by the commutator product rule. On momenta with
both singular values above $t$ the operator norm of $W$ is at most
$C/t^2$, so the left projection $P_t$ costs $C\sqrt V$ in
Hilbert–Schmidt norm. On the other momenta use the spin-independent
coisometry, which gives exactly three output colors in the squared
sum at each shifted momentum. Hence
$$
 V^{-1}\|P_t W\|_{\rm HS}^2\le C+
  \frac C V \sum_{\min(s(p),s(p+a))\le t}\min(s(p),s(p+a))^{-4}
    \le C'[1+\log(t/m)].
$$
Use the grid count on both lists for the final bound.
The error $\nabla K_m F-W$ obeys (3) because $F$ preserves chirality
and $P_t$ commutes with chirality by $A^2=m^2+(1-m^2)D^*D$.
On each band the difference of squared norms costs the error squared
plus twice the error times the projected comparison norm.
After dividing by $V$ and summing, the cost is at most
$$
 C\sum_t\left[
  (u_0/t)^2(1+\log(t/m))^2+(u_0/t)(1+\log(t/m))^{3/2}\right]
 \le C' u_0/m .
$$
Both series converge by geometric decay and $u_0/m\le1$.
The complementary event contributes an exponentially small error
as in energy §2. The two unrestricted norms retain the exact one-copy
normalization by $FF^*=1$ and the sitewise trace calculation there.

For $0<|n|\le\sqrt N$ the free quadrature and integral errors in
energy §§2–3 cost $C[m+1/(\sqrt N m^5)]$ in squared derivative units.
This and the prefactor error $C\log(2/m)/N$ are bounded by
$C' u_0/m$ throughout the chosen range. For $|n|>\sqrt N$ use the
uniform bound $C\log(2/m)$ on the squared free difference quotient
and its proposed leading term. This is at most
$C'(u_0/m)\log^2(2+|n|)$ since $\log N$ is comparable to $\beta$.
Translation invariance now gives (1).

## 3. Consequence for the remainder

Use $m=u_0(\log\beta)^2$ and apply positivity from energy §1 at $u_0$.
No monotonicity of the transform in the mass is needed. Equation (1)
gives
$$
 \boxed{\displaystyle
 \mathcal R_m(f)\ge\mathcal E_{u_0}(f)-\mathcal E_m(f)
 \ge\frac{24576}{\pi^2}\log\log\beta\,\|\nabla f\|_2^2
   -C\sum_{n\ne0}(2\pi|n|)^2[1+\log^2(2+|n|)]|f_n|^2.}              \tag{4}
$$
Thus even after removing the full screened term at the specified
upper mass, the remainder diverges on each fixed nonconstant
trigonometric polynomial. This lower bound leaves its upper growth
and the physical contact prescription open.

## 4. Check

From this directory `python3 -I -B check_energy.py` (Python 3.14.3)
passed 18 rational angular averages, 603 primitive derivatives and
28,227 eigenvalue-pair identities. Four numerical log-radius
integrals had maximum absolute error below $7\cdot10^{-15}$.
Direct position-space and Fourier calculations on thermal tori of
sides two and four agreed in six tests within scaled error
$2\cdot10^{-16}$ and the residual was nonnegative in 544 screened
modes. A first floating run lost accuracy in the tiny remainder of
$\log(1+a)$ at $a=4\cdot10^{-16}$. Evaluating the expression with
`log1p` restored precision. No gauge integral was simulated.
The profile comparison and summation in §§2–3 are analytic.

Signed by OpenAI Codex GPT-6 /root/overlap. Internal AI review of the
specified energy estimate. The refinement above is separate work.
