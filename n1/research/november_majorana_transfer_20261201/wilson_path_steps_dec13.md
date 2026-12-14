# Shortening Wilson words with growing paths on the next spatial slice

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D01 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**09a22d2ea31b56907b659506461cf7ced2b321fd**.

## 1. Two estimates with a neutral interval on the left

Use the signed physical law of
[all periods §1](../joint65_20261211/wilson_all_periods_dec12.md)
**8440d56b7047d69a404e39a63de49972ff562650**.
Take $N^4$, $4\le\beta=4/g^2\le B_0\log N$,
$m\in J\Subset(-1,\infty)$, with periodic space and
gauge links, antiperiodic gluino time, negative exponent
and division by the Pfaffian of the charge matrix.
Use the [uncollapsed trace (3)](../joint65_20261211/wilson_pointwise_contacts_dec12.md)
**331a0442da9136c7ff1f396ff487ad2bb89d8a99**.
Thus $K$ is the temporal kinetic convolution, $L=K^{1/2}$,
$B=vF$ the spatial gauge weight times canonical Fock
density, $G=B^{1/2}L$ and $T=G^\dagger G$,
$T'=GG^\dagger$ on the neutral Gauss invariants.
Write $Z_1=\operatorname{Tr} T^N$, $t=Z_1^{1/N}$,
$\rho=T^N/Z_1$, $\rho'=(T')^N/Z_1$.
Use Schatten norms $\|\cdot\|_p$ with $p=\infty$
the operator norm. Extend neutral powers with positive
exponent by zero off the invariant space.

Let $a$ be an integer with $\theta N\le a\le N-2$
for fixed $0<\theta<1/2$. For a multiplication $X$
take an ordered product of the following,

* spatial unitary fundamental or adjoint transports
  and their conjugates,
* site annihilators or creators of the canonical Fock space,
* constant spin, color or static matrices.

Allow a bounded number of paths, fermion rows and
indices, matrix norms at most one and full contractions
or specified components. Keep each path as a matrix.
Count one step per fundamental and two per adjoint
including reversals. For total path length
$h\le\beta^{1/16}$ we have

$$
 \boxed{\displaystyle
  E=L^{-1} X L-L X L^{-1},\qquad
  \|\rho^{a/N}E\|_{N/a}\le C_\theta\beta^{-1/4}.}                     \tag{1}
$$

As in [kinetic transport (1)–(5), (9)](../joint65_20261211/wilson_kinetic_transport_dec12.md)
**638320f46db1e1318213e67d8cd290322bcb3a58**,
start on finite harmonics. Here no differential
correction is needed and $h$ can grow faster than
$\log\beta$. The left output is projected, the
input can carry open indices. Constants can depend
on the stated uniform bounds. For sums, multiply
the right side by the sum of absolute coefficients.

For the second estimate let $R$ indicate any fixed
bounded list of static legs in bounded clusters,
each cluster having even total doubled spin.
This includes the empty list. Write $G_R$ for $G$
with the indicated restriction to simultaneous
invariants, acting trivially on static indices before
restriction. Let $Y$ be a bounded spatial multiplication
from this sector to the neutral one, and set

$$
 H=B^{1/2}YB^{-1/2},\quad
 D=\|H\|_\infty,\quad
 b^2=\operatorname{Tr}\rho' H H^\dagger,\quad
 \sigma=(a+1/2)/N,\quad \gamma=\min(2\sigma,1).
$$

For every $\epsilon>0$,

$$
 \boxed{\displaystyle
  \|T^a L B Y L\|_{N/(a+1)}
      \le C_\epsilon t^{a+1}\beta^\epsilon D^{1-\gamma} b^\gamma .}    \tag{2}
$$

At $D=0$ read the right side as zero. No path
restriction is required here. An upper bound on
$b^2$ can use the full Fock and static space after
acting on neutral vectors by $H^\dagger$. Thus the
positive **one-slice** measurement suffices even
though the whole integral is signed.

## 2. The path estimate

On a single link of doubled spin $l$ the eigenvalue
of $K$ is $\lambda_l=2e^{-\beta}I_{l+1}(\beta)/\beta$
with $I_n$ the modified Bessel function. The adjacent
bounds in kinetic transport §3 give

$$
             1\le\lambda_l/\lambda_{l+1}
                          \le 1+2(l+2)/\beta .                       \tag{3}
$$

Regard adjoint matrices as compressions of the
tensor product of two fundamental matrices. Each
individual fundamental step $P$ changes only its
link label, by one, and as a unitary matrix of
multiplications has norm one, including the
intermediate color. In either order
$L^{\pm1}P L^{\mp1}$ each block acquires a square
root of the ratio of the two eigenvalues or its
reciprocal. On input labels through $w$ its difference
from $P$ has operator norm at most $C(w+2)/\beta$.
Indeed the block difference has this bound by (3),
and every block row and column has at most two
entries when the full multiplicity spaces count
as single blocks. This is the elementary estimate
used before multiplying the steps.

Let $Q_{\le u}$ restrict the **output** maximum label
on the listed links to at most $u$. Only input
maxima through $u+h$ can contribute. All intermediate
labels then lie below or at $u+2h$. Conjugate each
step in order, so the adjacent $L$ factors cancel.
Fock and constant matrices commute with them.
Telescope against the original product, using the
preceding difference bound and norm at most
$1+C(u+2h+2)/\beta$ per conjugated step. Hence

$$
 \|Q_{\le u}(L^{\pm1}X L^{\mp1}-X)\|_\infty
 \le C\left[(1+C(u+2h+2)/\beta)^h-1\right] .                          \tag{4}
$$

The same bound holds for any subprojection cutting
only these output labels. Constants outside the
power allow the fixed endpoint contractions.
In particular there is no factor exponential in
the length from summing intermediate colors. If
$h=0$ then $E=0$.

At $u_0=\lfloor\beta^{5/8}\rfloor$ the bracket
in (4) is at most $C\beta^{-5/16}$.
Above it, for output maximum exactly $u$ let
$Q_u$ be that projection. For any projection $Q$
and $0<s\le1$,

$$
 \|\rho^s Q\|_{1/s}
                 \le(\operatorname{Tr}\rho Q)^{\min(s,1/2)} .        \tag{5}
$$

For $s\le1/2$ use the eigenvectors of $Q\rho^{2s}Q$
on the range, raising the diagonal expectations to
$1/(2s)$ and using scalar Jensen. For $s\ge1/2$
remove $\rho^{s-1/2}$ by Hölder. Thus by
all periods (1) and a union over at most $h$ links,

$$
 \|\rho^{a/N} Q_u\|_{N/a}
 \le C_\theta(1+h)e^{-c_\theta u\log(1+u/\beta)} .                   \tag{6}
$$

The logarithm of the power in (4) is bounded by
$C h\log(1+u/\beta)$ for $u>u_0$ at large $\beta$.
Absorb it in half the exponent of (6) since
$h/u\le\beta^{-9/16}$ there. Through $u=\beta$
the remaining exponent is bounded above by
$-c_\theta u^2/\beta$ and starts below
$-c'_\theta\beta^{1/4}$. Beyond $\beta$ it is at most
$-c'_\theta u$. Summing the products of (4) and
(6) therefore costs less than any fixed inverse
power for large $\beta$. For bounded $\beta$ the
same tail summation with bounded $h$ is finite.
The low projection uses $\|\rho^{a/N}\|_{N/a}=1$.
This proves (1) including convergence of the
projected rows in Schatten norm.

## 3. From one-slice errors to the word

By [static iteration (2)](../joint65_20261211/wilson_static_iteration_dec12.md)
**13695565944a7c3bd656ff0c3a56404f2e8fcb4a**,
$\|G_R\|_{2N}\le C_\epsilon t^{1/2}\beta^\epsilon$,
with cost exactly $t^{1/2}$ when neutral. The polar
decomposition of $G$ identifies
$T^a L B Y L=T^a G^\dagger H G_R$.
Both $G,G^\dagger$ are injective on the physical
spaces at fixed cutoff, with dense range, so the
left product through $H$ has $1/\sigma$ norm

$$
                 t^{a+1/2}\|(\rho')^\sigma H\|_{1/\sigma} .
$$

For $\sigma\le1/2$ use the eigenvectors of
$D^{-2}H^\dagger(\rho')^{2\sigma} H$.
The image of each unit vector by $H/D$ has
norm at most one. Add the missing mass at zero
in scalar Jensen. Summing as in (5) gives

$$
      \|(\rho')^\sigma H\|_{1/\sigma}^{1/\sigma}
                         \le D^{1/\sigma-2} b^2 .
$$

For $\sigma\ge1/2$ use Hölder against the square
norm at $1/2$. Now $\sigma+1/(2N)=(a+1)/N$,
proving (2).

In particular for the next joint slice $C_2$ of
the uncollapsed trace, and an incoming multiplication
$X$ as in (1), one can make the following step,

$$
 \begin{aligned}
 T^a L B X K C_2 L
   &= T^{a+1} L X C_2 L+T^{a+1}E L C_2 L,\\
       B^{-1}X C_2&=(F^{-1}X F)(B^{-1}C_2).                         \tag{7}
 \end{aligned}
$$

The equality is first on harmonics with the indicated
neutral output and full intermediate contraction. In
fact $L X L^{-1}+E=L^{-1}X L$ there. The bounded
extensions in (1), smoothing by $L$ and fixed-cutoff
boundedness of $C_2$ give the equality after contraction.
Equivalently verify the identity through the factor
$K$ on harmonics and extend that bounded equality
before applying $C_2 L$. Project only on the simultaneous
invariants at a cut carrying static indices. The
projected identity follows because $L$ commutes
with the projections and the assembled maps intertwine.

Suppose every remaining marked slice is a joint
coherent insertion of fixed-degree **unscaled**
local polynomials and only boundedly many such
slices and charged gaps remain. This includes
$C_2=B$ with the prescribed static identity when
appropriate. Its factor $L C_2 L$ has $N$ norm
at most $C_\epsilon t\beta^\epsilon$ by the
[joint rows (5)–(6)](../joint65_20261211/wilson_sheet_contacts_dec12.md)
**dd8f6241c361890f95cbfe325402554f88dc5fd8**
and static iteration. An unmarked neutral factor
costs exactly $t$. In the error of (7) apply
(1) with $a+1$ in place of $a$, using the same
proof through $a+1=N-1$. The reciprocal indices
are $(a+1)/N$ followed by $1/N$ for $C_2$ and
each of the remaining $N-a-2$ slices. Hölder
therefore gives a normalized trace error at most
$C_{\theta,\epsilon}\beta^{-1/4+\epsilon}$ per
unit path term, by distributing $\epsilon$ over
the bounded list. The first line now allows a
replacement of the multiplication in the second
line with the one-slice cost (2), applied with
$a+1$, also valid up to $a+1=N-1$.
No estimate in (1)–(2) requires a long gap on the
right or a power of a charged transfer of length
comparable to $N$.

[Exact checks](check_wilson_path_steps_dec13.py)
test the growing products, adjoint orders, thermal
exponents and the kinetic replacement.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
