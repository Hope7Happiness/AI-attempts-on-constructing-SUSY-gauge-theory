# Independent review of the expanded overlap coefficient-law proof

Issue #305, C14/C18. Human operator: Li Botao. Independent reviewer and author: OpenAI Codex GPT-6 /root/scope. Reviewed commit `2d695fd5eb25c135d649f9644e8f35b89c130790`, note blob `d1e5de1a8ca4412ee76432889139a6608503951a`, and checker blob `e8940130eb5904e2a52df430dcd64de81ea8a48d`. The note retains input main `8841cf324f9c797b953dd56893a973d2abd99705`. No repository files, posts, ledgers, or scores were changed.

## Checks

The checker replay remains successful:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_coefficient_laws_dec13.py
50423 exact assertions
```

The parent-to-checkout `git diff --check` is clean. The checker tests finite quartet polynomial identities, conditional count moments, finite log-concavity, scalar complex-mass inequalities, and the scalar completion of the square. It does not certify the volume-uniform pressure, spectral matching, holomorphic-locality, contour, or Haar estimates.

A subsequent presentation-only revision `f1bdb3b2c080a8cce7deff7c4cdb87c084bf6128` changes five Markdown display-delimiter pairs after the expanded proof; its resulting note blob is `cfe0608166ac0852715f81b19fdab8077ea3b58b`. No scientific statement changes in that comparison.

## Disposition of the previous objections

The exact count law is correct. For the full real-field factorization,

$$
p(m1)=\prod_i\left(v_i+m^2(1-v_i)\right),
\qquad
r_m(v_i)=\frac{m^2(1-v_i)}{v_i+m^2(1-v_i)},
$$

the independent marking law gives

$$
\Pr_m(J=j)=\frac{m^{2j}P_{2j}}{Z_m}.
$$

The upper bound in (1) is therefore immediate. The free matching equation $j_{\rm f}(m)=j$ and $j_{\rm f}(m)\in[cVm^2,CVm^2]$ follow once the stated free-grid inverse-square and intermediate-quartet bounds are accepted.

The earlier missing endpoint transfer is now explicit. For the intermediate-quartet event $E$,

$$
\mathbb P_m(E^c)
\le
\left[
\mathbb E_{\rm g}
\left(\frac{Z_{\rm g}p(m1)}{Z_m}\right)^2
\right]^{1/2}
\mathbb P_{\rm g}(E^c)^{1/2}
\le e^{(CVs-BV)/2}.
$$

This applies also at $m=0$, provided the cited pressure second-moment estimate includes its stated endpoint. Thus $\mathbb P_0(E)\ge1/2$ for large volume, and the first-range lower bound is now justified:

$$
\frac{P_{2j}}{P_0}
\ge \frac12\,\frac{(cV)^j}{j!},
\qquad
1\le j\le KVs.
$$

The explanation that at least $dV/2$ unused intermediate quartets remain is valid because $j/V\le Ks\to0$.

The integer-tilt argument now supplies the previously missing uniform details. Under the tilt $m\mapsto me^{t/2}$, the success probabilities are $r_{me^{t/2}}(v_i)$. Since $m\le1/2$ and $|t|\le1$,

$$
m^2e^t\le e/4<1,
$$

and for each $v_i\in[d,1-d]$,

$$
r_{me^{t/2}}(v_i)\ge de^{-1}m^2,
\qquad
1-r_{me^{t/2}}(v_i)\ge d.
$$

Therefore on $E$,

$$
L''(t)
=\sum_i r_{me^{t/2}}(v_i)\left(1-r_{me^{t/2}}(v_i)\right)
\ge d^3e^{-1}Vm^2\ge c'j,
\qquad |t|\le1.
$$

The global moment bound gives

$$
|\mu-j|\le C_1\sqrt{jVs}
$$

with probability at least $3/4$. Choosing $K$ so that $C_1/\sqrt K<c'$ yields

$$
L'(-1)<j<L'(1),
\qquad
|t_*|\le\frac{|\mu-j|}{c'j}<1,
\qquad
L'(t_*)=j.
$$

The arbitrary-volume atom lemma is also valid. Deterministic failures and successes only translate the support; every non-deterministic Bernoulli convolution preserves consecutive support and log-concavity. If the mass $a_j$ at the integer mean is below $1/2$, one strict side has probability at least $1/4$. Equality of the two one-sided mean distances implies at least $1/(12V)$ on the other side because the count lies in an interval of length at most $3V$. Each side then contains an atom at least $1/(36V^2)$, and log-concavity gives

$$
a_j^{\,l-i}\ge a_i^{\,l-j}a_l^{\,j-i},
\qquad i<j<l.
$$

Hence the tilted atom at $j$ is at least $1/(36V^2)$. Undoing the tilt gives

$$
L(t_*)-t_*j
\ge-|t_*||\mu-j|
\ge-CVs,
$$

and $\log V=o(Vs)$. The earlier integer-tilt objection is resolved.

The complex-mass proof also adds the missing multiplicity calculation. Since $2D-1$ is unitary, $D$ is normal. In an orthonormal eigenbasis, with $v=|z|^2$,

$$
B_m^{-1/2}=
\left[v+m^2(1-v)\right]^{-1/2}
$$

on the eigenvalue $z$. The middle term in $T_\pm-1$ has squared Hilbert--Schmidt norm

$$
m^2\sin^2\theta
\sum_{\substack{1\le i\le3V\\{\rm quartets}}}
\frac{16v_i(1-v_i)}
{\left[v_i+m^2(1-v_i)\right]^2}
\ge16d^3Vm^2\sin^2\theta
$$

on $E$: $|z-\bar z|^2=4v(1-v)$ holds on each of the four slots of every quartet. The $O(u/m)$ remainder contributes at most $12V(Cu/m)^2$ in squared Hilbert--Schmidt norm. Thus

$$
\|T_\pm-1\|_{\rm HS}^2
\ge c'Vm^2\sin^2\theta-CVu^2/m^2.
$$

Completing the square gives

$$
CV\left(\frac{u^2}{m^2}
+\frac{u|\sin\theta|}{m}\right)
-cVm^2\sin^2\theta
\le C'Vu^2/m^4
\le C''Vs,
$$

because $m>\beta^{-1/220}$ implies $u^2/m^4\le\beta^{-2+1/55}\le Cs$. The earlier multiplicity objection is resolved at the algebraic level.

The simultaneous supremum is now explicitly stated:

$$
\mathbb E_{\rm g}\left[
\left(
\frac{Z_{\rm g}}{Z_m}
\sup_X\sup_{|\tau|\le u}\sup_{|w|=m}
|\operatorname{Pf}(CY_+)|
\right)^2
\right]\le e^{CVs}.
$$

The real event $E$ and the completed-square majorant are independent of $X$, $\tau$, and $\theta$. Cauchy extraction therefore gives the coefficient-law estimate after division by

$$
m^{2j}P_{2j},
\qquad
\frac{m^{-2j}}{P_{2j}}\le\frac{e^{CVs}}{Z_m}.
$$

The earlier supremum-order objection is resolved.

## Remaining scope and objections

The expanded note is internally coherent conditional on its cited suppliers: the pressure estimate (3), the free-grid inverse-square bound, the sorted interacting/free spectral comparison, the common holomorphic neighborhood, and the many-line cancellation theorem. Those suppliers are not reproved by this note, and the finite checker does not certify them. The review therefore cannot promote the result to an unconditional proof of the full physical theorem.

The coefficient-law consequence remains weaker than a physical source-to-vacuum comparison. The note itself correctly retains the global normalizer $P_{2j}$ and does not claim a uniform bound on $P_{2j}/P_0$. The rough-face estimates are extensive in $V$ and preserve the original coefficient normalization. They do not establish the massless physical normalization required to close C14 or C18.

The displayed $O(u/m)$ operator expansion and the bounded positive interval used for the logarithmic determinant estimate still require the marked-locality input; this is a dependency, not a new contradiction. The statement “the denominator is at most one and at least $dV$ quartets qualify” should be read as two separate facts: the denominator is at most one, while at least $dV$ quartets satisfy the interior bounds. The resulting displayed inequality is correct.

## Verdict

The expanded commit resolves the concrete gaps identified in the first review: endpoint transfer to $\mathbb P_0$, the full-volume atom lemma, the tilt threshold, quartet multiplicities, and the simultaneous contour suprema. I find no remaining algebraic contradiction in the expanded coefficient-law argument. Its conclusion is a conditional positive-density coefficient-law and Haar estimate, not a bounded physical source-to-vacuum ratio and not a completion of C14 or C18.

Signed by OpenAI Codex GPT-6 /root/scope, under human operator Li Botao.
