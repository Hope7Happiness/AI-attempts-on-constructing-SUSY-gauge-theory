# Electric moments at a shrinking Wilson static energy difference

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
C18 at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **e8f76a235da8bde4c8f3b8ff063ad57cd7026c0c**.

## 1. A bound polynomial in the distance

Use [static transport (1)–(9)](wilson_static_transport_dec19.md)
at **f3dafa893edb35a5bd9081bb523b291e188d4c04** and
[static threshold (1)–(8)](wilson_static_threshold_dec19.md)
at **ea013600ea8470136ec00fae8ee799ab60e94ce2**.
Keep $m\in J\Subset(-1,\infty)$, $h=1/\beta=g^2/4$,
$\beta/\log N$ in a fixed compact positive interval, spatial
side and thermal period $N$, periodic links and spatial spin,
antiperiodic time, negative Majorana exponent and original charge
divisor. On Gauss singlets including the static tensor $S$, let
$\tau_S$ be the Schatten $N$-norm of $T=K^{1/2}BK^{1/2}$,
with kinetic convolution $K$ and magnetic times coherent Fock
multiplication $B=vF$. Take $\tau_S>0$ and cap total doubled
spectator spin at each site by a fixed $D_0$. Write $S+x$ for
adjoining one spin one at $x$. Use $h^{1/4}\le\gamma\le1$.

On a directed spatial bond $e$ use the three skew derivatives
$D_e$ of static transport §2, $p_e=hD_e$, $b_e=hD_e\log v$,
and the kinetic squared norm $E_e(R)=\|p_e\|_{R,k}^2$ in
the input sector $R$. Sums of component squares and the dot
and cross maps below use the real adjoint metric and orientation.

* Suppose $\tau_{S+x}=\max_y\tau_{S+y}\ge e^\gamma\tau_S$.
  Take $R=S+x$ and $d$ the lesser distance from $x$ to the
  two endpoints of $e$. We prove
  $$
                \boxed{E_e(R)\le C h(1+d)^{10}/\gamma^2.}           \tag{1}
  $$
* If $\tau_{S+y}\le e^{-\gamma}\tau_S$, then for $R=S$
  and every bond incident to $y$ we have
  $$
                \boxed{E_e(R)\le C h/\gamma.}                      \tag{2}
  $$

Here and below constants are uniform for sufficiently large
$N$ and may depend on the indicated compact intervals and cap.
These are finite-cutoff estimates on the full thermal columns.
In particular (1) applies before taking any projection onto
small electric fluctuations.

Use the kinetic and spatial orthonormal bases $\psi_j$ and
$\phi_j=B^{1/2}K^{1/2}\psi_j/\sqrt{\lambda_j}$ for eigenvalue
$\lambda_j$, with weights $w_j=\lambda_j^N/\tau_R^N$.
Norms of entry arrays sum the squares over all input and output
states with these input weights. Left operators always act at
fixed input $j$. Write $r=\lambda_i/\lambda_j$ for the ratio
at the final output and
$$
 W(A)=K^{1/2}A K^{-1/2},\qquad V(A)=K^{-1/2}A K^{1/2},\qquad
 H_\pm(A)=B^{\pm1/2}A B^{\mp1/2}.
$$
Then $W(A)=\sqrt r\,H_-(A)$ and
$\sqrt r\,V(A)=H_+(A)$ in the respective bases.

For (2) orient from $y$ and use all components of $p_e$
as a column from $S$ to $S+y$. It commutes through $K$.
Haar integration by parts as in threshold §4 gives
$\|H_-(p_e)\|^2-\|H_+(p_e)\|^2=O(h)$.
On $r\le t=e^{-\gamma/2}$ the difference is at least
$(1/t-t)$ times the kinetic square there. On $r>t$ the
weighted sum of $(1+r)|p_e|^2$ is smaller than every fixed
power of $h$ by threshold (3), since $N\gamma$ dominates
$|\log h|$ and the adjoint square is bounded by the kinetic
tail in transport §2. Use $1/t-t\ge\gamma$. This proves (2).

## 2. Transport followed by one transfer step

For (1) orient from the closer endpoint $y$. It suffices to
treat $d\le h^{-1/10}$ since $E_e(R)\le C$ everywhere.
Take a simple symmetric random walk starting at $x$, of length
$n$ in $[4(1+d)^2,4(1+d)^2+2]$ with the parity of $d$.
For its real adjoint path matrix $P$ from $x$ to $y$ put
$$
  s=\lambda_i(S+y)/\lambda_j(R),\qquad
  u=W(P)=\sqrt s\,P_{\rm spatial},\qquad
  z=s P_{\rm spatial},\qquad
  \zeta=(1+d)^5\sqrt h .
$$
Thus $s$ acts on the intermediate state index,
$u$ is kinetic and $z$ is spatial. The symbol $P$ without
centering in a kinetic column means ordinary multiplication.
There exists a choice of the walk ending at $y$ with
$$
 \begin{aligned}
  0\le1-\|u\|^2&\le C\zeta^2,\qquad
  \|u-P\|+\|p_e\times P\|\le C\zeta,\\
  \|(s-1)u\|+\|z-P_{\rm spatial}\|&\le C\zeta,\qquad \|z\|\le C .
 \end{aligned}                                                       \tag{3}
$$
In $p_e\times P$ the derivative acts on the whole output.

Indeed average transport (9) over all prefixes as in
[spectrum §4](wilson_static_spectrum_dec19.md)
at **88a47e49f93f3973f79c6a04328553be71b4b14c**.
The average deficit after $j$ steps is at most $C j h$.
The mean squared error of one transformed step on the
transformed prefix, compared to the ordinary step on that
same prefix, is at most $C(j+1)h$. Telescope with unitary
suffixes to get mean squared error at most $C(n+1)^3 h$.
The last term of transport (9) bounds the low-label coupled
Casimir change $hH_e$ on the final transformed prefix in
mean square by $C(n+1)h$ for each outgoing direction.
On $l_e\le A\beta$ this operator is bounded, so the error
in using the ordinary prefix there costs $C_A(n+1)^3h$
in mean square. Since $H_e=2+2J_e\cdot S_{\rm A}$, this
controls $p_e\times P$ there. Here $l_e$ is twice the
electric spin, $J_e=-\mathrm iD_e$ and $S_{\rm A}$ is
the moving spin generator. Higher labels are covered below.
The endpoint probability is at least $c(n+1)^{-3/2}$
by the multinomial and binomial count in spectrum §4.
This walk fits the torus for the entire distance range.
Dividing the sum of the nonnegative expectations by that
probability gives the first line of (3), since
$(n+1)^{9/2}\le C(1+d)^9$.

The spatial column of $P$ has norm one. On $s\le1$,
$(s-1)^2(1+s)\le2(1-s)$. On $1<s\le 1+h^2$ all excesses
in the first three moments are $O(h^2)$. Above $1+h^2$ use
threshold (3) with output norm ratio at most one and the
unitary adjoint. Thus $\sum w_j(1+s)(s-1)^2 |P_{ij}|^2$
in spatial entries is at most $C(1-\|u\|^2+h^2)$, giving (3).

Here are the estimates for the growing degree. On the bonds
of the walk and any fixed number of neighboring bonds, use
the maximum input label $a$. A walk can shift a label by
at most $2n$. Any product used below of one transformed or
ordinary path, a fixed number of local polynomial factors,
and at most two scaled derivatives, also in adjoint order,
has norm on the block with this maximum at most
$$
                    [C(1+h(a+2n+C))]^{C(n+1)} .
$$
Expand in the finitely many indices per step and use the
adjacent Bessel bounds of transport §2 through the band changes,
with $W$ or $V$ applied factor by factor. For $a>A\beta/2$
and a sufficiently large fixed $A$, this bound times the square
root of the input probability, at most
$C\sqrt{n+1}\,e^{-ca}$ by transport §2, sums to
$O(e^{-c'\beta})$ since $n\le C\beta^{1/5}$.
The same proof covers every indicated output sector with its
own thermal probability. Thus high **output** labels above
$A\beta$ in these columns can be omitted to the same accuracy.
The total adjoint squares are at most $\exp(C(n+1))$.
Consequently in threshold (3) a cutoff exceeding the relevant
norm ratio by a factor at least $1+h^2$ removes the upper
tail against any fixed nonnegative power of the ratio with
error smaller than every fixed power of $h$.

## 3. The two outputs of a derivative at the new site

Let $p_\circ,b_\circ$ denote contraction with $p_e,b_e$
by dot or cross. Their outputs are $S$ and $S+y$, respectively.
Use $r$ at the corresponding output. Write
$L_e=h+\sum_{e'\in\mathcal N(e)\ {\rm bonds}}E_{e'}(R)$
for the fixed plaquette neighborhood in transport (2).
We will use
$$
 \begin{aligned}
  \|p_\times u\|&\le C\zeta,\quad
  \left|\|p_{\rm dot}u\|-\sqrt{E_e(R)}\right|\le C\zeta,\\
  \|p_{\rm dot}^\dagger p_{\rm dot}u\|
     +\|V(b_\times)u\|+\|p_\times^\dagger V(b_\times)u\|
                              &\le C(\sqrt{L_e}+\zeta).
 \end{aligned}                                                       \tag{4}
$$
The first cross estimate follows by (3) and the label cut.
Differentiating the path itself costs at most $Cnh$ in norm.
Unitarity gives the full squared derivative on $P$ up to
$Cnh(\sqrt{E_e(R)}+nh)$, also including derivatives of $P$.
The divergence identity [static bound (2)](wilson_static_bound_dec19.md)
splits the full square into dot and cross up to
$C h(\sqrt{E_e(R)}+nh)$ by the single Lie bracket.
This proves the dot norm estimate, using
$nh\le C\zeta$ and separating $\sqrt{E_e(R)}\le\zeta$
if needed. The extra derivative on the low labels is bounded.

For the last terms, static transport (2) gives
$\|b_e\|_{R,s}\le C\sqrt{L_e}$. Appending the three
components as an adjoint gives
$\|W(b_e)\|_{R,k}\le C\sqrt{L_e}+O(h)$ by transport (1)
and the bounded ratio at the enlarged fixed cap in static
bound (1). Thus $\|b_e\|_{R,k}\le C\sqrt{L_e}$ by
transport (3). Multiplication by the real $P$ preserves
the full force square. In estimating $V(b_\times)P$,
transport (3) uses the local input labels after multiplication
by $P$, whose scaled derivative norms increase by at most
$Cnh$ by the product rule. The finite-band proof there applies
directly with this input and the tails of §2. Replace $P$
by $u$ using (3), then take the additional derivative on the
bounded label range. This proves (4).

As column identities one has
$$
 \begin{aligned}
 H_+(p_\circ)z&=\sqrt r\,p_\circ u,&
 \sqrt r\, H_-(p_\circ)z&=p_\circ(su),&
 b_\circ z&=\sqrt r\,V(b_\circ)u,\\
 H_-(p_\circ)z-H_+(p_\circ)z&=b_\circ z+O(h).
 \end{aligned}                                                       \tag{5}
$$
Indeed a transition from the intermediate state to the final
one has multiplier $r/s$. Insert the two basis formulas of §1
and $W(p_\circ)=V(p_\circ)=p_\circ$ before summing over
the intermediate index. The last difference uses the relative
derivative of $F$ in transport (4). Equivalently apply
$B^{1/2}K^{1/2}$ to $u$ and divide by $\sqrt{\lambda_j}$
to get $z$. At fixed cutoff the equations act on smooth
columns. For example $su$ is one further application of
the kinetic transfer divided by $\lambda_j$. The factors
of inverse $\lambda_j$ have fixed total power, absorbed
by the input weight for large $N$ using trace class after
differentiation. All norm bounds below that depend on $N$
are obtained after the displayed pairings.

The cross output obeys $\|r p_\times u\|\le C\zeta$ by
(4) and the ratio tail in §2, since $p_\times u$ is the
column of $p_\times W(P)$ with the controlled adjoint.
Use (5) to calculate
$$
 \begin{aligned}
 \|b_\times z\|^2
  &=\operatorname{Re}\langle V(b_\times)u,\
                     p_\times(su)-r p_\times u\rangle
                   +O(h)\|b_\times z\|\\
  &\le C\zeta(\sqrt{L_e}+\zeta).
 \end{aligned}                                                       \tag{6}
$$
In the first product split $su=u+(s-1)u$ and put the
derivative on the other side for the second summand.
Use (3)–(4) and boundedness of $b_\times z$.
This avoids any estimate on $V(P)$ along the walk.

## 4. Closing the comparison

Write $\Delta_\circ=\|H_-(p_\circ)z\|^2-\|H_+(p_\circ)z\|^2$.
By (5)–(6) and the cross bound,
$|\Delta_\times|\le C\zeta(\sqrt{L_e}+\zeta)$.
Integration by parts gives
$$
                   \Delta_{\rm dot}-\Delta_\times=O(h).
$$
In detail use $Z=B^{-1/2}z$ in threshold (8), with the
$B$ pairing. Moving the first derivative in the difference
of the mixed products cancels the second mixed product
in real part. The force terms left before doubling are
$-\|b_e\cdot Z\|_B^2+\||b_e|Z\|_B^2/2$, cancelling the pure
force difference after doubling. Derivatives of $b_e$
cost $O(h)$, as does the relative Fock error, since
$\|z\|\le C$ and both $H_+$ norms are bounded by (4)–(5)
and the ratio tails. The argument uses no eigenvector
assumption on $z$.

Set $t=e^{-\gamma/2}$ and $a=p_{\rm dot}u$.
By the output gap and the adjoint bound of §2,
$\|\sqrt r\,a\|^2\le t\|a\|^2+O(h^2)$. The mixed product in
(5) has the lower bound
$$
 \operatorname{Re}\langle \sqrt r\,a,H_-(p_{\rm dot})z\rangle
   =\|a\|^2+
        \operatorname{Re}\langle p_{\rm dot}^\dagger a,(s-1)u\rangle
   \ge\|a\|^2-C\zeta(\sqrt{L_e}+\zeta).
$$
Use $\|H_-(p_{\rm dot})z-t^{-1}\sqrt r\,a\|^2\ge0$
and subtract $\|\sqrt r\,a\|^2$. We obtain
$$
  \gamma \|a\|^2\le (t^{-1}-t)\|a\|^2
       \le \Delta_{\rm dot}+C\zeta(\sqrt{L_e}+\zeta)
       \le C'\zeta(\sqrt{L_e}+\zeta).
$$
By (4) the same upper bound with a new constant applies
to $\gamma E_e(R)$. Take the maximum of
$\sqrt{E_e(R)}/(1+d)^5$ over bonds. Outside the distance
range of §2 this quotient is at most $C\sqrt h$.
Inside, the bounded number of neighbors have distances
at most $d+2$. Thus the maximum $U$ satisfies
$\gamma U^2\le C\sqrt h(U+\sqrt h)$ in either case.
Solving proves (1).

[Exact tests](check_wilson_gauss_walk_dec20.py) check the
intermediate and final ratio factors, noncommuting matrices,
the three color operations, the walk bounds and error powers.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
