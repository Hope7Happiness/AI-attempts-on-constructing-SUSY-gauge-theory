# Size and lower tail of the site correction in the original gauge integral

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14, C18 and D07. Li Botao, operator. OpenAI Codex
GPT-6 /root, 20 December 2026 UTC. Use the original thermal
adjoint half overlap, $A=N^3$, $N=32b$, $b=3^i$, $1\le\beta\le N$,
$0\le m\le1$, $rN(1+\log N)\le A$ and deleted density
$p_m^{[r]}$ of [tails (1)–(5)](overlap_layer_tails_dec20.md)
at **455554f365dd248d4be2595a8bb98c1e0f7bc1d5**.
Use [graphs (1)–(5)](overlap_layer_graphs_dec20.md)
at **1d400549e054873c8941e0c8965050e69e1638e2**.
At each translated pair of fixed times $j,j+N/2$, let
$d_j$ be its scalar $d(X,Y)$ in that calculation.
Move the thermal spin seam with the cut by the scalar
site signs. The scalar is independent of this choice.

For absolute $c,C>0$, all sufficiently large $N$ and $u\ge0$,
$$
 \boxed{\displaystyle
 \frac1{Z_m}\int p_m^{[r]}
   \mathbf1_{\{\min_j d_j<c e^{-u} A/\beta\ \text{or}\
                         \max_j d_j>C(1+u) A/\beta\}}
        \,d\mu_\beta\le e^{-c A(1+u)}.}                             \tag{1}
$$
Both extrema run over *all* site cuts. This is a bound in the
unaltered vacuum units, even where the weight under the integral
has filled exact zeros.

## 1. A spatial measurement from the first three steps

Take $j=0$. Put the adjacent temporal links to identity from
the fixed array on each half, leaving that array unchanged.
For each spatial bond $e$ let $U_e^+,U_e^-$ denote the
fundamental spatial links at $1,-1$ in these frames. With the
adjoint representation on the original three colors put
$$
 F_1=\sum_{e\ {\rm spatial\ bonds}}
     \|\operatorname{Ad}U_e^+-\operatorname{Ad}U_e^-\|_{\rm HS}^2 .
$$
Write $F$ for the geometrically weighted temporal energy in
graphs §3. Then $F_1\le C F$ by the two one-step plaquettes.
We prove
$$
                  d_0\ge c F_1(F_1/F)^{9/2}.                       \tag{2}
$$
Use the positive term $A e^{-cN}$ in $F$ also at zero curvature.

Let $Z$ be the difference of the two $Y_1$ matrices in
graphs §1, in the two forward frames just fixed. Its
only entries are nearest-neighbor spatial hops. For $N>4$
these labels are distinct and the two-spin Pauli norm gives
$\|Z\|_{\rm HS}^2=F_1$, since each direction occurs twice
with squared scalar $1/4$ and spin trace two. In addition
$$
          \|B_0^{1/2}Z B_0^{1/2}\|_{\rm HS}^2\ge F_1/8 .           \tag{3}
$$
Indeed use $D_i=1-T_i$ on the common boundary, with
$B_0=\tfrac12\sum_{i\ {\rm spatial\ axes}} D_i^\dagger D_i$.
The left side is one quarter of the sum of
$\|D_i Z D_l^\dagger\|_{\rm HS}^2$ over ordered axis pairs.
For $l=i$, at row $x-\hat i$ and column $x+\hat i$ only the
term $-T_i Z$ survives, since the other entries of $Z$
have displacements two or three in that direction. This
recovers every forward block by a unitary color rotation,
giving (3) even on a boundary with parallel sections.

Expand the doubled resolvents of graphs (3) in powers of
$1/(\mathrm i t)$ at $t>7$. In the compression to the
first boundary pair at time zero (the upper spin block),
the doubled powers through two agree. In fact the zeroth
and first use the common array, and a two-step excursion
and return gives the same unitary product. At power three
the only different paths hop out to the lower block at one,
use its diagonal $Y_1$ and hop back. The other terms contain
only boundary operators and an immediate return. Thus the
coefficient in the difference of the corresponding $R_{11}$
blocks, up to a common sign, is $B_0^{1/2}Z B_0^{1/2}$.
This is a block of $P_X-P_Y$ by graphs (3).

At each higher power $l$ the difference of the compressed
moments has Hilbert–Schmidt norm at most $C_0^{l+1}\sqrt F$.
To see this telescope the two Wilson powers. The changed
stencil between the two legs of each term can be restricted
to distance $l$ from the fixed slices by propagation. Up to
that distance the telescoping estimate of graphs §3 costs
at most $C(l+1)^2e^{c(l+1)}F$ in squared norm. For $l$
reaching the middle step use the additional bound
$CA\le C e^{cN}F$ with $N\le4l+8$. The powers to the left
and right cost at most $7^{l-1}$ in product, proving the
claimed geometric estimate after increasing $C_0$.

It follows for $t\ge2C_0$ that
$$
 \|P_X(t)-P_Y(t)\|_{\rm HS}
      \ge t^{-4}\sqrt{F_1/8}-C t^{-5}\sqrt F .
$$
If $F_1>0$, take $T=C_1\sqrt{F/F_1}\ge\max(8,2C_0)$ with
$C_1$ large. The second term costs at most half the first
on $[T,2T]$. There $d\theta=8\,dt/(64+t^2)$, giving (2)
by graphs (4) since the integral of $t^{-10}$ costs a
positive constant times $T^{-9}$. At $F_1=0$ use positivity.

For the opposite pulses at $1,-1$ in
[the site obstruction](overlap_site_obstruction_dec19.md)
with fixed small angle $s$, each direction-one adjoint pair
differs by a rotation of angle $2s$. Hence $F_1=8 A\sin^2 s$,
while $F\le C A(s^2+e^{-cN})$. The optional last-step
constant holonomy there has identity temporal plaquettes
at that end. Thus $c A s^2\le d_0\le C A s^2$ at sufficiently
large $N$ for fixed $s\ne0$, including the join with zero vacuum.

## 2. The probability of matching the two adjacent arrays

For the auxiliary tail parameter $v\ge0$ apply tails (1) with $z=A(1+v)$. On the retained set its
maxima satisfy $H+B+R\le C A(1+v)$. The site energy
estimate then gives $F\le C A(1+v)/\beta$ at every cut,
which proves the upper bound of (1).

For the lower bound take the short interval $Y$ consisting
of times $-1,0,1$ and $X$ its complement, now using the
interval notation of tails §2. Set
$$
                    G=R_r(\{X,Y\})-\eta(h_{X,m}+a_X).
$$
For every $0<\rho\le1$ the following sharper version of
the integral there holds.
$$
 \frac1{Z_m}\int_{F_1\le\rho^2 A/\beta}
        e^G p_m^{[r]}\,d\mu_\beta\le e^{CA}\rho^{3A}.               \tag{4}
$$
After cancellation the crossing Haar bound still applies
since the test uses only links internal to $Y$. Delete the
short double and unused gauge factors as in tails (5).
Impose temporal gauge in $Y$ from time zero. Hold all spatial
links except those of direction one at time $1$ fixed.
For these $A$ variables drop their incoming temporal
factors and use the test. For any one fixed $V\in SU(2)$
and $a\ge1$,
$$
 \int\exp[-a\|\operatorname{Ad}U-\operatorname{Ad}V\|_{\rm HS}^2]
                         \,dU\le C a^{-3/2}.
$$
Indeed for the fundamental eigenangles $\pm\varphi$ of
$V^{-1}U$ the squared norm is $8\sin^2\varphi$ and the
normalized angular measure is $(2/\pi)\sin^2\varphi\,d\varphi$.
Integrate from both ends using $\sin\varphi\ge2\varphi/\pi$
on $[0,\pi/2]$. Taking $a=\beta/\rho^2$ bounds the test
integral over the selected variables by
$e^A[C\rho^3(1+\beta)^{-3/2}]^A$. This includes both
central lifts of the adjoint link. The other $2A$ incoming
factors at $1$, the $3A$ at zero, the spatial factors on
$-1$ and the crossing powers are exactly those of tails (5).
Its pressure cancellation proves (4).

On the retained set $G\ge-C A(1+v)$. Hence $\rho=e^{-C_2(1+v)}$
with fixed large $C_2$ puts the small-array integral below
$e^{-2A(1+v)}Z_m$ per cut by (4). Take a union over the
$N$ translations. Outside these sets and the first exception,
(2) gives
$$
       \min_j d_j\ge
           c\,\frac{A}{\beta}\,
              e^{-11 C_2(1+v)}(1+v)^{-9/2}.
$$
For the parameter $u$ in the statement (1) take
$v=u/(11 C_2+5)$. Since $\log(1+v)\le v$,
$$
 e^{-11 C_2(1+v)}(1+v)^{-9/2}
  \ge e^{-11 C_2}e^{-(11 C_2+9/2)v}
  \ge e^{-11 C_2}e^{-u}.
$$
Also $1+v\ge(1+u)/(11 C_2+5)$ and $1+v\le1+u$.
The exceptional integral costs at most
$(e^{-A(1+v)}+N e^{-2A(1+v)})Z_m$.
Absorb the fixed factor and decrease $c$ to prove (1).

## 3. Terminal coefficients

For the complete physical top $T_b$ and the supremum of
ordered readings in [frequency sources §1](overlap_frequency_sources_dec20.md),
take $r=12\cdot32^4$, $m=0$. Their exceptional integrals
in $Z_0$ units satisfy (1) after a constant adjustment by
$2^r p_0^{[r]}$ domination. The same is true of the probability
under the full top by its lower bound $2^{-r/2}Z_0$.
Consequently for $L\ge\beta$, even if a cut $j$ is chosen
depending on the whole history,
$$
 \boxed{\displaystyle
 \frac1{Z_0}\int e^{-L d_j}\sup|I|\,d\mu_\beta
             \le \exp[-c A(1+\log(L/\beta))]}                       \tag{5}
$$
along $\beta\to\infty$ for all sufficiently large $N$.
Use (1) with $u=\tfrac12\log(L/\beta)$, which uses
$v=\log(L/\beta)/(22C_2+10)$ in the array test (4).
Off the exception,
$$
 L d_j\ge c A (L/\beta)e^{-u}=c A\sqrt{L/\beta}.
$$
The integral without the scalar costs $e^{o(A)}Z_0$ by
[endpoint (2)](overlap_frequency_endpoint_dec20.md) on
this sequence. This proves (5) since
$1+\log x\le C\sqrt x$ for $x\ge1$. The empty reading
is included. The estimate concerns the absolute effect
of the extra factor. It gives no uniform bound on the
unweighted top ratio.

[Exact tests](check_overlap_layer_cost_dec20.py) cover
the spatial measurement, the doubled powers, the thermal
Haar count, the two pulses and the tail exponents.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
