# A positive massless integral from the average of the boundary graph projections

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **859831affc8a35d4a4a461713a7fb379eba04ca4**.

Use [the boundary graphs (1)–(6)](overlap_cut_graphs_dec19.md)
at **9419f540eaf71021c0d101e2707a65c05f25d8d4** and the
[thermal cut coordinates](overlap_cut_observation_dec19.md).
All auxiliary projections below act only in the proof of the
inequality. In particular the input fields are never truncated.
Retain $S_A\le C_0N\log N$ for the halves used in the lower
bound. All such halves have strictly positive $p_{AA}$.

## 1. A paired determinant with a lower singular threshold

On any probability law of the half $A$ let $\rho$ be the mean
of the rank-one projections $|g_A\rangle\langle g_A|$ on the
finite exterior space in the graph calculation. Use two independent
draws $A,B$ with that same law, and put
$$
        O=G_A^\dagger G_B=(1+V_A^\dagger V_B)/2 .
$$
Then for sufficiently large $N$,
$$
 \boxed{\displaystyle
  \mathbb E\left[\mathbf1_{\{\sigma_{\min}(O)\ge N^{-10}\}}
                           |\det O|^2\right]
             \ge \tfrac12\operatorname{Tr}\rho^2.}                   \tag{1}
$$
Indeed the unrestricted mean is $\operatorname{Tr}\rho^2$.
With singular values $s_j$ of $O$, on the excluded part
$$
 |\det O|^2\le N^{-20}
     \sum_{\substack{i\\\mathrm{singular\ slots}}}
                 \prod_{\substack{j\ne i\\\mathrm{singular\ slots}}}s_j^2
       = N^{-20}\|\bigwedge^{D_*-1}O\|_{\rm HS}^2 .
$$
For an orthonormal basis of the common $2D_*$-space let
$\iota_x$ be contraction by its $x$-th basis covector on
the exterior power. Its norm is one. Then
$$
 \begin{aligned}
 \|\bigwedge^{D_*-1}O\|_{\rm HS}^2
   &=\sum_{\substack{x,y\\\mathrm{basis\ slots}}}
        |\langle\iota_x g_A,\iota_y g_B\rangle|^2,\\
 \mathbb E|\langle\iota_x g_A,\iota_y g_B\rangle|^2
   &=\operatorname{Tr}[(\iota_x\rho\iota_x^\dagger)
                         (\iota_y\rho\iota_y^\dagger)]
       \le\operatorname{Tr}\rho^2 .
 \end{aligned}
$$
For the first identity, the sum of projections, with actual
squared lengths, onto all $\iota_x g_A$ is the projection
onto the $(D_*-1)$-st exterior power of the graph. Compute
in an extended orthonormal graph basis, then use invariance
of this sum. Take the trace against the corresponding projection
for $B$. The second line uses independence and Hilbert–Schmidt
Cauchy–Schwarz. Since $D_*\le CN^4\log N$ the excluded integral
is at most $(2D_*)^2 N^{-20}\operatorname{Tr}\rho^2$, proving
(1). The estimate is relative even for exponentially small
$\operatorname{Tr}\rho^2$.

## 2. How many graph coordinates must be kept

Let $j_0$ be an integer between $C_1\log N$ and $J$, with
$J=\lceil C_2 N\log N\rceil$ as in the graph calculation.
Use the half-integer Fourier basis of mixed (4) and any
orthonormal basis in its boundary fiber. A coordinate of
frequency $k$ has level $i=\lceil |k|\rceil$, and there are
$\le CN^3$ coordinates at each level. Give a basis wedge
the following nonnegative cost. For each coordinate at
level $i$, add $i/j_0$ for using its negative graph vector
and $i/j_0$ for omitting its positive graph vector. Here
the positive and negative graphs mean $(v,\pm v)/\sqrt2$
respectively. Use the notation $L_A$ for the **mean** of
this cost under the squared coordinates of $g_A$.

For any internal half $A$ and any admitted partner $B$
satisfying the same bound on $S_B$, we have
$$
          L_A\le C\left[N^3 j_0+
              \frac1{j_0}\sum_{\substack{j_0\le j<J\\
                    \mathrm{Fourier\ levels}}}
                        n_{D_{AB}}(e^{-c j})\right].                 \tag{2}
$$
The same $c>0$ as in graph (2) may be decreased. Indeed the
occupation probability of a basis vector in a unit graph
wedge is its squared projection length onto the graph, by
the contraction calculation of §1. For a coordinate $v$
of norm one the negative occupancy and the positive vacancy
therefore **both** equal $\|(1-V_A^\dagger)v\|^2/4$.
For $j\ge j_0$ the total expected number of negative
occupancies and positive vacancies above level $j$ is at most
$$
                       C n_{D_{AB}}(e^{-c j})+C N^{-40}.             \tag{3}
$$
In fact the compressed approximation in graph §2 has a
low part of rank at most $n_{b_A}(e^{-c_0j/2})$ and a
remaining part supported on $P_j$ on both sides. Its norm
error is at most $N^{-30}$ after increasing $C_1$.
By graph (4), the restriction of $1-V_A^\dagger$ to
coordinates above level $j$ thus has norm at most two and
every singular value after that rank is at most $3N^{-30}$.
Sum their squares, using $D_*\le CN^4\log N$ and mixed (5).
This proves (3). Each level through $j_0$ costs in total
at most $C N^3$ in expectation. Count the first $j_0$
units of level on the higher coordinates by (3) at $j_0$,
and count each remaining level by (3) again. To absorb the
first term $n_{D_{AB}}(e^{-c j_0})$ into (2), use (3)
with exponent $2c$ at $j_0$ and decrease $c$ by a factor
two for (2), so that the summands up to $2j_0$ dominate it
when $J\ge 2j_0$. When $J<2j_0$ the full dimension already
costs at most $CN^3j_0$. This proves (2).

For a law supported on halves of $L_A\le L_*$, Markov gives
at least half of the trace of $\rho$ on the basis wedges
of cost at most $2L_*$, also when $L_*=0$.
The number of those wedges is at most
$$
       e^{2 L_*}\prod_{\substack{1\le i\le J\\\mathrm{levels}}}
            (1+e^{-i/j_0})^{C N^3}
                \le \exp(2L_*+C N^3j_0).
$$
Here the two choices of defects per coordinate are counted
independently, dropping the constraint on total wedge degree.
Cauchy–Schwarz with the projection onto these wedges gives
$$
                 \operatorname{Tr}\rho^2\ge
                \tfrac14\exp(-2L_*-C N^3 j_0).                       \tag{4}
$$
The level weights avoid a logarithmic dimension loss in this
bound. In particular a polynomially resolved approximation
of the graph does not require a polynomial **lower** bound
for the singular values on the original mixed field.

## 3. The original gauge integral

Write $w_A$ for the product of the internal plaquette weights
and $w_{AB}$ for the $6N^3$ crossing factors. Both use the
[original smooth convolution and Wilson factor](gauge_weight.md).
The product measure on internal links of a half is denoted
by $dA$. In the coordinates of (1) of the link estimate the
vacuum is exactly
$$
            Z_0=\int w_A w_B w_{AB} p_{AB}\,dA\,dB .
$$
For any measurable collection $\mathcal D$ of halves obeying
the stated $S_A$ bound, internal positive support and
$L_A\le L_*$, the following holds:
$$
  \boxed{\displaystyle
   \left(\int_{\mathcal D}w_A\sqrt{p_{AA}}\,dA\right)^2
        \le \exp\{C[N^3(\log N)^2+N^3 j_0+L_*]\}\, Z_0.}             \tag{5}
$$
Indeed partition the internal links within $d=\lceil C_3\log N\rceil$
layers of either cut into chord cells of diameter $N^{-60}$
in the common unrotated half coordinates. Use all bonds
internal to those layers. A net of the unit three-sphere and
a nearest point rule give at most $C N^{180}$ choices per
bond. At most $\exp[C N^3(\log N)^2]$ joint bins result.
For two histories in the same bin each crossing plaquette
is within $N^{-60}$ of identity since the two crossing bonds
are identity and the two tangential links agree to that
tolerance. In particular every such pair is admitted and
$w_{AB}\ge\exp(-C N^3)$ by continuity and positivity of the
convolution at identity, using $\beta\ge0$.
Also $\|\mathcal E_{AB}\|\le N^{-50}$ by mixed (3) with
$C_3$ large. The halves inside the box can be unrelated.

Restrict the vacuum to two copies of $\mathcal D$ in the
same bin and sum these disjoint restrictions. In a bin of
positive mass use the probability proportional to
$w_A\sqrt{p_{AA}}\,dA$. The singular threshold of (1) is
exactly that of graph (6), since left multiplication by
$V_A$ is unitary. Use (6) there with
$|\det O|^{1/2}\ge|\det O|^2$. Equations (1) and (4) give
a lower bound of $\exp[-C(N^3+N^3j_0+L_*)]$ times the square
of the bin mass. Cauchy–Schwarz over the bins proves (5).
The restriction occurs in a **lower** bound for a positive
ordinary vacuum integral. Neither a reflected configuration
nor a zero-tolerance cut has been assigned positive Haar mass.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
