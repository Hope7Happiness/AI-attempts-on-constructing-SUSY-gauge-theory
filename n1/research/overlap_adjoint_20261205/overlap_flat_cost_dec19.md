# The size of the two cancelling terms at the physical overlap mass

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Li Botao, operator. OpenAI Codex GPT-6 /root, proof and checks.
19 December 2026 UTC. Input main
**bf84abdb04f781929272a6f6b8461dcd51b94dcb**.

Use [the compensated Hessian (1)–(9)](overlap_compensated_hessian_dec19.md)
of #663, blob **e4233bc23a23e2b3a6f793a620af0810eac2ae84**,
and the [rectangle bound (1)](overlap_rectangle_dec19.md)
at **9ad7198e175f36911aab5cbbc2811edb84a980b4**.
We test the sufficient expectation proposed immediately before
(9) of #663. The identity (6) and the implication in (9) stand.

## 1. Uniform obstruction

Use $N=32b$, $b=3^j\ge3$, $V=N^4$ and $\beta/\log N$ in a
compact positive interval. Keep the original [gauge law](gauge_weight.md)
$d\mu_\beta$, the full massless thermal Majorana Pfaffian with
positive exponent, its orientation and partition $Z_0$, periodic
links and spatial spin and antiperiodic time spin. In the
notation of #663 let $H_1=D^*D$ on the actual gauge field.
For $H_0$ use the squared overlap on **any** [commuting flat
reference](overlap_compensated_flat_dec19.md), in any gauge.
Set $E=H_1-H_0$ and $s=1/(4N^2)$. The same fields are used for
both spectral probes. There is no change of sea mass.

There is a gauge-invariant set $\mathcal A$ with
$\int_{\mathcal A^c}d\mu_\beta\le e^{-V} Z_0$ such that, on
$\mathcal A$, for all sufficiently large $N$ and **simultaneously**
for every such $H_0$,
$$
 \boxed{\begin{aligned}
 -\tfrac34\operatorname{Tr}F_s'(H_0)E&\ge c N^2/\beta,\\
 Q_N(H_1)-Q_N(H_0)-\tfrac34\operatorname{Tr}F_s'(H_0)E
                              &\ge c N^2/\beta .
 \end{aligned}}                                                     \tag{1}
$$
Here $F_s$ and $Q_N$ have exactly the normalization of #663.
In particular even the **exact nonnegative** integral in (6)
of that note is too large for a logarithmic expectation.
The estimate is uniform under any measurable choice of reference,
including a reference varying with the observed field.

The [ordered minor bound](ordered_source_minors.md) gives
absolute cost at most $(1+1/\sqrt2)^k e^{-V}$ on $\mathcal A^c$
in $Z_0$ units for any degree-$k$ terminal word in unit rows,
contacts included, with any spectator of modulus at most one.
This preserves every kernel-saturating contribution on the
retained set. Also $\mathcal A$ has probability at least
$1-e^{-V}$ under each of the [inserted laws of strengths
$0\le r\le1$](overlap_thermal_chart_dec19.md) and their mixtures
over origins. Indeed at $x=r x_b$ the density (1) of
[the terminal polynomial](terminal_quadratic_response.md)
is at least the original vacuum by (2) there. It is at most
one by expansion over the charge pairs of the projection.
Selecting $k$ pairs from $2l$ costs at most
$\binom{2l}k x^k(1-x)^{2l-k}$ by the ordered unit-row minor
bound, where $l=3\cdot32^4$. Sum to obtain one. These comparisons
never condition on a nonzero vacuum at fixed links.

## 2. The rectangles under the gauge integral

We prove the following two conditions together, for a sufficiently
large constant $U$ and a sufficiently small constant $\epsilon>0$:
$$
 \begin{aligned}
 \frac1V\sum_{p\ {\rm plaquettes}}\|1-\operatorname{Ad}U_p\|^2
                      &\le 8U/\beta,\\
 \frac1V\sum_{x\ {\rm sites}}\|1-\operatorname{Ad} U(P_{41}(x))\|
                      &\ge\epsilon/(16\sqrt\beta) .
 \end{aligned}                                                      \tag{2}
$$
Here $P_{41}$ is the positive two-by-two square of the rectangle
bound. Define $\mathcal A$ by (2) on the closed support.
For the first inequality use the [upper action tail (1)–(2)](massless_source_action_range.md)
and $\|1-\operatorname{Ad}U\|^2\le8(1-\operatorname{Tr}U/2)$.
The action tail estimate for the gauge integral alone follows
by retaining half its exponential cost and using (2) there
at $a=1/2$. It is at most $e^{-2V}Z_0$.

For the second inequality choose even first coordinate, arbitrary
second and third coordinates, and even time $t$ with $0\le t\le N-4$.
This gives
$$
          k=N^2(N/2)(N/2-1)\ge V/8
$$
squares. Mark each whose adjoint chord is at most
$\epsilon/\sqrt\beta$. Failure of the second inequality in (2)
requires at least $k/2$ marked squares.

Remove the common scalar $e^{6\beta V}$ from both sides of
the integral and use the [thermal face comparison](massless_vacuum_pressure.md),
blob **e37c565065ac23cbfa3491e9bf0df671766ee27a**. The shifted
$Z_0$ is at least
$e^{-C V}(1+\beta)^{-3(3V+1)/2}$.
In the upper bound drop the collar factors, which are at most
one, and keep just the shifted temporal face factors away from
the seam. At fixed temporal links and spatial links of slice
zero these $q=3(V-N^3)$ faces use one new spatial Haar variable
each as the slices are generated forwards. More precisely the
face at $(x,t)$ in the $(4,i)$ plane uses, in cyclic order,
$$
 U_4(x,t)\,U_i(x,t+1)\,U_4(x+\hat i,t)^{-1}\,U_i(x,t)^{-1}
 \qquad(0\le t\le N-2).
$$
For fixed spatial top link $U_i(x,t+1)$ this is the only
retained face ending there. Its occurrence as a bottom link
is on the next slice, which has already been integrated in
the backward order. Neither another direction nor the omitted
seam contributes. The shifted factor
$\exp[-\beta(1-\operatorname{Tr}U_p/2)]$ lies in $[0,1]$.

For a **prescribed** subset of $m$ marks integrate backwards.
At time $t+2$ each prescribed square based at $t$ has a top side
of two spatial links. These top sides on a common slice are
pairwise disjoint. Integrate one of the two links per prescribed
square first, at fixed values of all the others. The group element
around the square then has the form $A U^{\pm1} B$ with $U$ that
one Haar variable. Later square constraints have already been
integrated out, and earlier ones do not use this link. The retained
temporal face ending on the link is at most one. Thus the integral
for that variable is at most
$$
 \frac2\pi\int_{\substack{0\le\theta\le\pi\\
                 2\sin\theta\le\epsilon/\sqrt\beta}}
                   \sin^2\theta\,d\theta
       \le C\epsilon^3(1+\beta)^{-3/2}
$$
for $\beta\ge1$, $0<\epsilon\le1$. Indeed their radii are
$\arcsin(\epsilon/(2\sqrt\beta))\le\pi\epsilon/(4\sqrt\beta)$,
so the integral is at most $\pi^2\epsilon^3/(48\beta^{3/2})$.
The two neighborhoods of
the center are both included. Every other new variable costs
at most $12(1+\beta)^{-3/2}$ using its own temporal face.
There is no independence assertion for the squares in the
physical law.

Sum over subsets of size $\lceil k/2\rceil$ and divide by the
lower bound. The resulting cost in $Z_0$ units is at most
$$
  2^k e^{C V}(1+\beta)^{3(3N^3+1)/2}
                        (C\epsilon^3)^{\lceil k/2\rceil}.
$$
Since $\log(1+\beta)/N\to0$, choosing $\epsilon$ small once
makes this at most $e^{-2V}$. This proves the claimed exception
bound for $\mathcal A$.

## 3. The low reference vectors

In a frame with the reference diagonal and constant, use
$U_\mu^{\rm flat}=\exp(\mathrm i\theta_\mu\sigma_3/N)$, with
$|\theta_\mu|\le\pi$. On the torus any commuting flat reference
has such a frame. Diagonalize the four commuting fundamental
holonomies at a base point and match parallel transports to the
constant links along paths from that point. Flatness and equality
of the four holonomies give the same matching on every path.
In the adjoint representation absorb the one common color
diagonalization into a constant unitary change of column basis.

Use all three weights, all four spin columns and momentum
label zero in (1)–(2) of [the flat calculation](overlap_compensated_flat_dec19.md).
They span exactly the columns $\psi$ of the rectangle bound
in this frame. These labels need not be ordered by increasing
energy. For each of the twelve vectors the squared singular
value $v$ of the reference is at most $C/N^2$ by (4) and (7)
of [the free symbol](overlap_compensated_free_dec19.md), since
each shifted momentum has modulus at most $3\pi/N$. In contrast,
(1) of the rectangle bound and (2) give
$$
 \frac{\epsilon}{16\sqrt\beta}\le
           C\left(\|D\psi\|_{\rm HS}+\frac{8U}{\beta}\right),
 \qquad
 \boxed{\operatorname{Tr}\psi^* H_1\psi\ge c/\beta} .                \tag{3}
$$
The last inequality holds at sufficiently large $\beta$.
It is a sum over twelve **test vectors**. It is not a lower
bound on any of the twelve smallest singular values of $D$.

## 4. Keeping the sign until after taking the trace

For $0\le v\le1$ write $A_s(v)=s+(1-s)v$ and
$B_s(v)=4s+(1-4s)v$. By (4) of #663,
$$
 \begin{aligned}
 -F_s'(v)&=
 \frac{s^2(1-v)(A_s(v)+B_s(v))}{A_s(v)^2 B_s(v)^2}
                 \le C \frac{s^2}{(v+s)^3},\\
 -F_s'(v)&\ge c_{C_0}/s\qquad (0\le v\le C_0s)
 \end{aligned}                                                       \tag{4}
$$
for fixed $C_0$ and sufficiently small $s>0$. In particular
$-F_s'(H_0)$ is nonnegative. Its trace against $H_1$ is at least
$c N^2/\beta$ by (3), dropping all but the twelve diagonals in the
flat eigenbasis. Its trace against $H_0$ costs at most $C(1+\log N)$.
Indeed $-vF_s'(v)\le C s^2/(s+v)^2$. For each weight at radius
$k\le |n+\alpha|< k+1$ in the shifted momentum labels of #660
there are at most $C(1+k)^3$ labels by enclosing the disjoint unit
cubes in the enlarged shell. In four dimensions each point in
such a cube lies between radii $(k-1)_+$ and $k+2$, giving
at most $\pi^2[(k+2)^4-(k-1)_+^4]/2$ labels independently of
the common shift, with centered representatives. The free symbol has
$v\ge c |n+\alpha|^2/N^2$ in the centered zone. This follows near
zero from its exact formula with $a<0$, and away by compactness
since all other corners have $a>0$. Thus the sum is bounded by
$C\sum_{0\le k\le 2N\ {\rm shells}}(1+k)^{-1}$ including all
multiplicities. The same sum bounds $Q_N(H_0)$, as in #660.
The first line of (1) follows. For the second use $Q_N(H_1)\ge0$
and $N^2/\beta$ growing faster than $1+\log N$.

In (7) of #663 the nonnegative integral on the second line
majorizes the exact remainder in (1) by (6) there. If
$E=K+R$ with $\operatorname{Tr}F_s'(H_0)K=0$, the trace norms
on the first line of (7), with the displayed prefactor, majorize
the absolute first line of (1) by cyclicity and (4) of #663.
Thus **each line** of (7) has expectation at least $c' N^2/\beta$
in the massless vacuum and in each inserted law of §1. For such
a lower bound no cancellation on $\mathcal A^c$ is possible.
The negative linear term in (6) there involves the *full*
$E$, even when every normal link derivative vanishes.

## 5. A band of auxiliary masses

The second line of (1) also has a lower bound $c V s/\beta$
for the same expression with $1/(4N^2)\le s\le c_0/\beta$,
where $c_0>0$ is sufficiently small. Here use
$Q_N(H)=3\operatorname{Tr}F_s(H)/4$ at the indicated probe
value only. Indeed take all integer labels $n$ with
$|n_i|\le\lfloor N\sqrt{s}\rfloor$ on each axis. Their count
is at least $V s^2$. In each twelve-column test multiply the
old phase by $e^{2\pi\mathrm i n\cdot x/N}$. The proof of
the rectangle bound is unchanged. The four extra unit phases
multiply the corresponding shifts, cancel on both plaquettes
and squares and are included in the bond norm $d$.
Thus (3) holds separately for each label. All the corresponding
reference $v$ are at most $C_0s$ uniformly.

For a flat unit eigenvector $u$ of eigenvalue $v$, its contribution
to the second line divided by $3/4$ is
$$
 \langle u,F_s(H_1)u\rangle-F_s(v)
      -F_s'(v)(\langle u,H_1u\rangle-v)\ge0 .
$$
This is scalar convexity on the spectral measure of $H_1$ at $u$,
with the tangent at $v$. Discard all other labels. The twelve
contributions for each selected label sum to at least
$c/(s\beta)-C$ by (3)–(4), $0\le F_s\le1/4$ and
$|v F_s'(v)|\le C$. Choose $c_0$ so that the difference is at
least $c/(2s\beta)$. Summation proves the band claim.

These estimates rule out bounding the linear and convex pieces
separately at the proposed scale. They do not bound their
difference from below by a power of $N$. The interacting
fourth trace, saturation-sector normalization and complete
physical source estimates remain open.

[Finite checks](check_overlap_flat_cost_dec19.py) cover the Haar
elimination order, both scalar signs, exact resonance, band counts
and an explicit cancellation. Uniform bounds use the argument above.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
