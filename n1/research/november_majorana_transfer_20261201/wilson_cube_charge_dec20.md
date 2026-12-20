# Static color and the full Wilson fermion on a prescribed slice

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4cc6811a73ec4b481b9fa2ce27d9e199f4e9358e**.

Use the signed Wilson law, original time and spin structures,
$S,F,S(U),S_0,\Psi$ and $R$ of
[occupation (1)–(4)](wilson_cube_occupation_dec20.md) at
**139749b7feffccb2b77d2f6c84d82f4980908e18**. The local cap on
doubled spectator spin is fixed. The positions and number of
sites carrying **static spectator spins** may depend arbitrarily
on $N$. Independently, the number $b$ of inserted fermion
coordinates below is fixed. Only those coordinates enter the
selection of the tree cubes.

## 1. Fixed ordered products on a slice

For any fixed number $b$ of site coordinates at arbitrary
locations one can choose a common frame in which the following
holds on the spatial and kinetic cuts. Use their framed
probabilities $\omega=\omega_s,\omega_k$ and allow a multiplication
$X$ on the links and the entire spectator tensor of norm at most
one, acting trivially on Fock space. For $A$ the ordered product
of the indicated entries of $\Psi$, each conjugated by $F$
to its own fixed real power, let $A_0$ use $F_0$ at identity
links. Use the full free thermal state $\omega_0$ with density
$F_0^N/\operatorname{Tr} F_0^N$. Then
$$
 \boxed{\displaystyle
     |\omega(X A)-\omega(X)\omega_0(A_0)|\le C_b R^{-1}.}            \tag{1}
$$
The constant may depend on the powers, mass interval and
fixed parameter bounds. The same frame works for sums of
products on the selected sites with bounded total absolute
coefficients. The multiplication may read the original links
before the frame change, with its static matrix rotated into
the chosen frame. For a
joint original slice reading in the spatial state use the
whole coherent map of
[the source theorem (8)–(10)](signed_pressure_dec12_inputs/source_transfer_theorem.md)
and [the metric (2)–(5)](../team_20261124/c14/canonical_source_metric_20261125/proof.md).
Move annihilation parts before creation parts with their
Grassmann signs. Apply the conjugations $F^{-1/2}c F^{1/2}$
and $F^{1/2}c^\dagger F^{-1/2}$ respectively in this order.
Thus all coincidence terms of the original Majorana rows
are included. No new field normalization occurs.

Here is the choice of frames for nonlocal tuples. Use the
cyclic maximum distance between sites. Choose a number $L$
among
$$
       L=R(20b)^i,\qquad i=0,\ldots,b^2,
$$
such that no pair distance belongs to $(L,20bL]$. There are
fewer pairs than intervals. Group sites by paths of distances
at most $L$. Each group has diameter at most $bL$, and every
intergroup distance exceeds $20bL$. At one site of each group
take the coordinate tree in the cube of radius $4bL$. These
cubes are disjoint for large $N$ and their radii are fixed
integer multiples of $R$ from a finite set. Use all the resulting
frame rotations together, identity elsewhere.

For each selected row, (4) of occupation still applies in this
frame. Its internal link argument takes place entirely within
the corresponding cube and the exterior estimate was uniform
in all remaining links. For (1) of occupation the proof tests
only rows at distances at most $R$ from the given coordinate
after truncation in §3 there. Each is internal, with the same
single adjoint at that cube's root. Truncation outside this
support uses the canonical operator norm for arbitrary frames.
Thus occupation (1) applies simultaneously. The three-color
sum in that proof includes every single color.

Replace the conjugation matrices by their free values using
occupation (4) on the respective cuts. In a telescoping term
the other factors have uniformly bounded operator norm by the
linear canonical anticommutator. The cost is $C_b R^{-4}$.
In the remaining product split the leftmost row into $b_1$
and $(b'_1)^\dagger$ as in occupation (1). The latter at
the left end costs $C_b/R$ by Cauchy–Schwarz with $b'_1$
on the bra, moving $X$ past this row. Move $b_1$ to the right
end by anticommutation. The remaining end term costs the same.
Each scalar anticommutator with a row to its right is its
ordered vacuum contraction, with sign $(-1)^{j-2}$ when
the second row was at position $j$. Repeat on each shortened
word. This gives $\omega(X)$ times the free vacuum reading
to accuracy $C_b/R$. The same argument in $\omega_0$ with
$X=1$ proves (1). It includes the zero-energy block.

## 2. The Gauss term at a fixed charge

Write $J_{\rm F}^i(x)$ for the Hermitian generator of the
canonical site action in any one of the three adjoint
directions. In the unrotated probability, on either cut,
$$
 \boxed{\displaystyle
    |\langle X J_{\rm F}^i(x)\rangle|\le C/R,\qquad
    |\langle J_{\rm F}(x)\cdot J_x\rangle|\le C_{D_0}/R,}             \tag{2}
$$
where $J_x$ acts on the static tensor there and the dot uses
the adjoint metric. Indeed take the tree rooted at $x$ so
the rotation there is identity. The spectator factor becomes
a multiplication of unchanged norm. The Fock generator is the
sum over the two spin components of the second quantization
of the adjoint generator, hence a bounded list of quadratic
words $c^\dagger J_{\rm A}^i c$. Its free reading is zero:
the global color-invariant free density has a scalar color
block, and the generator is traceless. This proves the first
inequality. Apply it to each static generator divided by
a common norm bound, giving the second. In particular this
also controls any transported linear combination with bounded
link-dependent coefficients.

For an irreducible list at $x$ of doubled spin $k\le D_0$,
split off $p$ fundamental slots, $1\le p\le k$, by the isometry
$A$ of [static sectors (2)](wilson_static_sectors_dec20.md).
For the moving generator $S_{\rm mov}$ compressed by $A$ and
the directed electric generators $J_e$ at $x$, the exact
Gauss sum on the kinetic cut gives
$$
 \left|\sum_{e:\,x\to y\ {\rm bonds}}
   \langle A^\dagger(J_e\cdot S_{\rm mov})A\rangle
                      +\frac{p(k+2)}4\right|\le C_{D_0}/R .          \tag{3}
$$
Use $A^\dagger S_{\rm mov} A=(p/k)J_x$ and the Casimir
$k(k+2)/4$. The sign is fixed by the original singlet
projection. This removes the possible fixed static contribution
of the Fock spin from the six-bond comparison. No conclusion
on a winding ratio follows from the Gauss sum alone.

The [exact checks](check_wilson_cube_charge_dec20.py) include
the frame separation, canonical signs and the compression
to the symmetric tensor.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
