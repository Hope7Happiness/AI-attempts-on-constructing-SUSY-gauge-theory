# The two sets of rows are jointly stable on the examples

The three [Spokes](spokes.md) examples have more than full
row rank. For **each** family there is $\sigma_B>0$ independent
of the sufficiently large ternary width and the chosen fixed
point such that
$$
   \|Q^*g+N^*h\|^2\ge
      \sigma_B^2(\|g\|^2+\|h\|^2) .                         \tag{1}
$$
In particular $(Q,N)$ has a right inverse of norm at most
$\sigma_B^{-1}$. No derivative estimate on this inverse is
implied. Family C thus has eight common low trial directions
in the kernel of a **uniformly stable** pair of observations.
The example distinguishes stability of a dual frame from
a high gap in its kernel.

## 1. Formula in a cell

Complexify and diagonalize the charged plane, treating one
charged character first. The other follows by conjugation.
The neutral color has the antiperiodic spin signs. Use the
coarse Fourier basis in the cell index $X$ of $x=bX+d$,
$0\le d_j<b$. The charged spin signs cancel the seam and its
frequencies are $k_j=2\pi m_j/B$. Neutral frequencies are
$k_j=(2m_j+1)\pi/B$ on the lift. Different frequencies are
orthogonal even at each fixed offset after summing over $X$.
It suffices to prove (1) at one frequency and spin.

Put $u_j=\exp(-i(k_j+b\tau_j))$ for the charged character.
Define, for $0\le d\le b$,
$$
 F_d(z)=\sum_{m\in\mathbb Z} b\,p_b(d+bm) z^m\qquad (|z|=1)
$$
with the one-coordinate law in [Directional (1)](directional.md).
The coefficients sum to one and are nonnegative. By
[Readout §3](readout.md), $1/3\le F_0(z)\le1$ is real.
We also have
$$
 F_b(z)=z^{-1}F_0(z),\qquad
 |F_d(z)-F_e(z)|\le8|d-e|/b.                               \tag{2}
$$
For one step the discrete difference of the first box leaves
the difference of two translates of the other three-box law
divided by $b$. Each three-box probability is at most $1/b$.
At most four multiples contribute in the union of the two
supports for consecutive offsets, by the four-box support.
This proves (2) even with a factor two for the difference.

Strip off the common factor $b^{-2}e^{ik\cdot X-i\tau\cdot d}$
from the adjoint readings at $x$ (and the common normalization
of the coarse Fourier basis). Denote the remaining scalars by
$Q(d)$, $N(d)$. The first has modulus one. On offsets strictly
inside the cell with every coordinate outside the initial
and final segments and with zero pulse values at the endpoints,
$$
 N(d)=\tfrac14\sum_{i=1}^4 e^{-i\theta_i}
    F_{d_i}(e^{-2i\theta_i}u_i)\prod_{j\ne i} F_{d_j}(u_j).
                                                               \tag{3}
$$
Indeed the coarse input at $X-m$ supplies $e^{-ik\cdot m}$
relative to the one at $X$. The first path segment, if on
axis $i$, goes from a coarse root through signed displacement
$d_i+bm_i$. Its extra angle is $(2m_i+1)\theta_i$ by
telescoping, including for negative $m_i$. All other
segments have one transverse coordinate nonzero modulo $b$.
The common tilt has been accounted for in the $u_j$ and the
stripped factor. This proves (3). In B with $\theta=0$ one
only needs zero pulse value in coordinate one, and the
initial and final segment exclusions are unnecessary.
For the neutral character set $\tau=\theta=0$ and omit
the pulses entirely, with $Q(d)=1$.

At this frequency, (1) amounts to a lower bound for the
average over offsets of $|Q(d)g+N(d)h|^2$. Both entries
have modulus at most one. It suffices to exhibit at least
$\rho_B b^4$ disjoint pairs of offsets, for some fixed
$\rho_B>0$, each with the determinant of the corresponding
two by two matrix bounded away from zero. Its largest
singular value is at most two, so each pair supplies the
squared lower bound on the determinant divided by four.

## 2. Charged characters in A and C

Put $s=b/2187$ and take $j$ large enough that $s$ is an
integer tending to infinity. Choose integers
$5s/8\le d'_i\le7s/8$ independently. Let $\ell=3$ in A
and $\ell=2$ in C, so $\theta_\ell=c$. Make the offsets
$$
 d=d'+s(e_\ell+e_4),\qquad \widetilde d=d+s e_1 .
$$
These are disjoint pairs of positive density. Their
coordinates lie strictly above $r$ and below $2s$, away
from the pulses. The measured paths have their first
nonzero ternary level at scale $s$. There are at least two
nonzero digits at that level in each case. Equation (5)
of Spokes applies with that scale in place of $b/3$,
giving $Q(d)=e^{-ic}$ and $Q(\widetilde d)=e^{-ia}$ after
the tilt is stripped. Their difference has modulus at least
$2\sin(\pi/8)>3/4$.

For (3) replace all the $F_{d_j}$ formally by $F_0$ with
the same arguments. This defines a number $Z$ for comparison,
without asserting (3) at zero offset. Let $P$ be the mean
of its four positive products before their phase factors.
Then $P\ge1/81$. The phases lie on an arc of length at most
$3\pi/4$, so $|Z|\ge\cos(3\pi/8)P>3P/8$ by taking a real
part after rotation. On either set of offsets each factor
changes by at most $48/2187$ relative to its positive value
by (2). Thus
$$
 |N(d)-Z|,\ |N(\widetilde d)-Z|
 \le ((1+48/2187)^4-1)P<P/10 .
$$
The determinant has modulus greater than
$(3/4)(3/8)P-2P/10>P/16$. This estimate is uniform even
at the ends of the allowed interval for $c$.

## 3. The neutral character and family B

Here $N(d)=\prod_j F_{d_j}(u_j)$ on the offsets below.
Set $\delta=1/(100B)$ and $\varepsilon=\delta/1000$.

Suppose some $|u_i-1|\ge\delta$. Take all four offsets
between $1$ and $\lfloor\varepsilon b\rfloor$ and pair
each with the offset obtained by replacing $d_i$ by
$b-d_i$. Neither endpoint sees a pulse. The measured
readings agree and equal one. The only case requiring
a check is a large coordinate on axis 1 in B. Its first
two trits are 2, and the other coordinates have two initial
zero trits. Before a different axis can turn, the path has
already left the second pulse, so its accumulated difference
is zero. For large coordinates on another axis a later
axis-1 segment cannot see a selected line. The small corner
never reaches the first pulse.

Set $P=\prod_j F_0(u_j)\ge1/81$. By (2) the smooth readings
on the pair differ respectively from $P$ and $u_i^{-1}P$
by at most $((1+24\varepsilon)^4-1)P<\delta P/4$.
Thus the determinant is at least $\delta P/2$ in modulus.
Every neutral frequency belongs to this case since
$2\sin(\pi/(2B))\ge2/B$.

It remains to treat charged B with $|u_i-1|<\delta$ for
all $i$. Pair the same small corner with its translate
by $\lfloor b/2\rfloor(e_1+e_2)$. There is no nonzero
pulse at either endpoint, but the measured leading digits
at the translate start with $(1,1)$. Hence the two measured
readings are $1$ and $e^{-i\alpha}$. In the disk construction
of Spokes §4, $-\pi<\alpha<-\pi/2$. Indeed
$|\arg z|\le\arctan(7/22)<1/3$ and
$\arccos(|z|/52)\le\pi/2-\arcsin(22/52)<\pi/2-1/3$,
while $\arccos(36/52)>1/3$. This uses the reduced choice
of angle. Therefore their difference has modulus greater
than one. Each smooth entry is within $8\delta$ of one,
by telescoping the four factors with $|m|\le2$ in each.
The determinant exceeds $1-16\delta$ in modulus.

These pairs again have fixed positive density for all
sufficiently large $b$, at fixed $B$. Together with §2
this proves (1), including the joint statement on the full
space of the two row families.
