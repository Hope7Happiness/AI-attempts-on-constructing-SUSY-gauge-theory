# Reality of the low static electric transfer correlations

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4cc6811a73ec4b481b9fa2ce27d9e199f4e9358e**.

Keep [local maxima (1)–(5)](wilson_static_maxima_dec20.md)
at **2b84b9443101f5c9ec5a533d18d3429cc1fe61d7**. In particular
use its signed physical transfer, bounded static input,
$h=1/\beta$, ratio $r$, two cuts and fixed-support tests,
with the center restriction if $p=2$. Use the input weights
$w_j$ on entries in either basis. Let $C$ be any fixed positive
matrix on a fixed set of spectator slots, identity on the others.
It commutes with the unrestricted $K,B,T$ before Gauss restriction.
An entry column below includes $C^{1/2}$ on the left, **after**
mapping the singlet input into the space before projection.

## 1. The force and the two columns

Use the bond directions $i$ of local maxima §3, and as in
[static spectrum (3)](wilson_static_spectrum_dec19.md) put
$$
 b_i=hD_i\log v,\qquad
 H_{ij}=-2(D_j b_i+D_i b_j).
$$
Here $H$ is the symmetric magnetic Hessian with factor four
in the counting metric on bonds times the adjoint metric.
It has bounded entries and range independent of the cutoff.
For any real vector $q$ of fixed local link polynomials with
finitely many bond directions, use the following two operators
and their respective columns:
$$
 \begin{aligned}
 X(q)&=C^{1/2}\sum_{i\ {\rm bond\ directions}}q_i\sqrt h\,D_i
                   &&\text{in the kinetic bases},\\
 Y(q)&=C^{1/2}\sum_{i\ {\rm bond\ directions}}q_i b_i/\sqrt h
                   &&\text{in the spatial bases}.
 \end{aligned}
$$
The coefficients of $Hq$ are understood in the same metric.
For two such real vectors $q,q'$ and any real continuous
function $f$ on $[0,1]$ we prove
$$
 \boxed{\displaystyle
 \lim_{N\to\infty}\operatorname{Im}
    \langle X(q'),f(\min(r,1))X(q)\rangle=0 .}                        \tag{1}
$$
The inner product here and below sums the entries with weights
$w_j$, conjugating the first. The matrix $C$ need not be real.
No assumption on the spin carried by the neighborhood of
the selected site is made beyond local maxima §1.

Let $R$ in this calculation be multiplication of entries by
$\min(r,1)$. In input column norm,
$$
 \boxed{\begin{aligned}
 (1-R)X(q)&=R^{1/2}Y(q)+o(1),\\
 (1-R)Y(q)&=R^{1/2}X(Hq)+o(1).
 \end{aligned}}                                                       \tag{2}
$$
To prove these identities, the $X$ columns are bounded by
local maxima (3). The $Y$ columns are bounded by
[static transport (2)](wilson_static_transport_dec19.md)
because all neighboring electric moments
$h^2\langle l_e(l_e+2)\rangle_{l,k}$ are $O(h)$.
In the kinetic state $b_i$ tends to zero in squared norm
by [local flatness (4)](wilson_cube_flatness_dec20.md),
since each contribution is the derivative of a plaquette
trace and vanishes at a flat face. In particular
$$
                       \|b_i\sqrt h D_j\|_{l,k}=o(1).                \tag{3}
$$
Indeed in the square commute the left derivative past
$b_i^2$. The derivative of $b_i^2$ is bounded, leaving an
error $O(\sqrt h)$ by Cauchy–Schwarz. The remaining term is
bounded by $\langle b_i^4\rangle_{l,k}^{1/2}$ times the
fourth-moment bound for $\sqrt h D_j$. This tends to zero.

For an operator $A$ use the basis identities
$$
 W(A)=\sqrt r\, B^{-1/2} A B^{1/2},\qquad
 r V(A)=\sqrt r\, B^{1/2} A B^{-1/2}
$$
of [threshold (2)](wilson_static_threshold_dec19.md), with
kinetic entries on the left and spatial entries on the right.
They hold on the enlarged output too, using its own unrestricted
eigenbasis. Subtract the identities at $A=X(q)$.
Since $C,q$ commute with $B$, the spatial difference before
$\sqrt r$ is $Y(q)$ plus an operator of norm $O(\sqrt h)$.
This uses the Fock relative derivative
$\|F^{-1/2}(D_iF)F^{-1/2}\|\le C_J$ of transport (4).
In the kinetic columns $W(X(q)),V(X(q))$ differ from $X(q)$
by $O(\sqrt h)$ by local maxima (4), using $[K,D_i]=0$.

For the second line, $Y$ commutes with $B$. Hence
$$
         (1-r)Y(q)=-\sqrt r\,[W(Y(q))-V(Y(q))].
$$
By local maxima (4) the bracket in kinetic norm is
$$
   4 C^{1/2}\sum_{i,j\ {\rm bond\ directions}}
         [D_j(q_i b_i)]\sqrt h D_j+o(1)
             =-X(Hq)+o(1).
$$
Terms differentiating $q_i$ vanish by (3).
The difference between $-4D_j b_i$ and $H_{ij}$ is a
same-bond Lie bracket, a fixed linear combination of $b$
there. Its contribution also vanishes by (3).
Use both calculations first on $r\le t_N$ of local maxima §1.
There all entries multiplying errors have bounded norm, and
replacing $r$ by $R$ costs $o(1)$ since $t_N\to1$.
On $r>t_N$ the needed $X,Y$ columns have vanishing norms by
local maxima (2) and the polynomial adjoint bounds there.
This proves (2) without an estimate on the inverse of a
transfer operator.

## 2. The real limiting inner products

First take $f=1$ in (1). In the kinetic inner product the
difference of the two orders of the real columns reduces to
the skew part of the operator
$$
           -h C\sum_{i,j\ {\rm bond\ directions}}
                            D_i (q'_i q_j) D_j ,
$$
where $D_i$ acts on the product **and** the vector to its
right. On commuting the left derivative past the real
multiplication the coefficient derivatives cost $O(\sqrt h)$.
The remaining skew part uses $h[D_i,D_j]$, again $O(\sqrt h)$
in column norm. The static matrix commutes with all these
operators. This proves the assertion for $f=1$.

Take a subsequence for the countably many Gram entries of
columns $R^i X(H^j q)$ and $R^i X(H^j q')$ for nonnegative
integers $i,j$. Each is bounded for fixed powers. Quotient
the limiting positive form by its null space and complete.
The shift in the first power defines a positive self-adjoint
contraction $R$ in this Hilbert space, by the same bound at
each cutoff. We use the same names for the resulting vectors.
Apply (2) twice for each polynomial coefficient vector to get
$$
                 (1-R)^2 X(H^j q)=R X(H^{j+1}q) .                   \tag{4}
$$
Each vector on the left before applying $(1-R)^2$ is
orthogonal to the kernel of $R$, by projecting (4) there.
For $L=(1-R)^2/R$ defined spectrally off that kernel, (4)
therefore gives
$$
               L^j X(q)=X(H^j q),\qquad j\ge0 .
$$
Indeed on $R\ge\epsilon>0$ divide by $R$ and then send
$\epsilon$ to zero. The right side has finite norm and no
kernel component, proving the domain statement at each step.

There are constants $A,B_0$ such that
$\|X(H^j q)\|\le A B_0^j$ for all $j$ in this limit.
The sum of the supremum norms of the coefficients grows
at most geometrically by the bounded column sums of absolute
bounds for the entries of $H$. The individual derivative
columns in the limit have uniformly bounded norms by
local maxima (3), independent of the fixed displacement
at which they occur. Hence the spectral measure of $L$
on $X(q)$ is supported in $[0,B_0]$: mass above
$B_0+\epsilon$ would contradict the even moments.
On that interval the inverse relation is
$$
              R=\frac{2+L-\sqrt{L^2+4L}}2 ,
$$
the root in $[0,1]$. Approximate $f$ of this scalar
expression uniformly by real polynomials in $L$.
Each resulting inner product is real by the first argument
with $H^j q$ in place of $q$. Continuous functions of the
entry multiplier pass to the Gram limit by polynomial
approximation on $[0,1]$ as well. Every subsequence admits
this argument. Thus (1) holds on the original sequence.

The [exact checks](check_wilson_static_reality_dec20.py)
test the two transfer orders, sign and factor of the Hessian,
complex static weights, recurrence and reciprocal root.
The limiting functional calculus uses the written argument.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
