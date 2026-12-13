# Paying for every shifted Wilson box in the full compact integral

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**e5ee1838c405d909faaca2b7bbe1d19eccd61a8a**.

## 1. Common event and sector estimate

Keep all parameters of the [residual inverse (1)–(3)](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**,
in particular $0<c<c'<\alpha_*=2G_0+4I_W$,
$b=m+cg^2>0$, $m\le m_1$, $h_0=c'g^2$, $d=(c'-c)g^2$,
and take $|z-m|\le d/4$. Use all sixteen real spin signs
$\eta$ and the full gauge measure
$d\mu_{\rm g}=e^{-S_W/g^2}dU$ on the periodic torus.
For any set $S$ of boxes let $n_S$ be its total number
of sites and $P_S$ its site projection. Let $\Omega_S$
be the event that the **exact** set of bad boxes is $S$
in [residual boxes (1)](wilson_residual_boxes_dec13.md)
**ad298f044deb59396fd87f373906ca20657f378a**.
Write $G=\Omega_\varnothing$. Use the [real spin
orientation §1](wilson_shifted_winding_dec13.md)
**c8815192cf1f7bee3da09a3f96e0fa79f205287f**,

$$
 p_{\eta,S}(z)=
    \frac{\operatorname{Pf}(-C[D_W^\eta(z)+h_0 P_S])}
         {\operatorname{Pf}(C)},\qquad p_\eta(z)=p_{\eta,\varnothing}(z).
$$

Here $C$ is the charge matrix. A site scalar preserves
the skew relation, and $p_{\eta,S}^2$ is the corresponding
Dirac determinant. For every fixed $A>0$ there is
$\kappa>0$ such that at sufficiently large $N$, uniformly
in these parameters,

$$
 \boxed{\displaystyle
 \sum_{\substack{S\ne\varnothing\\{\rm box\ subsets}}}
     e^{A g n_S}\int_{\Omega_S}|p_{\eta,S}(z)|d\mu_{\rm g}
  \le \varepsilon \int_G |p_\eta(z)|d\mu_{\rm g},\qquad
               \varepsilon=N^4e^{-\kappa/g^4}.}                    \tag{1}
$$

Moreover for **the original** $p_\eta$,

$$
 \begin{aligned}
 \int_{G^c}|p_\eta(z)|d\mu_{\rm g}
        &\le\varepsilon\int_G|p_\eta(z)|d\mu_{\rm g},\\
 Z_\eta(m)=\int p_\eta(m)d\mu_{\rm g}
        &\ge(1-\varepsilon)\int_G p_\eta(m)d\mu_{\rm g}>0 .
 \end{aligned}                                                       \tag{2}
$$

The constants can be decreased in the exponent to cover
any fixed finite list of costs $A$. These estimates concern
the vacuum. Other sources require their own restoration.

## 2. Conditional comparison with a fixed shift

Fix $S\ne\varnothing$. Condition on all links except
those internal to individual boxes of $S$, keeping also
the links between such boxes fixed. If any other box
is bad the event $\Omega_S$ is empty. Otherwise for
**every** remaining link assignment, every bad box is
covered by $S$. In particular $p_{\eta,S}(z)$ is never
zero by the residual inverse (1), with $E=(z-m)1$.
At the real center it is positive. Indeed increase the
real mass to large positive values. Invertibility up to
zero from a negative center follows from residual inverse
§2, and for strictly positive mass it follows from
$K+h_0P_S\ge0$. The determinant is real by chirality
conjugation to the adjoint for real site masses. The
Pfaffian is the continuous square root with positive
leading coefficient since $6N^4$ is even.

For the positive weight $W=|p_{\eta,S}(z)|$ along variation
of a single internal link,

$$
       \partial\log W=\tfrac12\operatorname{Re}
       \operatorname{Tr}\!\left(
         [D_W^\eta(z)+h_0P_S]^{-1}\partial D_W^\eta(z)\right).
$$

The derivative has both ends on the two sites of the
link and norm at most an absolute constant for unit
speed on the quaternion sphere by the two hopping
projections and the adjoint rotation formula. The trace
bound of residual inverse (2) on two sites, valid for
all intermediate assignments, bounds this derivative
by a constant. Shorter great-circle length is at most
$\pi/2$ times chord distance. Successive single-link
changes therefore give the required log variation on
each box with a uniform constant.

By residual boxes (1) the conditional probability of
all boxes in $S$ being bad is at most $e^{-b_1 n_S}$
for some $b_1>0$. The conditional probability of none
being bad is at least $1-N^4 e^{-b_1 R^4}\ge1/2$
eventually, since $R=\lfloor a_0/g\rfloor$ and
$\log N=O(g^{-2})$. Both statements use the same
fixed weight. Taking the ratio and integrating gives

$$
       \int_{\Omega_S}|p_{\eta,S}(z)|d\mu_{\rm g}
        \le 2 e^{-b_1 n_S}\int_G |p_{\eta,S}(z)|d\mu_{\rm g}.         \tag{3}
$$

The same union bound for unit weight shows $G$ has
positive Haar measure. On $G$ the original real Pfaffian
is positive by the same argument with $S=\varnothing$.

## 3. Two determinant comparisons

On $G$, the ratio $p_{\eta,S}(z)^2/p_\eta(z)^2$ is
the determinant on the $P_S$ space of

$$
             1+h_0 P_S D_W^\eta(z)^{-1} P_S .
$$

Use block triangularity of the perturbation after
factoring out $D_W^\eta(z)$. The compressed inverse
has trace norm at most $C_1 n_S$ by residual inverse
(2) with the empty covering set. For any matrix $T$,
the singular values of $1+T$ satisfy
$s_j(1+T)\le1+s_j(T)$ in decreasing order by minimizing
the norm on subspaces of codimension $j-1$. Thus
$|\det(1+T)|\le e^{\|T\|_1}$. This proves

$$
                 |p_{\eta,S}(z)|\le e^{C_2 g^2 n_S}|p_\eta(z)|
                              \quad\text{on }G .
$$

Conversely on $\Omega_S$ factor out the **shifted**
operator and change $+h_0$ to $-h_0$ in the compressed
determinant, now with its shifted inverse. This gives

$$
             |p_\eta(z)|\le e^{C_2 g^2 n_S}|p_{\eta,S}(z)|
                              \quad\text{on }\Omega_S .              \tag{4}
$$

The latter argument also covers zeros of $p_\eta(z)$.
No lower bound for it on $\Omega_S$ enters.

Combine (3) with the comparison on $G$. For $g$ small,
$A g+C_2g^2<b_1/2$. Summing remaining costs gives at most

$$
   2[(1+e^{-b_1 R^4/2})^{N^4}-1]\le N^4 e^{-\kappa/g^4}
$$

for a sufficiently small fixed $\kappa>0$, since
$R\ge a_0/(2g)$ eventually. This proves (1).
Use (4) and positivity on $G$ for (2).

[Exact checks](check_wilson_defect_cost_dec13.py)
test determinant compression in both directions,
including zero determinants, and the conditional subset
costs. The proof cannot by itself keep a distance
exponent on a difference of two very close vacuum laws.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
