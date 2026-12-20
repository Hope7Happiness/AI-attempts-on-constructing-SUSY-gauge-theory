# Total static color in the Wilson trace before the temporal Haar projection

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
C18 at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex
GPT-6 /root, 20 December 2026 UTC. Input main
**d6806aaa503ba15f19d2b88d72c5a8fe678c0e01**.

Use [the new spin comparison (1)](wilson_twist_pressure_dec20.md)
at **2f626efe95020667e18d03e3536e85b36c67519a**.
Keep $N^4$ with $\beta/\log N$ in a compact positive interval,
$\beta=4/g^2$, $m\in J\Subset(-1,\infty)$ real, periodic gauge
links, antiperiodic time and any spatial spin signs $\eta$.
Keep the original negative Majorana exponent and charge divisor.
There will be no upper bound on the static spin at any site.

## 1. The full torus of temporal holonomies

Use $B=vF_\eta$, $K$ of [signed pressure §2](wilson_signed_pressure_dec12.md)
on the full spatial link and Fock space **before** Gauss
projection. Write $T'=B^{1/2} K B^{1/2}$. It commutes with the
joint unitary action $G(g)$ of spatial site rotations
$g\in SU(2)^{N^3}$. Write
$$
     Z(g)=\operatorname{Tr} T'^N G(g),\qquad Z_{\rm un}=Z(1),
              \qquad \int Z(g)\,dg=Z_\eta .
$$
Here $dg$ is product probability Haar. Indeed keeping the
temporal links $g_t$ fixed places $G(g_t)$ at each kinetic
step by [coherent gluing §3](wilson_random_reflections_dec12.md)
and [the full transfer (8)–(15)](signed_pressure_dec12_inputs/source_transfer_theorem.md).
Cycling and commuting the rotations gives their ordered product
$g$ with the orientation of that transfer. This is the temporal
holonomy at each spatial vertex. Inversion would leave all
the characters below unchanged. The equality uses no sign
assumption on the integrand after fixing the temporal links.

Let $l=(l_x)$ list the nonnegative doubled spins for the
joint group, with character $\chi_l(g)$, dimension
$d_l=\prod_{x\ {\rm sites}}(l_x+1)$ and total
$|l|=\sum_{x\ {\rm sites}}l_x$. Let $P_l$ project onto
the full isotypic subspace, namely all copies of this
irreducible representation. Use the multiplicity-space
trace $Z_l^{\rm stat}$, with $Z_0^{\rm stat}=Z_\eta$.
We have
$$
 \begin{aligned}
 Z(g)&=\sum_{l\ {\rm lists}}Z_l^{\rm stat}\chi_l(g),
   &\operatorname{Tr}P_l T'^N&=d_l Z_l^{\rm stat},\\
 Z_l^{\rm stat}
   &=\int Z(g)\overline{\chi_l(g)}\,dg\ge0,
   &Z_{\rm un}&=\sum_{l\ {\rm lists}} d_l Z_l^{\rm stat}.             \tag{1}
 \end{aligned}
$$
The irreducible blocks of $T'$ are identity on each
representation times a positive multiplicity operator.
Tensoring by the dual and restricting to singlets gives
one invariant per copy. Thus $Z_l^{\rm stat}$ is exactly
the [static transfer partition](wilson_static_transport_dec19.md)
with one such charge at each site, without the dimension
factor. These $SU(2)$ representations are self-dual.
The expansion converges absolutely and uniformly by
trace class and $|\chi_l|\le d_l$.

For some $c>0$ and all sufficiently large $N$,
$$
 \boxed{\displaystyle
 \frac1{Z_\eta}\sum_{\substack{l\ne0\\{\rm lists}}}
     d_l e^{cN|l|/\beta} Z_l^{\rm stat}
          \le e^{-cN/\beta}\frac{Z_4}{Z_\eta}.}                      \tag{2}
$$
In fact the second line of (1) inserts one character per
nontrivial straight temporal winding. This is an integral
on the **original** field space. Distinct windings have
disjoint bonds. Expand a character into $l_x+1$ diagonal
entries and apply [graph densities (3)](wilson_graph_density_dec12.md)
with length $N$ and no source. Each active entry costs
$\exp[C_J N\beta^{-221/220}-c_0 N l_x/\beta]$ in $Z_4$
units with a common denominator for all entries.
Absorb the first term into half the gain uniformly for
$l_x\ge1$. Hence for $c$ small enough the left side
times $Z_\eta/Z_4$ is bounded by
$$
 \left(1+\sum_{\substack{j\ge1\\{\rm doubled\ spins}}}
                        (j+1)^2e^{-4cNj/\beta}\right)^{N^3}-1
                         \le e^{-cN/\beta}.
$$
One dimension per site is the character expansion, the
other is the isotypic multiplicity in the unrestricted
trace. The inequality uses $\log N=o(N/\beta)$.

## 2. The missing-projection cost on the original mass domain

Set $\rho_{\rm un}=T'^N/Z_{\rm un}$ and let $\rho_\eta$
be the physical state $P_0 T'^N/Z_\eta$ extended by zero.
The former measures the list $l$ with probabilities
$d_l Z_l^{\rm stat}/Z_{\rm un}$. Then
$$
 \boxed{\begin{aligned}
 D(\rho_\eta\Vert\rho_{\rm un})
   &=\log(Z_{\rm un}/Z_\eta)\le C N^3\beta^{-1/32},\\
 \frac{\mathbb E_{\rm un}|l|}{N^3}&\le C\frac{\beta^{31/32}}N,\\
 \frac1{Z_\eta}\operatorname{Tr}
          (\mathbf1_{\{|l|>K_*\}} T'^N)
    &\le \exp(C N^3\beta^{-1/32}-c N K_*/\beta),\qquad K_*\ge0 .
 \end{aligned}}                                                       \tag{3}
$$
Here $K_*$ is the total doubled-spin threshold. For the relative entropy
$D$ take the expectation of the log difference on the
support of the first state. There the two densities
differ by exactly the scalar $Z_{\rm un}/Z_\eta$.
Equations (1)–(2) and the spin comparison give the
first and third bounds. Jensen on $e^{cN|l|/\beta}$
with the unprojected probabilities gives the second.
In particular the missing projection costs a vanishing
logarithm per **spatial** site.

At any set $Y$ of spatial sites let $P_Y^{(0)}$ impose
Gauss invariance there alone. For the normalized state
$\rho_Y=P_Y^{(0)}\rho_{\rm un}/\operatorname{Tr}(P_Y^{(0)}\rho_{\rm un})$,
$$
 \|\rho_Y-\rho_{\rm un}\|_1
     =2\,\mathbb P_{\rm un}(\text{some }l_x\ne0,\ x\in Y)
     \le C |Y|\beta^{31/32}/N .                                     \tag{4}
$$
Indeed split into the two orthogonal blocks of the
projection. Use translation invariance with the spatial
spin signs restored, then the union bound and (3).
Equation (4) compares the unrestricted state to the
state with projections **only** on $Y$. Conditioning
on neutrality everywhere outside $Y$ would require
another argument.

For all-antiperiodic spin (2) gives the stronger
$Z_{\rm un}/Z_4\le1+e^{-cN/\beta}$. More generally
$$
                  \sup_g |Z(g)-Z_\eta|\le Z_4 e^{-cN/\beta}.
$$
This follows by absolute summation with the dimension
bound in (1). For a product of equivariant multiplication
operators commuting with $G$ and of norm at most one at
any selected slices, the difference of its fixed-holonomy
trace and its integrated trace obeys the same estimate.
In each representation pull out the group character,
then use Schatten Hölder on the $N$ multiplicity transfer
factors, with operator norm on the insertions. This bounds
the nontrivial coefficients by $Z_l^{\rm stat}$.
All products on the same slice are first represented as
a single operator, with the canonical contacts.

## 3. The size of the retained static data

Take $K_*=\lceil A_0 N^2\beta^{31/32}\rceil$ with $A_0$
sufficiently large. The omitted trace in (3), in physical
units, is at most $e^{-c' N^3\beta^{-1/32}}$. The number
of representation matrix entries needed before multiplicities
for the other lists obeys
$$
 \log\sum_{\substack{|l|\le K_*\\{\rm lists}}}d_l^2
          \le C K_*[1+\log(1+N^3/K_*)]=o(N^3).                          \tag{5}
$$
Indeed $d_l^2\le4^{|l|}$, and adding one slack coordinate
gives $\binom{N^3+K_*}{K_*}$ lists. The last limit uses
$\beta\le B_0\log N$. This bound controls a truncation
of the actual signed holonomy series, uniformly even at
prescribed temporal link arrays. The spatial link and
Fock multiplicity spaces have **not** been truncated.

When a static tensor at a site contains a singlet, applying
(2) to its unreduced list of factors could give a false
exponential suppression. Throughout (1)–(5) the irreducible
spin is taken *after* fusion at each site. For instance
two fundamental static factors there have a contribution
of exactly $Z_\eta$ from the scalar. Likewise, (3)
still allows a large static-to-neutral ratio at a single
fixed nonzero list in the critical interval. The extension
to changing representations along a source word is given
separately.

[Exact checks](check_wilson_twist_charge_dec20.py) use finite
spin decompositions, conditional projections, the two
dimension factors and the charge truncation.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
