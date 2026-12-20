# The scalar needed by a positive thermal transfer controls all electric plaquettes

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14, C18 and D07. Li Botao, operator. OpenAI Codex
GPT-6 /root, 20 December 2026 UTC. Use
[layer spectrum §2](overlap_layer_spectrum_dec20.md) and
[the site projections](overlap_layer_graphs_dec20.md) at
**1d400549e054873c8941e0c8965050e69e1638e2**.
Keep the original [admitted links](gauge_weight.md), spatial spin
periodic, temporal spin antiperiodic, $N=32b$, $b=3^i$,
$A=N^3$, $V=NA$. The shift and gap are those of the
[November Hermitian Wilson matrix](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L56).

For the spatial array at time $j$ let $U^{(j)}$ repeat that
array at all times with identity temporal links. It is admitted.
Use the same thermal spin also on this comparison.
Write $\mathcal S(U)=\tfrac12\operatorname{Tr}_{\mathbb C}\log(8+|H|)$,
and define
$$
 \begin{aligned}
 \Delta(U)&=\frac1N\sum_{j\ {\rm times}}\mathcal S(U^{(j)})
                                    -\mathcal S(U),\\
 E_j&=\sum_{f\ {\rm temporal\ faces\ based\ at}\ j}
                                (1-\operatorname{Tr}(U_f)/2),
                 \qquad E=\sum_{j\ {\rm times}}E_j .
 \end{aligned}
$$
The first term of $\Delta$ is a sum of functions of single
spatial arrays. For absolute $c,C>0$ we prove
$$
 \boxed{\displaystyle
       \max(0,c E-C V e^{-cN})\le \Delta\le C E+C V e^{-cN}.}       \tag{1}
$$
The bounds are pointwise on the complete gauge support.

## 1. A single link reflection

In the [site transfer (2)–(3)](overlap_site_quotient_dec19.md)
for the denominator $W_0$ at even layer count $L$ use
Schatten Hölder on the $N$ factors $F_0(j)\Gamma(U_j)$.
The transport is unitary, and $F_0(j)$ is positive
semidefinite. Thus
$$
           p(W_0)(U)\le\prod_{j\ {\rm times}}
                                   p(W_0)(U^{(j)})^{1/N}.
$$
Take logarithms, divide by $L$ and let $L$ tend to infinity
at fixed $N$ in layer spectrum §2. This proves $\Delta\ge0$.

Now use the [link reflection (1)](overlap_cut_observation_dec19.md)
through steps $j$ and $j+N/2$, moving the seam to the
second step. Set the crossing links to identity by endpoint
gauge changes. Let $X,Y$ denote its two halves, with $Y$
pulled back by reflection. Write $XX,YY$ for their doubles
with the same two identity crossings. Set
$$
      D_j=\tfrac12[\mathcal S(XX)+\mathcal S(YY)]-\mathcal S(U).
$$
These are **link** cuts. The two spatial arrays at either
crossing need not agree. As in [boundary sign §1](overlap_boundary_sign_dec20.md)
let $P_X(t)$ be the graph projection of
$L_X^\dagger(H_X-\mathrm i t)^{-1} L_X$ on the two copies
of the boundary space, $t>0$. Here $H_X$ is Dirichlet,
$L_X$ includes the lower spin at the first slice and the
upper at the last, and the same frames are used on $Y$.
Use $t=8\tan\theta$. Then
$$
 c\int_0^{\pi/2}\|P_X(t)-P_Y(t)\|_{\rm HS}^2\,d\theta
   \le D_j\le
 C\int_0^{\pi/2}\|P_X(t)-P_Y(t)\|_{\rm HS}^2\,d\theta .             \tag{2}
$$
Indeed the link matrix has diagonal blocks $H_X,-H_Y$
and crossed boundary projections. The determinant lemma
after eliminating the two diagonal blocks leaves
$\det(1+y^\dagger x)$, for $x,y$ the respective graph
coordinates. The self factors leave the two normalizing
determinants exactly as in site graphs (2). The oblique
inverse here has norm at most $1+\sqrt2$ by
[mixed (1)](overlap_cut_mixed_dec19.md). Apply the pole
product and projection calculation of site graphs (4).
In particular each $D_j$ is nonnegative.

## 2. Summing over the positions of the cuts

For each cut define
$$
 F_j=A e^{-c_0N}+
        \sum_{k\ {\rm times}}e^{-c_0\ell_j(k)} E_k ,
$$
where $\ell_j(k)$ is the smaller cyclic distance of step
$k$ from the two cut steps. Take $c_0>0$ small and fixed.
Then
$$
 \begin{aligned}
 \sup_{t>0}\|P_X(t)-P_Y(t)\|_{\rm HS}^2&\le C F_j,\\
 \|P_X(t)-P_Y(t)\|_{\rm HS}
 &\ge c t^{-2}\sqrt{E_j+E_{j+N/2}}-C t^{-3}\sqrt{F_j}
                                        \quad(t\ge C_1).            \tag{3}
 \end{aligned}
$$
For the first line use the full doubled resolvent formula
$$
 P_X(t)=\begin{pmatrix}1&0\\0&0\end{pmatrix}
       +\begin{pmatrix}0&-1\\1&0\end{pmatrix}
             \mathcal B^\dagger(H_{XX}-\mathrm i t)^{-1}\mathcal B ,
 \qquad \mathcal B=\operatorname{diag}(L_X,L_X).
$$
This is boundary sign §1. In the two endpoint frames,
the squared spatial stencil mismatch right at the ends is
bounded by $C(E_j+E_{j+N/2})$ by the identity crossings.
Gauge inwards independently, leaving those frames unchanged
and setting temporal links to identity up to a middle step.
At depth $l$, the squared stencil mismatch is bounded by
$C(l+1)$ times the sum of temporal face energies within
$l+1$ of the cuts, plus $C A$ if reaching the middle.
This follows by summing the spatial link changes along the
two temporal lines from the crossing, then Cauchy–Schwarz.
The same holds on the reflected legs. In the resolvent
identity both outer factors decay as $C e^{-c l}$ by
the fixed Wilson gap and exponential conjugation of the time
hops as in site graphs §3. Summing gives the first line
for sufficiently small $c_0$.

In the expansion at large $t$, the compressed zeroth powers
cancel. In the first power, restrict to the first leg of
$\mathcal B$ and the same end at input and output.
The two diagonal blocks of the difference are the spatial
differences of $Y_{\rm first}$ and $-Y_{\rm last}$ in the
[temporal spin frame](overlap_layer_graphs_dec20.md).
The squared norm summed over both is exactly the squared
adjoint link mismatch by [cost §1](overlap_layer_cost_dec20.md).
For a crossing face with fundamental eigenangles $\pm\varphi$
this squared mismatch is
$8\sin^2\varphi=8(1+\cos\varphi)(1-\cos\varphi)$.
The admitted chord gives $1+\cos\varphi\ge1$.
Each higher difference of compressed powers, of degree $l$,
is bounded in Hilbert–Schmidt norm by $C_2^{l+1}\sqrt{F_j}$.
Indeed telescope the powers, use the preceding stencil
estimate through depth $l$ by finite propagation, and bound
the other factors by $7^{l-1}$. For a middle step use
$N\le4l+8$. Summing the convergent remainder for
$t\ge2C_2$ proves (3).

Since $\sum_{j\ {\rm times}}F_j\le C(E+V e^{-c_0N})$,
(2) and the first line of (3) bound $\sum_j D_j$ above
by this last expression up to a constant. For the lower
bound square the second line using
$(x-y)_+^2\ge x^2/2-y^2$ for $x,y\ge0$.
Integrate just $T\le t\le2T$ against
$d\theta=8\,dt/(64+t^2)$ for $T\ge\max(C_1,8)$.
This gives
$$
 \sum_{j\ {\rm times}}D_j
       \ge c T^{-5} E-C T^{-7}(E+V e^{-c_0 N}).
$$
Choose $T$ large and fixed. Thus
$$
       c E-C V e^{-c_0N}
       \le\sum_{j\ {\rm times}}D_j\le C E+C V e^{-c_0N}.            \tag{4}
$$

## 3. Passing from differences to the full scalar

Starting at $U$ choose $j$ uniformly in the $N$ steps,
then keep $XX$ or $YY$ with probability $1/2$ each. Repeat
on the chosen double. This is an auxiliary finite average
of pointwise identities. All fields remain admitted.
Use $U_s$ for the field after $s$ repetitions and $U_0=U$.
The spatial-array term of $\Delta$ is preserved in mean:
each single-array function is gauge invariant, and each
slice occurs twice on exactly one of the two doubles.
The two new crossing arrays of faces are identity, and
every noncrossing temporal face occurs twice in one double,
possibly inverted and conjugated. Consequently
$$
 \begin{aligned}
 \Delta(U_s)-\mathbb E[\Delta(U_{s+1})\mid U_s]
               &=N^{-1}\sum_{j\ {\rm times}}D_j(U_s),\\
 \mathbb E[E(U_{s+1})\mid U_s]&=(1-2/N) E(U_s).                     \tag{5}
 \end{aligned}
$$
Sum (4)–(5) through $N^2$ steps. The coefficient on $E(U)$
is bounded above and below by positive constants since
$$
 N^{-1}\sum_{0\le s<N^2\ {\rm steps}} (1-2/N)^s
                         =[1-(1-2/N)^{N^2}]/2 .
$$
The residual $\mathbb E\Delta(U_{N^2})$ is nonnegative.
For its upper bound, after **one** doubling the temporal
holonomies are identity by exact retracing. In temporal gauge
each spatial array therefore differs from the first by at
most $C\sqrt{N E}$ in operator norm for each adjoint link.
Compare the full matrix and each static matrix to the first
static one. The scalar eigenvalue function
$\log(8+|x|)$ is $1/8$-Lipschitz. The ordered Hermitian
eigenvalue bound and the bounded stencil incidence imply
$\Delta\le C V\sqrt{NE}$ on these doubles.
Thus the expected residual is at most
$C V\sqrt{NE(U)}e^{-N}$ by Cauchy–Schwarz and (5).
Since $E\le6V$, this and the accumulated
$C N V e^{-c_0 N}$ fit (1) after decreasing $c$.

The [finite checks](check_overlap_layer_electric_dec20.py)
test the link determinant, end mismatch, full temporal
powers, geometric energy dissipation and the thermal closing
orientation. This estimate concerns the scalar and does
not divide out the gauge-dependent denominator.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
