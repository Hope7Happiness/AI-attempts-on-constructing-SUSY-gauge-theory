# Comparing both end responses through the local color rows

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **27eaaa111faf7d41896b3a1829f6a954f4b942ba**.

Use [reflected intervals (1)–(5)](overlap_sewing_bands_dec20.md)
at **a3cee61544f702b9dea73aaba31f8ab2b84550cf**, including
the original full thermal expectation $\mathbb E_{N,m}$
and the independent translation of the color rows.
Keep $A=N^3$, $\tau=(\log\beta/\beta)^{1/4}$, $u_0=\tau^2$,
$d=\lceil\tau^{-5}\rceil$ and $0\le m\le1$. Take $\beta/\log N$ in a fixed
compact positive interval as there, so $d\le N$ for
all sufficiently large $N$. Fix an interval $I$ of
length $d$. For $\mathcal B,\mathcal T$ of that note use
$$
             \mathcal T^\dagger f_\tau(\mathcal B)\mathcal T,
   \qquad f_\tau(x)=\frac{x}{x^2+\tau^2}
                     +\frac{\tau^2 x}{(x^2+\tau^2)^2}.
$$
Only this comparison uses $f_\tau$. The true response in the
joining determinant remains $W_{I,m}=T^\dagger b^{-1}T$.

## 1. The regular term on a single interval

Write $F$ for site multiplication by the color rows on the
two copies of the interval, including spin identity, and
$F_{\rm end}$ for the same multiplication on the boundary
space. The latter acts at the two end slices, on both
spectral components and without changing the spectral
variable. Both maps have product with their adjoint equal
to identity. The subscript $\rm f$ denotes the free operator,
repeated on all color copies when composed with $F$ or
$F_{\rm end}$. We prove
$$
 \boxed{\displaystyle
 \mathbb E_{N,m}\|
    \mathcal T^\dagger f_\tau(\mathcal B)\mathcal T
       - F_{\rm end}\mathcal T_{\rm f}^\dagger
                 f_\tau(\mathcal B_{\rm f})\mathcal T_{\rm f}
                                   F_{\rm end}^\dagger
                  \|_{\rm HS}^2\le C A u_0^2/\tau=C A\tau^3 .}      \tag{1}
$$

On the reflected double let $Q=H_{II}F-F H_{II,\rm f}$
be the Wilson hopping error. We use $F$ before and after
the constant spin change to the off-diagonal form of
$\mathcal B$ since the two legs carry identical color rows.
For any deterministic free operator $L$ repeated identically
on independent copies, with value $L_1$ on one copy,
$$
 \begin{aligned}
 \mathbb E_{N,m}\|Q L\|_{\rm HS}^2&\le C u_0^2\|L_1\|_{\rm HS}^2,\\
 \mathbb E_{N,m}\|(\mathcal B F-F\mathcal B_{\rm f})L\|_{\rm HS}^2
                                    &\le C u_0^2\|L_1\|_{\rm HS}^2 .
 \end{aligned}                                                       \tag{2}
$$
Here the copies are orthogonal direct summands. For the
first line split into the fixed number of hops. At output
$x$ from neighbor $x'$ the squared row norm is at most
$$
 C\|O(x,x')F(x')-F(x)\|_{\rm HS}^2
                           \|\mathbf1_{x'} L_1\|_{\rm HS}^2 .
$$
Indeed the first factor includes **all** copy columns,
and the operator norm of the repeated row of $L$ is that
on one copy. Sum over $x$ using reflected intervals (1).
For the second line use the gapped contour of
[momentum trace §2](overlap_momentum_trace_dec13.md)
at **9647cc9e9750dce12032b70c09b54101a56be60c**.
Between the resolvents of $H_{II}$ and $H_{II,\rm f}$
is $Q$. The left resolvent has bounded operator norm.
On the right apply the first line to the free resolvent
times $L$, with the fixed spin changes as required.
The chirality term intertwines exactly and the Wilson
sign is multiplied by $1-m$. Integrating on the fixed
contour proves (2).

For the scaled rows at the two ends,
$$
 \mathbb E_{N,m}\big[
  \|\mathcal T F_{\rm end}-F\mathcal T_{\rm f}\|_{\rm HS}^2+
  \|\mathcal T^\dagger F-F_{\rm end}\mathcal T_{\rm f}^\dagger
                                  \|_{\rm HS}^2\big]\le C A u_0^2 . \tag{3}
$$
In the first difference take the Wilson resolvents
$R(t)=(H_{II}-\mathrm i t)^{-1}$ and $R_{\rm f}(t)$
of [link §2](overlap_cut_observation_dec19.md). The input
inclusion of the two end projections intertwines the color
maps. The difference before fixed compressions is therefore
$-R(t) Q R_{\rm f}(t)$ applied to this free inclusion.
Its mean squared Hilbert–Schmidt norm is at most
$C A u_0^2/(1+t^2)^2$ by (2), the rank $C A$ of the
inclusion on one copy and the Wilson gap. In the second
difference the same expression at $-t$ has the physical
end projection on the left. For an input at site $x$ of
$R(-t)$ the operator norm from that site to the ends is
at most
$$
             C e^{-c\,\mathrm{dist}(x,\mathrm{ends})}/\sqrt{1+t^2}.
$$
This follows by the depth conjugation of
[singular bands §2](overlap_terminal_bands_dec20.md)
at **f4c187c5f0b53e98f926975ac0f354e361addddb**,
using distance to the nearer end on both legs.
Split $Q$ by hops and sum the squared norms of the
resulting columns over sites and copies. By the same
bond estimate as in (2) this costs $C A u_0^2/(1+t^2)$
before the free resolvent on the right, since the sum
of the exponential over all sites is at most $C A$.
The free resolvent gives the remaining factor
$C/(1+t^2)$. Integrate both squared bounds against
$dt/\pi$ and use $\sqrt{1-m}\le1$ to prove (3).

## 2. The two resolvent powers

For $z=\pm\mathrm i\tau$ write $R_z=(\mathcal B-z)^{-1}$
and $R_{z,\rm f}=(\mathcal B_{\rm f}-z)^{-1}$ here.
The imaginary part estimate of singular bands (2) gives
$$
 \|\mathcal T^\dagger R_z^j\|+\|R_z^j\mathcal T\|
                      \le C\tau^{1/2-j}\qquad(j=1,2).
$$
For $j=1$ use $\|\mathcal B R_z\|\le1$ and
$\|R_z\|\le1/\tau$ there, then take adjoints and use
one extra inverse for $j=2$. The same holds in the
free case. On one free copy,
$$
         \|R_{z,\rm f}^j\mathcal T_{\rm f}\|_{\rm HS}^2
                                    \le C A\tau^{-2(j-1)} .         \tag{4}
$$
Indeed at centered spatial momentum $p$ the least absolute
eigenvalue of $\mathcal B_{\rm f}(p)$ is at least
$c(|p|+1/d)$ by [free anchor §1](free_anchor.md)
at **44696809e864b0a0e87b725fe95a4626e1fed480** and the
antiperiodic gap. The squared Hilbert–Schmidt norm of the
free end row at each $p$ is bounded by a constant by the
Wilson resolvent integral and its bounded input fiber
dimension at each $t$. For $j=1$ the sum over the grid
is bounded by $C A$. The term $p=0$ costs at most
$C d^2\le C N^2$ and a shell of radius $s\ge1/N$ costs
at most $C A s^3/s^2$ by counting grid points.
Sum in dyadic $s$ through the bounded grid and use the
operator norm for one extra power.

Before right multiplication by $F_{\rm end}^\dagger$,
the order $j$ difference in (1) expands exactly as
$$
 \begin{aligned}
 &\mathcal T^\dagger R_z^j(\mathcal T F_{\rm end}-F\mathcal T_{\rm f})
  +(\mathcal T^\dagger F-F_{\rm end}\mathcal T_{\rm f}^\dagger)
                                 R_{z,\rm f}^j\mathcal T_{\rm f}\\
 &\quad-\sum_{\substack{j_1,j_2\ge1,\ j_1+j_2=j+1\\
                                  \rm resolvent\ positions}}
  \mathcal T^\dagger R_z^{j_1}(\mathcal B F-F\mathcal B_{\rm f})
                             R_{z,\rm f}^{j_2}\mathcal T_{\rm f} .
 \end{aligned}
$$
The first two squared costs are at most
$C A u_0^2\tau^{1-2j}$ by (3). Each summand costs at most
$$
 C\tau^{1-2j_1}u_0^2 A\tau^{-2(j_2-1)}
                                   =C A u_0^2\tau^{1-2j}
$$
by (2) and (4). Take coefficients $1/2$ for $j=1$
at both signs and $\tau/(4\mathrm i),-\tau/(4\mathrm i)$
for $j=2$ at the positive and negative imaginary poles.
Their sum gives $f_\tau$. The contraction on the right
proves (1).

## 3. Comparing unrelated copies at the outer slice

Consider either end and compress to it on both sides.
On this end the free regular operator has spatial convolution
kernel $K(x-y)$ times color identity. Here $K$ acts on spin,
the doubled components and spectral variables. With
$|z|_1$ the centered spatial length we have
$$
     \sum_{z\ {\rm spatial\ displacements}}
           |z|_1^2\|K(z)\|_{\rm HS}^2\le C(1+\log(1/\tau)).          \tag{5}
$$
For the proof allow continuous spatial momentum $p$
modulo $2\pi$ and set $g=\tau+|p|+1/d$ in centered
coordinates. The Wilson momentum derivative has bounded
operator norm by the stencil. The gapped contour gives
$\|\partial_i\mathcal B_{\rm f}(p)\|\le C$. Differentiating
the end row by the Wilson inverse identity gives
$\|\partial_i\mathcal T_{\rm f}(p)\|_{\rm HS}\le C$
from the squared integral of $C/(1+t^2)$ as an operator
bound at each $t$ and the bounded fiber dimension.
The free bounds above give
$$
 \|R_{z,\rm f}^j(p)\mathcal T_{\rm f}(p)\|\le C g^{1/2-j},
 \qquad
 \|R_{z,\rm f}^j(p)\mathcal T_{\rm f}(p)\|_{\rm HS}\le C g^{-j}.
$$
Here $z$ again denotes the pole. Apply the first bound
on one side of a differentiated resolvent and the second
on the other. Since $\tau\le g$, the momentum derivative
of the symbol of $K$ has Hilbert–Schmidt norm at most
$C g^{-3/2}$, including both differentiated rows.
On a grid step $2\pi/N$ the corresponding $g$ stays within
a constant factor of its initial value since $\tau\ge1/N$.
The normalized grid sum of $g^{-3}$ is at most
$C(1+\log(1/\tau))$, by counting the ball through $\tau$
and the dyadic shells above it. Use Parseval for the
forward momentum difference multiplied by $N$,
with spatial kernel convention
$K(z)=A^{-1}\sum_{p\ {\rm spatial\ momenta}}
                    e^{\mathrm i p\cdot z}\widehat K(p)$.
Since $N|e^{2\pi\mathrm i z_i/N}-1|\ge4|z_i|$
for centered coordinates, this proves (5).

Take any two intervals with the same end orientation,
outer spatial adjoint links $O,O'$ and corresponding
outer rows $F,F'$ in their respective copy spaces.
Suppose
$$
 \sum_{(x,y)\ {\rm outer\ directed\ bonds}}
 \left[\|O(x,y)F(y)-F(x)\|_{\rm HS}^2
  +\|O'(x,y)F'(y)-F'(x)\|_{\rm HS}^2
  +\|O(x,y)-O'(x,y)\|_{\rm HS}^2\right]\le L A u_0^2 .              \tag{6}
$$
Use one shortest coordinate path for each displacement
and its translates. With transport from $y$ to $x$,
the difference between $F(x)F(y)^\dagger$ and that
transport is bounded by the sum of row errors on the
path, by $F(y)F(y)^\dagger=1$. Use the primed version
and the telescoped difference of transports. Thus for
$y=x-z$,
$$
 \sum_{x\ {\rm outer\ sites}}
  \|F(x)F(y)^\dagger-F'(x)F'(y)^\dagger\|_{\rm HS}^2
                      \le C L |z|_1^2 A u_0^2 .
$$
Multiplying by $\|K(z)\|_{\rm HS}^2$ and summing yields a
squared Hilbert–Schmidt difference of the two compressed
free expressions in (1) at most
$C L A u_0^2(1+\log(1/\tau))\le C L A\tau^3$.
This uses no identification of the two copy spaces.

## 4. The half tests and the true response

On an interval take the minimum over real color rows
with row square identity of the squared difference
in (1) plus $\tau^{-1}$ times the sum of its own outer
squared row errors in (6). Use exactly the finite number
of columns in the construction of reflected intervals §1.
This is a measurable function of the interval alone, by
continuity in the rows on a compact product of finite row
spaces, or a countable dense subset for the infimum.
The Hilbert–Schmidt test uses finite-rank operators built
from the continuous Wilson rows. The minimum has expectation
at most $C A\tau^3$ by (1) and the bond fourth moment,
since the outer sum before weighting has expectation at
most $C A u_0^2=C A\tau^4$.

Require that the weighted minimum, and separately the
rank plus trace cost of reflected intervals (5), are at
most $L A\tau^3$ on each interval. Suppose also that the
outer link difference sum in (6) is at most $L A u_0^2$.
Use minimizing rows in (6) with enlarged $L$. From
§3, the two regular terms at the common outer end
differ in squared Hilbert–Schmidt norm by at most
$C L A\tau^3$. Replacing them by the corresponding blocks
of $\mathcal T^\dagger\mathcal B^{-1}\mathcal T$ adds
terms of rank plus trace cost at most $C L A\tau^3$.
Discard the singular slots above one of each trace error,
charging rank at most its trace norm. The rest costs
at most that norm in squared Hilbert–Schmidt norm.
The lower left block is $W_{I,m}$ and has norm at most
one by [surface trace §1](overlap_surface_trace_dec20.md).
For the projection $P_{\rm out}$ to the common outer end,
rank interlacing therefore gives
$$
 \boxed{\displaystyle
   \|P_{\rm out}(W_{I,m}-W_{I',m})P_{\rm out}\|_{\rm HS}^2
                                                 \le C L A\tau^3 .} \tag{7}
$$
Each discarded slot costs at most four in this last square.
The original joint law enters only the expectations for
the individual tests. After the tests, (7) holds for every
such pair of intervals.

The [exact checks](check_overlap_sewing_frames_dec20.py)
test the two-sided resolvent difference, direct-sum copy
counts, color estimates and finite Fourier differences.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
