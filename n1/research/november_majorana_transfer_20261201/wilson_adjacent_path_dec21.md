# A physical Wilson path with an insertion on the neighboring time slice

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
C18, D02 and E07. Operator Li Botao. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **d3529c68751f59cd7086b320c8e428fb224bf428**.

## 1. An estimate without a time-gap hypothesis

Use [the one-step formula (1)–(7)](wilson_adjacent_polynomial_dec21.md)
at **b8f14dc898c73b9f4e04be77892b9c2a38876fa3** with its
transfer, both sector conventions and the full signed $Z_1$.
In particular keep periodic gauge and spatial spin, antiperiodic
time, the original negative exponent and charge divisor, $N^4$,
$m\in J\Subset(-1,\infty)$ real and $\beta=4/g^2$ with
$\beta/\log N$ in a compact positive interval.

Take a straight spatial segment of length at least $\beta^2$
and at most $N$, at time $t$. Use its ordered product just once
in one fixed nontrivial irreducible representation, with either
orientation. On this slice allow the following additional factors,
all independent of its bonds.

* Take a fixed number of ordered gluino rows of spatial counting
  norm at most one, including all coincidences. The row coefficients
  can contain spatial transports, possibly different at every site,
  with each positive bond used at most a fixed number of times
  in either direction together on each path. The deterministic
  coefficient rows before transport have counting norm at most
  one. Fixed finite linear combinations are allowed.
* Allow a fixed number of further bounded representation entries
  on paths with the same repetition bound. All representations
  used in these factors and rows have fixed degrees.

Use at time $t+1$ **or** $t-1$ a fixed number of site gluino
components and spatial links in a fixed-radius neighborhood
of a site. Allow also fixed-degree temporal entries joining
the two slices there. Use a bounded number of such neighborhoods.
Require spatial graph distance at least $2\beta$ from the
selected segment to each neighborhood. All contracted words
must give the actual rectangular maps in (2) of the one-step
formula, with boundedly many static slots of bounded pairing
length. In particular one can transport a local adjoint from
the neighboring time, with an additional temporal fundamental
pair across an elementary bond. Numerical prefactors of a fixed
power of $\beta$ are allowed.

Then for some $c,C>0$ uniform in this class, with $I$ the
original ordered integral,
$$
               \boxed{|I[\mathcal O]|/Z_1\le C e^{-c\beta}.}        \tag{1}
$$
One may first take the small fixed degree and radius bounds,
then choose the constants. The positive power of $N^{-1}$
implicit here is unspecified. In particular (1) does not
erase an arbitrary power of the inverse spacing.

## 2. Angular derivatives of a thermal column

Use [the spatial lift (1),(3),(5)](wilson_thermal_lift_dec20.md)
at **a07b01aab1667d8b1ae3e366500b565050f3fda5**. With auxiliary
links $Y$ independent of the spatial coordinates $U$ of the
selected slice, use
$$
 W=\sqrt{v(U)w(U,Y)}\,\widetilde F(Y)^{1/2},
 \qquad
 \Phi_j=W Y_j/\sqrt{\lambda_j},\qquad
                 \sum_{j\ {\rm states}}w_j\|\Phi_j\|^2=1 .
$$
Here $Y_j$ are the kinetic images in the one-step formula and
$w_j$ its thermal probabilities. The norm includes both arrays
and all Fock components. Write $\|\cdot\|_{\rm th}$ for the
square root of the sum of squared column norms with weights $w_j$.
For any ordered list of $p\le\beta$ derivatives on arbitrary
spatial bonds, repetitions allowed, we claim
$$
       \left\|\frac{D_1}{\beta}\cdots
              \frac{D_p}{\beta}\Phi\right\|_{\rm th}
                      \le C^{p+1}.                                 \tag{2}
$$

First let the derivatives act only on $Y_j$. Keep the complete
three-component index of each derivative, adjoining $p$ adjoints
at the positive beginnings. Write $A$ for this column of
scaled derivative products, mapping sector $1$ to the resulting
sector $R'$. It commutes through $K$. In the kinetic column
norm of the neutral input,
$$
      \|A\|_{1,k}^2
       =\mathbb E_{1,k}
         \prod_{\alpha=1}^p
         \frac{l_{e_\alpha}(l_{e_\alpha}+2)}{4\beta^2}
       \le C^{2p+2}.                                                \tag{3}
$$
The product runs over the ordered derivative occurrences.
Contract the leftmost index first, obtaining the Casimir,
which commutes with all remaining derivatives. For the bound
use Hölder with exponent $p$ and the single-bond exponential
moment [all periods (1)](../joint65_20261211/wilson_all_periods_dec12.md)
at **4d01fefe00c6e817c8ac07ce44c0dd16299f33eb**.
Above $l=\beta$ the tail is at most $Ce^{-c l}$, so the
$2p$-th moment of $(l+1)/\beta$ costs at most
$C^{2p+1}(1+(2p)!/\beta^{2p})\le C'^{2p+1}$. The empty
list has norm one.

The output in this argument can have growing spin even at
one site. For $T_{R'}=G_{R'}^\dagger G_{R'}$ we need only
$$
     \left(\frac{\operatorname{Tr}_{R'} T_{R'}^N A A^\dagger}
                     {Z_1}\right)^{1/N}\le C^{p+1}.                \tag{4}
$$
For all used spins below $N^6$, the operator $A A^\dagger$
on their simultaneous harmonic subspace costs at most
$(C N^6)^{2p}$ by the Casimir estimate. The trace ratio to
power $1/N$ costs at most $C^p$ by
[critical products (1)](wilson_critical_products_dec21.md)
at **e1dc7adcd7354f623292858a175ddbafae19699e**.
All site parities are even. This uses the unrestricted list
bound, without a cap.

For larger labels one can use a much coarser estimate.
By [signed pressure (2)–(3)](wilson_signed_pressure_dec12.md),
blob **893f67f7d8ca929e450324d9ac63a467876355fd**,
$\|B\|\le e^{C N^3}$ and $Z_1\ge e^{-C\beta N^4}$.
The latter also follows from testing the constant spatial
function times the empty canonical state, since the magnetic
weight and the constant eigenvalue of each kinetic factor
are at least $e^{-C\beta N^3}$ in product. On the invariant
space
$$
             T_{R'}^N\le \|T_{R'}\|^{N-1} T_{R'}
                         \le e^{C N^4} K .
$$
In the trace against a positive operator commuting with the
label projections we can thus use the full trace of $K$
including $2^{6N^3}3^p$ from Fock and static slots.
Each bond convolution has trace $k_\beta(1)=1$, and the
tail of its trace at spin $l$ is at most $Ce^{-c l}$ for
$l\ge N^6$ by the adjacent ratios including the polynomial
multiplicity $(l+1)^2$. Summing on the maximum $u$ of the
used labels gives a contribution before the root bounded by
$$
       e^{C\beta N^4} 3^p p
         \sum_{u\ge N^6\ {\rm maximum\ labels}}
                   [C(1+u)]^{2p} e^{-c u}\le 1.
$$
This proves (4). Equations (3),(4) with the two-weight Hölder
calculation of one-step (7) bound the thermal norm of
$W A Y_j/\sqrt{\lambda_j}$ by $C^{p+1}$.

Finally $D^i\log\sqrt{v w}/\beta$ on any one bond is a fixed
bounded sum of entries of products of bounded degree. Only
incident faces and that auxiliary kernel occur. Expanding
successive product rules preserves the bound in (2). In
detail, at each step either a derivative reaches $Y_j$,
or a logarithmic derivative is inserted, or a factor in
one of at most $C p$ existing entries is differentiated.
The latter choices cost at most $C p/\beta$ in coefficient
sum since fundamental generator entries are bounded.
The factors $\widetilde F(Y)$ are unchanged. Multiplication
by any of the resulting scalar terms is bounded pointwise.
Together with (3)–(4) this proves (2) in the indicated
operator order.

## 3. The neighbor's full coherent multiplication

Order the slices with the neighbor on the right in (2) of
the one-step formula, taking the adjoint if necessary.
A neighboring coherent insertion, with all spin and ordering
signs kept, has the form $A B$. To see the dependence of
$A$ on the neighboring links, sort the lower and upper
components inside the **single** joint insertion. By
[joint compression (1)](wilson_joint_odd_blocks_dec14.md)
at **9876df4961a507eebdad50d4691c632cf7ab93f6** this yields
the signed product of annihilators on the left of $F$ and
creators on the right. The original field rescaling cancels
the coherent row factor. In moving $F$ past the creators
use the exact matrix of conjugation
[coherent integral (11)–(14)](signed_pressure_dec12_inputs/source_transfer_theorem.md),
blob **75324f1cb1179284b54652d2eb2dc8f16e2087a5**.
Its factors use only the finite spatial matrices $B_m$,
$A_{\rm can}$, their transposes or adjoints and $B_m^{-1}$.
The reversed adjoint word obeys the same bounds.
There are no inverses of the full spacetime Wilson operator.

Use the convergent expansion with $T_i$ the spatial adjoint shifts
$$
 B_m^{-1}=\frac1{4+m}\sum_{j\ge0\ {\rm Neumann\ orders}}
     \left[\frac{\sum_{i\ {\rm spatial\ axes}}(T_i+T_i^\dagger)}
                         {2(4+m)}\right]^j .
$$
The norm of the bracket is at most $3/(4+\min J)<1$.
Truncating each occurrence at $s$ gives an error $C e^{-c s}$
in the relative norm of the neighboring insertion. Indeed
each changed linear row has this counting norm error, and
the half conjugations by $F$ cost a bounded multiple of the
row norm, also on telescoping a fixed product. The bounded
temporal slot count then gives the same error in the signed
reading by critical products (1). Each truncation preserves
equivariance because the site matrices are covariant. The
truncated $A$ is a sum of the words of one-step §1, of degree
at most $C_0(s+1)$ and charge at most $C_0^{s+1}$ for a
fixed $C_0>1$. Expand the six choices at each step and the
bounded-size representation products, keeping the canonical
fermions in their given order. Their number in each word stays
bounded, independently of $s$. All bonds used are within
$C_0(s+1)$ steps of the given neighborhoods.

Take $r=\lfloor\theta\beta\rfloor$ as in one-step §1 and
$s=\lfloor\zeta\beta\rfloor$ with $\zeta$ sufficiently small
after $\theta$. For clarity, the constant $c$ in one-step (1)
may be fixed once $\theta$ and an admissible upper bound on
$d/\beta$ are chosen, also for smaller degrees. Choose
$C_0\zeta$ below half that upper bound and below $1/4$.
Taking $\zeta\log C_0<c/2$, we can replace $K A K^{-1}$
by its $P$ at additional cost $C e^{-c\beta/2}$.
All new angular derivatives have distance greater than one
from the segment. This leaves a sum of matrix elements on
one slice.

## 4. The two frequency projections

Use the spectral law of [the spatial path §§2,5](wilson_thermal_path_dec20.md)
at **2bcde819154a86d15390a706eab59620652c1d04** on precisely
the lifted columns $\Phi_j$. For the segment length $L$
and prefix circle with generator $D_X$ there, put
$P_0=\mathbf1_{\{|D_X|<L/2\}}$ on the full enlarged space.
By its estimate (6), uniformly in the circle direction,
$$
 \|(1-P_0)\Phi\|_{\rm th}^2
      \le C\left(\frac{\beta^{31/32}}N+
                       \frac{\beta}{L}e^{-cL/\beta}\right)
      \le C e^{-c_1\beta}.                                         \tag{5}
$$
The last inequality uses $L\ge\beta^2$ and the upper bound
on $\beta/\log N$.

Between the lifted columns use the relative coherent insertion
$\widetilde F^{-1/2}\widetilde F[\mathcal O_t]\widetilde F^{-1/2}$
for the central rows, with the scalar path entries included.
Conjugating $P$ through $W$ replaces each $D/\beta$ by
$D/\beta-(D\log\sqrt{v w})/\beta$. The bounded canonical
factors from $A$ are conjugated by $\widetilde F^{1/2}$
on the left and its inverse on the right. Their norms remain
bounded. In fact for either elementary canonical operator $c_*$
and each positive density $F'$ in the sign mixture of spatial
lift §4, the uniform half bound gives
$c_*^\dagger F' c_*\le C F'$. Average this form inequality
to get the same bound with $\widetilde F$. Products telescope.
This argument uses the actual independent auxiliary links.
In particular the conjugated canonical maps are independent of
the central spatial links.

For each resulting operator $H$ on the lifted columns,
write $H(h)$ for the same operator with the segment product
left multiplied by $h\in SU(2)$. Let $H_\Delta=H-H(h)$.
By the irreducible representation of the segment, with
**full group** probability Haar,
$$
                \int_{SU(2)} H_\Delta\,dh=H .
$$
Indeed the integral of the representation is the projection
onto its invariant vectors. The subtraction is made after
the reduction to one slice, so $H(h)$ need not intertwine.

For each fixed $h$, use the direction $X$ of spatial path
§2 with $h=\exp(t'X)$, possible by diagonalization. Here
$X$ has **fundamental operator norm one**, with eigenvalues
$+{\rm i},-{\rm i}$, as required in that estimate. The
angular derivatives in §2 above use their own original
generators $-{\rm i}\sigma_i/2$ of norm $1/2$. In particular
the circle of $D_X$ has period $2\pi$. In doubled spin
$k$ its weights are $k-2j$ for $j=0,\ldots,k$, by taking
the symmetric power of the fundamental action. The fundamental
weights on this circle are $1,-1$. Use this direction also
for $P_0=P_0(X)$ in (5). In the selected representation
let $E_m$ project onto circle weight $m$, so the action on
this summand at parameter $v$ is $e^{{\rm i}mv}$.
Under the prefix circle at parameter $v$, the difference
of the two selected matrices, with original segment product
$U_{\rm seg}$ and representation $D$, becomes
$$
 \left(\sum_{m\ {\rm circle\ weights}}
           (1-e^{{\rm i}m t'})e^{{\rm i}mLv} E_m\right)
           D(U_{\rm seg}) .
$$
In particular the adjoint's zero weight is killed by
$1-e^0=0$ **before averaging**. The circle average of
the original adjoint would retain that weight. Every
remaining frequency shift has size at least $L$.
All other multipliers and differential operators commute
with this circle, including the new logarithmic derivatives
since their incident faces miss the segment. Hence
$P_0 H_\Delta P_0=0$ by the spectral projections of spatial
path §5. Open static indices can be kept until contraction.
Use, for this particular $h$,
$$
 H_\Delta=(1-P_0)H_\Delta+P_0 H_\Delta(1-P_0) .                     \tag{6}
$$
The norm estimate below is uniform in the chosen direction.
Only the scalar matrix element **after** this estimate is
integrated in $h$ over the whole group.

For the first term estimate the norm of $H_\Delta\Phi$,
for the second that of $H_\Delta^\dagger P_0\Phi$.
Both, summed over the expansions with their coefficients,
are bounded by $C^{r+s+1}$ with $C$ independent of the two
small constants. Here are the product rules for that bound.
There are at most $C_0(s+1)+2r$ scaled derivatives, which
we take below $\beta$ by choice of $\theta,\zeta$. Move
them to the column in each order, reversing and changing
sign on adjunction. A hit on an elementary factor or on
a logarithmic derivative gives the same bounded-degree
entries with a factor $C/\beta$. At most $C(r+s+1)$
such places are present. A hit on a long path affects at
most the prescribed number of occurrences of that bond.
At a row of the central insertion this is a counting norm
bound. At each endpoint its own path receives the generator
in each allowed position, so the norm of the differentiated
row is at most $C/\beta$ times the original deterministic
norm. Repeated hits obey the same estimate per derivative,
by keeping generator matrices in their ordered positions.
Multilinearity and the relative bound of spatial lift (1)
apply also to the resulting joint rows. No derivative of
$\widetilde F$ occurs. Thus the sum of choices per derivative
costs at most $C(1+(r+s+1)/\beta)$. Derivatives reaching
the column obey (2), also on $P_0\Phi$ since those derivatives
commute with $P_0$. Combine with the coefficient bounds of
§3 and one-step §1. All these operations may be done on smooth
columns at each finite cutoff. The frequency projection is a
finite sum of circle averages with characters and preserves
smoothness. No derivative on a projected high column requires
a high-frequency **derivative** estimate.

By Cauchy–Schwarz against the untouched high column in each
term of (6), the resulting bound is
$C^{r+s+1}e^{-c_1\beta/2}$. First take $\theta$ small enough
for this exponent and one-step §3, then take $\zeta$ small
enough for both this bound and §3 above. All errors are then
exponentially small in $\beta$, also after the stated polynomial
factors. This proves (1). The argument concerns an insertion
next to the selected time. Iterating it through an unbounded
number of times would require further estimates.

[Finite verification](check_wilson_adjacent_path_dec21.py).
Signed by OpenAI Codex GPT-6 /root under Li Botao.
