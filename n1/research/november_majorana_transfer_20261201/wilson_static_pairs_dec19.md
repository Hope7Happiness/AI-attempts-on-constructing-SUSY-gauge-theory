# Static pairs and signed loop estimates from a single electric measurement

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and
C18 at B08 and the physical current products. Li Botao, operator.
OpenAI Codex GPT-6 /root, 19 December 2026 UTC.
Use [static transport §§1–2](wilson_static_transport_dec19.md)
and [the static limit (1)](wilson_static_threshold_dec19.md) at
**bc61922c6dc4d10b50f916a3a6abb32bd3e88500**. The one-bond lower
bounds in §§1–2 do not need the limit.

## 1. Inserting the same spatial bond at two times

Keep the periodic spatial and thermal gauge lattice, spatial side
$N\ge8$, temporal period $M\ge3$, the original antiperiodic
time and periodic space spin, negative Majorana exponent and
charge divisor. Use $m\in J\Subset(-1,\infty)$ real,
$h=1/\beta=g^2/4\le1/4$. Write $S$ for any static spectator
list in a nonzero sector. Let $R$ add a spin $s/2$ and its dual
on the two ends of a spatial bond $e$, where $s$ is a nonnegative
integer. We use the spatial transfer $T'_S=B^{1/2}KB^{1/2}$ on
Gauss invariants, and similarly in $R$. Thus
$Z_S=\operatorname{Tr}(T'_S)^M=\tau_S^M$.

At the spatial cut let $A$ append the matrix of $U_e$ in this
representation, in the two new static slots, divided by
$\sqrt{s+1}$. This realizes the normalized character on closing
the ends, since the squared Hilbert–Schmidt norm of the unitary
matrix is $s+1$. The map is isometric and equivariant. It commutes
across $B$ on the full spaces. At integer $0\le d\le M$ write
$$
 W_s(d)=Z_S^{-1}\operatorname{Tr}\big((T'_S)^{M-d}
                             A^\dagger(T'_R)^d A\big).
$$
This is the signed normalized rectangular Wilson loop of spatial
extent one and duration $d$ in the given spectator trace.
Indeed the [temporal Haar rule through (38)](../wilson_physical_flux_current/ward_compression.md)
inserts the two temporal representation matrices on each of
the $d$ transitions. Their matrix products close against the
bond matrices at the first and last spatial cuts. The two
factors $1/\sqrt{s+1}$ give $\operatorname{tr}_{s+1}/(s+1)$.
At $d=M$ the adjacent ends give $AA^\dagger$ in the charged
trace. No restriction on the orientations of the other static
factors is needed.

Let $l$ be the doubled electric spin on $e$ in the input kinetic
probability of static transport §1, and $n=l+1$.
With $I_n=I_n(\beta)$ the modified Bessel function,
$$
 \boxed{\displaystyle
 W_s(1)=\left\langle
 \sum_{\substack{l'=|l-s|,\,|l-s|+2,\ldots,l+s\\
                    \mathrm{spin\ product}}}
          \frac{l'+1}{(s+1)n}\frac{I_{l'+1}}{I_n}
                    \right\rangle_{S,k}.}                            \tag{1}
$$
To verify it use $G_S=B^{1/2}K^{1/2}$ from static transport.
The expectation of $A^\dagger T'_R A$ against
$(T'_S)^{M-1}/Z_S$ is $\|K^{1/2}AK^{-1/2}\|_{S,k}^2$
by the spatial eigenvectors there. In $A^\dagger K A$
the bond kernel is multiplied by the normalized character of
the relative link. Every other convolution remains unchanged.
For the one-link eigenvalue in input spin $l/2$, integrate
the product of the two characters against the Wilson kernel
and divide by $(s+1)n$. Each output character gives
$(l'+1)2e^{-\beta}I_{l'+1}/\beta$ by the original
[electric eigenvalues (1)](../wilson_signed_electric_flux/README.md).
Division by the input eigenvalue proves (1), including $l<s$.
The Gauss restrictions enter on both ends since $A$ maps
invariants to invariants. This uses no pointwise positivity
of the spacetime Pfaffian.

## 2. A lower bound through the full period

Before the Bessel ratio the weights in (1) sum to one by the
tensor product dimension. For $k=l'-l$, let the following
expectation refer to these weights at fixed $l$. Then
$$
                  2n\,\mathbb E k+\mathbb E k^2=s(s+2).
$$
Indeed the normalized trace of the coupled Casimir is
$[l(l+2)+s(s+2)]/4$ because each single generator is traceless.
Use [the adjacent ratios (8)](../wilson_signed_electric_flux/README.md).
For $k>0$ the log ratio is bounded below by minus the sum of
$\operatorname{arsinh}((n+i)h)$ over $i=1,\ldots,k$, hence by
$-k\operatorname{arsinh}(nh)-h k(k+1)/2$.
For $k=-j<0$ use the lower bound on the inverse ratios,
the sum of $\operatorname{arsinh}((n-i+1/2)h)$ for $i=1,\ldots,j$.
It is at least $j\operatorname{arsinh}(nh)-h j^2/2$.
These follow from the derivative bound one. Jensen now gives
$$
 \begin{aligned}
 \log\mathbb E(I_{n+k}/I_n)
 &\ge -\frac{\operatorname{arsinh}(nh)}{2n}
               (s(s+2)-\mathbb E k^2)
       -\frac h2(\mathbb E k^2+\mathbb E\max(k,0))\\
 &\ge -\frac h2 s(s+3),
 \end{aligned}
$$
using $|k|\le s$. In the two spatial eigenbases $W_s(d)$
is a moment of $(\lambda_i/\lambda_j)^d$ with input probabilities
$w_j$ times the squared entries of $A$. The latter sum to one
in each column, and the row sums are at most one since $A$ is
isometric. Jensen from $d=1$ and Hölder from $d=M$ give
$$
 \boxed{\displaystyle
 e^{-d s(s+3)/(2\beta)}
 \le W_s(1)^d\le W_s(d)\le(\tau_R/\tau_S)^d.}                        \tag{2}
$$
For $d=0$ all quantities are one. In particular this supplies
a full partition **lower** bound $Z_R/Z_S\ge
e^{-M s(s+3)/(2\beta)}$. For a list of $p$ fundamental pairs
on possibly repeated bonds, telescope at $s=1$ to obtain
$$
                   \frac{Z_{\rm full}}{Z_S}\ge e^{-2pM/\beta}.        \tag{3}
$$
Neither a spectator cap nor a large-$M$ hypothesis was used.
Each addition preserves a nonzero sector by the isometry.
For the neutral input with nonnegative mass, positivity of the
original gauge marginal also gives $W_s(d)\le1$. For the general
signed law we retain the upper bound in (2).


## 3. Local electric moments with arbitrary spectators

Now cap the total doubled static spin at each site by $D_0$
as in static transport. We claim
$$
 \boxed{\displaystyle
 E_e(S)=\tfrac14 h^2\langle l(l+2)\rangle_{S,k}
 \le h^2+\tfrac38\left(\frac{\tau_{S+x+y}}{\tau_S}-1+4h\right),}     \tag{4}
$$
where $x,y$ are the ends of $e$ and the additions are independent
adjoints. For $s=2$ the input expression in (1) is
$$
 \begin{aligned}
 \frac{(n+2)I_{n+2}+n I_n+(n-2)I_{n-2}}{3n I_n}
 &=1+\tfrac43(n^2+2)h^2-4h I'_n/I_n\\
 &\ge1-4h+\tfrac43 h^2 l(l-1).
 \end{aligned}
$$
At $n=1$ the second and third terms of the numerator cancel,
since $I_{-1}=I_1$, and at $n=2$ the last vanishes.
The recurrence $I_{n\mp2}=I_n\pm2(n\mp1)h I_{n\mp1}$
and $I'_n/I_n=nh+I_{n+1}/I_n\le nh+1$ prove both lines.
Use $l(l+2)\le2l(l-1)+4$ by $(l-2)^2\ge0$, and (2) at $d=1$.
This proves (4) without any tail truncation.

Apply [the static limit](wilson_static_limit_dec19.md) twice with
the cap increased by two at the intermediate step. As
$N,\beta\to\infty$ with $M/\log\beta\to\infty$ we obtain
$$
 \sup_{e,S,m}E_e(S)\longrightarrow0,\qquad
 \sup_{e,S,m}\|hD_e\log v\|_{S,s}\longrightarrow0 .                  \tag{5}
$$
The force assertion uses static transport (2) in each sector.
Unlike the estimates under the gap alternative, (5) holds
throughout the stated domain, with no maximizing-site or
translation hypothesis. It does not assert bounded moments
of $l/\sqrt\beta$ in arbitrary static sectors.

## 4. Moving a representation and filling the actual current intervals

Move a single bounded spin along one bond by its unitary
representation matrix $P$ as in static transport §3. Write
$S,R$ for the sectors before and after the move. Then
$$
  1-o(1)\le\|W(P)\|_{S,k}^2\le\tau_R/\tau_S .
$$
The first bound follows from static transport (3) and (5)
by the triangle inequality. The second is static transport
(1), with the two spatial norms exactly one. Apply the same
argument to $P^\dagger$ at the new site. The fixed cap may
be enlarged by the doubled spin. Thus
$\log(\tau_R/\tau_S)\to0$ uniformly. This comparison includes
half-integral spins. Telescoping gives an error bounded by
the number of moves times the common one-bond error whenever
the same enlarged cap applies throughout.

In particular, add a fundamental pair on a bond and transport
one end to the other. The fused norm is
$(\tau_S^M+\tau_{S+x}^M)^{1/M}$ by the scalar and triplet
decomposition, so the log ratio of the fused norm to $\tau_S$
lies between zero and
$$
                 (\log 2)/M+\max(0,\log(\tau_{S+x}/\tau_S)).
$$
Combining the move, the static limit and (3), for some uniform
nonnegative $\epsilon_{N,\beta,M}\to0$ we have
$$
 \boxed{\displaystyle
 e^{-2p/\beta}\le \tau_{\rm full}/\tau_S
                                  \le e^{p\epsilon_{N,\beta,M}}.}     \tag{6}
$$
Here $p$ is arbitrary under the fixed cap on all ends and
spectators. One may take $\epsilon_{N,\beta,M}$ to be the
supremum of the positive log ratio for one added pair.
At $s=1$ the signed loop in (2) is bounded between
$e^{-2d/\beta}$ and $e^{d\epsilon_{N,\beta,M}}$.
For fixed integer $s$ the log norm ratio in (2) tends to
zero too. To see the upper bound after moving one end, embed
both representations in $s$ fundamental copies each and
pair them at the same site. The resulting $s$ scalar-plus-triplet
factors contain the desired subrepresentation. Order on the
direct-sum trace and repeated adjoint comparison apply with
a fixed enlarged cap. The lower bound is (2).

At $M=N$, $\beta/\log N$ in a compact positive interval, use
the physical probe and current of [static multiplicity §4](wilson_static_multiplicity_dec14.md).
Let $a$ count the designated factors and $p_t$ the number of
fundamental pairs across transition $t$ of a fixed nonzero
leaf term. The exact half-factor price in Schatten Hölder,
after division by the neutral halves, is
$$
 e^{-2a/\beta}\le
 \prod_{t\ {\rm transitions}}
          \frac{\|G_{R_t}\|_{2N}^2}{\|G_1\|_{2N}^2}
 \le e^{a\epsilon_{N,\beta,N}} .
$$
Indeed the twelve-slot bound gives at most $168$ ends per site
per transition and $\sum_{t\ {\rm transitions}}p_t\le a$.
The relative coherent slice matrices and the factors $1/g$
remain separate. This is an estimate of the half-factor norms.
A lower bound on their product is no lower bound on a signed
correlation. Neither (5) nor (6) bounds the long-interval upper
price uniformly at $d=N/3$, or gives the required physical
Ward denominator, tuned mass or complete renormalized source
integrability.

[Exact checks](check_wilson_static_pairs_dec19.py) cover the
spin weights at the lower endpoint, the averaged adjoint
recurrence, the exponential cost and the eigenbasis moments.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
