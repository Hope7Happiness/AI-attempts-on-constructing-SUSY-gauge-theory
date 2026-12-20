# Fourier tails of the full terminal Wilson polynomial in thermal units

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Base **33293204296a2de9f60cb67970ce7beef149f742**.

Use [electric (1),(7)](wilson_static_electric_dec20.md) at
**3c21066ef47955e48cccb6bfc017bd348b14dedb** and
[static distance (1)](wilson_static_distance_dec20.md). The
normalization everywhere is the actual thermal $Z_1$, for the
negative Majorana exponent and original charge divisor, periodic
links and spatial spin, antiperiodic time. Take $N=nb$, $b=3^j$,
$j\ge1$, $n\ge2$, $\beta/\log N$ in a compact positive interval
and $m\in J\Subset(-1,\infty)$. All constants below are uniform
in these variables for sufficiently large $N$.

## 1. One entry, with all charges kept

There are $v=n^4$ terminal cells. Use the $4v$ oriented straight
products $W$ and [means (1)](wilson_forest_graph_dec19.md)
$$
 M_X=b^{-5/2}\sum_{\substack{x\in bX+\{0,\ldots,b-1\}^4\\
                             {\rm fine\ sites}}}
                 \operatorname{Ad}(U_{{\rm root}\leftarrow x})\lambda_x .
$$
Keep the spin signs of the transport. For an ordered subset $I$
of $p$ of the $12v$ coordinates and doubled spins $k$ on the
terminal links, take the normalized integral of $M_I$ times
one matrix entry on each $W$ in the indicated irreducible
representation. Entries can be conjugated. Denote the result
by $F_I(k)$, suppressing the chosen matrix indices. It is the
corresponding Fourier entry of $S H_I$ in
[forest density (4)](wilson_forest_density_dec19.md) for
$S=Z_4/Z_1$.

Write $d(k)=k\log(1+k/\beta)$, $\epsilon_N$ as in electric §1
and
$$
              Q_N=1+\log(2+\beta)+\beta\epsilon_N^2,\qquad
                         h_N=A\sqrt{\beta Q_N}.
$$
Thus $Q_N/\beta\to0$ and $h_N/\beta\to0$ at any fixed $A$.
For each transition $t$ from a fine slice to the next, let
$\pi_t$ be the odd temporal labels crossing it, placed at
their fine spatial vertices. If any $|\pi_t|$ is odd the
entry is zero. Otherwise let $L(\pi_t)$ be the least total
length pairing these sites on the spatial torus.
For sufficiently large fixed $A$ there exist $C,c>0$ such that
$$
 \boxed{\begin{aligned}
 |F_I(k)|\le \exp\!\bigg[&
      C p\big(\log(2b)+b\epsilon_N\big)
      +\frac C\beta\sum_{t\ {\rm transitions}} L(\pi_t)\\
 &+ b\sum_{e\ {\rm temporal\ edges}}\big(C\epsilon_N k_e-cd(k_e)\big)
      -c b\sum_{\substack{e\ {\rm spatial\ edges}\\k_e\ge h_N}}
                                                     d(k_e)\bigg].
 \end{aligned}}                                                       \tag{1}
$$
In particular the bound for a purely spatial gauge entry with
no means is one even if many low spatial representations are
present. Neither a factor per inactive cell nor a factor per
unmarked transition occurs here.

## 2. Original temporal Haar integrals

Expand each selected mean over its $b^4$ sites. A time-first
ternary path has at most $4j$ straight moves. Resolve only
the joins of the moves and the final color index, using at
most $3^{(4j+1)p}$ choices. The product of this count with
$b^{4p}b^{-5p/2}$ is at most $\exp(Cp\log(2b))$.
Leave each temporal stretch intact, including all intervening
matrix contractions. A terminal temporal entry similarly
passes unchanged through $b$ transitions.

At transition $t$ take $R_t$ to be the tensor product of all
these temporal representations, using duals where required.
By [the temporal Haar rule and (38)](../wilson_physical_flux_current/ward_compression.md)
integration gives the Gauss projection $P_{{\rm G},R_t}$
between the two kinetic halves. In detail, the temporal
matrix coefficients give the entries of
$\int\mathcal U(g)\otimes R_t(g)\,dg$ for the site action
$\mathcal U$ and probability Haar $dg$. The remaining
operator on this cut is the temporal convolution $K$
tensored with identity. Inside a stretch adjacent slices have
the identity on the passing slots, with unit coordinate
vectors or covectors at the ends. This calculation is valid
also for an open matrix entry, since the projections are on
the kinetic cuts, before contraction of the external indices.
The antiperiodic seam and source permutation signs are kept
in the original coherent trace.

Let $q_t$ count the adjoint stretches of the means crossing
$t$, and $k(t)$ be the list of terminal temporal labels
crossing $t$, extended by zero on the other spatial sites.
There is at most one such terminal label per site. At a given
site at most twelve mean stretches cross since the path is
monotone within its own cell and at most twelve coordinates
are selected there. A translated grid has the same property
on the lift. Let $q_t(x)$ be their number at $x$. There are at
most $3^{q_t}$ irreducible lists $l$ of $R_t$ with multiplicities,
and for each
$$
 \begin{aligned}
 &\pi(l)=\pi_t,\quad |l_x-k(t)_x|\le2q_t(x),\qquad
        |l|\le |k(t)|+2q_t,\\
 &D(l)\ge\tfrac12 D(k(t))-48q_t/\beta,\qquad
                    \sum_{t\ {\rm transitions}}q_t\le bp .
 \end{aligned}                                                       \tag{2}
$$
Indeed $d(u+v')\le2d(u)+2d(v')$ and
$d(2q)\le4q^2/\beta\le48q/\beta$ for $0\le q\le12$.
An odd $|\pi_t|$ annihilates the whole projection by the
simultaneous center at every site.

## 3. Shifting spatial links in the same trace

Choose any high spatial edges, for now with any nonnegative
shifts $u$ constant along each edge. On every one of their
fine bonds use a fixed generator $X$ as in electric §3.
Make the substitution $U\mapsto e^{z u X}U$ on each bond,
with independent choices of $X$. For real $z$ this preserves
product Haar. At $z=i$ it gives the same integral by analytic
continuation. Use inverses on backward links and the
holomorphic extension of each matrix on real $SU(2)$,
also for conjugate entries.

Here are the two halves on a translated slice. For real $z$
the incoming kernel evaluated at the new spatial link is
obtained by pullback $\mathcal C_z$ on its output. An outgoing
kernel evaluated there uses $\mathcal C_z^\dagger$ on its
input. This follows directly by writing a spatial matrix
element as the integral of the incoming wavefunction times
the coherent density and the conjugate outgoing wavefunction.
Consequently for arbitrary complex $z$ the slice has the form
$$
 (B^{1/2}\mathcal C_{\bar z}K^{1/2}P_{{\rm G},R_{t-1}})^\dagger
 H_t(z)
 (B^{1/2}\mathcal C_z K^{1/2}P_{{\rm G},R_t}),\qquad
 H_t(z)=B^{-1/2}B[O_t](U^z)B^{-1/2}.                              \tag{3}
$$
Here $B$ outside the translated insertion is always at **real**
links and $O_t$ includes all marked factors on the slice.
The $R$ spaces have identities on the appropriate halves.
For real arguments (3) simply cancels the outside square roots.
The kernel equality continues by the trace norm convergence
of electric §3 and compactness at each finite cutoff. No
Gauss projection has been commuted through the translation.
The two signs at $z=i$ obey the same bound (7) of electric.

On a high spatial edge of doubled spin $k$, expand the product
into $b$ single-bond matrix entries, with $(k+1)^{b-1}$
choices. Use the [coherent identity (2)](wilson_weighted_lines_dec12.md)
separately on the left of each entry. It costs $k+1$ per
bond since
$$
 (k+1)\int w w^\dagger\,dg=1,\qquad
 w=D_k(g)e_1^{\otimes k},\quad
 w^\dagger D_k(e^{iuX})=e^{-ku}w^\dagger,\quad
 X=g\,{\rm diag}(i,-i)g^{-1} .
$$
For a conjugate representation use its conjugate coherent
column and the opposite Lie generator, or first identify
it unitarily with the self-dual representation. Each test
vector has norm one. The resulting $X$ are constant in the
link variables. The gain in (3) is $e^{-ku}$ per bond.
The other terminal spatial products have disjoint bonds and
their entries have modulus at most one.

For clarity the remaining changes in $H_t(i)$ have the
following uniform log prices, added over the selected fine
bonds of this slice.

* The magnetic weight costs at most $C\beta u^2 e^{C u}$
  per bond. In a spatial face the first derivative of the
  deficit on the real axis is real. The second derivative on
  the imaginary segment costs at most
  $(\sum_{e\in f}u_e)^2 e^{\sum_{e\in f}u_e}$ by the product
  rule. Bound by $16u_{\max}^2e^{4u_{\max}}$ on each face
  and count the bounded incidence as in [weighted lines (3)](wilson_weighted_lines_dec12.md).
* The adjoint transports of the means cost at most $24u$
  per bond. Each occurrence has norm at most $e^{2u}$,
  and each path uses that bond at most once.
* Keep all the original gluino rows on this slice together.
  With $p_t$ such rows, the unshifted coherent bound is
  $(2/(1+m))^{p_t/2}$ for unit rows by [twist sources (3)](wilson_twist_sources_dec20.md).
  Expand the difference of the shifted and original **spatial**
  fermion exponents at fixed real links. On one bond it is a
  sum of products of two site rows with absolute coefficient
  sum at most $C_J u e^{2u}$, by the bounded spin and charge
  matrices and the derivative bound $2e^{2u}$ for the adjoint.
  The temporal coherent kernel has already been included in
  the two halves. In exponential degree $s$ the joint bound
  with $2s$ extra rows costs another $(2/(1+m))^s$ before
  the factorial. Summing gives log price $C_J u e^{2u}$ per
  bond. This is one joint relative insertion at real links,
  so all equal-time contractions and zeros of the fine
  Pfaffian are retained.

Apply Schatten Hölder with exponent $2N$ for all $2N$
halves in the cyclic trace, and operator norm for the $H_t$.
The powers of $\tau_0$ cancel $Z_1=\tau_0^N$ exactly. Each
cut appears on two halves. Equation (7) of electric,
using (2) above for the static tensor, costs
$$
 \frac C\beta L(\pi_t)+C\epsilon_N(|k(t)|+q_t)-cD(k(t))
$$
per cut in the logarithm, besides the selected bonds of the
neighboring slices. This uses $3^{q_t/N}$ and
$\epsilon_N\ge1/N+1/\beta$. Without a shift on that slice
the same estimate follows directly from static distance.
Summation over the cuts counts each temporal $k_e$ exactly
$b$ times. For each selected spatial bond all remaining
log costs including the gain are at most
$$
   -ku+2\log(1+k)+C(1+\beta\epsilon_N^2)
          +C\beta u^2 e^{C u}+C u e^{C u}.                         \tag{4}
$$
This proves the first two lines of the exponent in (1),
with the spatial term still to be optimized.

## 4. Optimization and absolute summation

Select precisely the spatial edges with $k\ge h_N$ and set
$u=\kappa\log(1+k/\beta)$ there. For fixed sufficiently small
$\kappa>0$, $C\beta u^2 e^{C u}\le ku/4$. Indeed with
$x=k/\beta>0$ the ratio is at most
$C\kappa\log(1+x)\sqrt{1+x}/x$, uniformly bounded by a
constant times $\kappa$. Also $C u e^{C u}\le ku/8$
eventually since $\sqrt{1+k/\beta}/k\to0$ uniformly above
$h_N$. When $h_N\le k\le\beta$, use
$d(k)\ge k^2/(2\beta)\ge A^2 Q_N/2$. When $k>\beta$,
$d(k)\ge k\log2$ and $Q_N=o(\beta)$. Thus for sufficiently
large $A$ the other positive terms in (4) cost at most
$ku/4$. This proves (1) since every selected edge has $b$
fine bonds.

Let $\mathcal D(k)=\sum_{e\ {\rm terminal\ edges}}d(k_e)$ and
$\mathcal D_*(k)$ be the same sum omitting spatial edges
with $k_e<h_N$. Use any fixed radius $r>0$ in
[the coefficient norm (2)–(5)](wilson_forest_density_dec19.md).
Write $\mathcal A_r(P;k)$ for the sum at list $k$ of absolute
Fourier entries of a polynomial $P$ with Haar inversion
dimensions and with $r^{|I|}$ on each coefficient of degree
$|I|$. This sum majorizes its contribution to the coefficient
sup norm. Take $P$ to be any of
$$
 \begin{aligned}
 &S H(W,z),\qquad e^{-c_b z^T C^{-1} z/2}\, S H(W,z),\\
 &U(W,\chi_b)=S\sum_{I\ {\rm ordered\ subsets}}L_I(\chi_b)H_I(W),
 \qquad D(W,\chi_b)=c_b^{6v}e^{-\chi_b^T C\chi_b/(2c_b)}U(W,\chi_b),
 \end{aligned}                                                       \tag{5}
$$
where $c_b=(1-b^{-1})/2$ and $C$ in (5) is the charge matrix.
These include the original integrated and unintegrated terminal
polynomials. Use the same order signs of forest density (3)–(5).
A fixed positive physical spacing just changes the fixed radius
by the prescribed field factor.

For some $c>0$,
$$
 \boxed{\begin{aligned}
 \sum_{k\ {\rm lists}} e^{cb\mathcal D_*(k)}\mathcal A_r(P;k)
 &\le \exp\!\left[C_r v\left(\frac{b^2}{\beta}
           +b\beta\epsilon_N^2+\log(2b)+\log(2+\beta)\right)\right],\\
 \sum_{k\ {\rm lists}} e^{cb\mathcal D(k)}\mathcal A_r(P;k)
 &\le \exp\!\left[C_r v\left(\frac{b^2}{\beta}
                                +b Q_N+\log(2b)\right)\right].
 \end{aligned}}                                                       \tag{6}
$$
For the independent center average on the **terminal temporal**
links omit $b^2/\beta$ in both lines. For the temporal Haar
average (all temporal labels zero) one may also replace
$b\beta\epsilon_N^2$ in the first line by $b\epsilon_N$.

In fact $L(\pi_t)\le 2b(n^3-1)$ whenever the parity is
allowed. Traverse a spanning tree of the spatial grid twice,
visiting all the odd vertices, and pair successive first visits
by shortest paths. Sum over $N=nb$ transitions. Every temporal
character of odd label drops out under the independent center
average by its sign. Complete the square in (1) as in
[electric (6)](wilson_static_electric_dec20.md) for the temporal
costs, using the large-label linear estimate above $\beta$.
We have $p\le12v$ and $\epsilon_N\le\beta\epsilon_N^2$.
The remaining weighted label sum at any edge is bounded by
$$
 \sum_{\substack{0\le k<h_N\\{\rm doubled\ spins}}}(1+k)^3
       +\sum_{k\ge0\ {\rm doubled\ spins}}(1+k)^3 e^{-cb d(k)}
 \le C(2+\beta)^4 .
$$
Here $(1+k)^3$ accounts for both matrix indices and Haar
inversion. Use $d(k)\ge k/(2\beta)$ for integer $k\ge1$
and $b\ge1$. The $2^{12v}$ mean subsets and the contact
polynomials cost $\exp(C_r v)$ by $1/c_b\le3$ and
$\|L_I\|_r\le e^{432(r+1)|I|}$. This proves the first line.
Adding back low spatial weights costs $C b v Q_N$ in the
logarithm since $d(k)\le h_N^2/\beta$ there. This proves
the second. The sums represent the actual continuous densities
by Haar uniqueness, or by polynomial density after termwise
integration. No conditional normalization has been performed.

For example, for the full polynomial the absolute error on
discarding all $\mathcal D(k)\ge T$ is at most
$$
               e^{-cbT/2},\qquad
 T\ge C'_r v\left(b/\beta+Q_N+\log(2b)/b\right).                    \tag{7}
$$
For the temporal center average omit $b/\beta$. In that
case at fixed $n$ the required threshold divided by $\beta$
tends to zero. In particular the full tail with at least one
$k_e\ge\delta\beta$ for any fixed $\delta>0$ vanishes in
absolute thermal units. At fixed $n$ without the center
average one may discard all lists with any
$k_e\ge A_{n,r} b/\beta^2$ at error at most
$\exp(-c_{n,r}b^2/\beta)$. Indeed $\log(1+A_{n,r}b/\beta^3)
\ge c_1\beta$ eventually, while $Q_N=o(\beta)$ and
$\beta^2/b\to0$. The resulting cutoff is a sufficient upper
bound. These tails leave the low temporal sectors and the
uniform physical mean and composite estimates open.

## 5. Uniform density convergence for the spatial marginal

Take $I$ empty and integrate all the terminal temporal links.
More generally take $s$ spatial grids at distinct times with
common spacing $b$, $3sn^3$ spatial products in total. Write
$f$ for the resulting signed gauge density in the original
thermal units after integrating every other variable. For
fixed $s,n$ and pairwise cyclic time distances at least
$\delta N$ with $0<\delta\le1/2$, we have
$$
 \boxed{\displaystyle
 \|f-1\|_\infty
 \le C_{s,n,\delta}(2+\beta)^{12sn^3}
       \left[\left(\frac{\beta\log N}{N}\right)^{\delta/2}
                         +e^{-c b Q_N}\right]\ \longrightarrow\ 0.}  \tag{8}
$$
The spatial grids can have different origins. In particular
take every one of the $n$ terminal times and $\delta=1/n$.
The density is real, hence eventually strictly positive on
the whole product. This is a marginal of the signed integral.

To prove (8), apply §§2–4 with only the selected spatial
edges. There are no static charges or source rows. Any list
with a high edge has absolute inversion sum bounded, after
summing such lists, by $C_{s,n}(2+\beta)^{12sn^3}e^{-c b Q_N}$:
retain half of its decay in (1), since $d(h_N)\ge A^2Q_N/2$
eventually. For the remaining nonzero lists group the matrix
entries on each slice into a single contraction. At least
one slice has Haar mean zero by irreducible orthogonality.
Apply [reflected spatial products (1),(8)](wilson_forest_reflected_dec19.md)
with no source rows and one residue class to the real and
imaginary parts there. At other times the compressed
multiplications have norm at most one. For one slice use
the single-slice estimate there. This bounds every such
entry by $C_{n,\delta}(\beta\log N/N)^{\delta/2}$, uniformly
in all its labels. The inversion count of low labels is at
most $C_{s,n}(2+\beta)^{12sn^3}$. The zero list has coefficient
exactly one. This gives (8), including joint bounded measurable
tests that change with the cutoff by integration against the
density. The limit concerns the unrenormalized spatial
products only.

[Finite replay](check_wilson_static_forest_dec20.py) tests the
path, charge and inversion counts, analytic half order,
coherent resolution, contacts and summation inequalities.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
