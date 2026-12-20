# Exponential exclusion of nonminimal and nearby static Wilson charges

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4cc6811a73ec4b481b9fa2ce27d9e199f4e9358e**.

## 1. Unrestricted and prescribed parity traces

Use [the original static trace](wilson_static_sectors_dec20.md)
at period and side $N$, $m\in J\Subset(-1,\infty)$ and
$\beta/\log N$ in a fixed compact positive interval.
Keep periodic links and spatial spin, antiperiodic time,
the negative Majorana exponent and original charge divisor.
For $p=1$ allow all irreducible lists $l$ of doubled spins.
For $p=2$ prescribe their parities at **every** site, using
any pattern of positive mass. The fixed labels are parities
only. Let $Z_l^{\rm stat}$ be the singlet multiplicity trace,
$d_l=\prod_{x\ {\rm sites}}(l_x+1)$ and $a_l=d_l$ or $a_l=1$.

Fix a positive integer $r$. Count a site $x$ once in $b(l)$ if
$$
    l_x>p\quad\text{or}\quad
    [l_x=p\ \text{ and some }\ y\ \text{ has }\
                        0<\operatorname{dist}(x,y)\le r,\ l_y>0].
$$
Use spatial graph distance. Write $D_p=L_p-1$, so
$D_1=11,D_2=14$, and take
$\Phi_p(l)$ from [static sectors §4](wilson_static_sectors_dec20.md),
the sum of the nonnegative large-spin potentials starting
at $L_p$. There are constants $c>0,N_0$ uniform over the
mass and coupling ranges, both choices of $a_l$ and all
allowed parity patterns, such that for $N\ge N_0$
$$
 \boxed{\displaystyle
 \sum_{\substack{l\ {\rm allowed}\\ b(l)>0}}
   a_l \exp\!\left(\frac{cN}{\beta} b(l)+\frac N8\Phi_p(l)\right)
                  Z_l^{\rm stat}
 \ \le\ e^{-cN/\beta}
 \sum_{\substack{l\ {\rm allowed}\\ b(l)=0}}a_l Z_l^{\rm stat}.}       \tag{1}
$$
The constants can depend on $r$. In particular with the
probability proportional to $a_l Z_l^{\rm stat}$,
$\Pr(b(l)\ge j)\le e^{-(j+1)cN/\beta}$ for every $j\ge1$.

For the unrestricted trace the retained lists have only
isolated fundamentals with pair distances greater than $r$.
Their number of occupied sites is even by the simultaneous
center action. For prescribed parities the odd sites carry
exactly one fundamental each. The only other retained
nonzero spins are adjoints at distance greater than $r$
from every other charge. In particular for the all-even
pattern only separated adjoints and the vacuum remain.

## 2. A finite local improvement

Use [flow (1)](wilson_static_flow_dec20.md) and
[separation (1)](wilson_static_separation_dec20.md) at
**d7d5b96a9321b217a5ca90d2ea3758e6e37fd447**. There exist
a finite radius $L\ge r$ and $\gamma>0$ such that, for
every sufficiently large $N$, if $\max l_x\le D_p$,
$Z_l^{\rm stat}>0$ and $x$ is counted by $b(l)$, then there
is an allowed list $l'$ equal to $l$ outside that ball about
$x$ with
$$
            Z_{l'}^{\rm stat}\ge e^{\gamma N/\beta}Z_l^{\rm stat}.  \tag{2}
$$
No cap is placed on the new labels.

Otherwise use radii $r+j$, gains $\gamma=1/j$ and successively
larger counterexample cutoffs $N_j>4(r+j)$. For each such counterexample,
every allowed output in the ball satisfies
$$
 \frac{\tau_{l'}}{\tau_l}=
    \left(\frac{Z_{l'}^{\rm stat}}{Z_l^{\rm stat}}\right)^{1/N_j}
       < e^{1/(j\beta)} .
$$
Place the counted site at the origin, translating spatial
coordinates. Every allowed modification in the indicated
ball then obeys [local maximality (1)](wilson_static_maxima_dec20.md)
with $\eta_{N_j}=1/j$. Stabilize each finite set of input
labels along a subsequence. The event at the origin depends
only on its fixed $r$-ball and still holds. The label at
the origin cannot exceed $p$ by flow (1). At equality,
separation (1) excludes the required occupied partner.
This gives (2).

## 3. A weight for every counted site

Let $V_u=(2u+1)^3$, an upper bound for an integer ball of
radius $u$. Write $A(l)$ for the entire nonnegative summand
on the left of (1), defined also when $b(l)=0$.
For the capped inputs in (2) choose one counted site
and one improving output. The potential starts at zero
and cannot decrease. Only sites in the ball of radius $L+r$
can change their counted status. For either weight
$a_l/a_{l'}\le (D_p+1)^{V_L}$. Consequently
$$
             A(l)\le (D_p+1)^{V_L}
                  e^{-(\gamma-cV_{L+r})N/\beta} A(l').
$$
For each choice of center an output has at most
$(D_p+1)^{V_L}$ such preimages. This compares the sum
over the capped counted lists to the **whole** weighted sum
with factor
$$
          N^3(D_p+1)^{2V_L}e^{-(\gamma-cV_{L+r})N/\beta}.           \tag{3}
$$

For a list above the cap choose a maximizing site $x$ with
$k=l_x\ge L_p$. Use the single-bond inequality
[static sectors (6)](wilson_static_sectors_dec20.md),
$q_k=1+k/(216\beta)$, with its six neighbors and all
output spins. Each output changes $\Phi_p$ downward by
at most $2\log q_k$, changes $b$ by at most $V_{r+1}$,
and has total doubled spin no larger than the input.
The weight ratio excluding the exponentials is at most
$(p+1)^2$. For a fixed chosen site and edge the preimage
count is at most $p+1$. Thus the high sum is bounded by
the whole weighted sum times
$$
                   N^3(p+1)^3 e^{c V_{r+1}N/\beta} q_{L_p}^{-3N/4}. \tag{4}
$$
For finiteness, at fixed $N$ apply
[static sectors (7)](wilson_static_sectors_dec20.md)
and $b(l)\le N^3$. The sum with $N\Phi_p/8$ is finite
for every sufficiently large cutoff, so both comparisons
can be added without an infinite subtraction.

For all large $N$, $\beta\log q_{L_p}\ge L_p/432$.
Choose $c>0$ so that
$$
    c(4+V_{L+r})\le\gamma,\qquad
    c(4+V_{r+1})\le3 L_p/(4\cdot432).
$$
Since $\log N=o(N/\beta)$ the sum of (3),(4)
is eventually at most $e^{-2cN/\beta}$. Move the counted
part to the left, using
$e^{-2cN/\beta}/(1-e^{-2cN/\beta})\le e^{-cN/\beta}$.
This proves (1).

## 4. Original holonomy coefficients

For the unrestricted series or a prescribed parity component,
let $Z_{\rm keep}(g)$ be
[the character sum (1)](wilson_twist_charge_dec20.md)
restricted to $b(l)=0$, with $g$ the temporal holonomies.
Write $Z_{\rm allowed}(g)$ for the same series before deletion.
By $|\chi_l(g)|\le d_l$ and (1),
$$
 \sup_g |Z_{\rm allowed}(g)-Z_{\rm keep}(g)|
                   \le e^{-cN/\beta} Z_{\rm keep}(1).                \tag{5}
$$
The same error in those units applies with a product of
equivariant bounded operators of norm at most one on selected
cuts as in [static color §2](wilson_twist_charge_dec20.md).
On each isotypic block use the character and Schatten Hölder
on the entire ordered product. For the corresponding positive
trace density without insertions, dropping the counted blocks
and renormalizing changes it in trace norm by at most
$2e^{-2cN/\beta}$. Indeed each term on the left of (1)
has an exponential weight at least $e^{cN/\beta}$,
since $b(l)\ge1$ there and $\Phi_p(l)\ge0$. The ratio
of the **unweighted** discarded to retained masses is
therefore at most $e^{-2cN/\beta}$. For two orthogonal
blocks the trace norm change is twice the discarded
probability, which is at most twice this ratio.

The divisor in (5) is the retained value at identity, including
isolated charges. The neutral partition $Z_1=Z_0^{\rm stat}$
alone need not bound that value by this argument. In particular
a bound for a single isolated adjoint in neutral units does
not follow by taking an all-even parity pattern.

[Finite checks](check_wilson_static_exclusion_dec20.py)
test the parity conditions, neighborhoods, input counts,
weight losses and retention estimates.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
