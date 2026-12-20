# Differentiation of the complete terminal overlap density

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14, C18 and E07 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **b15f5ac0f49251a24e19824042bd3b2dc19fc424**.

Use [the terminal Gaussian identity](terminal_spectral_probability.md)
and [the top word](terminal_normalization_equivalence.md)
at **243d3a559763571b671a4750a1c8588700babbc5**.
Use the physical $N=32b$, $b=3^i\ge3$, $V=N^4$, real
thermal coisometry $Q_b$ with $r=12\cdot32^4$ rows,
and $P=Q_b^T Q_b$. Throughout this note write $Q=Q_b$,
$c_b=(1-b^{-1})/2$, $t=(bc_b)^{-1}$ and $A=D+tP$,
where $D$ is the original massless thermal half overlap.
The full density before the gauge factors is
$T_b=c_b^{r/2}\operatorname{Pf}(CA)$. At $T_b>0$ write
$M=A^{-1}$ and
$$
                 D_b=c_b^{-1}(1-tQ M Q^T).
$$
This chart carries the entire probability $\mathbb E_{\rm top}$
of [local action §3](overlap_local_action_dec20.md).
There is **no** requirement that $D$ be invertible.

## 1. Two derivative bounds

Use the original derivative $X_{e,i}$ along
$-\mathrm i\sigma_i/2$ from [the force](overlap_collar_force_dec20.md).
In inequalities with $X_e$, take a supremum over unit
directions for each link independently, using Euclidean
length on the three coefficients. Put
$$
                      W=1+V^{-1}\|M\|_{\rm HS}^2 .
$$
Uniformly on this whole chart and for any one fixed origin,
$$
 \boxed{\begin{aligned}
  \frac1V\sum_{\substack{e\\\mathrm{positive\ links}}}
                    |X_e\log T_b|^2 &\le C W,\\
  \frac1V\sum_{\substack{e\\\mathrm{positive\ links}}}
                    \|X_e D_b\|_{\rm HS}
   &\le C\left[\frac{\|M\|}{V}
                   +\frac{\sqrt{N\|M\|}}{V}\right]
                   \le C N^{-2}\sqrt W .
 \end{aligned}}                                                     \tag{1}
$$
Here $\|\cdot\|$ is the operator norm. Constants may depend
on the fixed terminal resolution. For any coefficient $I$
of a fixed ordered product of bounded terminal rows with
the rows held fixed in the terminal frame,
$$
 \boxed{\begin{aligned}
  \frac1V\sum_{\substack{e\\\mathrm{positive\ links}}}
                      |X_e(I/T_b)| &\le C N^{-2}\sqrt W ,\\
  \frac1V\sum_{\substack{e\\\mathrm{positive\ links}}}
                         |X_e I| &\le C T_b\sqrt W .
 \end{aligned}}                                                     \tag{2}
$$
Both estimates differentiate the actual tree transports.
Derivatives of any externally varying rows or spectators
must be added separately.

## 2. Resolvent factors and paths

From $D^*D=DD^*=(D+D^*)/2$ we get
$$
 \operatorname{Re}M=M^*(D^*D+tP)M=M(DD^*+tP)M^* .
$$
Consequently
$$
 \|QM\|_{\rm HS}^2,\ \|MQ^T\|_{\rm HS}^2
        \le r\|M\|/t,\qquad
             \|tQMQ^T\|\le1 .                                       \tag{3}
$$
For the first two bounds use $tM^*PM,tMPM^*\le\operatorname{Re}M$
and rank at most $r$. For the last one apply the first
positive inequality to $Q^T v$, then use
$t\|QMQ^T v\|^2\le\|QMQ^T v\|\|v\|$.

For each $e$ let $n_e$ count sites whose path to its cell
root uses $e$. Let $\Pi_e$ project onto those sites including
the full spin and colour space. The [tree proof §2](overlap_quartet_tree_dec19.md)
at **84d884f7e339cd5178c5cbdfeb85398e33f4ff92** yields
$$
 \begin{aligned}
 \sum_{\substack{e\\\mathrm{positive\ links}}}n_e&\le4b V,&
 \sum_{\substack{e\\\mathrm{positive\ links}}}\Pi_e&\le4b\,1,\\
 (X_eQ)\Pi_e&=X_eQ,&
 \|X_eQ\|_{\rm HS}&\le C\sqrt{n_e/V}.                               \tag{4}
 \end{aligned}
$$
Indeed each path has length at most $4b$, no repeated
link, coefficient $b^{-2}$ and fixed spin signs of
modulus one. The adjoint generator norm is at most one
for a unit direction in these coordinates. Each site
contributes a fixed-size block. In particular the sum
of the squared last bounds is at most $C N$.

For the fine operator use positive diagonal endpoint
multipliers $B_e$ with entries $e^{-c d(x,e)}$ on each
site, where $d$ is the least distance to an endpoint.
Choose $c>0$ sufficiently small. Then
$$
     X_e D=B_e H_e B_e,\qquad \|H_e\|\le C,\qquad
       \sum_{\substack{e\\\mathrm{positive\ links}}} B_e^2\le C1,
       \qquad \|B_e\|_{\rm HS}\le C .                              \tag{5}
$$
This is the single insertion of [site (6)](overlap_collective_sites_dec19.md)
at **01006c5ee83848c53abb17d7079fec4ba2a63360** after
removing $2N\Gamma$. Directly, on the positive Wilson
rectangle of [local fillings §1](overlap_local_fillings_dec20.md)
each resolvent has exponential decay from each endpoint.
Conjugate the stencil by $e^{2c d(x,e)}$. The change
of norm is at most $8(e^{2c}-1)$ by the eight unit hops.
Take it smaller than half the spectral distance to the
contour. The resolvent identity bounds the conjugated
resolvent uniformly, also with opposite weight. The
stencil derivative is supported on the two endpoints.
Inserting it between the two resolvents and integrating
gives (5). The last two estimates follow by summing a
decaying exponential times the polynomial lattice ball
counts, uniformly through the thermal seam.

## 3. Differentiating without a lost power of the volume

The log derivative of $T_b$ is
$\operatorname{Tr}(M X_e A)/2$ by the Pfaffian square.
With (5) the contribution of $D$ has modulus at most
$C\|B_e M\|_{\rm HS}$ by the trace inequality and
$\|B_e\|_{\rm HS}\le C$. Its squared sum is bounded by
$C\|M\|_{\rm HS}^2$. For $P$ use
$X_eP=(X_e Q)^TQ+Q^T X_eQ$, obtaining
$$
 \sum_{\substack{e\\\mathrm{positive\ links}}}
       |t\operatorname{Tr}(M X_eP)|^2
 \le C t^2(\|QM\|_{\rm HS}^2+\|MQ^T\|_{\rm HS}^2)
                  \sum_{\substack{e\\\mathrm{positive\ links}}}
                       \|X_e Q\|_{\rm HS}^2
      \le C t N\|M\|\le C\|M\| .
$$
This proves the first part of (1).

For brevity use a dot for the one link derivative.
The differentiated Schur formula, in the given order, is
$$
 c_b\dot D_b
   =t QM\dot D M Q^T
    -t(1-tQMQ^T)\dot Q M Q^T
    -t QM\dot Q^T(1-tQMQ^T).                                      \tag{6}
$$
Indeed $\dot M=-M[\dot D+t(\dot Q^T Q+Q^T\dot Q)]M$.
By (5) and Cauchy–Schwarz the first term has sum of
Hilbert–Schmidt norms at most
$$
      C t\|QM\|_{\rm HS}\|M Q^T\|_{\rm HS}\le C\|M\| .
$$
For the second term use (3), (4) and the site support
of $\dot Q$. The sum is at most
$$
 C t\left(\sum_{\substack{e\\\mathrm{positive\ links}}}
                        \frac{n_e}{V}\right)^{1/2}
       \left(\sum_{\substack{e\\\mathrm{positive\ links}}}
                  \|\Pi_e M Q^T\|_{\rm HS}^2\right)^{1/2}
 \le C t N\sqrt{\|M\|/t}\le C'\sqrt{N\|M\|}.
$$
The third term uses $QM\Pi_e$ and the same estimate.
These calculations permit independent choices of the
directions at different links. Divide by $c_b V$ and use
$\|M\|\le N^2\sqrt W$ to finish (1).

At $T_b>0$ the entire terminal density is
$T_b\exp(\chi_b^T C D_b\chi_b/2)$, including the noise
contacts. The terminal Gaussian identity gives $\|D_b\|\le2$.
Each $I/T_b$ is a fixed polynomial of entries of $D_b$
on this bounded set, with bounded first derivative by
finite exterior expansion. The first inequality of (2)
follows from (1), and the second follows by the product
rule and Cauchy–Schwarz. No inverse of $D_b$ occurs.
The terms containing the derivative of the density itself
remain in the second bound.

[Exact checks](check_overlap_terminal_response_dec20.py)
include a singular fine operator, noncommuting real
coisometry motions, the complete differentiated Schur
formula and counted path supports. The bounds are
pointwise in $W$. Neither a bound on its expectation
nor a uniform top-to-vacuum ratio follows from (1)–(2).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
