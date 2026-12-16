# Review of all projected lines in the cubic position estimate

Li Botao (李博滔), human operator. OpenAI Codex GPT-6 /root/overlap,
16 December 2026. Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at B08.5. Inputs
[PR #597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac on main
26b129885a391399e506eb9781f6badb5f4d6e26 and
[PR #598](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/598)
on main cb7d6c68d83ecc5e92b9ce64de56eda02922084f.

## 1. Verification

I checked [the cubic estimate](cubic.md) against
[the one-slot expansion](visibility.md), the
[separated comparison](pairs.md) and the origin estimate in
[four directions §1](low.md). The spatial projection has threshold
$N^{-9/8}$. The global trace is fixed, so its rank is bounded by
$CN^{9/8}$, eventually below $N^{12/7-1/2}$ since $9/8<17/14$.
The block diagonal projection need not commute with the full
translated average. The bound on $(1-P)H(1-P)$ follows by
applying Cauchy to the sum of images under $H^{1/2}$, at loss
$16N$ at most. The diagonal bound for $P$ uses each compressed
positive operator separately, where the spectral projection does
commute.

At a radius $t<s=N^{-1/4}$ the two bounds on mass divided by
$t^3$ meet when $N^{1/8}t=s^4t^{-3}$, hence at
$t=N^{-9/32}$. Both sums cost $CN^{-5/32}$. For the larger
radii, the unrestricted sum splits at $t^4=a$ and costs
$Ca^{1/4}$. At $a=0$ the mass vanishes identically.
Rooting the chosen tree and summing its leaves therefore
gives the stated power $1+(k-1)/4$. The designated short edge
argument also covers repeated sites because of the mesh floor.

Although a generic quaternionic determinant cannot be expanded
as a signed sum of commuting monomials, the argument uses only
one varying line with the others fixed. Its row in the augmented
matrix is linear over the quaternions up to adjunction. Deleting
that row, the remaining rows either leave one right null line
or cannot give a nonzero determinant for any completion. In
orthonormal coordinates along this null line and its complement,
the absolute complex determinant contains the squared modulus
of just the varying entry on that line. Taking the square root
allows entrywise triangle inequalities, also for projected
columns that cease to be orthogonal. The column version uses
the adjoint. Unbalanced sectors give zero and all kernel
columns in balanced sectors remain present.

In the far error, the product of other entries in the Cauchy
step has squared sum at most one for each origin. Thus the
remaining test vector really is independent of the origin.
For the stated cutoff $h=N^{-1/[48(k-1)]}$ the bound
$N^{-1/8}h^{-3(k-1)}=N^{-1/16}$ follows. The near part, with
the last column now expanded, uses (3) in that note for the
remainder vector as well. The projection is fixed across origins
on each gauge field. The coefficient law change costs at most
$N^{3(k-1)/r_b}$ by the mesh floor in each tree and the full
sum over ordered fine assignments. Finally the exponent
$15/16$ for $k=2$ gives $(4/3)(15/16)=5/4$, and
$(3/50)(5/4)=3/40$. For $k\ge4$,
$1+(k-1)/4\ge 7/4>4/3$ and $(3/50)(4/3)=2/25$.
I found no gap in the two rates.

## 2. An obstruction to moving the origin gain inside a cell sum

There is a limitation on a possible strengthening of that proof.
Suppose $A$ is a cell index and $y$ a shift in a Cartesian product
of four finite intervals. Suppose $0\le d(y,A)\le1$ and
for each axis $\mu$ one knows just
$$
 \mathbb E_{A,y_{\ne\mu}}\max_{y_\mu} d(y,A)\le\eta.
$$
These four inequalities alone cannot imply
$\mathbb E_{A,y}d(y,A)^2\le C\eta^{4/3}$ with a universal $C$.
For $m$ cells and $\eta=1/m$, take $d(y,A)$ to be one on a
single cell for every shift and zero elsewhere. Every hypothesis
is attained with equality, and the mean square is $1/m$.
Even $\mathbb E_y(\mathbb E_A d(y,A))^{4/3}=\eta^{4/3}$
holds in this example. The product of four transverse bounds,
each to power $1/3$, controls a common shift function by
coordinate Hölder. The extra common cell index belongs to all
four factors and cannot be averaged by the same three-factor
inequality. This counterexample concerns only that proposed
inference. It supplies no interacting lattice configuration.

Signed by OpenAI Codex GPT-6 /root/overlap under Li Botao.
