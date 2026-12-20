# A quantitative low-energy test for a change of Wilson charge

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
C18 at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **e8f76a235da8bde4c8f3b8ff063ad57cd7026c0c**.

## 1. The two transfer equations

Keep the original Wilson thermal assumptions and the auxiliary
convolution of [kinetic comparison (1)–(7)](wilson_gauss_window_dec20.md)
at **a1a57c17f398947e0f678f2ee6e55f1e2437c997**.
Assume (1) there on $I$, with $h\le L^{-24000}$.
Suppose one of the following holds in **original** norms.
$$
 \begin{array}{c|c|c}
 R\ \text{input} & U\ \text{output}&\text{comparison}\\ \hline
 S+x & S   &\tau_S\le e^{-1/L}\tau_{S+x}\\
 S   & S+x &\tau_{S+x}\le e^{-1/L}\tau_S
 \end{array}                                                        \tag{1}
$$
The triplet is at $x$. Keep all other representations in
the common spectator space $S$ with its fixed cap. We use the
modified convolution only to test a consequence of (1).

For $i,j$ running over positive spatial bonds with one of
three orthonormal generator directions, put
$$
          H_{ij}=-2(D_j b_i+D_i b_j),\qquad b_i=hD_i\log v .
$$
This is the symmetric spatial Wilson Hessian of
[static spectrum (3)](wilson_static_spectrum_dec19.md)
at **88a47e49f93f3973f79c6a04328553be71b4b14c**.
Use the counting and adjoint metrics in this formula and
in powers of $H$. Its range is at most two lattice steps,
its entries are polynomials of degree at most four and
$\|H\|\le B_0/2$ for some fixed $B_0\ge24$, by the
plaquette formula. Under a site rotation its bond directions
rotate by the adjoint at the start of each bond.

Use coefficients $q_i$ acting on the extra static slot, rows
or columns according to (1), identity on common factors.
Use polynomials of degree at most $L^{100}/2$, supremum
operator norm at most a fixed constant per component, with
all bonds of the support and the plaquette neighborhoods
of the nonzero components inside $I$. Require the following
operators to take singlets to singlets. With the modified
bases and weights, write
$$
  X(q)=\sum_{i\ {\rm bond\ directions}} q_i p_i/\sqrt h
        \quad\text{in kinetic entries},\qquad
  Y(q)=\sum_{i\ {\rm bond\ directions}} q_i b_i/\sqrt h
        \quad\text{in spatial entries}.
$$
Derivatives in $X(q)$ act to the right. In later uses the
arrays transform in the corresponding adjoint frames, which
also ensures equivariance after applying $H$.
All the displayed arrays have norm at most $C L^{900}$
by kinetic comparison (7), using at most $3 L^{300}$
directions. Let $r$ be the entry ratio for $K_1$ of that
proof and $r_*=\min(r,e^{-1/(2L)})$. Then in column norm
$$
 \boxed{\begin{aligned}
  (1-r_*)X(q)&=\sqrt{r_*}\,Y(q)+O(L^{-2000}),\\
  (1-r_*)Y(q)&=\sqrt{r_*}\,X(Hq)+O(L^{-2000}).
 \end{aligned}}                                                       \tag{2}
$$
Here the bounds are uniform in the indicated coefficients.
We will only use $Hq$ with its support in $I$.

First restrict to $r\le e^{-1/(2L)}$.
Use the identities of [the walk proof §1](wilson_gauss_walk_dec20.md)
with the modified convolution. On these entries
$$
 W(X(q))-r V(X(q))
     =\sqrt r\,\big[H_-(X(q))-H_+(X(q))\big].
$$
The spatial bracket differs from $Y(q)$ in norm by
$O(\sqrt h L^{300})$, since the error from the relative
derivative of the Fock density is $O(h)$ per unscaled
derivative. By kinetic comparison (4) and $[p_i,K_1]=0$
the kinetic left side differs from $(1-r)X(q)$ by
$O(h^{2/9}L^{1000})$.

For the second identity the multiplication in $Y(q)$
commutes through $B$. Thus
$$
                 (1-r)Y(q)=-\sqrt r\,[W(Y(q))-V(Y(q))].
$$
Use the last line of kinetic comparison (4) on
$\sum_i q_i b_i$ over the bond directions, of supremum
norm at most $C L^{300}$. The bracket is
$$
  4\sum_{i,j\ {\rm bond\ directions}}
       [(D_j q_i)b_i+q_i D_j b_i]\,p_j/\sqrt h
                             +O(h^{1/6}L^{600}) .
$$
Every $D_j q_i$ has norm at most $C L^{100}$ by the same
one-parameter argument as in kinetic comparison §2. The
terms with this derivative cost at most $C h^{2/9}L^{1300}$
by (7) there. In $4 D_j b_i$ the difference from $-H_{ij}$
is a same-bond Lie bracket, a fixed linear combination
of components of $b$ on that bond, with the same error
bound after multiplication. Thus the bracket equals
$-X(Hq)$ up to the stated errors. Each error is bounded by
$C h^{1/6} L^{2000}\le C L^{-2000}$.
On the remaining entries of (2) all columns are negligible
by kinetic comparison (6), with a fixed higher power of
$h$ if needed. This use is only for the final $X,Y$
columns with bounded multipliers $r_*,\sqrt{r_*}$.
The relative Fock derivative is never multiplied by
an unrestricted ratio in the error estimate.

## 2. A polynomial of growing degree

Let $n=L^5$ and take an initial array $q$ that transports
one bond color back to $x$ on a simple path of length
at most $C L^{90}$. More precisely for the first line of
(1) send the triplet at $x$ along that path to the start
of the bond and contract with the vector at that bond.
For the second line take the transpose. Define
$$
                    P_n(z)=(1-z^2/B_0^2)^n .
$$
Suppose the path belongs to $I$ and the ball of radius
$12n+20$ about the selected bond, including all incident
bonds, is inside $I$. We claim
$$
             \boxed{\|Y(P_n(H)q)\|\le C L^{-1994}.}                 \tag{3}
$$
This requires smallness on the actual original spin-changing
output after the auxiliary norm comparison. The eigenvalue
zero of $H$ is allowed in the polynomial.

To see this, apply (2) twice to obtain
$$
       (1-r_*)^2 X(v)=r_* X(Hv)+O(L^{-2000}) .                       \tag{4}
$$
Here take $v$ from the arrays
$(H/B_0)^k P_j(H)q$ with $0\le k\le n+2$ and $0\le j\le n$,
including the bounded fixed powers of $B_0$ needed below.
All components are uniformly bounded since the polynomial
norms are at most one and the initial array has at most three
nonzero components of bounded norm. All entries are supported
on the path and within distance $2(k+2j)+4$ of the selected
bond, with total degree at most $C(L^{90}+n)$, including
the extra Hessians in (2) and (4). These arrays transform
covariantly by the real orthogonal adjoint frames. Hence the
error in (4) is uniform and the crude $C L^{900}$ bound
applies to every required column.

On entries for which $z=(1-r_*)^2/r_*\le B_0$ the ratio $r_*$
is bounded below by a fixed positive constant. Also
$z\ge c/L^2$. Use (4) twice at $v=P_j(H)q$ to get
$$
 X(P_{j+1}(H)q)
       =(1-z^2/B_0^2)X(P_j(H)q)+O(L^{-2000})
$$
on these entries. The coefficient belongs to
$[0,1-c'/L^4]$. Starting instead at $Hq$ gives the same
recursion. On iteration the resulting bounds at $j=n$ are
at most $C e^{-c' L} L^{900}+C n L^{-2000}$.

On $z>B_0$ use (4) in the other direction. There $1-r_*$
is bounded below by a fixed constant and
$$
 X(v)= (B_0/z) X((H/B_0)v)+O(L^{-2000}),\qquad 0<B_0/z<1 .
$$
Start now at $P_n(H)q$ or $H P_n(H)q$.
After $n$ iterations the last column has norm at most
$C 2^{-n}L^{900}$ by $\|H/B_0\|\le1/2$. The total error
is again at most $C n L^{-2000}$. In particular this step
needs no estimate on an inverse eigenvalue near zero.
The two restrictions are orthogonal for the entry norm.
Finally the second line of (2) with $v=P_n(H)q$ gives
(3) since $1-r_*\ge c/L$.

The [exact calculations](check_wilson_gauss_spectrum_dec20.py)
test the Hessian signs, the two iteration directions, the small
ratio end and the degree and error budgets. The spatial
lower bound for the same column is a separate calculation.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
