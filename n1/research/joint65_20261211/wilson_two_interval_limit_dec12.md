# Signed Wilson clustering and scaled time differences at arbitrary separation

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **4e13758411b0e111875feb77b2c05c567aabdb09**.
[Spacetime limit](wilson_patch_limit_dec12.md) **871e55e5485584950c62382a0ef690c997978b81**.

## 1. Two intervals

Use the exact parameter domain, physical expectation and free
rule of [the spacetime limit, §1](wilson_patch_limit_dec12.md).
Now split the product into two groups, each confined to a
bounded time interval. Their cyclic separation and all spatial
placements are arbitrary. With the original continuation signs,

$$
 \boxed{\displaystyle
 \sup_{\mathrm{allowed\ placements},\,m\in J}
      |\langle O\rangle_m-\langle O\rangle_{\rm free}|
                          \longrightarrow0 .}                        \tag{1}
$$

Moreover translate the second group in time, holding its
internal placement fixed. Let $d$ be the smaller of the
two numbers of vacant slices between the groups. For $d\to\infty$,
let $G$ be their connected correlation, subtracting the
product of the two separate means in the given group order.
For any fixed nonnegative integer $j$, with $\nabla$ the
forward unit difference of this translation,

$$
                   \boxed{d^j |\nabla^j G|\longrightarrow0 .}         \tag{2}
$$

These are uniform assertions on the full mass interval
$J\Subset(-1,\infty)$, including for odd groups and $N/3$
separation. They concern a fixed number of **point** polynomials
and do not permit summation of the error over a spatial sheet.

## 2. Positive weights for a group and its reflection

Work by linearity at fixed Grassmann parity for each group.
Use the original sign to collect the two groups cyclically
in the product. If $d$ remains bounded the union is in one
bounded interval after moving the seam, so (1) follows from
the spacetime limit. It suffices to handle $d\to\infty$.
Move the holonomy and spin seam into the unused time, keeping
the continuation through all shifts in (2). Pad the narrower
interval on one side by unmarked transfers to give equal
width $s$ in slices, changing gaps by at most a bounded amount.
Denote the resulting two operators of [spacetime limit (2)](wilson_patch_limit_dec12.md)
by $A,B$ and the positive neutral transfer by $T$.
For $U=A,B$ put

$$
       u=\operatorname{Tr}(T^{N-s}U)/Z_1,\qquad U_c=U-u T^s .
$$

These scalar means are bounded by the one-interval theorem;
odd means vanish. With $a,b$ the new two gaps, $a+b=N-2s$,
the connected correlation in this order is

$$
         G(a)=\operatorname{Tr}(T^b A_c T^a B_c)/Z_1 .                \tag{3}
$$

The Hilbert adjoint $U^\dagger$ is another allowed interval
in the same trace. Indeed reverse all slices, conjugate
coefficients and exchange the arguments of every crossing
kernel. Its temporal face differences become reversed,
conjugated differences. The unmarked convolution is self-adjoint.
The adjoint of an ordered annihilation product times the full
spatial density times a creation product exchanges and reverses
the two lists. This is the joint [coherent involution (8)–(10)](../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md).
The gauge contractions are reversed in the dual representations.
In particular the adjoint of an odd interval is admissible,
without a signed parity weight on its spectral square. At
each cutoff these are bounded operators with smoothing end
factors, by (2) in the spacetime limit.

Let $\lambda_i>0$ be the physical transfer eigenvalues.
For $0\le r\le N-2s$ consider

$$
 F_U(r)=\frac1{Z_1}\sum_{i,k\ \mathrm{states}}
   \lambda_i^{N-2s-r}\lambda_k^r |(U_c)_{ik}|^2 .
$$

The endpoints are finite since $U_c$ is bounded and the
transfer is trace class. Hölder gives log convexity, allowing
also identically zero squares. For fixed positive integer $R$,
$F_U(R)$ is the connected reading of $U$ with its reflected
adjoint, with $R$ intervening slices. The one-interval theorem
applies to the whole product and separately to the two means.
For $F_U(N-2s-R)$ exchange $U$ and $U^\dagger$. Thus

$$
 \lim_{R\to\infty}\limsup_{\beta\to\infty}
       \max\{F_U(R),F_U(N-2s-R)\}=0 .                                 \tag{4}
$$

Indeed on the free side each disconnected pairing is subtracted,
and each remaining pairing contains at least one cross contraction.
The Fourier ball and polynomial argument in [spacetime limit
§5](wilson_patch_limit_dec12.md) makes this entry tend uniformly
to zero with temporal distance, irrespective of spatial displacement
and mass. The other entries are uniformly bounded. This argument
also works for products of separated spatial patches within a
single time group. At fixed $R$ the joint one-interval theorem
requires only a fixed width $2s+R$. No uniformity as that width
grows is invoked.

By log convexity (4) holds throughout the intervening range.
Cauchy–Schwarz in (3) gives
$|G(a)|^2\le F_A(a)F_{B^\dagger}(a)$, proving (2) with $j=0$.
Adding back the two means and using free clustering proves (1).

## 3. Derivatives with the physical time scale

Choose the increasing direction of $a$ first. The joint weight
in (3) gains $(e^x-1)^j$ for $x=\log(\lambda_k/\lambda_i)$.
Set $h=\lfloor\min(a,b)/2\rfloor$. For $h\ge2j$, $j\ge1$,

$$
 h^j |e^{\pm x}-1|^j\le (h|x|)^j e^{j|x|}
                   \le C_j(e^{h x}+e^{-h x}),\qquad
 C_j=(2j/e)^j .
$$

This follows by maximizing $u^j e^{-u/2}$ for $u\ge0$.
For a shift decreasing $a$ use the other sign. Taking absolute
values **after** spectral expansion and applying Cauchy–Schwarz
gives

$$
 h^j |\nabla^j G(a)|
 \le C_j\sum_{\pm\ \mathrm{shifts}}
      \sqrt{F_A(a\pm h)F_{B^\dagger}(a\pm h)} .
$$

Both shifted gaps diverge and $d/h$ stays bounded. This proves
(2), also for iterated centered differences by fixed translations
and averaging. The estimate gives no relative sign if the
two amplitudes in a quotient both approach zero.

[Finite checks](check_wilson_two_interval_limit_dec12.py) test
centering, parity, the two spectral squares and shifted bounds.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
