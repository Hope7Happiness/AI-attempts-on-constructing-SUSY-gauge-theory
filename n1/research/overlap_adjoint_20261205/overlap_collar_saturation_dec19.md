# Local gauge comparisons through accidental and protected zero modes

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **287c3079a6ded46bd4c71e432f8da23c6c810fdc**.

Use the full thermal half overlap at zero mass and the
[local comparison (1)–(6)](overlap_collar_comparison_dec19.md)
at **57cb0b064e57f1f0466cb3630fb14b9e2bea3d81**.
Keep $N=32\cdot3^j$, $V=N^4$, with $\beta/\log N$ in a compact
positive interval. Use [cluster opening (1)](overlap_cluster_opening_dec19.md)
for the event $\mathcal E$, with fixed index of magnitude $2h$,
$h$ even, fixed $q$, and $4q+2h$ complex low coordinates.
The low space $P$ contains all $q$ paired quartets of height
$2N\sigma_j\le s_0$, and $2h$ forced complex zeros.
All complementary singular values are at least $g/(2N)$ with
$g>s_0$. Retain its deficit, trace and co-presence hypotheses.
Take $p_{\rm hard}$ to be the product of the square roots of
the complementary singular values. We impose no further
condition on the paired singular values or low spacings.

## 1. The local estimate

Use either of the following choices of the region and the
normalizing integral $H$.

* On $\mathcal E$, take $H=Z_{\rm red}$, the integral over
  this whole index sector with just its forced zeros deleted,
  with $H=Z_0$ for $h=0$.
* For $h=2k>0$ also impose [the two-plane test (1)](overlap_charge_vacuum_dec19.md)
  and take $H=Z_0$ on this restricted region. The comparison
  here only needs a polynomial cost and uses no strict power
  gain from the coupling.

Denote the chosen region by $\mathcal A$. Use $M$ for a
mask of $n$ links, and $L_M,S_M$ as in local comparison §1
for fixed $B>0$. There are constants $c,C>0$ such that
for $1\le n\le c V$, $t\ge0$,
$$
 \boxed{\displaystyle
 \int_{\mathcal A\cap\{S_M-L_M>C n(1+\log N)^3+t\}}
          p_{\rm hard}\,d\mu_\beta \le e^{-t} H .}                   \tag{1}
$$
The constants may depend on the fixed tests, ranks and coupling
interval. In particular the zero-mass bound is on the **hard**
product even when the full incoming Pfaffian is identically
zero. No spatial condition is imposed on the mask.

For all these masks at once one can increase $C$ by a fixed
constant. Sum (1) using at most $(4V)^n$ choices of size $n$ and
absorb the sum by an additional $n\log(8V)$ in the threshold.
For every fixed list of original terminal rows of norm at most
one and bounded gauge spectator, the integral of the absolute
reading on this simultaneous exception is at most $C' e^{-t} H$.
Indeed split into low and high coordinates as in
[the terminal calculation §1](overlap_collective_terminal_dec19.md).
The high mean contractions after extracting $p_{\rm hard}$ cost
at most $2N/(bg)$ with $b=N/32$. All low complementary minors
on orthonormal rows cost at most one by the circle bound, and
the noise contractions cost at most $1/2$. Expansion over the
fixed rows gives the assertion including fully saturated terms.

## 2. A version with prescribed deletions

For a fixed integer $r<12V$, let $p^{[r]}$ omit the $r$ smallest
complex slots in the massless product. The proof of local
comparison (1) applies with $p^{[r]}$ on both sides and the
incoming test $\sigma_{r+1}\ge N^{-A}$ in increasing order.
One can restrict both integrals to any one index sector.
In fact take isometries onto the input and output singular
spaces of the $12V-r$ largest slots at the reference.
Compress $D(z)$ between them in (3)–(5) there. The compressed
incoming matrix is invertible with inverse norm at most $N^A$,
and the singular-value upper bounds on the perturbation remain
valid by compression. At a real image the modulus of the
compressed determinant is at most $(p^{[r]})^2$ by the exterior
power norm, with equality at the reference. This suffices in
(6) there. Along the entire real path the Hermitian Wilson
matrix retains a gap by (2) there, hence its sign trace and
the index are fixed, even off the gauge support. This proves
the unnormalized tail with the whole sector integral on the
right, including when that integral is zero.

## 3. Opening away from the mask

Let $r=2h$ in the first version of §1 and $r=0$ in the second.
For each incoming field in $\mathcal A$ we produce real images
$U'$ in the sector of the denominator with
$$
 \begin{aligned}
  S_M(U')=S_M(U),\qquad &L_M(U')=L_M(U),\\
  p^{[r]}(U')\ge N^{-C_1} p_{\rm hard}(U),\qquad
   &w_{\rm gauge}(U')\ge N^{-C_1}w_{\rm gauge}(U) .                 \tag{2}
 \end{aligned}
$$
Here $w_{\rm gauge}$ denotes the complete gauge density relative
to Haar. We need a fixed distribution of Haar-preserving maps
such that the probability of qualifying images is at least
$N^{-C_1}$ for each input. We verify the quantifiers.

In the first version with $q=0$ use the identity map. With
$q>0$ use §§2–5 of the cluster opening. There is a fixed
finite number $d$ of two-link marks, and at least $c_1V^d$
ordered placements satisfying the separated tests there.
Discard all tuples where any changed link lies on a face
incident on $M$. This removes at most $C_d n V^{d-1}$ tuples
by the fixed support sizes. Take $c$ small enough to retain
at least $c_1V^d/2$ choices. The estimate on each qualifying
tuple in §5 there is the **mean** over raw left angles in
the cube of radius $\beta^{-1}$,
$$
   \mathbb E_t p^{[2h]}(U')
       \ge c_2\beta^{-C_2} p_{\rm hard}(U)
           \prod_{\substack{1\le j\le q\\\mathrm{paired\ quartets}}}
                    (\sigma_j^2+V^{-2}) .
$$
Use fixed raw axes. The directional derivative tests used for
the minor bound there are tests inside these three real
coordinates per link, so no input-dependent multiplication
is needed. Rotating the coordinates if necessary, use
independent isotropic balls of radius $2/\beta$ containing
the cubes and with bounded volume ratio. The gauge change
costs a bounded factor on these balls by the same compact
collar conditions. Choose the centers with independent
uniform counting law, accepting qualifying tuples only.
At fixed centers and angles each map preserves Haar.

In the second version use §§2–6 of
[the charged vacuum comparison](overlap_charge_vacuum_dec19.md).
Place its $k$ fixed opposite-charge templates and $d$ small
marks. The number of forbidden tuples is now at most
$C_{k,d}nV^{k+d-1}$ out of at least $c_3 V^{k+d}$ suitable
ones. Again reduce $c$. Use uniform centers, the finite list
of rotations with uniform probability, the fixed small
real cube there, and independent Haar site frames on all
endpoints, one per site. The probability of the required
frame tolerance is at least $c_4\beta^{-C_4}$. On qualifying
choices the gauge price is at most $C e^{k\beta A_*}$, a
polynomial for any of the stated couplings since the action
$A_*$ of the comparison is fixed. The charged determinant
identity and the positive mean in §§3–5 there give
$$
     \mathbb E_t p_0(U')
         \ge c_5 p_{\rm hard}(U) V^{-h}
             \prod_{\substack{1\le j\le q\\\mathrm{paired\ quartets}}}
                   (\sigma_j^2+V^{-2}) .
$$
This includes $q=0$ with the cube integral omitted. At fixed
parameters these maps again preserve Haar. The discard rule
in both constructions preserves every incident link, hence
both equalities in (2). The tests of the cited proofs are
measurable in the completed measures. Overlapping placements
can be rejected before the change of variables.

## 4. A least singular value on the images

Keep $Q=1-P$ and extend the incoming hard inverse $D_h^{-1}$
by zero on $P$. Use the invertible matrix
$$
    L=DQ+P,\qquad L^{-1}=D_h^{-1}+P,\qquad
    |\det L|^{1/2}=p_{\rm hard},\quad \|L\|\le1 .
$$
For each of the maps on the qualifying choices before
thresholding the output determinant,
$$
    \|L^{-1}D'-1\|_1
        \le\|P(D-1)P\|_1+\|(D_h^{-1}+P)(D'-D)\|_1
        \le C .                                                     \tag{3}
$$
Here $D'=D(U')$. The first rank is fixed. For the second use
[the marked factorization (2)](overlap_charge_multiplicity_dec19.md)
or cluster opening §3. In the former,
$D'-D=B H_{\rm mark} B^*$ with bounded middle norm and bounded
Hilbert–Schmidt norms of $B,D_h^{-1}B$, so the trace norm
bound follows also for the nonperturbative marks.

Every exterior power of $L^{-1}D'$ has norm at most $e^C$ by
(3) and the product bound for identity plus a perturbation.
For fixed $j$ the product of the largest $12V-j$ singular
values of $L$ is at most $p_{\rm hard}^2(2N/g)^j$ for large
$N$. Thus
$$
                 (p^{[j]}(U'))^2
                     \le e^C (2N/g)^j p_{\rm hard}^2 .              \tag{4}
$$
The two means of §3 are at least $N^{-C_6}p_{\rm hard}$
since $V=N^4$. By (4) at $j=r$ each gives the Pfaffian
inequality of (2) on a fraction at least $N^{-C_7}$ of its
angle law, by splitting the mean at half its lower bound.
Together with the frame and placement probabilities this
proves the assertion of §3 after increasing $C_1$.
On that same set (4) at $j=r+1$ gives
$$
         \sigma_{r+1}(D')
            =\left(\frac{p^{[r]}(U')}{p^{[r+1]}(U')}\right)^2
                  \ge e^{-C} N^{-2C_1}(g/(2N))^{r+1}
                  \ge N^{-A}
$$
for a fixed sufficiently large $A$. This estimate is on the
output, regardless of all the incoming paired spacings.

Finally integrate the input over the event in (1), multiply
by the probability of the successful choices, and use (2).
For each fixed choice the image integral is bounded by the
integral of $p^{[r]}$ in the denominator sector on the same
action event with the polynomial singular-value test.
There is no multiplicity loss for a fixed left multiplication.
Averaging those upper bounds costs one. Applying §2 with
threshold $C_{A,B} n(1+\log N)^3+t+3C_1\log N$ proves (1)
since $n\ge1$. No pointwise division by a vanishing vacuum
has occurred.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
