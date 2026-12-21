# A cell pressure and an exact-count limit for physical overlap mass marks

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **cafb63c257cbaeed40dd4ef8a0c57cba8c44b615**.

## 1. Two physical ensembles

Use [the compression (1)–(2)](overlap_row_compression_dec21.md)
at **a68e742426fe3e3acd7c6b40423c05ade8aa2bfd**,
[exact conditioning (1)–(2)](overlap_row_conditioning_dec21.md)
at **194102587c3505e6ade4dffd3114f97e107d279e** and
[the mass polynomial (1)–(2)](overlap_exterior_marks_dec13.md)
at **e82a41ee2117dd4a37def5814efdef1d079b082d**. Keep the
single Majorana power, periodic links and spatial spin,
antiperiodic time spin, full gauge collar and all kernel sectors.
Thus $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a fixed compact
positive interval, $\ell=1+\log\beta$, $s=\ell^{33}\beta^{-3/2}$
and $\rho=\ell^5(s/\beta)^{1/4}$.

Take ternary widths $a\to\infty$, $a\le1/\rho$, $n=N/a$,
$r=12n^4$, $R=r/2$. Keep $P=Q_{a,x}^TQ_{a,x}$ on the whole
grid at any prescribed fine origin $x$. Let $A$ count mismatches
among the $R$ retained quaternionic lines. The total mismatch
count is $2J$. Use either law below with the indicated $m$.
In both cases $am\to z$ for a fixed $0<z<\infty$.

* Use the sea with gauge density $p_m/Z_m$ relative to
  $d\mu_\beta$ and its mass measurement.
* For integers $j$ take $m=m_j$, $j_{\rm f}(m_j)=j$, and
  condition that law on $J=j$. This gives the original
  homogeneous gauge density $p_{2j}/P_{2j}$ and the exact
  degree measurement.

For real $\lambda$, let $\mathbb E$ use the chosen joint
law and $\mathbb E[\ \cdot\mid U]$ its conditional expectation
given the gauge field. For $p$ in the principal momentum cube,
write $q=p+2\pi k$ in each summand below, with $k$ an integer
alias vector. Define the spin matrix from the free cell
average by
$$
 \begin{aligned}
 B_z(p)&=\sum_{\substack{k\in\mathbb Z^4\\{\rm aliases}}}
   \prod_{\mu\ {\rm axes}}
       \left(\frac{\sin(q_\mu/2)}{q_\mu/2}\right)^2
             z\left(z1+\tfrac{\mathrm i}2\gamma\cdot q\right)^{-1},\\
 \Lambda_z(\lambda)&=\int_{[-\pi,\pi]^4}
   \frac14\operatorname{tr}_{\rm spin}
       \log[1+(e^\lambda-1)B_z(p)]\,\frac{d^4p}{(2\pi)^4}.
 \end{aligned}                                                       \tag{1}
$$
Use continuous quotients at zero. The dot is the Euclidean
Clifford contraction of [the free half overlap §1](overlap_terminal_aliases_dec13.md)
at **e787de31989e44e5ccea8551b06e09e6fc748665**. The logarithm
continues from the identity along real $\lambda$. We prove
$$
 \boxed{\begin{aligned}
 \mathbb E\left|
    R^{-1}\log \mathbb E[e^{\lambda A}\mid U]-\Lambda_z(\lambda)
                       \right|&\longrightarrow0,\\
 \mathbb E\left| A/R-\Lambda_z'(0)\right|&\longrightarrow0,\\
 \Lambda_z'(0)&=\int_{\mathbb R^4}
   \frac{4z^2}{4z^2+|q|^2}\prod_{\mu\ {\rm axes}}
       \left(\frac{\sin(q_\mu/2)}{q_\mu/2}\right)^2
                                     \frac{d^4q}{(2\pi)^4}
                   \ \in(0,1).
 \end{aligned}}                                                       \tag{2}
$$
With the extra restriction $a\ell^8/\sqrt\beta\to0$, the full
integral also satisfies
$$
 \boxed{\displaystyle
          R^{-1}\log\mathbb E e^{\lambda A}\ \longrightarrow\
                             \Lambda_z(\lambda).}                   \tag{3}
$$
The distinction concerns the position of the gauge integral
relative to the logarithm. The first range includes the largest
ternary width below $\beta^{3/5}$ for all sufficiently large
$N$. The terminal width $N/32$ is outside both ranges.

## 2. A trace without a commuting-projection assumption

First take the sea measurement at fixed $U$. For $w=e^\lambda$,
the positive square in the mass polynomial gives exactly
$$
 \begin{aligned}
 \mathbb E_m[w^A\mid U]
   &=p(m[1+(w-1)P])/p_m,\\
 \big(\mathbb E_m[w^A\mid U]\big)^2
   &=\det[1+(w-1)B_m],\qquad
 B_m=Q_{a,x}m(1-D)D_m^{-1}Q_{a,x}^T .                              \tag{4}
 \end{aligned}
$$
Indeed in the squared polynomial factor out $D_m$ on the
left and exchange the rectangular factors in the determinant.
The same identity holds at exact kernels since $m>0$.
By compression (1) the matrices $2B_m-1$ and
$2B_{m,\mathrm f}-1$ are contractions. Factor out $(1+w)/2$
in the log and expand the remainder in powers of $2B_m-1$
with parameter $(w-1)/(w+1)$ of modulus below one. This proves
that the conditional log divided by $R$ is
$r^{-1}\operatorname{Tr}\log(1+(w-1)B_m)$. The branch is real
by (4) and continuity.

For the isometry $G$ in compression (2), telescope each power
with $G$ inserted between the physical and free factors.
The term of order $l\ge1$ before the series coefficient has
normalized trace error bounded by
$$
                2l\, r^{-1/2}\|GB_m-B_{m,\mathrm f}G\|_{\rm HS}.
$$
This uses trace Cauchy–Schwarz with $\|G\|_{\rm HS}=\sqrt r$.
For a free power between $G^\dagger,G$, the physical trace
equals its trace on one free copy. Each diagonal site block
acts by the identity on the copies and colors times a spin
matrix, and $G$ is a site isometry with spin identity.
Summing the series costs a constant for $\lambda$ in a fixed
compact interval. Thus the translated mean absolute log error
after normalization tends to zero on the event of compression.
The uniform single-grid error tends to zero for (3).
The event has failure probability at most $e^{-BV(s+a^{-4})}$
for any fixed $B>0$ and corresponding constants.

## 3. Matching the prescribed degree at the stronger probability

At this width use the event and fine isometries in compression §2.
Put $\epsilon'=((s+a^{-4})/\beta)^{1/4}$ and
$\rho'=\ell^5\epsilon'$. Uniformly on the event we have
$$
 \operatorname{rank}\mathbf1_{\{|D|\le u\}}\le C_B V(u+\rho')^4,
   \qquad a\rho'\le1+\ell^5\beta^{-1/4}.                            \tag{5}
$$
Indeed [the physical count §§2–3](overlap_path_spectrum_dec20.md)
at **aa0855ff0e20a981e18d6873c7d55e39a58c3b49** uses exactly
the weighted extension (6) there with $\epsilon'$ in place of
$\epsilon$. The diagonal thermal sums require $\rho'\ge\rho$,
$\rho'\to0$. At $u\ge\rho'$ the coefficient
$C\ell^2\alpha/\sqrt u$ can be absorbed since
$\ell^4\alpha^2/\rho\to0$, with $\alpha=\sqrt{\ell/\beta}$.
The fourth Schatten power costs $C_B V(\rho')^4$ and the free
projection traced on physical colors costs $CVu^4$ as there.
For $u<\rho'$ use monotonicity. This proves (5) without a new
probability loss.

For any fixed continuous function of $|D|^2$ the normalized
trace differs from the free trace by a quantity tending to zero
uniformly on this event. To see this, write $F$ for the fine
coisometry and $H,H_{\rm f}$ for the physical and free Hermitian
Wilson matrices. Then
$$
 V^{-1/2}\|F^\dagger H-H_{\rm f}F^\dagger\|_{\rm HS}
                \le C_B(\ell\alpha+\ell^2\epsilon')\longrightarrow0
$$
by the single-hop color bounds of compression §2. Both spectra
obey the Wilson gap. The scalar sign on their union is Lipschitz
there, so the same estimate holds for their signs with an
absolute extra factor. Indeed in the two eigenbases each entry
of $F^\dagger$ is multiplied by the corresponding difference.
Now $F^\dagger$ commutes with chirality between spaces, giving
the same bounds for $D,D^\dagger$. Telescope polynomial powers,
take the free trace through $F$ as in §2 and use uniform polynomial
approximation on $[0,1]$.

Write $v_i$ for the squared singular values once per quartet.
For $m=m_j$ we therefore have, uniformly,
$$
 \frac1V\sum_{i\ {\rm quartets}}
   \frac{1-v_i}{v_i+m^2(1-v_i)}-\frac{j}{Vm^2}\ \longrightarrow0 .
                                                                    \tag{6}
$$
Use a continuous cutoff vanishing for $\sqrt{v_i}\le u/2$ and
equal to one above $u$ for fixed $0<u<1/2$. The cut summand
converges uniformly to the cut zero-mass function. The removed
terms have normalized sum at most $C_{B,z}(u^2+m^2)$ by (5).
Indeed $\rho'\le C_z m$, the band through $m$ costs $C_{B,z}m^2$,
and dyadic bands above $m$ cost $C_{B,z}$ times the square of
the upper endpoint. Use the same argument on the free grid
and let $u$ decrease to zero. No zero slot was divided out.

The free mean satisfies $cVm^2\le j\le CVm^2$ by
[coefficient laws §2](overlap_coefficient_laws_dec13.md).
The trace comparison on a nonnegative continuous test supported
strictly inside $(0,1)$ and positive on an open part of the free
spectrum supplies at least $dV$ intermediate quartets in
$[d,1-d]$ for some fixed $d>0$. The variance at masses
$m e^{t/2}$ for $|t|\le1$ is between $c'j$ and $C'j$ by the
same Bernoulli calculation as exact conditioning §4. Hence (6)
gives a matching tilt $t=o(1)$ uniformly. Apply exact conditioning
(1) at that mass, now to all $R$ retained lines, and then
exact conditioning (2) to compare the two masses. Since
$R/j\le C_z/a^2$, the two normalized conditional logarithms in
the sea and the exact-count measurements at the **same** field
differ by at most $C R/j+|t|\to0$. This justifies using the event
of §2 directly under the coefficient law even when $Va^{-4}$
exceeds $Vs$. The probabilities of the two gauge marginals
are never interchanged.

## 4. The free momentum integral and the two orders of integration

By thermal aliases §1 the free complex spin matrix on a coarse
momentum $p$ is the sum of the fine multipliers
$m(1-D_{\mathrm f}(q/a))D_{m,\mathrm f}(q/a)^{-1}$
with weights
$$
  \prod_{\mu\ {\rm axes}}
       \left[\frac{\sin(q_\mu/2)}
                      {a\sin(q_\mu/(2a))}\right]^2,\qquad
    -(a-1)/2\le k_\mu\le(a-1)/2 .
$$
Here $p$ has periodic spatial momenta and half-shifted temporal
momenta on the $n$ grid. The weights sum to one by the cell
isometry, also for continuous $p$ by the finite geometric sum
and root orthogonality. Each is bounded by
$C\prod_{\mu\ {\rm axes}}(1+|k_\mu|)^{-2}$ by the sine bound
in the principal cube. For each fixed alias, the free symbol
gives $aD_{\mathrm f}(q/a)\to\mathrm i\gamma\cdot q/2$
uniformly in $p$ by differentiating at zero. The fine
multipliers converge uniformly at that alias since $am\to z>0$.
The summable tails give uniform convergence to (1), including
the continuous values on the faces, where the aliases reindex.
The weights in (1) therefore sum to one. The log series of §2
converges uniformly and the thermal Riemann sums converge to
$\Lambda_z(\lambda)$, using the three colors and four spin
entries per momentum.

Both gauge laws are invariant under translating links and
restoring the seam. Thus the first estimate of §2 averaged
over all origins gives the same bound for the prescribed
origin in gauge mean, including §3 for the conditioned law.
Use $|R^{-1}\log\mathbb E[e^{\lambda A}\mid U]|\le|\lambda|$
on the exceptional set. This proves the first line of (2).
For (3) choose $B>12|\lambda|+1$ before using the uniform
one-grid estimate. The exception contributes at most
$\exp[R|\lambda|-BV(s+a^{-4})]$, negligible even compared
to $e^{-R|\lambda|}$ since $R=6V/a^4$. On the good set
integrate the matching upper and lower exponential bounds.

Differentiate (1) at zero. The spin trace removes the Clifford
term and gives $4z^2/(4z^2+|q|^2)$. Unfolding the aliases gives
the displayed integral in (2). It lies strictly between zero
and one by the weight identity and strict inequality away
from the origin. For any fixed positive tolerance use one
small positive and one small negative $\lambda$ so the two
secant slopes at zero lie within half the tolerance of
$\Lambda_z'(0)$. With gauge probability tending to one the
conditional log values at both points are within
$|\lambda|$ times a quarter of the tolerance of their limits.
Exponential Markov then bounds each conditional deviation
probability by $\exp(-R|\lambda|\,\mathrm{tolerance}/4)$.
Boundedness of $A/R$ proves its mean absolute convergence.

[Exact checks](check_overlap_row_pressure_dec21.py) test the
noncommuting determinant, quaternionic powers, thermal alias
orthogonality, scalar spin trace, log-series telescope and
the two probability budgets. Neither the complement-vacancy
probability at physical width nor its massless ratio follows.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
