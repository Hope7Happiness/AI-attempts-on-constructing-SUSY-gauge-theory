# Wilson sources with a deterministic fourth-power bound

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**c040d31fd42843efd3d67bb01fd0ac1a5bdc8e87**.

## 1. A weighted tail

Use the entire original signed family, tags and comparison of
[localized sources (1)–(4)](wilson_localized_sources_dec13.md)
**5b20357f95401a8a7230d5d7bec8b9a125533472** and the counts and exceptions of
[diffuse sources (1)–(2)](wilson_diffuse_sources_dec13.md)
**3ad8274b4ac47574d13d6dd2ed699f9055a93571**.
Thus $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a fixed
compact positive interval and $-cg^2<m\le1/2592$ at fixed
$0<c<c'<\alpha_*$. Keep $q=(\log\beta)/\sqrt\beta$,
$H=1+\log\beta$, $J=1+\log(1+\beta q^2)$,
$A=\mathrm{chir}\,D_W(m)$ and $X=A^{-1}-K$ with the
thermal transported kernel $K$.

Take deterministic diagonal $W$ with real weights $w_i$ and
$L_4=(\sum_{i\ {\rm coordinates}} w_i^4)^{1/2}$. This is the
square of the fourth-power norm. Let $\nu=|P_m|d\mu_\beta/Z_m$.
On $G\cap\mathcal A$, the empty bad set and the geometric
event of diffuse sources, for every $u\ge0$ we prove

$$
 \boxed{\displaystyle
 \nu\left(G\cap\mathcal A\cap
 \{\|W X\,\mathrm{chir}\,C^{-1} W\|_{\rm HS}^2>
                         C_0 L_4^2(J+u)\}\right)\le C_1 e^{-u}.}    \tag{1}
$$

Use the fixed charge matrix $C$ in the formula. No
stationarity is assumed of the box tiling. In particular
one can mix deterministic large weights and small weights.
Write $W=W_1+W_2$ on disjoint coordinate sets, and now use
$L=\sum_{i\ {\rm coordinates}}(W_1)_{ii}^2$ and
$L_4=(\sum_{i\ {\rm coordinates}}(W_2)_{ii}^4)^{1/2}$.
For $L_4$ below a fixed positive constant, uniformly in $L$,

$$
 \boxed{\begin{aligned}
 &\frac1{Z_m}\int\|Z(W\eta;U)-{\cal F}_W\|_1\,d\mu_\beta\\
 &\ \le C e^{C(L^2+L_4^2 J)}
 \left[L\beta^{-1/4}+\sqrt{L L_4}+L_4\sqrt J+V e^{-\kappa/g^4}\right].
 \end{aligned}}                                                     \tag{2}
$$

This includes all measurable rectangular substitutions
$TT^\dagger\le W^2$ by the same contraction argument.
In particular bounded $L$ and $L_4\sqrt J\to0$ suffice.
For $W_2=0$ localized sources has the sharper first term.
For $W_1=0$ the fourth-power criterion allows concentration
on any number of sites without the maximum restriction of
diffuse sources. The enveloping $W$ in (1)–(2) is deterministic.

## 2. Kinetic compression

Return to one $W$ and $L_4$ as in (1).
Let $B=\operatorname{Re}D_W(0)+g^2$ with the thermal seam,
and $P_h=\mathbf1_{\{B\le h\}}$. This kinetic projection
commutes with every constant spin matrix. By
[residual inverse (1)–(2), §3](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**
on $G$, $\|B^{1/2} A^{-1} B^{1/2}\|\le C$.
The same factorization bound holds on each shifted sector
for $G_S$ in localized sources, since $C$ acts on spin.
Above the fixed upper endpoint use accretivity and bounded
$\|B\|$. For $g^2\le h\le10$ the returning-walk heat bound
there gives, at each coordinate $i$,

$$
 (P_h)_{ii}\le C(V^{-1}+h^2)\le C' h^2,\qquad
 (P_h B^{-2})_{ii}\le C[1+\log(h/g^2)] .
$$

Use $P_h\le e\,e^{-B/h}$ and then dyadic bands starting
at $g^2$ with $\beta^2/V\to0$. For the Schatten fourth norm,

$$
 \begin{aligned}
 \|B^{-1/2}P_h W\|_4^4
 &=\sum_{i,j\ {\rm coordinates}}w_i^2w_j^2
                         |(P_h B^{-1})_{ij}|^2\\
 &\le\sum_{i\ {\rm coordinates}} w_i^4(P_h B^{-2})_{ii}
       \le C L_4^2[1+\log(h/g^2)] .
 \end{aligned}
$$

We used $2w_i^2w_j^2\le w_i^4+w_j^4$. By Schatten Hölder
with the two fourth norms and the bounded middle operator,

$$
 \|W P_h A^{-1} P_h\,\mathrm{chir}\, C^{-1} W\|_{\rm HS}^2
                   \le C L_4^2[1+\log(h/g^2)].                       \tag{3}
$$

At $h=10$ this gives $C L_4^2 H$ also for every $W G_S W$.
For $K\,\mathrm{chir}\,C^{-1}$ the same scalar weight
inequality gives $C L_4^2$ directly since every row and
column has bounded squared norm by the $r^{-3}$ estimate
of [geometric transport §3](wilson_geometric_transport_dec13.md)
**fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497**.

## 3. A small global error outside the compression

For $q^2\le h\le q$, on $G\cap\mathcal A$ we claim

$$
                \|X-P_h A^{-1}P_h\|_{\rm HS}^2\le C V q^2/h .       \tag{4}
$$

Write $\Pi_h=\mathbf1_{\{|A|\le h\}}$. By diffuse
sources (2) at $s=h$ and its count through $q$,

$$
 \|X-\Pi_h A^{-1}\|_{\rm HS}^2
 =\|(1-\Pi_h)X\|_{\rm HS}^2+\|\Pi_h K\|_{\rm HS}^2
 \le CV[q^4/h^2+\beta^{-1}\log^3(2+1/q)+q^2]
 \le C' V q^2/h .
$$

For the $K$ term use the list bound (5) in
[inverse moments](wilson_inverse_moments_dec13.md)
**fda4b2906c2c1e2b73718868e30acaf7fb063b7d**.
The last inequality uses $q^2/h\ge q$ and
$\beta^{-1}\log^3(2+1/q)\le Cq$. On an eigenvector
$u_i$ of $A$ of unit norm and eigenvalue $\lambda_i$,

$$
 \langle u_i,Bu_i\rangle\le|\lambda_i|+|{\min}(0,m)|+g^2
                  \le C|\lambda_i|
$$

by the gap $c_0/\beta$. The same two counts as in
diffuse sources give
$\sum_{|\lambda_i|\le q,\ {\rm eigenstates}}|\lambda_i|^{-1}
\le C V(q^3+\int_0^{q^2}dt+q^4\int_{q^2}^q t^{-2}dt)\le CVq^2$.
Thus

$$
 \|(1-P_h)\Pi_h A^{-1}\|_{\rm HS}^2
 \le h^{-1}\sum_{\substack{|\lambda_i|\le h\\{\rm eigenstates}}}
          |\lambda_i|^{-2}\langle u_i,Bu_i\rangle
 \le C V q^2/h .
$$

Since $\Pi_h A^{-1}$ is selfadjoint, the same holds
on the other side. Apply the triangle inequality to
$X-P_h X P_h$ using $\Pi_h A^{-1}$ in both places.
Finally $\|P_h K P_h\|_{\rm HS}^2\le CV h$ by the
rank bound $CVh^2$ in §2 and inverse moments (5) at
a constant times $\sqrt h\ge q$. Since $h^2\le q^2$,
this proves (4) with no commutation of the two projections.

## 4. Translation and tails

For each $h$ extend the error in (4), multiplied on the
right by $\mathrm{chir}\,C^{-1}$, by zero wherever $A$
is singular **or (4) itself fails** with its fixed constant.
Call the resulting matrix $Y_h$. This rule is covariant
under translation with the thermal signs even for a tiling
that is not invariant. The measure $\nu$ is translation
invariant and has mass at most two by
[full remainder (1)](wilson_exterior_remainder_dec13.md)
**7da3123227c4ac05c641441b8b5232e962a77e7d**.
By (4), the integral of any squared row or column norm of
$Y_h$ is at most $C q^2/h$, using the full site trace and
summing over translates. Hence

$$
 \int\|W Y_h W\|_{\rm HS}^2d\nu\le C L_4^2 q^2/h
$$

by the scalar weight inequality of §2. For
$0\le u\le\log(1/q)$ take $h=q^2 e^u$. The deterministic
cost in (3) is at most $C L_4^2(J+u)$. The probability
mass where the remaining squared error exceeds $L_4^2$
is at most $C e^{-u}$ by Markov for $L_4>0$.
For larger $u$ use the full bound at $h=10$, since
$H\le C[1+\log(1/q)]$. This proves (1), with zero
weights immediate.

## 5. Mixed weights

One more deterministic estimate is needed. For a
lattice spinor $\psi$ put $f(x)=|\psi(x)|$ in the
Euclidean fiber norm. Then

$$
   \|f\|_{\ell^4}\le C\langle\psi,B\psi\rangle^{1/2}.                \tag{5}
$$

Here spatial and temporal sites both enter, with counting
measure. To verify (5), for a nonnegative scalar $v$ at
each site and each of the four directions, bound $v$
by the mean of $v$ on its coordinate line plus the sum of
the absolute forward differences on that line. Denote the
result by $b_i$, independent of the $i$-th coordinate.
Then $v^{4/3}\le\prod_{i\ {\rm axes}}b_i^{1/3}$. Sum
successively over each coordinate, using Hölder with
exponent three on the three factors that involve it.
This yields

$$
 \|v\|_{\ell^{4/3}}\le
 \prod_{i\ {\rm axes}}(N^{-1}\|v\|_{\ell^1}
                              +\|\nabla_i v\|_{\ell^1})^{1/4},
$$

where $\nabla_i$ is the forward difference. Take $v=f^3$.
Its first norm on the right is at most
$\|f\|_{\ell^4}^2\|f\|_{\ell^2}$, and each difference
norm is at most $3\|f\|_{\ell^4}^2\|\nabla_i f\|_{\ell^2}$.
Cancel $\|f\|_{\ell^4}^2$ for nonzero $f$. Unitarity of
each hop including the seam bounds the scalar gradient
by the covariant difference. Half the sum of those squared
difference norms equals the zero-mass Wilson real form,
and $N^{-2}\le g^2$. This proves (5).

Use $W_1,W_2,L,L_4$ from (2). By (5) and Hölder,
$\|W_2 B^{-1/2}\|\le C\sqrt{L_4}$, while
$\|W_1 B^{-1/2}\|_{\rm HS}\le C\sqrt L$ by the first
local heat integral of residual inverse §3. Thus both
mixed blocks for $G_S$ cost $C\sqrt{L L_4}$ in
Hilbert–Schmidt norm on their sectors. The same estimate
holds for $K\,\mathrm{chir}\,C^{-1}$ by its squared row
and column bounds and $\max_i(W_2)_{ii}^2\le L_4$.

On $G\cap\mathcal A$, (1) for $W_2$ bounds both its
two-form error and its inverse two-form, the latter by
adding the comparison. In detail if $R$ denotes the
Hilbert–Schmidt norm in (1) for $W_2$, then

$$
 \int_{G\cap\mathcal A} R^2 d\nu\le C L_4^2 J,\qquad
 \int_{G\cap\mathcal A} e^{b R^2}d\nu\le C e^{b C_0 L_4^2 J}
                  \quad(b C_0 L_4^2\le1/2,\ b>0).
$$

Integrate the tail with density $1$ or $b e^{b t}$
in the squared variable $t$. The $W_1$ error in
Hilbert–Schmidt norm is bounded by $CL$ pointwise
and its integral is at most $CL/\sqrt\beta$ by localized
sources (4), since the pair error is undivided there.
Its second moment is therefore at most $C L^2/\sqrt\beta$.

Apply localized sources (2) to the full two-forms and use
Cauchy–Schwarz between their difference and the exponential.
The squared norms in the exponential are bounded by
$C(L^2+L_4^2+R^2)$ by the mixed bounds. Choose the fixed
upper limit on $L_4$ small enough for the doubled
exponential coefficient $b$ above. This gives all three
algebraic terms of (2). On the other sectors the Gaussian
cost is at most $\exp[C(L^2+H L_4^2)]$, and localized
sources (3) costs at most $\exp[C(L^2+L_4^2)]$ times the
full remainder norm. Absorb $e^{C H L_4^2}$ as in
diffuse sources §3. The resulting exceptional term proves
(2) including unshifted zeros. This is an estimate in
the strict residual interval. The physical normalization
and a tuned mass still require further results.

[Exact checks](check_wilson_fourth_sources_dec13.py)
test the two distinct compressions, the stationary
weight argument and the four-dimensional line inequality.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
