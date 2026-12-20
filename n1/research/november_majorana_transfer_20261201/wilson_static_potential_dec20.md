# The electric potential of a finite static cluster at order $1/\beta$

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4cc6811a73ec4b481b9fa2ce27d9e199f4e9358e**.

## 1. Allow a bounded deficit in one parity pattern

Use the signed Wilson–Majorana law, kinetic and spatial cuts,
$N,h=1/\beta,\tau_l$ and local coordinates of
[static maxima §1](wilson_static_maxima_dec20.md).
Keep the bounded input spin cap, the compact mass interval
in $(-1,\infty)$ and compact positive range of $\beta/\log N$.
We use the [current](wilson_static_current_dec20.md) and
[flow calculation](wilson_static_flow_dec20.md) as of
**456fd9711536fe368fef3ec41b08e86a5aa13780**.
Here **only** the competitor comparison is changed.
Require in balls of radii tending to infinity, at one fixed
constant $B_0\ge0$,
$$
     \tau_{l'}\le e^{B_0 h}\tau_l,\qquad \tau_l>0,                    \tag{1}
$$
for every modification preserving all site parities, with
unbounded output spins. The exponent in (1) need not be $o(h)$.
The magnetic and Fock estimates for general capped input apply.
In particular the local term with $J_{\rm F}$ tends to zero
by [charge (2)](wilson_cube_charge_dec20.md).

After extraction suppose the occupied sites of the limiting
list in $\mathbb Z^3$ form a finite set $S$. This only restricts
the limit at fixed displacements. For $x,y\in S$ let
$$
 a_{xy}=\lim\operatorname{Re}\langle
      (\operatorname{Ad}(U_{y\leftarrow x})J_x)\cdot J_y\rangle_k ,
         \qquad a_{xx}=C_{l_x},\quad C_j=j(j+2)/4 .
$$
Use the kinetic cut, adjoint metric and the transport of
flow §2. Take a common subsequence of all local readings,
as justified below. For every $x\in S$ the directed current
of flow §2 still has a potential $V_x$, normalized at $x$.
With $R$ the unit-flow resistance in flow (5), it is exactly
$$
 \boxed{\displaystyle V_x(z)=-\frac12
         \sum_{y\in S\ {\rm sites}}a_{xy}[R(y,z)-R(y,x)] .}         \tag{2}
$$
In particular no field at infinity is to be chosen in (2).

## 2. Continuity of the unscaled current at this deficit

We give the changes to the estimates, including the issue
that a charge-changing trial below need not preserve parity.
Use $t_N=\exp((B_0+1)h)$ in static maxima (2). For columns
whose scalar link coefficients are invariant under all central
site transformations, the right side is now
$C\beta^C\exp(-Nh)$ after increasing the constant for
fixed powers of $r=\lambda_i/\lambda_j$. The output trace
comparison uses a finite sum even when a fixed matrix on
the static factors is present. Site centers act by scalars
on these irreducible input factors, and the matrix is
conjugated in its orbit. The same argument works for
equivariant changes with the same parities.

The large even auxiliary spin of static maxima §2 has
the same bounded number of fusion terms because the input
cap is unchanged. The upper bound there becomes
$C^{1/N}e^{B_0 h}\le C'$. Hence all scaled electric moments
in static maxima (3) are bounded, uniformly at every fixed
displacement eventually inside the balls with its neighbors.
Its expansion (4) is a finite-band estimate on the input.
It therefore holds for **any** fixed polynomial multiplication
on the links and static slots, even one changing the parities,
also with fixed right words in $\sqrt h D_i$.

There is also an independent output-tail estimate for
every fundamental trial used in §4. For clarity, let $R'$
be its **entire** output before the final spin decomposition,
including the unchanged exterior. It has bounded cap and
differs in parity exactly at $x,y$. For a simple path of
fixed length $d$ joining these sites, use
[static distance (3)](wilson_static_distance_dec20.md)
on $R'$ itself. Appending two more fundamentals restores
the input parities. If $R'$ is nonzero,
$$
   e^{-Cdh}\tau_{R'}
       \le \tau_{R'\otimes{\bf2}_x\otimes{\bf2}_y}
       \le C_3^{1/N}e^{B_0h}\tau_l .
$$
Indeed after fusion at the two endpoints every summand is
a competitor in (1), and the number counted with multiplicity
is bounded by the cap. A zero output satisfies the resulting
upper bound trivially. This argument takes no lower comparison
from the potential theorem. Static distance (3) at the input
main uses the previously proved path estimate with bounded
spectators and the two-adjoint $o(1)$ comparison.
Consequently for the spatial entries of any fixed trial
$B_1$ into $R'$ and fixed $a\ge0$,
$$
 \begin{aligned}
 \sum_{\substack{i,j\ {\rm states}\\r>\exp((B_0+Cd+1)h)}}
    w_j r^a |(B_1)_{ij}|^2
   &\le e^{(a-N)(B_0+Cd+1)h}
        (\tau_{R'}/\tau_l)^N\|B_1\|^2\\
   &\le C_{B_1,a,d} e^{-Nh}.
 \end{aligned}
$$
Use $w_jr^N=\lambda_i^N/Z_l^{\rm stat}$ and the row
square bound. This applies also to each projected channel.
The threshold here belongs to the two-end comparison.
It is **not** the same-parity threshold $t_N$ above.
In particular even after division by $h$ an upper tail
can be discarded with this larger threshold. In the
calculation below the full two-end form keeps all ratios.

For the two columns in [reality (1)–(4)](wilson_static_reality_dec20.md)
retain the center restriction. On $r\le t_N$ the cost in
the recurrences of replacing $r$ by $\min(r,1)$ is $O(h)$
times the bounded column norms. The complementary tails
are controlled as above. The recurrence passes unchanged
to each fixed power of the Hessian. More explicitly its
coefficients have bounded range and absolute column sums,
so for a fixed vector the sum of the sup norms of the
coefficients of its $j$th iterate is bounded by $C_1 C_2^j$.
The limit norms of individual electric columns are uniformly
bounded by the preceding moments. Thus the same geometric
bound holds on the Gram limit. The spectral division off the
zero kernel and real polynomial approximation in reality §2
apply without a new domain assumption. No $1/h$ multiplies
the clipped recurrence error.

Use $A$ for a polynomial multiplication. The two changes
of centering give the exact identity of current §1
$$
 \mathcal D(A,A)=h^{-1}
       \langle(V(A)-W(A))^\dagger W(A)\rangle_k .
$$
This identity and its expansion in current (2) also hold
for parity-changing multiplications. Indeed they use only
the two unrestricted bases and the preceding input estimates.
In fixed columns the norms of $[\mathcal C,A]$ and
$[\mathcal C,[\mathcal C,A]]$ are $O(h^{-1/2})$ and
$O(h^{-1})$ by the commutator product rule. The equal
second-order terms cancel in $V-W$. Their product with
the leading difference after division by $h$ costs
$O(\sqrt h)$. The remaining $o(h)$ errors cost $o(1)$.
For a finite path combination the same estimates hold
for its sum. Equivalently bound each mixed error by
Cauchy–Schwarz times the product of its two fixed absolute
coefficients and sum. There is no growing path support
in this step.

For real center-invariant $f,g$ and a fixed positive
static matrix $C$ the imaginary-part identity of current (3)
is unchanged by the preceding reality result.
The positivity argument now uses the form
$$
 \mathcal D_C(f,g)+(B_0+2)\langle f C g\rangle_s
$$
on the spatial cut. The coefficient of the spatial entries
is nonnegative on $r\le t_N$ for all large $N$ since
$(t_N-1)/h\to B_0+1$. Above $t_N$ the error tends to
zero even after division by $h$. Thus its limiting Gram
matrices are positive. The added term for real $f,g$
is real. The diagonal upper bound is
$$
  \|C\|\left[2\sum_{i\ {\rm bond\ directions}}
                     \langle |D_i f|^2\rangle_k
                         +(B_0+2)\langle f^2\rangle_s\right]+o(1).
$$
For the force polynomials $g_n$ of current §3 the two
column identities on $r\le t_N$ and the vanishing imaginary
part continue to hold. In the product with $X(q)$,
$\min(r,1)-r$ there has modulus $O(h)$ and the two
$X$ columns are bounded. If $g$ vanishes on pure gauges,
so does $g-g_n$ for each $n$, and the extra spatial square
vanishes in the cutoff limit by [flatness (4)](wilson_cube_flatness_dec20.md).
The kinetic gradient square then tends to zero with $n$
by current (5). Cauchy–Schwarz in the shifted form proves
current (4) and the adjoint-coordinate decomposition proves
current (6) for center-invariant coefficients. It also bounds
the currents for each fixed test. Subsequence extraction on
the countable coordinate words and static matrix units
therefore suffices. For the exact derivatives in current §4
one still uses the **unshifted** imaginary part with the
constant column, whose entries have $r=1$.

## 3. Harmonic ambiguity

All transported coefficients of flow §2 are center-invariant.
The loop there is closed, including for an odd label at $x$.
Thus the argument giving the gradient, the Gauss identity
and path independence applies. In particular
$$
     \sum_{e:\,v\to w\ {\rm bonds}}[V_x(w)-V_x(v)]
       =\begin{cases}-a_{xv}&v\in S,\\0&v\notin S.\end{cases}        \tag{3}
$$
To bound this potential below even for a fundamental input,
append a moving **adjoint** at $x$ while keeping the same
doubled spin $k=l_x>0$ there. In the orthonormal real
adjoint frame the isometry $A$ sends $\xi$ to the three
components $J_x^i\xi/\sqrt{C_k}$. Equivariance follows by
the adjoint transformation of $J_x$. For the moving
generator $S_{\rm mov}^j$ with entries $-\mathrm i\epsilon_{jin}$,
$$
 A^\dagger S_{\rm mov}^j A
 =\frac{-\mathrm i}{2C_k}
  \sum_{i,n\ {\rm adjoint\ metric}}\epsilon_{jin}[J_x^i,J_x^n]
 =J_x^j/C_k.
$$

Transport by any fixed real path combination from $x$ to
$z$ with coefficients summing to one as in flow §3.
Denote the resulting multiplication by $B_1$, its signed
bond weights by $a_e$, and its full output tensor by $R'$
(including all channels). The spatial square
$u=\|B_1\|_{l,s}^2$ tends to one by local flatness.
The entrywise Hölder bound of [separation §2](wilson_static_separation_dec20.md)
gives the exact inequality
$$
 \frac{\tau_{R'}}{\tau_l}
     \ge \frac{u-h\mathcal D(B_1,B_1)}
                 {(1-1/N)u+\|B_1\|^2/N} .                           \tag{4}
$$
Indeed the numerator is the spatial square with an extra
factor $r$ in each entry and the denominator uses the
arithmetic mean bound. For a zero output both sides vanish
when the displayed denominator is positive. By (1),
$\tau_{R'}/\tau_l\le3^{1/N} e^{B_0h}$, since adding the
adjoint preserves parities and has at most three channels.
It follows that $\liminf\mathcal D(B_1,B_1)\ge-B_0$.
On the other hand the pure-gauge gradients of flow (3)
with this isometry give
$$
 \limsup\mathcal D(B_1,B_1)
        \le4\sum_{e\ {\rm positive\ bonds}}a_e^2+4 V_x(z)/C_k .
$$
Minimize over the finite flows **after** the cutoff limit.
$R(x,z)$ is bounded uniformly in $z$, since (5) of flow
has numerator at most four and the inverse squared lattice
gradient is integrable in three dimensions. We obtain
$V_x(z)\ge-C_k(B_0/4+R(x,z))$ for all $z$.

The right side of (2) is bounded, vanishes at $x$ and
has the same difference sum (3) by flow §4. Their difference
is harmonic and bounded below. Here is a proof that it
is constant. Add a constant to obtain a strictly positive
harmonic function, then normalize at the origin to one.
Nonnegative harmonic functions with this normalization
form a pointwise compact convex set since the neighbor
ratio is at most six and every vertex is at finite distance.
Every extreme element is constant. In fact its translate
by any unit step is nonnegative and bounded by six times
the element, so by decomposing into one sixth of the
translate and the nonnegative remainder, then normalizing
at zero, the translate must be a scalar multiple. A
nonnegative harmonic function zero at the origin vanishes
everywhere, covering the zero-remainder case. The two
multipliers in opposite directions are reciprocal, and
all six sum to six. Each reciprocal pair sums to at least
two, hence all are one. To attain a maximum or minimum at
a given vertex by an extreme element, restrict to that
closed face and successively maximize evaluations along
an enumeration of the lattice. Compactness gives a point
in every successive face, unique since all coordinates
are fixed, and extreme by the face property. Thus all
evaluations are identically one. Undo the shift and the
normalization and evaluate at $x$ to conclude (2).

## 4. A fundamental changing two site parities

Suppose the input has a spin $k/2$ at $x$ and split off
one fundamental by the symmetric inclusion of flow §3.
Transport it to $y\ne x$, with all output channels kept.
Although a path multiplier may change sign under site
centers, the sign is the same for every path and every
derivative. Thus the coefficients in the current term of
its square are center-invariant. By §2, flow (3) and (4)
above, minimizing as in §3 gives
$$
 \boxed{\displaystyle
  \liminf\frac1h\log\frac{\tau_{R'}}{\tau_l}
         \ge-2 C_1 R(x,y)-(4/k)V_x(y) .}                            \tag{5}
$$
To see the order explicitly, for each fixed trial
$\limsup\mathcal D$ is bounded above by the corresponding
gradient and current cost. Replace $\mathcal D$ in (4)
by that upper bound plus any fixed positive tolerance
for large $N$. Since $u\to1$ and $1/N=o(h)$, taking
the logarithm gives the asserted lower comparison for
the trial, with no requirement on the rate at which
$u\to1$. The infimum of the gradient cost gives (5).
No comparison between different parities is assumed.
The direct bound of §2 at the larger threshold would
also suffice to remove the upper tail from this form.

Here are the three comparisons used in
[the parity traces](wilson_static_parities_dec20.md).
Use $R=R(x,y)$ just in the following table. A new pair
on empty sites is created by appending a normalized
singlet at $x$ and moving one slot to $y$. Its generator
compression vanishes. For the other rows use (2),(5).

| limiting occupied sites | operation | lower bound on the left side of (5) |
|---|---|---|
| none | create the pair | $-3R/2$ |
| one adjoint at $x$ | split into two fundamentals | $R/2$ |
| fundamentals at $x,y$ | fuse at $y$ | $-2a_{xy}R\ge-R/2$ |

In the second row $V_x(y)=-C_2 R/2=-R$.
In the third it is $-(C_1-a_{xy})R/2$, and the two
eigenvalues of the aligned spin product are $-3/4,1/4$.
In all rows the input may carry additional charges escaping
every fixed neighborhood.

The [exact checks](check_wilson_static_potential_dec20.py)
test the moving adjoint, the center signs, the clipped
coefficient, the harmonic difference and the three costs.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
