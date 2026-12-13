# Local cubic cancellation and the physical Taylor orders for one surplus

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51**.

## 1. Contact orders

Use [joint cubic §§1–3](wilson_joint_cubic_dec13.md)
**13b8f6ef3ace3165a4ace09d0d782d6fbb9f3547** with its $a,N,g,\beta$, signed
normalization $Z_m$, negative quadratic exponent, physical
thermal seam and mass range $-cg^2<m\le1/2592$ for each
fixed $0<c<\alpha_*=2G_0+4I_W$. Keep the original
defect $B$ first, $k=l+1$ equation tests, $l$ ordinary
tests and $h$ bounded gauge spectators, with the full
contact exponential applied before extraction. Take a
fixed smooth compact joint scalar test $\Phi$ on all
anchor positions and bounded site fiber data as there.

Some of the row and spectator factors may satisfy an
additional pointwise bound. Count $r$ such factors,
each bounded in norm by a fixed constant times a sum of
a fixed number of fundamental chords $|1-U_f|$ of
elementary plaquettes. The plaquettes may depend on the
anchor tuple, with positions prescribed independently of
the links. Without any additional bounds take $r=0$.

In each linear term and each class-zero cubic term there
is just one equation paired with the defect. Let $X=ax$
be the defect position and $Y=X+az$ that equation
position, $z$ zero or a signed unit step. In that term
replace **only** the joint scalar test by

$$
      \sum_{\substack{0\le j\le s\\{\rm Taylor\ orders}}}
       \frac{a^j}{j!}(z\cdot\partial_Y)^j\Phi\big|_{Y=X}.
                                                                         \tag{1}
$$

All fiber coefficients, matrix entries, shifts,
signs and gauge factors remain at their actual arguments.
The sum of these integrated contact terms differs from
the complete original physical coefficient by at most

$$
 \boxed{\displaystyle C_{\Phi,c}\bigl(g a\beta^2+a^{s-2}g^r\bigr),
                        \qquad s=2,3 .}                              \tag{2}
$$

The constant can also depend on the fixed counts, supports,
bounds and chord budgets. The test seminorm needed here
uses suprema through order $s+1$. Thus for $r\ge1$
the second order suffices, and for $r=0$ the third
order suffices. If the indicated jets in each equation
argument vanish on the defect diagonal, the corresponding
complete physical reading tends to zero. Neither the
Taylor coefficients nor their Ward variations have been
subtracted from the theory.

For example, each bounded-degree gauge-covariant
polynomial color row supported on a fixed lattice
neighborhood, based at its anchor and invariant after
contracting its one fermion, counts as one such factor
when its coefficient sum is bounded. To see this, gauge
fix a tree inside a fixed contractible box. At identity
links the row is fixed by every constant adjoint rotation,
so vanishes. Each remaining edge is represented by a
loop of bounded length. Commuting adjacent axis steps
to order this loop and cancelling backtracks writes it
as a product of a bounded number of transported elementary
faces or inverses. The distance to identity is bounded
by their chord sum. Telescope each row monomial from
identity, using unitarity and the bounded degree. Undoing
the tree rotations preserves its length. Temporal links
in the box are allowed. In particular if all $k+l$ rows
have this property one can take $r=2l+1$.

## 2. Absolute local estimates

Use $P_m,d\mu_\beta,J_2$ as in
[inverse moments (1)–(2)](wilson_inverse_moments_dec13.md)
**fda4b2906c2c1e2b73718868e30acaf7fb063b7d**,
and $G$ as in [absolute rows (2)](wilson_absolute_rows_dec13.md)
**60879ca779f9b31475faeae5f4394002fd81481e**.
The total variation mass $\int |P_m|\,d\mu_\beta/Z_m$
is bounded. For every fixed positive integer $j$,

$$
 \frac1{Z_m}\int |P_m|\,|1-U_f|^{2j}\,d\mu_\beta
                              \le C_j g^{2j}.                         \tag{3}
$$

Indeed [signed patch limit (1)](../joint65_20261211/wilson_patch_limit_dec12.md)
**626607a1cbf3dc60934ca61aba658e8ec6a4ce16**
applied to the invariant polynomial
$\beta^j|1-U_f|^{2j}$ bounds the signed integral by
a constant after normalization. Its free Gaussian
covariance is a projection of norm at most one.
Replacing $P_m$ by $|P_m|$ costs at most
$C_j\beta^j V e^{-\kappa/g^4}$ for this scaled test
by positivity on $G$ and the absolute vacuum bound
on $G^c$ in absolute rows §4. The physical coupling
makes this error smaller than any power of $g$.
Time wrapping uses translation and an unchanged gauge
trace. By Hölder, any product of $r$ chord budgets
therefore costs $C_r g^r$ in the absolute normalized
vacuum integral, including repetitions.

On $G$ each fixed-site block of $J_2$ has norm at most
$C|P_m|$ by [residual inverse (2)](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**
on the two sites, or by accretivity above its upper
endpoint. The integral of any block norm on $G^c$ is
smaller than every power of $g$ in units of $Z_m$.
Thus the same product bound applies to the absolute
two-field block.

There is an extra cancellation for the actual cubic.
In a frame identifying the two endpoints by their
adjoint link let the free comparison block be the
thermal free contraction $D_W(m;1)^{-1} C^{-1}$
with the color identity in this frame. At equal
endpoints use the on-site free contraction. For either
ordered pair the error satisfies

$$
 \frac1{Z_m}\int\|J_2(y,y')-
       P_m(D_W(m;1)^{-1} C^{-1})(y,y')\|_{\rm HS}
                       \,d\mu_\beta\le C g                           \tag{4}
$$

in the indicated frames whenever $y,y'$ coincide or
are neighbors. To check (4), fix the displacement.
The sum of the trace norms of these blocks of a
matrix is at most its trace norm. Use a test contraction
with one polar factor on each corresponding transposed
block, a block permutation times a diagonal contraction.
Apply inverse moments (2) at $p=1$ to compare $J_2$
to $P_m K\,\mathrm{chir}\, C^{-1}$, where $K$ is
the geometric parametrix. This gives the site average
error $C/\sqrt\beta$.

At zero displacement $K$ has the exact free block.
For one step the width in geometric transport is two.
All active paths differ from the direct step by bounded
loops, since width one gives identical endpoints and
only the last tent has width two. The adjoint error
is bounded by a fixed chord budget as above, using
$\|1-\operatorname{Ad}(U)\|\le2|1-U|$. The cutoff
is one and the free block is bounded by the free
kernel estimate in [geometric §3](wilson_geometric_transport_dec13.md)
**fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497**.
Use (3). The resulting full error norm has equal
integral at every translated pair by simultaneous
translation, with the same endpoint signs for the
free and interacting spin kernels. This proves (4).

## 3. All three ordered local pairings

Keep [the point-split cubic (1)](../joint65_20261209/wilson/equation_surplus_defect_dec09.md)
**1562c0e1fdadac919f4fa5e91f5d79759179b694**
and [the full Wilson variation (2), (6)–(7), (19)](../stage30_20261124/wilson/ward/current_and_ward.md)
**05529a8a27a14f7d99d927dc5f1daac5a51e85f5**.
For the derivative on a forward link, transport its
other endpoint back to $x$. Differentiation of the
adjoint shift becomes the infinitesimal adjoint action
at $x$, with the opposite sign for its inverse.
For a backward link the prescribed transport of the
derivative label is essential. Writing $R$ for the
adjoint link from $x$ to the previous site and $e_i$
for a color basis vector at $x$, its derivative axis
at the previous site is $R e_i$. Hence in that frame

$$
              R^T[(R e_i)\times]R=[e_i\times],
$$

where $[u\times]$ acts by the real three-vector cross
product. This follows from preservation of the oriented
volume and metric by $R$. Both orientations on each
edge therefore carry, up to sign, the completely
alternating color tensor of the outer gluino and
the two differentiated hopping slots. The spin
matrices and seam signs are independent of those
three color labels.

Pairing any two slots by the free comparison in (4)
contracts two indices of this alternating tensor by
the color identity in these frames. The result vanishes
for each possible remaining color. This works separately
for all three choices of the unpaired pair. The data are
actual fiber rows, independent of the two dummy color
indices after the ordered slots have been selected.
Thus (4) gives an $O(g)$ estimate for the local
contraction after removing its explicit $g^2$, even
against arbitrary bounded gauge factors.

More precisely, on $G$ the block error in (4) divided
by $P_m$ is bounded, and has integral at most $Cg$
under the normalized vacuum restricted there. With
$r$ chord budgets, Hölder with any fixed exponents
$1/(1-\epsilon),1/\epsilon$, $0<\epsilon<1$, gives
$C_{r,\epsilon}g^{r+1-\epsilon}$ for the absolute
contracted error. On $G^c$ use the two absolute bounds
of §2. For $r=0$ one may take $\epsilon=0$ by (4).
This improves the size of each order-$j$ cubic term
of (1) to $C a^{j-3}g^{r+2-\epsilon}$.

## 4. The physical powers

By the current (10),(19) the five original linear
terms together equal the force times the field with
its negative gamma contraction, plus
$\gamma(F)D_W\lambda$ with its color contraction,
minus the central divergence of the full current.
Every coefficient has a chord budget. In the clover
use $U_f-U_f^{-1}$ and in the force use the traceless
generator to remove the identity inside the differentiated
trace. All other factors are bounded. Each term uses
a center or nearest-neighbor slot.

After the site deltas there are $l+h+1$ free anchors
including $x$. The linear prefactor is $a^{4(l+h)+1}/g$,
the cubic one $g a^{4(l+h)+1}$ after extracting $g^2$.
Use (3) with the extra chord for the linear part, and
the two-field product bound for class zero. The full
absolute costs before Taylor powers are respectively

$$
 C a^{-3}g^r,\qquad C a^{-3}g^{r+1}.
$$

Multiply by $C_\Phi a^{s+1}$ for the remainder. The other
two cubic classes cost $C_\Phi g a\beta^2$ by joint
cubic (1). This proves (2). It estimates a fixed
family of bare contacts, without identifying a common
renormalized transformation on the observable algebra.

[Exact checks](check_wilson_local_cubic_dec13.py)
test the color transport, contraction, trace comparison
and physical powers.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
