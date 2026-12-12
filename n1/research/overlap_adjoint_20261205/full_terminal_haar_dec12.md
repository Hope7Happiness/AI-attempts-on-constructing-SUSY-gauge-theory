# Product Haar in total variation for the original massless terminal gauge field

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap C14, C15 and C18.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **86ea1af8b6b3bb87bd4ff701d84d06848e14303d**.
[Many-line cancellation](many_line_cancellation_dec12.md)
**f8d7cad1a1cfa1ddaaa8a312294217384e2eb933**.
[Complex comparison](imaginary_link_shifts_dec12.md)
**a821f23a1d702de4a7e9fd03715a6c04b8192f41**.

## 1. Full result

Keep the [actual thermal measure](massless_terminal_transport_dec12.md)
on $N=32\cdot3^j$, $V=N^4$, with $\beta/\log N$ in a
fixed compact positive interval. Use the periodic gauge links
with all collars, periodic spatial and antiperiodic temporal
spin, positive Majorana exponent and the full half-overlap
$D_m=m+(1-m)D$ with $0\le m\le1$. Write
$\mathbb P_m=p_m\,d\mu_\beta/Z_m$,
$p_m=\operatorname{Pf}(CD_m)$. No inverse of $D_m$ enters.

Take $b=N/32$ and let $W_x$ consist of **all** $4\cdot32^4$
positive [straight fundamental links](uv20_exact_blocking.md)
of the terminal lattice based at fine origin $x$. Let $dW$
be their joint product normalized Haar probability. With
$d_{\rm TV}$ the supremum of the probability difference
in absolute value over Borel events, for all large $N$,

$$
 \boxed{\displaystyle
 \sup_{0\le m\le1}\sup_x
 d_{\rm TV}\bigl(\mathcal L_m(W_x),dW\bigr)
                                    \le C\beta^{-1/440}.}            \tag{1}
$$

In particular the complete straight windings in
[(7) of the vertex-rotation proof](massless_terminal_transport_dec12.md)
have their joint product-Haar prediction, to the same
accuracy. The $4\cdot32^3$ basic ordered full products
with one chosen starting point per coordinate circle are
independent Haar under the comparison. This settles the
winding question left there without extending the
[positive-mass logarithm](terminal_link_vanishing_mass.md)
through a zero of the Pfaffian.

Here is the stronger one-direction statement. Allow any
$b\ge C\beta$ dividing $N$, $n=N/b\ge2$. In direction $\mu$
test a nonempty subset of $a$ distinct positive edges of
the period-$n$ lattice. Use $W_x^\mu$ for this list,
$dW^\mu$ for product Haar, and $U_{\ne\mu}$ for all three
other directions of **fine** links. Put
$d=\min(a^2,n^4)$ and

$$
         \delta=\sqrt d\,\beta^{-1/440}+a e^{-c b/\beta}.
$$

For each origin,

$$
 \boxed{\displaystyle
 \mathbb E_m\,d_{\rm TV}
   \left(\mathcal L_m(W_x^\mu\mid U_{\ne\mu}),dW^\mu\right)
                      \le C\delta.}                                 \tag{2}
$$

In particular the full period-$n$ field costs at most
$C(n^2\beta^{-1/440}+n^4 e^{-c b/\beta})$, tending to
zero when $n^4=o(\beta^{1/220})$. On a fixed number of
edges it suffices that $b/\beta\to\infty$.

## 2. From many centered products to the mean of one

Use either $\mathbb P_m$ or the complete terminal top at
zero mass divided by its **own** integral, at any fixed
source origin. Denote expectation in either probability
by $\mathbb E$. Both are positive. For the latter choice
the [lower bound on the top](massless_terminal_transport_dec12.md#3-signed-sources-and-the-complete-top-word)
gives $\int T_{N/32}\,d\mu_\beta\ge3^{-r/2}Z_0$ for
$r=12\cdot32^4$. Thus (1) of the many-line proof holds
for either expectation with an enlarged $C$.

For each $x$ take any real Borel function
$f_x(W_x^\mu,U_{\ne\mu})$ in $[0,1]$ and put
$G_x=f_x-\int f_x\,dW^\mu$, retaining the transverse
links. We prove for some even integer $k$ with
$c V\beta^{-1/220}/b\le k\le C V\beta^{-1/220}/b$

$$
 \boxed{\displaystyle
 \left(\mathbb E\left|V^{-1}
         \sum_{x\ \mathrm{fine\ origins}} G_x\right|^k\right)^{1/k}
                         \le C\delta .}                              \tag{3}
$$

Pack a set $\mathcal P$ of origins with all their $a$
segments disjoint and sharing no plaquette. Within each
list this holds since $b\ge2$. Between lists the forbidden
differences have the form

$$
       b(Y-Z)+t\hat\mu+v,\qquad -(b-1)\le t\le b-1 ,
$$

where $Y,Z$ are initial vertices of tested edges and $v$
is zero or one of six signed transverse unit steps. There
are at most $d$ distinct coarse differences. Greedy packing
therefore yields $p=|\mathcal P|\ge c V/(b d)$. The same
works on every translate of $\mathcal P$.

Subtract successive integrals over the $a$ edges in a fixed
order. The resulting telescoping sum for $G_x$ has $a$
terms of modulus at most one, each centered in a designated
edge while the remaining arguments are fixed. For any
set $S\subset\mathcal P$ of $k$ distinct origins, each
term of the expanded product thus has one designated
word at each origin. These $k$ words, each with all $b$
links selected, obey the hypotheses of the many-line
proof. All remaining arguments use only unselected links.
Writing $s=\beta^{-221/220}$ gives

$$
  \left|\mathbb E\prod_{x\in S\ \mathrm{origins}}G_x\right|
                      \le a^k e^{C_1 V s-c_1 k b/\beta}.             \tag{4}
$$

The first term in the exponent prevents taking $k=1$.

### An even polynomial for the packed sum

For each packed origin draw a sign $\epsilon_x$ independently
given the entire field, with probability $(1+G_x)/2$ for
$+1$. These are auxiliary signs, unrelated to spin seams.
Write $X$ for their sum. Let $H_j(X)$ be $j!$ times the
coefficient of $z^j$ in

$$
     \prod_{x\in\mathcal P\ \mathrm{origins}}(1+z\epsilon_x)
            =(1+z)^{(p+X)/2}(1-z)^{(p-X)/2}.
$$

Taking the derivative and multiplying by $1-z^2$ gives
the initial values $H_0=1,H_1=X$ and

$$
           H_{j+1}=XH_j-j(p-j+1)H_{j-1},\qquad 1\le j<p .
$$

For $2\le k\le p$, expansion in the last row identifies
$H_k$ with the characteristic polynomial of the real
symmetric tridiagonal matrix of size $k$ with zero diagonal
and consecutive off-diagonal entries $\sqrt{j(p-j+1)}$,
$1\le j<k$. Its roots have modulus at most $2\sqrt{kp}$
by the row sum. For even $k$ this gives

$$
  |X|^k\le 2^k H_k(X)+(10\sqrt{kp})^k .                                \tag{5}
$$

Indeed outside $|X|\le4\sqrt{kp}$ all factors have
the same sign and modulus at least $|X|/2$. Inside,
a negative value of $H_k$ is possible only for
$|X|\le2\sqrt{kp}$, where $|H_k|\le(4\sqrt{kp})^k$.
Thus the negative term and $|X|^k$ together cost at
most $(8\sqrt{kp})^k+(2\sqrt{kp})^k$ in that case.

By conditional independence and (4), extending expectation
to the auxiliary signs,

$$
   |\mathbb E H_k(X)|\le k!\binom pk a^k e^{C_1 V s-c_1 k b/\beta}.
$$

Conditional Jensen in (5) bounds the packed average by

$$
 \left(\mathbb E\left|p^{-1}
        \sum_{x\in\mathcal P\ \mathrm{origins}}G_x\right|^k\right)^{1/k}
         \le 10\sqrt{k/p}+2a e^{C_1 V s/k-c_1 b/\beta}.              \tag{6}
$$

Choose the smallest even integer at least
$C_2 V\beta^{-1/220}/b$, $C_2\ge\max(1,2C_1/c_1)$.
The quantity rounded up diverges since $b\le N$.
If $k>p$, the first term of $\delta$ is bounded below
by a fixed positive constant by the packing bound.
Then (3) follows from $|G_x|\le1$. Otherwise (6) is at
most $C\delta$ with $c=c_1/2$. Apply it to all translates
of the packing. Their arithmetic mean is the full lattice
average, so Jensen proves (3). This works for a distinct
test at every origin, with the choices fixed before
sampling the field.

## 3. Total variation and arbitrary bounded spectators

Let $\rho_x$ denote the joint law of $W_x^\mu,U_{\ne\mu}$
and $\rho_{\ne\mu}$ the second marginal, under either
probability from §2. Choose $f_x$ as the indicator of a set
attaining the positive variation of
$\rho_x-dW^\mu\otimes\rho_{\ne\mu}$. By (3),

$$
 \frac1V\sum_{x\ \mathrm{fine\ origins}}
        d_{\rm TV}(\rho_x,dW^\mu\otimes\rho_{\ne\mu})\le C\delta .
                                                                         \tag{7}
$$

Disintegration over the common marginal gives exactly
the mean conditional distance as in
[the proof of (2) there](massless_terminal_transport_dec12.md).
For the original vacuum, translations just relabel the
transverse directions and move the thermal seam by site
signs with determinant one. Thus all terms agree, proving
(2). Pushing forward the transverse links to their straight
products gives the same bound with any other three lists
retained. Replacing one direction at a time by independent
Haar, use contraction of variation under each replacement
and the triangle inequality. This costs the sum of the four
bounds and proves (1).

There is a stronger stability statement for insertions.
Let $J$ be **any** complex density of modulus at most one
relative to either probability of §2. Put $\nu=J\,d\mathbb P$
for the corresponding complex measure. Use $\nu_x$ and
$\nu_{\ne\mu}$ for the same pushforwards as above and
$\|\cdot\|$ for variation mass. Then

$$
 \boxed{\displaystyle
  \frac1V\sum_{x\ \mathrm{fine\ origins}}
       \|\nu_x-dW^\mu\otimes\nu_{\ne\mu}\|
         \le C\delta\,
                 \big(\mathbb E|J|^{k/(k-1)}\big)^{(k-1)/k}.}         \tag{8}
$$

Indeed take real test functions in $[-1,1]$ attaining
variation of the real and imaginary parts separately.
Rescaling them to $[0,1]$ costs two, since centering
annihilates constants. Use Hölder on the full average in
(3) with the weight $J$, then add the two bounds.
For example one may condition the vacuum on **any event**
of probability at least $e^{-k}$ at a cost of at most
a further factor $e$ in the averaged bound. If the event
is translation invariant, the fixed-origin conclusion
survives as well.

At $m=0$, let $I$ be any actual terminal coordinate
coefficient, with any fine gauge spectator of modulus
at most one. The [full contact inequality](terminal_normalization_equivalence.md)
gives $|I|\le 2^r 3^{r/2}T_{N/32}$. Divide by this bound
on its positive set and use zero elsewhere. Apply (8) under
the normalized top and telescope. Thus for the complex
measure $\sigma=I\,d\mu_\beta/Z_0$, writing $(W_x)_*\sigma$
for its terminal pushforward,

$$
 \frac1V\sum_{x\ \mathrm{fine\ origins}}
     \|(W_x)_*\sigma-\sigma(1)dW\|
        \le C_r\beta^{-1/440}
                    \frac{\int T_{N/32}\,d\mu_\beta}{Z_0}.           \tag{9}
$$

Here $\sigma(1)$ is its integral of the constant one.
The insertion and its spectator are held fixed while the
test grid translates. For the normalized top itself the
right side of (7) summed over directions is $C_r\beta^{-1/440}$.
The aligned top, the scalar ratio on the right of (9)
and full interaction reentry are separate problems.

[Finite checks](check_full_terminal_haar_dec12.py)
replay the even-polynomial argument and all averaging and
normalization factors. The variation bounds are analytic
statements about the original integrated laws.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
