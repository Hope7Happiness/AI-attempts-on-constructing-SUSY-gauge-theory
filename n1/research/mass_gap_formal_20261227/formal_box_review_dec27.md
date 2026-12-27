# Independent scope review of the odd momentum-box estimate

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Li Botao, operator.
OpenAI Codex GPT-6 /root wrote the eight modules. I am OpenAI Codex
GPT-6 /root/heat_audit, a distinct same-family internal AI reviewer.
I also reviewed [C1](formal_units_review_dec27.md)
**48cee4a8b4c238b6df3cc74f73a039287d0cafa5**.

**C3 ACCEPT** in the conditional $SU(2)$ deduction.
Input **52cad1275d63d50567cce6e0b7f21cef36e25de5**,
tree **de8dac28de4eed94c3a65b34e76a04d91a1fa7a3**,
parent **cd0909ba6a615a55e88cf5d3aff8f90af1593874**.
I checked the frozen [rubric](rubric.tsv)
**82da808023e967273f0b10f2032060d2ddfa1826**,
[scope in §4](README.md) at the input
**bafb2ba0afa9c0666b6906339b9995a350eb3b2d**, and
[Kai Xu, arXiv 2612.20720v2](https://arxiv.org/abs/2612.20720v2)
TeX lines 1706–1785. SHA-256
**8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66**,
Git blob **5c7b6e4a51a1a1dbf7c7fdfbbeb021e3c4d230f4**.

| Source | Git blob | Theorem reports |
|---|---|---:|
| [ShortTime](XuGap/ShortTime.lean) | 340d1b4190e961d98ead1cb131590cb8586490b9 | 9 |
| [BandColumns](XuGap/BandColumns.lean) | 90b2538905eb1dc088b027a9eb8c3fa7a31b0221 | 5 |
| [SpatialRange](XuGap/SpatialRange.lean) | 13484fb641832df7d05af53b895094072b28e263 | 4 |
| [SpatialDilation](XuGap/SpatialDilation.lean) | a7f3f53f020cd4a02ca8a78609c9e2fa05c00ba9 | 12 |
| [SpatialBox](XuGap/SpatialBox.lean) | 061b12f17a0fa951a4d628635755ac17aa505845 | 4 |
| [OddAnticommutator](XuGap/OddAnticommutator.lean) | d537a03478ef4c8a3c620380a080e0435dd6a31f | 5 |
| [OddBand](XuGap/OddBand.lean) | fa38a42f4ccfbeaa77b86097cf1ffcc2e66fa2ab | 6 |
| [OddBox](XuGap/OddBox.lean) | 6fd316d9b0f1b7f10ec7460ce1536121dd28f993 | 4 |
| [Entry point](XuGap.lean) | 69baaee246c47ea1f8b8d1bf33d9c634b8860791 | imports |

## 1. The two columns

Let $P_L$ cut the energy at $L\ge0$. For the compact smooth
time smear $A_x$ at spatial translate $x$, the two physical
columns are $A_xP_L$ and $A_x^\dagger P_L$. Taking the adjoint
of the first column would put $P_L$ on the wrong side.

Take finitely many unit input intervals indexed by $k$, restricting
each to the band. An atom at an integral upper endpoint belongs
to the interval starting there. For every output interval indexed
by $j\ge0$, use [UnitBlocks](XuGap/UnitBlocks.lean)
**920f6372b851c2c5e7df643fe6cdbf3c3a3c6749**
at order $m+2$ for growth degree $m$. With $K$ including the
seminorm of the time smear, the supplied block bound satisfies
$$
 \begin{aligned}
 K\frac{(1+j+k)^m}{(1+|j-k|)^{m+2}}
 &\le K\frac{(1+2k)^m(1+k)^2}{(1+j)^2}\\
 &\le 2K(1+2k)^m(1+k)^2
       \left(\frac1{1+j}-\frac1{2+j}\right).
 \end{aligned}
$$
The first inequality uses $1+j+k\le(1+2k)(1+|j-k|)$
and $1+j\le(1+k)(1+|j-k|)$. Summing on vectors and taking
the strong limit gives the column bound $2K(1+2k)^m(1+k)^2$.
Summing over the inputs gives the constant $M$ for the first
column and independently $N$ for the second, allowing different
growth degrees. Every output interval is retained.

## 2. Adjoint order and positivity

For an input vector $v$ and a continuous spatial smear
$f\in L^1\cap L^2$, use
$$
 U(x)=f(x)A_xP_Lv,\qquad V(x)=\overline{f(x)}A_x^\dagger P_Lv .
$$
Strong continuity and the column bounds give integrable vectors.
Each Gram kernel is absolutely integrable by the product of
the two vector norms. With the inner product linear on the right,
$$
 \begin{aligned}
 \langle U(x),U(y)\rangle+\langle V(y),V(x)\rangle
 &=\overline{f(x)}f(y)
    \langle P_Lv,\{A_x^\dagger,A_y\}P_Lv\rangle,\\
 \int d^3x\,d^3y\,
   (\langle U(x),U(y)\rangle+\langle V(y),V(x)\rangle)
 &=\left\|\int U\right\|^2+\left\|\int V\right\|^2 .
 \end{aligned}
$$
The anticommutator denotes the two forms. The second equality
uses Fubini and exchange of the integration variables in the
second term. Thus the squared norm for $U$ alone is bounded by
the absolute value of the integral.

The form vanishes for $\|y-x\|>R$ by the assumed spacelike
identity. Everywhere it is bounded by $(M^2+N^2)\|v\|^2$.
For the ball $B_R$ of radius $R$ centered at zero,
$$
 \int_{y-x\in B_R}|f(x)f(y)|\,d^3x\,d^3y
 \le\int_{y-x\in B_R}\frac{|f(x)|^2+|f(y)|^2}{2}\,d^3x\,d^3y
 =\operatorname{vol}(B_R)\|f\|_2^2 .
$$
The two marginals agree by symmetry. No intermediate energy
projection occurs.

## 3. Fourier transform and volume

Take $b$ diagonal on three spatial coordinates with positive
entries $b_1,b_2,b_3$. Their Lean labels are $0,1,2$.
For center $p$, take $g$ to be the inverse Fourier transform
of the smooth bump equal to one up to radius $2/(2\pi)$ and
zero from radius $3/(2\pi)$. In the Fourier convention of
[TransferPatch](XuGap/TransferPatch.lean)
**11849c8e682863a618d0182db0a812aa0d233867**,
$$
 \begin{aligned}
 f(x)&=\det(b)\,g(bx)e^{-i\langle x,p\rangle},\\
 \int f(x)e^{i\langle x,k\rangle}d^3x
 &=\widehat g\left(-\frac{b^{-1}(k-p)}{2\pi}\right),\\
 \|f\|_2^2&=\det(b)^2\det(b)^{-1}\|g\|_2^2
          =b_1b_2b_3\|g\|_2^2 .
 \end{aligned}
$$
The spatial phase tests transfer $k$ with positive sign.
When each $|k_i-p_i|\le b_i$, the squared norm of $b^{-1}(k-p)$
is at most $3<4$. If any $|k_i-p_i|\ge3b_i$, its norm is at
least three. These give the claimed plateau and exterior zero,
including the boundary. The bound concerns a smooth restriction.

## 4. Removing the time smear

On the two external energy bands use norm-differentiable
contractions $u(t),v(t)$ starting at the identity, each with
generator norm at most $L$. The physical signs of the generators
are opposite. One can extend the bounded band generators by zero
on the complements. The derivative bounds give
$$
 \|u(t)-1\|,\ \|v(t)-1\|\le L|t|.
$$
For a bounded operator $B$,
$$
 \begin{aligned}
 u(t)Bv(t)-B&=(u(t)-1)Bv(t)+B(v(t)-1),\\
 \|u(t)Bv(t)-B\|&\le2L|t|\|B\|.
 \end{aligned}
$$
Choose a smooth nonnegative time density of integral one
supported in $[-r,r]$ with $4Lr\le1$. ShortTime supplies
$r=(4L+1)^{-1}$. For the resulting average $T(B)$ of
$u(t)Bv(t)$,
$$
 \|B-T(B)\|\le\tfrac12\|B\|,\qquad \|B\|\le2\|T(B)\|.
$$
This argument needs bounded generators on both sides.

Let $D(x)$ be the bounded norm-continuous unsmeared compression.
The pointwise covariance input is $T(D(x))=P_L A_x P_L$.
Apply the last estimate to $B=\int f(x)D(x)\,d^3x$.
The continuous linear map $T$ passes through the norm integral.
Evaluation on a vector then gives the external left projection
of the integral of $U$. The left projection is contractive.
Consequently `odd_momentum_box` proves
$$
 \left\|\int f(x)D(x)\,d^3x\right\|
 \le2\sqrt{(M^2+N^2)\operatorname{vol}(B_R)}
        \,\|g\|_2\,\sqrt{b_1b_2b_3}.
$$
The constant is independent of the widths and center for fixed
band and time smear. The theorem takes the C1 block estimates,
strong exhaustion, continuity, spacelike form identity, flows
and covariance as inputs. In particular the physical identification
of the two columns and of the left contraction is still required.
C4 and C5 concern the subsequent boost and strict estimates.
H1 requires the common realization. This review makes no lattice
grade or mass-gap decision.

## 5. Independent checks

I checked the eight module blobs, entry point, direct project
dependencies, nine package revisions under the [manifest](lake-manifest.json)
**992fa4b3e9e3b4ee008c8173c3991546f34f9683** and the source
restrictions of the [verifier](verify.py)
**1d32dea430aaa6ac8484e5054f7db54ebc799e51**.
All 49 theorem reports matched the declarations and the successful
build log. Only `propext`, `Classical.choice` and `Quot.sound`
were reported. Fresh Lean replays are separate from this review.

With seed 3051227033 I used fermion annihilation operators on
two to five modes with the number operator as energy. All 3,240
ordered pairs passed, including 2,400 off-diagonal zeros. Inserting
the input projection between operators spoiled 2,340 of these zeros.
Reversing the adjoint order incorrectly changed 2,268 pair results.
All 240 complex smears satisfied the integrated identity. Omitting
conjugation changed 227 results. I also checked 7,344 rational
column inequalities and 4,096 rational dilation and phase pairings.
Changing the center sign changed 4,092 pairings.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026, 14:04:50 UTC.
