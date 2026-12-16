# Only the separated density can support a terminal chiral reading under contact control

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**8609bef29759ff6a5b72832e53b27aed12bca160**.

## 1. A bound with the physical cell volume

Use [the original mixed minors (1)–(4)](overlap_centered_minors_dec15.md)
**33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c** and
[the transported row estimate (1)–(5)](overlap_tree_moments_dec15.md)
**7fd558e7fbb2558c5ee66525e2478a86408f71f9**
at **8ab249bb7a3c543fd97794f6a8c81f131ba24485**.
Keep the massless thermal half overlap, smooth gauge
weight $d\mu_\beta$, positive Majorana exponent, vacuum
integral $Z_0$, $N=32b$ with $b=3^j\ge3$ and $V=N^4$.
Fix $n\ge2$ distinct terminal quaternionic coordinate
lines. Use their original physical fine inclusions
$R_+,R_-$ under $Q_b^*$, ordered by chirality. Let
$A$ be the product of their assigned physical cells
on the unit four-torus, taken in the same order. Cells
may repeat. For product Haar probability $dX$,
$|A|=32^{-4n}$.

Let $B(R_+,R_-)$ be the undivided centered line
reading with factor $\lambda^T C P_i\lambda/2-1$ per
selected line projection $P_i$, with charge $C$.
For a specified scalar multiplier $\eta_N>0$ use
the fine measure

$$
 \nu_N(\{X\})=\frac{\eta_N}{Z_0}
   \int\sum_{I,J\ {\rm fine\ line\ lists\ at}\ X}
                                  B(I,J)\,d\mu_\beta .
$$

The line lists have the fixed chiralities. As in the
row estimate, the measure uses the ordered site
polarization with exactly its prescribed contacts.
The original physical weight uses $\eta_N=x_b^n$,
$x_b=2/(b+1)$. The same scalar must occur on the
terminal reading and on the fine measure.

Let $\Delta$ be the union of pair diagonals. Suppose
$\nu_N$ converges against continuous compactly supported
tests on $\Delta^c$ to a locally finite positive measure
$\nu$. Denote by $f$ the density of its absolutely
continuous part with respect to $dX$. Under either
contact condition in §2,

$$
 \boxed{\displaystyle
 \limsup_{N\to\infty}
     \frac{\eta_N}{Z_0}\int B(R_+,R_-)\,d\mu_\beta
       \le \frac1{|A|}
           \left(\int_{A\setminus\Delta}\sqrt f\,dX\right)^2 .}       \tag{1}
$$

In particular a separated limit supported on a volume
null set gives zero terminal reading. If the separated
limit is $c\,dX$, the upper bound is $c\,32^{-4n}$.
There is no factor of $n!$ multiplying this bound.
The claim is for one selected set of lines, before
summing the terminal subsets. A gauge spectator of
modulus at most one on the left obeys the same bound
in absolute value by positivity prior to integration.

## 2. Two alternative sufficient contact conditions

Write $q_{ij}$ for the squared chord between labels
$i,j$, the sum of $2-2\cos(2\pi(X_i-X_j)_\ell)$ over
the four axes $\ell$, and $\delta=\min_{i<j}q_{ij}$.

* For arbitrary chiralities one can assume
  $\sup_N\nu_N(w_N)<\infty$ for the mesh weight (3)
  in the transported row estimate. This is the minimum
  over spanning trees of the product, over tree edges,
  of $t_{ij}^4(1+\log(1/t_{ij}))^2$ with
  $t_{ij}=\max(N^{-1},\min(1,\sqrt{q_{ij}}))$.
* For a single chirality one can instead assume

$$
 \sup_N\nu_N(\Psi_n)<\infty,\qquad
 \lim_{\rho\downarrow0}\limsup_{N\to\infty}
      \nu_N(\Psi_n\mathbf1_{\{\sqrt\delta\le\rho\}})=0 .             \tag{2}
$$

Here $\Psi_n$ is the minimum product of $q_{ij}^{\theta_{ij}}$
with nonnegative edge powers summing to at most four
at each label, zero on $\Delta$, as in
[the Gram comparison (2)](overlap_terminal_distances_dec15.md)
**139cce8ec0e65a66606bf5243763abcfa37a5f0c**.
One can use the larger $\delta^4$ in (2).
For example a uniform bound on the separated
$C^m$ test norm for an integer $0\le m<8$ suffices
by [the contact order criterion (1)](overlap_contact_order_dec15.md)
**3bd3d50b539c55505c5c7c193ddf363a65a65d8a**,
since off $\Delta$ at shortest chord at most $\rho$,
$\delta^4\le\rho^{8-m}\delta^{m/2}$.
A bound on the eighth moment by itself need not
give the vanishing eighth-moment tail for general
positive measures.

Let $\lambda_N$ be product grid probability in the
assigned terminal cells. For $0<\rho<1/2$ take a
continuous function $\chi_\rho$ between zero and one,
zero for $\sqrt\delta\le\rho/2$ and one for
$\sqrt\delta\ge\rho$. Under either condition,

$$
 \begin{aligned}
 &\left(\frac{\eta_N}{Z_0}\int B(R_+,R_-)\,d\mu_\beta\right)^{1/2}\\
 &\quad\le\sum_{X\ {\rm tuples}}\chi_\rho(X)
             \sqrt{\lambda_N(\{X\})\nu_N(\{X\})}
                   + e_{N,\rho},\\
 &\lim_{\rho\downarrow0}\limsup_{N\to\infty} e_{N,\rho}=0 ,
                   \qquad e_{N,\rho}\ge0 .                          \tag{3}
 \end{aligned}
$$

Indeed split the nonnegative row bound **before**
taking the gauge norm. On the portion with cutoff
take the triangle inequality as in (2) of the row
estimate. Under the first condition its (4)–(5)
applied to the remaining portion give the required
error, since eventually $1/N\le\rho$.

For the second condition only even $n$ need be considered.
By [the single-chirality law §§1–4](overlap_chiral_positions_dec15.md)
**c480bc750f47d20342d9b38fca2e3aedcc6e1d87** the measure
is a mixture of ordered probabilities $p_E$ for paired
frames $E$ spanning the full pure kernel of complex
dimension $2n$. With $p_{\rm red}$ the product of square
roots of positive singular values its mixing weight is

$$
          d\alpha_N=\frac{\eta_N n!}{Z_0}\,
             \mathbf1_{\rm sector}\,p_{\rm red}\,d\mu_\beta .
$$

The $n!$ counts the ordered line choices at an indicator
tuple relative to a uniformly ordered sample of the
line set. The [site mean bound (2)](overlap_site_occupation_dec15.md)
**43475010d3e27577eb832d650250ca49ed5f954b**
holds on every such frame. By the pointwise color
estimate preceding (2) in the row argument, the
discarded contribution to the gauge norm squared
is bounded by

$$
 \int\left(\sum_{\substack{X\ {\rm tuples}\\\sqrt\delta\le\rho}}
           \sqrt{\lambda_N(\{X\})p_E(X)}\right)^2\,d\alpha_N .
$$

Since $\lambda_N(\{X\})\le32^{4n}V^{-n}$, this tends
to zero in the order in (3) by
[the sparse tuple estimate (6)–(7)](overlap_terminal_spread_dec15.md)
**30c311c0cd65da4f14ddc1c7d890f736d5a92380**
at **43012b9ba869d49e1ad0ce8d0fa6927db3850178**.
The use of the conditional probabilities **inside**
this integral is essential. Applying Cauchy–Schwarz
only to the integrated tuple masses need not remove
an arbitrarily large atom at exact coincidence.

## 3. Limit of the upper bound

For two finite positive measures $\lambda,\mu$ on
the compact position space use $\sigma=\lambda+\mu$
and their respective densities $u,v$ with respect to
$\sigma$. Their affinity satisfies

$$
 \int\sqrt{uv}\,d\sigma
   =\inf_{g>0\ {\rm continuous}}\frac12
                         \left(\int g\,d\lambda+\int g^{-1}\,d\mu\right).
                                                                         \tag{4}
$$

The inequality toward each continuous test is arithmetic-
geometric mean. For the reverse inequality use
$g=\sqrt{(v+\epsilon)/(u+\epsilon)}$ with
$0<\epsilon\le1$. The two integrands $ug$ and $v/g$
are bounded by $\sqrt2$ and converge to $\sqrt{uv}$
including where one factor vanishes. For each fixed
$\epsilon$ approximate the bounded positive $g$ in
$L^1(\sigma)$ by continuous functions clipped to the
same positive compact interval. Such approximation
follows first for indicators by inner and outer
regularity and continuous separation of disjoint closed
sets, then for simple functions. Reciprocals also
converge in that norm. This proves (4).

The infimum gives upper semicontinuity under joint
weak convergence of the two measures. Apply it to
$\chi_\rho\lambda_N$ and $\chi_\rho\nu_N$. The first
converges to $\chi_\rho\mathbf1_A dX/|A|$ by the
cell Riemann sums. The second converges to
$\chi_\rho\nu$ by separated convergence. The singular
part of $\nu$ gives zero affinity against the first
limit since it is carried on a volume null set.
Hence the upper limit of the sum in (3) is at most

$$
                 |A|^{-1/2}\int_{A\setminus\Delta}
                                       \chi_\rho\sqrt f\,dX .
$$

Drop the cutoff in this upper bound and send $\rho$
to zero in the error. Squaring proves (1). The
inequality can be read with an infinite right side.

## 4. Consequence for a proposed constant chiral limit

Use [the relative Fourier tests (6)](overlap_chiral_collision_dec15.md)
**2707f9c1a667840613584bb2a4e78e625a6f18bc**.
For $n=2k$ and one chirality, let $Z_N$ denote the
ordered coefficient in vacuum units and $A_N$ its
separated pair normalization there, evaluated with
fixed nonnegative smooth profiles with disjoint supports
and positive integrals. Use the regime there in which
$A_N>0$ eventually. Take $\eta_N=A_N^{-k}$ so that
$\nu_N=Z_N/A_N^k$. With $W_n=\prod_{i<j}q_{ij}$
the tests for a fixed positive integer $r$ give weak
convergence of $W_n^r\nu_N$ to $W_n^r dX$ and
separated convergence of $\nu_N$ to $dX$.
If $r(n-1)\le4$, then $\Psi_n\le W_n^r$ by choosing
weight $r$ on every edge. The weak limit charges no
diagonal, so both bounds in (2) follow by first
testing closed shortest-chord neighborhoods and then
shrinking them. Thus for $n=2$, $1\le r\le4$, or
$n=4$, $r=1$,

$$
 \limsup_{N\to\infty}
       \frac{\int B(R_+,R_-)\,d\mu_\beta}{Z_0 A_N^{n/2}}
                \le32^{-4n}.                                       \tag{5}
$$

At every even order the same conclusion follows
from the separated limit together with (2). In
particular if $x_b^2 A_N$ converges to a finite
$L\ge0$, the physical weight $x_b^n$ gives upper
bound $L^{n/2}32^{-4n}$ on the limiting upper
reading in vacuum units. The implication is one-sided.
A flat limit for the local bilinears need not give
equality for gauge-transported rows. These estimates
do not establish the interacting input, a nonzero
condensate or a choice of vacuum.

[Exact diagnostics](check_overlap_terminal_density_dec15.py)
test the cell volume, singular measures, counting
factorials and allowed Fourier exponents.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
