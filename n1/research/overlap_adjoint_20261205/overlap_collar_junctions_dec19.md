# From a single near-boundary plaquette to three faces on one link

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **287c3079a6ded46bd4c71e432f8da23c6c810fdc**.

Use [the local integral (1)](overlap_collar_comparison_dec19.md)
at **57cb0b064e57f1f0466cb3630fb14b9e2bea3d81**,
[the saturated extension (1)](overlap_collar_saturation_dec19.md)
at **82d068e424fefd9d3a06ece20c8bb4970ccc9c08** and
[the sheet bounds §§1–3](overlap_collar_closed_dec19.md)
at **45100f836e42e364882f2d64246222f9cc20b5ba**.
Keep the original thermal overlap, $N=32\cdot3^j$, $V=N^4$,
$\beta/\log N$ in a compact positive interval, and set
$T=1+\log N$. Write $s_f=\operatorname{Tr}(U_f)/2-\cos\alpha$
for the cosine margin, $\alpha=4\arcsin(1/480)$.

## 1. A local alternative

Give faces graph distance by joining two if they have a
common link. For each link $e$ let $u_e$ be the **third
smallest** of its six incident $s_f$, counting ties.
For each face $f$ let $u(f)$ be the minimum $u_e$ over links
on faces at graph distance at most 376 from $f$.
The number of these links and the number of such neighborhoods
containing any one link are bounded by fixed constants.

On the region $\mathcal A$ of the saturated extension use
its neutral version with $H=Z_0$ and, for $h=2k>0$, its
charged version with $H=Z_0$ and the two-plane test. In
particular keep the fixed low ranks, gap to the complementary
spectrum, deficit, trace and co-presence assumptions there.
For each $t\ge0$ there is an exceptional set $\mathcal X_t$
satisfying
$$
 \boxed{\begin{aligned}
     &\int_{\mathcal A\cap\mathcal X_t}
               p_{\rm hard}\,d\mu_\beta\le 2e^{-t}Z_0 ,\\
     &s_f^{-1}\le C(T^3+t+u(f)^{-2})
          \quad\text{for all faces simultaneously on }
                              \mathcal A\setminus\mathcal X_t .
 \end{aligned}}                                                      \tag{1}
$$
This includes incoming exact zeros and every accidental
spacing. The first line holds with an additional fixed factor
for the absolute value of any ordered terminal coefficient
on the indicated event by saturated extension §1.

For the entire mass-$m$ vacuum law $\mathbb P_m$,
$0\le m\le1$, there is also the following result, with no
rank, sector, field-energy or trace test. Write
$L=1+\log(1/\sigma_{\min}(D_m))$, finite almost surely.
For each $t\ge0$, outside an event of probability at most
$2e^{-t}$,
$$
       \boxed{\displaystyle
        s_f^{-1}\le C(T^3+T L^2+t+u(f)^{-2})
                                      \quad\text{for all } f .}      \tag{2}
$$
In particular for $m\ge N^{-A}$ one can omit $TL^2$
after changing $C$ depending on fixed $A$. For the
unrestricted massless vacuum (2) still charges this term.

## 2. Moving a bounded number of links

First, uniformly for all trials on either measure, the
[angular cap estimates (1)](sewn_gauge_surface_probability.md)
give, for one incident contribution to $S_M$,
$$
       c s_f^{-1}-C
       \ \le\ \beta(1-\cos\theta_f)+\log(w(1)/w(U_f))
       \ \le\ C(1+\beta+s_f^{-1}).                                 \tag{3}
$$
Here $\theta_f$ is the fundamental angle. The angular and
cosine margins are comparable on the whole cap by continuity
of their ratio at the endpoint and $\sin\alpha>0$.
Each contribution is nonnegative by Cauchy–Schwarz for
the convolution and $1-\cos\theta_f\ge0$.

Fix $f$ with $u(f)\ge N^{-5}$ and put
$d=\min(d_0,u(f)/2)$ for a sufficiently small fixed $d_0>0$.
Consider faces with $s<d$. If $s_f\ge d$ the conclusions
follow directly. Otherwise start at $f$ and grow a connected
list among these faces until either 377 distinct faces have
been selected or the entire component has been reached.
All selected faces are within graph distance 376 of $f$.
Every link on them belongs to at most two faces with $s<d$,
since $d<u(f)$.

For a list of size 377 take a tree of links joining its faces.
No other face with $s<d$ meets any of those pivots. For a
smaller list use all its links, none of which touches another
face with $s<d$ outside the list. Apply the sheet bounds with
angular displacement budget $d/16$. In the first case take
the pivots for $M$, in the second take all links of the list.
The selected faces have new margins at least $c d^2$,
and every selected face touches $M$. All other incident
faces have new margins at least $d-4d/16$, by bi-invariance
and the unit Lipschitz constant of the cosine. In either
case $1\le |M|\le4\cdot377$. Taking $B=12$ in the trial
definition gives $N^{-B}\le c d^2$ at large $N$, and the
displacements are less than $1/58$. In particular (3) gives
$$
        c s_f^{-1}-C\le S_M,\qquad
        L_M\le C(1+\beta+u(f)^{-2}).                                \tag{4}
$$
The comparison is on all incident faces including those
outside the selected list.

## 3. Integrating the alternative

For (1) apply the simultaneous bound of saturated extension
§1 to (4). For (2), on
$j\le L<j+1$, $j\ge1$ integer, the proof of local comparison
(4) gives the bound $C |M|(1+j)^2$ on the log modulus
by splitting the singular-value sum after $C |M|(1+j)$
terms. Local comparison (5)–(6) then costs at most
$C |M|(1+j)^2 T$ in the exponent at fixed $B=12$.
Use $t+j+|M|\log(8V)$ for its additional threshold in
(1) there. The sum of the probabilities over all masks of
the indicated sizes and $j\ge1$ is at most $e^{-t}$,
by $(4V)^{|M|}$ choices and the two geometric sums.
No lower bound on the probability of a singular-value
interval was used.

For $u(f)<N^{-5}$ use
[the extensive exponential estimate §3](overlap_collective_contact_dec19.md).
It gives
$$
 \int_{\{\sum_{f\ \mathrm{faces}} s_f^{-1}>C(V+t)\}}
           d\mu_\beta\le e^{-t}Z_0
$$
at large fixed $C$, since its numerator upper bound used only
a factor at most one. Both $p_{\rm hard}$ and $p_m$ are at
most one, and $Z_m\ge Z_0$ by the circle identity. Off this
exception $s_f^{-1}\le C(V+t)\le C(u(f)^{-2}+t)$ in the
case in question. This proves (1)–(2).

There is a second simultaneous exclusion in (1). Fix $d_0>0$
and any fixed integer $K$. Within the collection $s_f<d_0$
take **any** piece of at most $K$ faces for which the links
shared with the rest of that collection form a forest on
sites. Then every face in the piece satisfies
$s_f^{-1}\le C_{K,d_0}(T^3+t)$, increasing the common
exception threshold constant if needed. Indeed freeze
exactly those shared links and apply
[sheet §4](overlap_collar_sheets_dec19.md) with displacement
less than $\min(d_0/16,1/60)$. A face cannot have all its
links frozen since its boundary is a cycle. This gives a
uniform positive trial margin for every affected face.
Use the same simultaneous mask estimate with $|M|\le4K$.
Thus even a junction in such a piece does not require an
extra moment. The corresponding version of (2) keeps $TL^2$.

## 4. Consequences at physical resolution

In the unrestricted law let $f$ be any fixed face and $p>0$.
Integrating the positive part of (2) by its tail gives
$$
 \mathbb E_m[s_f^{-p}]
     \le C_p\left(T^{3p}+T^p\mathbb E_m L^{2p}
                       +\max_e\mathbb E_m u_e^{-2p}\right).          \tag{5}
$$
Indeed the positive part of $s_f^{-1}/C-T^3-TL^2-u(f)^{-2}$
has tail bounded by $2e^{-t}$. The neighborhood size is
bounded independently of $N$. For $p=8$ the last term
tests simultaneous closeness of at least three incident
faces, since $u_e$ is their third order statistic.
The power 16 here comes from the quadratic shortening.

For the original **neutral** cluster with $q=1$ let
$G=2N\,\mathrm{chir}\,D$, $J=(1+G^2)^{-1/2}$, and now
intersect $\mathcal A$ with just
$$
       \operatorname{Tr}J^4\le C_0 N^\eta,\qquad
       \frac1V\sum_{\substack{e\\\mathrm{positive\ links}}}
                      u_e^{-16}\le C_0 N^\eta,\qquad
                    0<\eta<1/2.                                    \tag{6}
$$
For the integral on that intersection,
[the terminal bound (3)](overlap_collective_terminal_dec19.md)
holds for every $0<\gamma<\min(1/9,(1-2\eta)/3)$ with all
the original rows, top, bounded spectators and contacts.
To see this take $t=T^2$ in (1). Off its exception the
bounded overlap of neighborhoods gives
$$
          \frac1V\sum_{\substack{f\\\mathrm{faces}}} s_f^{-8}
              \le C\left[T^{24}
                     +\frac1V\sum_{\substack{e\\\mathrm{positive\ links}}}
                                      u_e^{-16}\right]
              \le C' N^\eta .
$$
Use the terminal calculation (4) there with the same trace
test, then its (3) by absolute restriction. On the exception
use the first line of (1) for the ordered reading and the
contact reading with its vacuum. No differentiation of a
geometric selection rule or of an ordered margin occurs.
In particular the collar condition in (6) can be omitted
on any region where at most two faces at every link have
margin below a fixed positive threshold. The size of their
connected components is unrestricted.

The estimates leave the branching configurations in (6),
the fourth trace and the complement of the original spectral
and spatial tests open. Formula (5) supplies no independent
upper bound on the logarithmic singular term at zero mass.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
