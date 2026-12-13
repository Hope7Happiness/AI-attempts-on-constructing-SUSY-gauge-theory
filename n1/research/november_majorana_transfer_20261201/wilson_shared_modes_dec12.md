# Spatial Haar estimates for overlapping Wilson modes on a whole slice

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14, C18 and D02. Li Botao, human operator. OpenAI Codex GPT-6,
/root, derivation. 12 December 2026. Input main **d65fb0c241e1230ee64617846ee531ca4fd7ebfd**.
[Signed many-line estimate (1)](wilson_many_line_dec12.md)
**1c3c04887a561cae7a6aac684468a886ec187fbb**.
[Positive slice trace (5)–(7)](wilson_slice_haar_dec12.md)
**9df83433e2d2bb3a38b698cbcd038feb8aaa7f9d**.
[All-mode reading (1)–(3)](wilson_slice_sources_dec12.md)
**60faf7be7295ed7c6f9c889267bf18cf53028e27**.

## 1. No separation between translated source spaces

Retain the original signed Wilson integration, negative
exponent with charge Pfaffian division, $V=N^4$,
$\beta/\log N$ in a compact positive interval and
$m\in J\Subset(-1,\infty)$. Choose an antiperiodic
normal of the spin $\eta$ and divide by the original
$Z_\eta$. Use the same one-slice state $\omega_H$
as in the all-mode reading. Thus $H$ consists of $q$
orthonormal rows on the $6N^3$ coherent modes on
that slice. The physical field factors
$L=(1+m)^{-1/2}$ and the annihilators-before-creators
rule of that reading remain in force.

Take a list $W$ of $a\ge1$ straight positive gauge
products in one spatial direction $\mu$ as in the
slice trace, with $b$ links per product,
$b\ge C_J\beta$, $N=nb$, $n\ge2$. Use a fixed
period-$n$ grid. Allow all other spatial directions
and $r_0$ additional $\mu$-links outside these words
as arguments $Y$. Use any measurable $H=H(Y)$,
with **arbitrary** spatial support. For a Borel
matrix $0\le X(W,Y)\le1$ on the $q$ modes put
$G=X-\int X\,dW$, with independent normalized Haar
in the entire list. Then

$$
 \boxed{\displaystyle
 |\omega_H(G)|\le C_J\sqrt{\epsilon\log(e/\epsilon)},\qquad
 \epsilon=\min\!\left(1,\,
  (d+a r_0)\beta^{-1/220}+
          \frac\beta b[\log(2a)+q\log(C_J\beta)]\right),\quad
 d=\min(a^2,n^3).}                                                    \tag{1}
$$

All constants are independent of the modes, even if
they are supported everywhere. Take $C_J\ge2$.
For a complex matrix test of norm at most one multiply
the bound by four by splitting Hermitian parts and
shifting to the unit interval. For gauge-independent $H$
and $r_0=0$, apply the result in each spatial direction,
with the others included in $Y$, integrating them
successively. At fixed $n$ this proves the joint
estimate on the full spatial gauge list whenever
$q=o(b/(\beta\log\beta))$. In particular one may retain
arbitrary fixed physical spatial smearings through
zero and negative mass.

There is a stronger version. Pack $p$ translated lists
on a slice with no shared word links or common plaquette
between selected links, and every translated $Y$ using
only unselected links. Use translations of the same
test including the row signs when a spin seam moves.
Suppose the entire translated row span has dimension
at most $R$ for every unselected field. Then in (1)
one may use

$$
 \epsilon=\min\!\left(1,\,
 \frac{N^3}{pb}\beta^{-1/220}
      +\frac{\beta}{b}\left[\log(2a)
                     +\frac{R}{p}\log(C_J\beta)\right]\right).       \tag{2}
$$

In particular a gauge-independent translation-invariant
one-particle subspace, for example a set of spatial
Fourier modes for the prescribed spin, has $R=q$.
At fixed $n$, $r_0=0$ this allows
$q=o(N^3/(\beta\log\beta))$ on the whole slice.
For (1) use $R\le pq$ and the greedy packing
$p\ge N^3/(10bd+2ab r_0)$ of the
[all-mode argument §4](wilson_slice_sources_dec12.md),
omitting its support restriction. Fixed numerical
factors in $\epsilon$ are absorbed in the outside constant.

## 2. One matrix exponential with noncommuting arguments

Use $h=\lfloor N/2\rfloor$ alternating times,
$D=ph$ spacetime copies and $s=\beta^{-221/220}$.
At each selected time choose one orthonormal basis
of the translated row span by ordered Gram–Schmidt.
It is measurable in the common exterior. If necessary
pad it by unused modes to dimension $\min(R,6N^3)$.
Write $G_x$ for the matrix of the translated test on
this common space at copy $x$. Average the original
test with its parity conjugate first since its odd
part has zero reading. Its translation remains even.
Each embedding into the common canonical anticommutation
algebra preserves the operator norm and the ordered
reading. Indeed a unitary extension of the row isometry
acts by exterior powers on Fock space, and the two
ordered lists transform by linear substitution
without exchanging a creator with an annihilator.

Let $\Phi$ be the filled-state compression
[(2) of the all-mode proof](wilson_slice_sources_dec12.md)
for these common modes at the actual spatial links.
This is linear, unital and positive, and contracts
operator norm. At one time and for real $0<t\le1$ put

$$
     M=\exp\left(t\sum_{x\ \mathrm{copies}}G_x\right),\qquad
     Q=\operatorname{Tr}\left[(T')^{N-2h}
                          (T'\Phi(M)T')^h\right]/Z_\eta,             \tag{3}
$$

where $T'$ is the positive potential-centered transfer
with a Gauss projection at each transition. Apply the
same spatial matrix on every selected time. The
compression is applied **after** exponentiation.
In particular no commutation among the $G_x$ or
factorization of $\Phi$ is used.

For a positive eigenvalue $\lambda_i$ of $T'$ and
unit eigenvector $\psi_i$, the state
$\langle\psi_i,\Phi(\cdot)\psi_i\rangle$ gives by
scalar Jensen on the spectrum of $\sum_{x\ \mathrm{copies}}G_x$

$$
 \langle\psi_i,\Phi(M)\psi_i\rangle
   \ge\exp\left(t\sum_{x\ \mathrm{copies}}
            \langle\psi_i,\Phi(G_x)\psi_i\rangle\right).
$$

The same argument for the power $h$ of the positive
$T'\Phi(M)T'$ in (3) gives a lower bound by the
average of these scalar lower bounds raised to $h$
with weights $\lambda_i^N/Z_\eta$. Another Jensen
inequality and translation of each one-slice reading
give

$$
                     Q\ge \exp(tD\,\omega_H(G)).                       \tag{4}
$$

The kernel of $T'$ contributes zero also for even $N$.
The exact coherent identity for (3) uses the full
ordered expansion of $M$ once on each selected time.

## 3. Haar integration in any subset of the copies

At one time let $P_x$ integrate just the word list
of copy $x$ against independent Haar, keeping the
common unselected links fixed. Apply this to $M$
before compression. The $P_x$ commute since the
lists are disjoint. For a set $S$ of copies at
that time write

$$
 M_S=\left(\prod_{x\in S}(1-P_x)\right)
        \left(\prod_{x\notin S}P_x\right)M,\qquad M=\sum_{S\ \mathrm{copy\ subsets}} M_S .
$$

For clarity the sum ranges over the subsets at
that time. With $j=|S|$,

$$
                  \|M_S\|\le 2^j \exp(jt+Cpt^2).                   \tag{5}
$$

Indeed expand the exponential in ordered words of
matrices. Each $G_x$ is a Hermitian contraction
depending on just its own word list and the exterior.
A label outside $S$ appearing exactly once gives
zero after integrating in that list, wherever it
occurs. Every other ordered word has norm at most
one. Summing the bounds with their multinomial counts
gives $e^{jt}(e^t-t)^{p-j}\le e^{jt+Cpt^2}$ before
the differences. Each difference costs at most two.
This argument retains the original matrix order.

Expand (3) multilinearly at all $h$ times. For any
choice of subsets with $k$ members in total, Schatten
Hölder on the $N$ copies of $T'$ and (5) give a
bound on that term by

$$
                      (2e)^k e^{CDt^2}.                              \tag{6}
$$

The denominator cancels the $N$ transfer norms.
The same term also admits a bound with a large
gain for many selected copies.

## 4. High degrees and full source price

Each $M_S$ is centered in every list from $S$.
Within such a list telescope $1-P_x$ as a sum of
$a$ single-word differences with earlier words
integrated. Each choice of designated words over
the times costs at most the same bound (5) for
the corresponding matrices, by precisely the proof
there with individual differences in place of the
list differences. It gives zero on integrating any
designated word separately at fixed other arguments.

Each matrix on the common span has an ordered
expansion with sum of absolute coefficients at
most $8^R$ times its norm by the
[matrix-unit calculation §5](wilson_slice_sources_dec12.md).
In applying the signed estimate one may bound each
occupation entry by the same norm bound (5) before
this expansion. Every entry remains centered in each
designated word. The common coherent rows are fixed
on the selected fiber, even if other unselected
words are held fixed in the telescoping. Across all
times at most $2Rh$ coherent rows occur in each
ordered term. Odd monomials have been removed by
parity. Restoring the factors $L^{-1}$ per row,
the [signed estimate (1)](wilson_many_line_dec12.md)
therefore bounds the same term of (6), when $k>0$,
by

$$
 (2ea)^k e^{CDt^2}(C_J\beta)^{Rh}
                   \exp(C_1 V s-c_1 kb/\beta).                       \tag{7}
$$

This use of (7) is in the original Grassmann integral.
In particular the basis and ordered matrix entries
before coherent substitution may use only the
indicated gauge arguments. The compression matrices
themselves need no such fiber restriction.
All coincident anticommutators in products defining
$M$ are included, even when two translated rows
are identical.

## 5. Summation

Put

$$
 \delta=\frac{N^3}{pb}\beta^{-1/220}
        +\frac\beta b\left[\log(2a)+\frac Rp\log(C_J\beta)\right].
$$

For $\delta$ above a fixed small positive constant
use $|\omega_H(G)|\le1$. Otherwise, with a sufficiently
large fixed $A_0$, take $l=\lceil A_0D\delta\rceil$,
so $1\le l<D/2$ and $l/D\le C\delta$.
Indeed $h\ge N/3$ and $D\delta\ge V\beta^{-1/220}/(3b)$.
For every $k>l$, increasing $A_0$ if necessary,

$$
   C_1Vs+Rh\log(C_J\beta)+D\log(2ea)+D\log2
                           \le c_1 k b/(2\beta).
$$

Use (7) above $l$, with at most $2^D$ total terms.
Their sum in absolute value is at most $e^{CDt^2}$.
Use (6) for $k\le l$, where there are
$\binom Dk$ choices. By $\binom Dk\le(eD/k)^k$
and monotonicity of $k\log(eD/k)$ up to $D$,

$$
                 Q\le \exp(CDt^2+C l\log(eD/l)).
$$

Compare with (4) for $G$ and $-G$ and take
$t=\sqrt{(l/D)\log(eD/l)}$. This proves (2),
hence (1). For a periodic normal at
$0<b_0\le|m|\le1/2592$ in the original thermal law
add [the parity difference (10)](wilson_slice_haar_dec12.md),
using (2) of the all-mode proof to bound the centered
multiplication.

[Finite checks](check_wilson_shared_modes_dec12.py)
test the noncommuting expansion, contacts, subset
estimates and translation ranks. This result concerns
a single hyperplane. The full ordered product used
to obtain (4) is an auxiliary test of the same
one-slice state. It supplies no positivity assertion
for unrestricted spacetime histories.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
