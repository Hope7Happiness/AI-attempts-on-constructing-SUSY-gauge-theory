# The Wilson electric potential with an arbitrary local color matrix

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**06b428d2c213a334d72547509bcbdfd63708e6f3**.

Use [the static potential §§1–3](wilson_static_potential_dec20.md)
at the input main. Keep the periodic spatial spin and links, the
antiperiodic time spin, the negative Majorana exponent and the original
charge divisor. Take $m\in J\Subset(-1,\infty)$, $\beta/\log N$ in
a compact positive interval, side and time period $N$, $h=1/\beta$.
Use its bounded input list $l$ with $\tau_l=(Z_l^{\rm stat})^{1/N}>0$
and the condition
$$
              \tau_{l'}\le e^{B_0h}\tau_l                                \tag{1}
$$
for all changes inside growing balls preserving each site's parity.
There is no cap on the output in (1). Along the chosen subsequence
the local labels stabilize, and the set $S$ of occupied sites of
the limiting list on $\mathbb Z^3$ is finite. All exterior charges
escaping fixed sets are retained at finite $N$.

## 1. A color test at one root

Use [current (1)–(6)](wilson_static_current_dec20.md) with the
bounded deficit extension in static potential §2. Take a common
subsequence of all local polynomial readings as there. At a fixed
root $o$, let $O$ have three Hermitian matrix components in the
adjoint frame, acting on fixed local static slots, with local
polynomial dependence on the links. Require each entry to be
invariant under the site centers. The matrix components need
not commute. Transport the vector index to $v$ along any fixed
path, writing $O_v$ for the result. On the directed edge
$e:v\to w$ let $J_e$ be the Hermitian electric generators.
Use the kinetic expectation $\langle\ \rangle_k$. Set
$$
 I_O(e)=\lim\operatorname{Re}\langle O_v\cdot J_e\rangle_k,
 \qquad a_{Oy}=\lim\operatorname{Re}\langle O_y\cdot J_y\rangle_k,
$$
where $J_y$ acts on the static spin at $y$ and the dot uses the
adjoint metric. For a path from $o$ to $z$ the sum of $I_O$
on its traversals satisfies
$$
 \boxed{\displaystyle
 V_O(z)=-\tfrac12\sum_{y\in S\ {\rm sites}} a_{Oy}
                        [R(y,z)-R(y,o)] .}                              \tag{2}
$$
Here $R$ is the resistance of [flow (5)](wilson_static_flow_dec20.md).

In fact current (6) makes the path defining $O_v$ immaterial
and gives antisymmetry on reversal by the inverse-link formula
of flow §2. To see zero circulation, transport a fundamental
around a loop starting at $o$ and call the resulting matrix $M$.
In the Pauli basis write $M=m_0 1+\mathrm i\boldsymbol m\cdot
\boldsymbol\sigma$. The three real functions $2\boldsymbol m$
vanish on pure gauges. At such fields their derivatives at
one traversal give the three transported components of the
generator direction, with its traversal sign. Indeed on a
forward step $D_{e,i}P_e=\mathrm i P_e\sigma_i/2$ and the
product around the loop is identity. Differentiate the
Hermitian matrix $2\boldsymbol m\cdot O$. Terms differentiating
$O$ vanish on pure gauges. The current of this derivative
vanishes by current §4, componentwise in constant Hermitian
matrices. The difference from the sum of the traversal
coefficients vanishes on pure gauges, so contributes zero by
current (6). This proves path independence of $V_O$ too.

All exact Gauss equations act on the right. At each fixed $v$
the Fock generator against $O_v$ contributes zero in the limit
by [charge (2)](wilson_cube_charge_dec20.md), which allows every
bounded static matrix after rotation into the prescribed frame.
The resulting difference equation is
$$
  \sum_{w:\,w\leftrightarrow v\ {\rm neighbors}}[V_O(w)-V_O(v)]
        =\begin{cases}-a_{Ov}&v\in S,\\0&v\notin S.\end{cases}         \tag{3}
$$

## 2. A lower bound independent of the observation site

This step removes a possible harmonic field at infinity.
For a cyclic triple $(i,j,k)$ of the three adjoint components,
take a column $A$ with entries $A_i=1$, $A_j=\mathrm i O^k/2$,
$A_k=0$. In these entries $O^k$ denotes the selected matrix at
the root. If $S_{\rm mov}^l$ has entries $-\mathrm i\epsilon_{lin}$
as in static potential §3, then
$$
     A^\dagger A=1+(O^k)^2/4,\qquad
     A^\dagger S_{\rm mov}^l A=\begin{cases}O^k&l=k,\\0&l\ne k\end{cases}
                     \quad\text{for the fixed component }k.          \tag{4}
$$
Transport this extra vector by a finite real combination $P$ of
adjoint paths from $o$ to $z$, with coefficients summing to one.
Let $a_e$ be their signed edge weights as in flow §3. Use the
three components of $P A$ as separate columns before imposing
output invariance, with identities on unmentioned slots.

Each column is center invariant. By static potential §2 and
[local maxima §1](wilson_static_maxima_dec20.md), for fixed
paths the squared entry sum at ratios $r>e^{(B_0+1)h}$
is exponentially small also with a factor $r/h$. Thus for
the form $\mathcal D$ of current (1),
$$
           \liminf\mathcal D(PA,PA)
                \ge -(B_0+1)\lim\langle A^\dagger A\rangle_k .
$$
Indeed the spatial square tends to this kinetic square by
local flatness on both cuts and the diagonal conjugation of
[separation §2](wilson_static_separation_dec20.md).
The finite orbit dimension can depend on the paths. It
does not multiply the displayed bound after the cutoff limit.

Use current (2) and discard its nonpositive square. On a pure
gauge $P$ agrees with one orthogonal transport. The derivative
of $P$ on one edge acts by the rotated spin-one generator with
coefficient $\mathrm i a_e$, as in flow (3). Hence the gradient
square of $PA$ in the limit is at most
$C_A(1+\sum_{e\ {\rm bonds}} a_e^2)$, by the product rule,
the Casimir two and the fixed derivatives of $A$. The current
of the derivative of $A$ is the same as for $A$ alone since
$P^\dagger P=1$ on pure gauges. The other part by (4) is
$V_{O^{(k)}}(z)$, using just the vector $O^{(k)}$ with component
$k$ retained. For this statement current (6) applies before
taking the current limit. Thus
$$
      4V_{O^{(k)}}(z)\ge -C_{A,B_0}
                    \left(1+\sum_{e\ {\rm bonds}} a_e^2\right).
$$
Use one orientation per bond in the square. All constants here
are independent of $z$ and the combination. The infimum of the
sum is $R(o,z)$ by flow (5), uniformly bounded in three spatial
dimensions. Sum the three component estimates. Replacing $O$
by $-O$ also bounds $V_O$ above.

The right side of (2) is bounded, has (3) by flow §4 and vanishes
at $o$. Apply the bounded harmonic argument proved in static
potential §3 to the difference. This proves (2).

[Exact checks](check_wilson_static_matrix_dec20.py) test the vector
column, loop derivatives, orientations, force signs and the finite
current with noncommuting static coefficients.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
