# The cost of a static adjoint at weak bare coupling

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270).
Wilson–Majorana C14 and C18, november-majorana-source-pressure-20261201.
Li Botao, operator. OpenAI Codex GPT-6 /root, 19 December 2026 UTC.
Input [static transport](wilson_static_transport_dec19.md) and
[the one-step bound](wilson_static_bound_dec19.md) at
**f3dafa893edb35a5bd9081bb523b291e188d4c04**, with the same November
[unitary shifts and Wilson form](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L56).

## 1. Statement and two alternatives

Use the original signed Wilson–Majorana trace of static transport §1,
including periodic gauge and spatial spin, antiperiodic temporal spin,
the negative exponent and the charge divisor. Keep $m\in J$ for any
compact $J\subset(-1,\infty)$, $h=1/\beta=g^2/4$, spatial side $N$
and time period $M$. The transfer is $T_S=K^{1/2} B K^{1/2}$ on
Gauss invariants with static spectators $S$, $B=vF$, $v$ the magnetic
weight, $F$ the full coherent Fock density. Write
$\tau_S=(\operatorname{Tr}T_S^M)^{1/M}$ and add one static adjoint
at $x$ to get $S+x$. Uniformly in the site and every nonzero sector
with at most $D_0$ total doubled static spin per site, we prove
$$
 \boxed{\displaystyle
 \lim_{\substack{N,\beta\to\infty\\M/\log\beta\to\infty}}
       \log\frac{\tau_{S+x}}{\tau_S}=0 .}                              \tag{1}
$$
In particular this holds on $M=N$, $\beta=4\log N$.
The proof continues in [the transfer spectrum](wilson_static_spectrum_dec19.md)
and [the spatial test](wilson_static_limit_dec19.md). All limits allow
arbitrary changes in the spectators within the given cap.

Suppose (1) fails. After passing to a sequence, there is a fixed $q>1$
and an input sector $R$ and output sector as follows.

* For an excess, take $x$ maximizing $\tau_{S+x}$, input $R=S+x$,
  output $S$, with $\tau_S/\tau_R\le q^{-1}$. We can also transport
  the input triplet to any $y$, with $\tau_{S+y}/\tau_R\le1$.
* For a deficit take input $R=S$, output $S+x$ at the given site,
  with $\tau_{S+x}/\tau_R\le q^{-1}$.

We put $x$ at the origin in either case. Use the kinetic and spatial
eigenvectors $\psi_j,\phi_j$, $Y_j=K^{1/2}\psi_j$ and weights
$w_j=\lambda_j^M/\tau_R^M$ of static transport §1. In all entries
below $j$ is in $R$, $i$ in the indicated output. Write
$r=\lambda_i/\lambda_j$ for the entry multiplier, common to the two
centerings. The weighted squared norm uses the sum over both states
with weight $w_j$. For an equivariant operator $A$, write
$$
 H_-(A)=B^{-1/2} A B^{1/2},\qquad H_+(A)=B^{1/2} A B^{-1/2}.
$$
The exact identities of static transport (1), in kinetic entries on
the left of the first equality and spatial entries on the right, are
$$
 W(A)=\sqrt r\,H_-(A),\qquad H_+(A)=\sqrt r\,V(A),\qquad
 W(A)=K^{1/2}A K^{-1/2},\quad V(A)=K^{-1/2} A K^{1/2}.             \tag{2}
$$
In particular, if the ratio of output to input norms is at most $s$,
then for any entry array $X$, fixed $t>s$ and integer $0\le k\le M$,
$$
 \sum_{\substack{i,j\ {\rm states}\\r>t}}
 w_j r^k |X_{ij}|^2
 \le t^k(s/t)^M
 \sum_{i,j\ {\rm states}} w_i |X_{ij}|^2 .                            \tag{3}
$$
This uses the normalized output weights $w_i$ and
$w_j/w_i\le(s/r)^M$. Any fixed polynomial in $\beta$ in the last factor
therefore costs less than every inverse power on this tail. The gap in
(3) concerns the weighted entries. Neither sector has been assumed to
have a spectral gap above its own ground state.

## 2. Short paths under the gap hypothesis

For a directed bond $e$ use the vector of skew derivatives $p_e=hD_e$
in the orthonormal real adjoint frame of static transport §2 and the
real multiplication $b_e=hD_e\log v$. Dot and cross use the adjoint
metric and the orientation $\epsilon_{123}=1$. Put
$$
 E_e=\|p_e\|_{R,k}^2,\qquad
 L_e=h+\sum_{e'\in\mathcal N(e)\ {\rm bonds}} E_{e'} .
$$
Both orientations have the same $E_e$. Static transport (2) gives
$\|b_e\|_{R,s}^2\le C L_e$ and bounds the spatially weighted derivatives
of $Y_j$ by $C L_e$. We prove, with $d$ the smaller graph distance
from the origin to an end of $e$,
$$
                         E_e\le C^{d+1}h .                            \tag{4}
$$
Throughout, $C>1$ can increase and may depend on $J,D_0,q$.
It suffices to work at $d\le\log\beta$, by the inherited uniform
$E_e\le C$. Orient $e$ from its closer end $y$ and choose a shortest
path to $y$ from the origin. Its adjoint transport $P$ has distinct
bonds and omits $e$.

In the excess case static transport (9)–(10) give
$$
 \|W(P)-P\|_{R,k}+\|p_e\times P\|_{R,k}\le C^{d+1}\sqrt h .           \tag{5}
$$
Here $p_e\times P$ differentiates the whole transported vector. Its
norm is that of $h A_e P$ in static transport §3, since the factors
of $i$ have modulus one. Use $H_e=2+2A_e$ on low labels and the
exponential one-bond tail on higher labels. The same bound on the
first norm holds for $V(P)-P$. We give the details, as the two changes
of centering have opposite signs.

On a single step the factors following the ordinary unitary are
$\sqrt{\lambda_{l'}/\lambda_l}$ for $W$ and its reciprocal for $V$,
in the same coupled Casimir bands. For $l\le A_0\beta$ each factor
is bounded above and below by fixed positive constants. The distances
to one are thus comparable. By (5) for the successive prefixes and
the one-step bound on $W$, the error of a single $W$ step on the
ordinary prefix has norm at most $C^{d+1}\sqrt h$ there. Equivalently
one can subtract the preceding prefix error from static transport (9).
Replace that step by $V$ using the distance comparison. Telescope
with subsequent $V$ steps on the left, at norm cost at most $C^d$.
In this argument all path labels can be restricted to $A_0\beta$
on input. Each omitted event contributes less than every power of $h$
uniformly through $d\le\log\beta$. Indeed on input maximum label $u$
the band and adjacent-ratio bounds give an operator bound
$[C(1+(u+d)/\beta)]^{C(d+1)}$ for the product and also with one
$p_e$ or a fixed-degree plaquette multiplication, including their
$V,W$ transforms. Include their finitely many bonds in the maximum.
Sum the squared bounds against $C(d+1)e^{-cu}$ for $u>A_0\beta$,
increasing $A_0$ if necessary. On low labels a path prefix or a subpath
shifts a used label by at most two. These arguments also apply to the
reverse ordered path and to adjoints on their own input sectors.

Consequently replacing either $W(P)$ or $V(P)$ by $P$ after applying
$p_e$ still costs at most $C^{d+1}\sqrt h$, by cutting $l_e$ as well.
For the two operators
$$
 A_{\rm dot}=p_e\cdot P,\qquad A_{\rm cross}=p_e\times P
$$
this proves
$$
 \begin{aligned}
 \|W(A_{\rm cross})\|_{R,k}+\|V(A_{\rm cross})\|_{R,k}
     &\le C^{d+1}\sqrt h,\\
 \left|\|W(A_{\rm dot})\|_{R,k}-\sqrt{E_e}\right|
 +\left|\|V(A_{\rm dot})\|_{R,k}-\sqrt{E_e}\right|
     &\le C^{d+1}\sqrt h .                                          \tag{6}
 \end{aligned}
$$
For the last line the divergence identity in the one-step bound (2)
gives $E_e=\|p_e\cdot P\|_{R,k}^2+\|p_e\times P\|_{R,k}^2+O(h)$,
using unitarity and $E_e\le C$.

## 3. Retaining the transverse force

The cross product outputs $S+y$. By the relative derivative of $F$,
$$
 H_-(A_{\rm cross})-H_+(A_{\rm cross})=b_e\times P+O(h)
$$
in operator norm for the remainder, by static transport (4). By (2),
(3) with $t=2$, and (6),
$$
 \|W(b_e\times P)\|_{R,k}\le C^{d+1}\sqrt h.
$$
Indeed the two derivative terms after multiplication by $\sqrt r$
are $W(A_{\rm cross})$ and $r V(A_{\rm cross})$.
For the other centering,
$$
 \|V(b_e\times P)-W(b_e\times P)\|_{R,k}
                \le C^{d+1}\sqrt h+C\sqrt{L_e}.
$$
First replace both transformed paths by $P$ as above. The local
transformed force is bounded on low labels. Static transport (3)
on the ordinary prefix uses $L_e$, since multiplying by $P$ changes
each local label by at most two and its derivative on each bond is
bounded. As $b_e\times P$ commutes with $B$, (2) expresses its
spatial square as the kinetic inner product of its $W,V$ entries.
We obtain
$$
 \|b_e\times P\|_{R,s}^2
       \le C^{d+1}\sqrt{h L_e},\qquad
 \|H_+(A_{\rm cross})\|_{R,s}\le C^{d+1}\sqrt h .                   \tag{7}
$$

For a spatial input $\phi_j$, write $Z=P Y_j/\sqrt{\lambda_j}$.
In the norm with weight $B$, the two dot terms $H_+,H_-$ are
$p_e\cdot Z$ and $p_e\cdot Z+b_e\cdot Z$ up to an $O(h)$ error
on the second, and likewise for the cross products. For either
operation $\circ$ set
$$
 \Delta_\circ=\|H_-(A_\circ)\|_{R,s}^2-\|H_+(A_\circ)\|_{R,s}^2.
$$
Haar integration by parts gives
$$
                    \Delta_{\rm dot}-\Delta_{\rm cross}=O(h).        \tag{8}
$$
Here is the cancellation. Use $i,j$ temporarily for the three
orthonormal adjoint directions, suppress the common bond, and let
$(\, ,\,)_B$ include Haar integration, the $B$ pairing and the
thermal average. On expanding the cross product the difference of
the two mixed terms, before the factor two, is the real part of
$$
 \sum_{i,j\ {\rm adjoint\ metric}}
 \left[(p_i Z_i,b_j Z_j)_B+(p_i Z_j,b_j Z_i)_B
                              -(p_i Z_j,b_i Z_j)_B\right].
$$
Integrating the first term cancels the second in real part and leaves
$-\|b\cdot Z\|_B^2+O(h)$. The negative third term contributes
$\|\,|b| Z\|_B^2/2+O(h)$. Indeed $p_i b_j$ as a derivative of a
coefficient is $O(h)$ and $B^{-1/2}(p_i B)B^{-1/2}=b_i1+O(h)$.
The pure force difference is
$2\|b\cdot Z\|_B^2-\|\,|b| Z\|_B^2$, proving (8). The fixed errors
use $L_e\le C$ and the fact that the path omits $e$.

By (7) and Cauchy–Schwarz, $|\Delta_{\rm cross}|\le C^{d+1}\sqrt{hL_e}$.
Choose $q^{-1}<t<1$. For the dot term, (2)–(3) give
$$
 t^{-1}\|W(A_{\rm dot})\|_{R,k}^2
 -t\|V(A_{\rm dot})\|_{R,k}^2\le\Delta_{\rm dot}+O(h^2).
$$
All adjoint readings in (3) here are bounded by $C^{d+1}$ by the
band estimates or the spatial product rule, also for the output:
the single derivative hits $Y_i$ or $B$, or a path with at most one
use of that bond. Thus (6)–(8) give
$$
                E_e\le C^{d+1}\sqrt{h L_e}.                          \tag{9}
$$
To absorb the neighbors take the maximum of $E_e/A^d$ with
$A>\max(C^2,\exp(2))$.
If it occurs at $d>\log\beta$ it is at most $Ch$. Otherwise call the
maximum $U$. Neighbor distances are at most $d+2$ and their number
is bounded. Dividing (9) by $A^d$ yields $U\le C_A\sqrt{h(h+U)}$.
This proves (4) in the excess case.

## 4. The opposite comparison

In the deficit case put $A=P^\dagger p_e$ with the derivative's
three outputs transported back to $x$ as the added triplet.
The weighted spatial difference $\|H_-(A)\|^2-\|H_+(A)\|^2$
is $O(h)$ directly. Unitarity removes $P^\dagger$ and integration
of each $2\operatorname{Re}(p_iY,b_iY)_B$ cancels the pure force
square as in (8). There is no missing channel in this direction.

For successive bonds of the path let $E_j^*$ be their kinetic
moments in their order from $x$. For either $V$ or $W$ the
transformed $A$ differs from $A$ in thermal norm by at most
$$
 C\sum_{\substack{1\le j\le d\\{\rm path\ steps}}}
 C^{j-1}\left(h+\sqrt{E_j^*}\right)+O(h^2).                         \tag{10}
$$
For a product in reverse path order, telescope with the transformed
factors on the left. The factors on the right act on other bonds and
are ordinary unitaries. On the low labels $p_e$ has bounded norm and
commutes with all path factors. The one-bond estimate of static
transport (3) proves (10), with the same high tails as in §2.

To avoid an accumulation of the powers in (10), use instead the
telescoping order with ordinary factors on the left. The $j$th
error then has the transformed factors to its right. On a given
label block the one-bond error costs $C h(1+l_j)$ and those factors
cost at most $C^{d-j}$. The bound holds on general low inputs
as well: $1+l_j$ commutes with the other bonds' factors, and the
one-bond error divided on the right by $h(1+l_j)$ is bounded by
the finite band estimate. Thus (10) also holds with $C^{d-j}$
in place of $C^{j-1}$. Use this version in (2)–(3) with
$q^{-1}<t<1$. Since $\|A\|_{R,k}=\sqrt{E_e}$, the resulting
quadratic inequality gives
$$
 \sqrt{E_e}\le C_q\sqrt h+
 C_q\sum_{\substack{1\le j\le d\\{\rm path\ steps}}}
                      C^{d-j}(h+\sqrt{E_j^*}).
$$
The distance of bond $j$ is $j-1$. Induction with a geometric
majorant $A^{d+1}\sqrt h$ closes for $A>C$ sufficiently large by
summing the geometric series in $C/A$. This proves (4) also in this case.

Finally on every fixed bond in either alternative,
$$
              \|b_e\|_{R,k}+\|b_e\|_{R,s}\le C^{d+1}\sqrt h           \tag{11}
$$
for all sufficiently large cutoffs at that distance. The spatial
estimate follows from static transport (2). For the kinetic one
use the two multiplications $b_e\cdot P,b_e\times P$ in the excess
case and $P^\dagger b_e$ in the deficit case. Their squared norms
sum to the full force square by the real three-vector identity or
unitarity. Their $W$ norms are bounded by their spatial norms
using (2)–(3). The error from $W$ to ordinary multiplication is at
most $C^{d+1}\sqrt h$ by the same path estimates and (4).
This is still a bound at an exponentially growing spatial cost.
The [next calculation](wilson_static_spectrum_dec19.md) obtains a
polynomial cost for the part needed in the low spectrum.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
