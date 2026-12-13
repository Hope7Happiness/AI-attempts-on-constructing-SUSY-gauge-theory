# Separation of the two current orders on physical Wilson columns

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727**.


## 1. Two separate positive laws

Use [the second current (1)–(6)](wilson_charged_spectrum_dec13.md)
**2b86d1be1eeaeb9236e069fbc0e61ad483e97bc9**.
Keep the original signed physical measure, Gauss space,
periodic gauge and spatial spin fields, antiperiodic temporal
spin, $\beta=4/g^2$ with $\beta/\log N$ in a compact positive
interval, $|m|\le1/2592$ and $E_*=|\log(1+m)|$.
For eigenvalues $\lambda_i$ of the potential-centered
transfer $T'$ use $E_{ij}=-\log(\lambda_i/\lambda_j)$,
$\rho'=(T')^N/Z_N$ with signed partition $Z_N$ and
$w_i=\lambda_i^N/Z_N$. Write $\|\cdot\|_q$ for a Schatten
norm, the $\ell^q$ norm of singular values.

Use the incoming columns $\Psi$ and energies $c$ there
with the following scope.

* Take either physical arc with $c=E_*$ or $c=-E_*$
  respectively, and either parity column with $c=0$.
* For interval columns require $c=E_*$ or $c=-E_*$,
  support $|E_{ij}-c|\le h$ with $h\to0$, and
  $\log\|\Psi\|_2^2=o(N)$. Keep the full two weights.
  The hypothesis is on the sum for a fixed finite
  direct sum. It holds in particular on the weak
  witness of [the sign test (5)](wilson_common_reversal_dec13.md)
  **6b396a8b9af198700e439e1a458199b41573fc2f**,
  since $h,l$ of that test vanish and its lower bound
  has logarithm $o(N)$. Use the orientation of
  [charged curvature §1](wilson_charged_curvature_dec13.md)
  **d5e40b9498fc15633fd38715fa6cfcecc1bba5a8**
  and both positions in the output half.

Bounded shifts are allowed. Use the additional full row
$R=R(f)$ there with spatial squared sum at most one.
The measure in second current (2) at $n=0$ is the sum
of two measures. Denote them by $\mu^{\rm dir}$ for
$R\Psi$ at $r=e^{E_{ij}-c}$ and $\mu^{\rm adj}$ for
$R^\dagger\Psi$ at $r=e^{-(E_{ij}-c)}$, both divided by
$\|\Psi\|_2^2$. Use the free reference $\nu_f$ of
[sheet limit (3)](../joint65_20261211/wilson_sheet_limit_dec12.md)
**4a02a828eed4a2d5f9a73ab9516ac700cc98cc26**.
Then for every continuous $a$ on $[0,1]$,

$$
 \boxed{\begin{aligned}
 \int a\!\left(\frac r{1+r}\right)
       [d\mu^{\rm dir}-\mathbf1_{\{r>1\}}d\nu_f]&\longrightarrow0,\\
 \int a\!\left(\frac r{1+r}\right)
       [d\mu^{\rm adj}-\mathbf1_{\{r<1\}}d\nu_f]&\longrightarrow0 .
 \end{aligned}}                                                       \tag{1}
$$

In particular for every $\epsilon>0$ the two action
matrices have relative squared mass tending to zero on
$E_{ij}<c+E_*-\epsilon$. The incoming arc with $c=E_*$
therefore has a **second** threshold at $2E_*$ relative
to its spectator. The proof must exclude a transition
to a lower-energy state. A bound on the sum of the two
masses alone does not assign the two orders.

## 2. Bounding the undesired direction

For either $A=R$ or $A=R^\dagger$ we first prove, at
every fixed $\epsilon>0$,

$$
 \frac1{\|\Psi\|_2^2}
   \sum_{\substack{i,j\ {\rm states}\\ E_{ij}<c-E_*-\epsilon}}
                |(A\Psi)_{ij}|^2 \longrightarrow 0 .                \tag{2}
$$

We use [sheet rosters (6)](../joint65_20261211/wilson_sheet_rosters_dec12.md)
**d30581f9540a39c22c960c63ff601bb0b2b3c38a**
on the **two different** marks. Set
$b=2/N$ and $a_0=1/4-b$. For large $N$ it gives

$$
  \|(\rho')^{a_0}A(\rho')^b\|_4\le C,\qquad
  \|(\rho')^b S(\rho')^{a_0}\|_4\le C ,                              \tag{3}
$$

where $S$ is the full initial sheet, or its adjoint,
with the original $N^{-3/2}/g$ spatial and coupling factors.
For an interval or an arc restricted to a narrow band
write its entries as
$X_{kj}=\sqrt{w_j}\,F(E_{kj})S_{kj}$, where $F$ includes
the interval indicator. For the arc use its intersection
with $|E-c|\le h$. Before a bounded shift the three
multipliers inside their intervals are

$$
 \begin{array}{c|c|c}
             &c&F(E)\\ \hline
  \text{arc at separation }v & E_* & e^{-\alpha N E}\\
  \text{adjoint arc} & -E_* & e^{-(1/2-\alpha)N E}\\
  \text{two weights}&\pm E_*&\sqrt{1+e^{-NE}}
 \end{array}
 \qquad \alpha=\frac v{2N},\quad
 \delta N\le v\le(1/2-\delta)N .
$$

A bounded shift multiplies the last column by $e^{-dE}$
for fixed bounded real $d$. Multiply the entries of the
second matrix of (3) by $e^{4E_{kj}}F(E_{kj})$, obtaining
a matrix $Y$. Since $2bN=4$,

$$
   Y_{kj}=w_k^{-b} X_{kj} w_j^{-a_0},\qquad
   ((\rho')^{a_0} A(\rho')^bY)_{ij}
           = e^{-a_0 N E_{ij}} (AX)_{ij}.                            \tag{4}
$$

The displayed equalities can be read first in the transfer
basis. At fixed outer indices the intermediate sum converges
by Cauchy since the eigenvectors are smooth. In particular
the right inverse powers are justified by the entrywise
construction of $Y$.

On the band the multiplier has total variation, including
endpoint jumps, at most $C\sup|F|$. Indeed $e^{(4-d)E}$
has bounded variation and positive lower bound on the
fixed compact range, and the remaining factor before the
indicator is positive monotone. The half-line Schatten
mask bound of charged curvature §2 thus gives
$\|Y\|_4\le C\sup |F|$. By Hölder with (3),

$$
  \left(\sum_{i,j\ {\rm states}} e^{-2a_0N E_{ij}}
                 |(AX)_{ij}|^2\right)^{1/2}\le C\sup|F|.             \tag{5}
$$

For the interval take $X=\Psi$. For the arcs take
$h\to0$ slowly enough that $\|X-\Psi\|_2=o(\|\Psi\|_2)$
by [physical threshold (3)–(4), §4](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**.
The three cases above obey

$$
       \frac{\sup|F|}{\|\Psi\|_2}
        \le \exp\!\left[\frac{N}{4}(E_*-c)+o(N)\right] .             \tag{6}
$$

Indeed in the first two cases
$\log\|\Psi\|_2=-\alpha N E_*+o(N)$, while the logarithm
of the supremum is at most $-\alpha N E_*+o(N)$ and
$(1/2-\alpha)N E_*+o(N)$ respectively. In the third case
it is at most $N\max(-c,0)/2+o(N)$ and the denominator
has logarithm $o(N)$. The estimates apply to each summand
using the **total** denominator. Equations (5)–(6)
on the region of (2) give the relative norm bound
$\exp[-N\epsilon/4+o(N)]$ for $AX$.

The arc truncation in this argument must also be removed
after applying $A$. To see this, the retained $X$ obeys
the same column estimates used in
[charged contacts §2](wilson_charged_contacts_dec13.md)
**bee2ba1c24735add79de90f99d7d72edadd5c864**.
In detail, all bounded shifts have comparable norms by
the band and $\|X\|_2\ge e^{-C N}$ for large $N$.
The initial inverse power bound in
[charged tails §2](wilson_charged_tails_dec13.md)
**a21f8cd5944653f9018231b703d0e6493feaf300**
follows for the arc with the indicator by applying its
half-line mask after subtracting the fixed power.
The exponent is between two and four as there, so the
constant is uniform. Interpolation, spatial translation
and the shifted identities of charged slice §2 then give
the same local product bounds. Only these bounds and
odd disjoint cancellation are used for
$\|\{A,A^\dagger\}X\|_2\le C\|X\|_2$.
Thus for $D=X-\Psi$,

$$
   \|AD\|_2^2\le\|D\|_2\,\|\{A,A^\dagger\}D\|_2
                 =o(\|\Psi\|_2^2).
$$

This proves (2) on both original arcs.

For the parity choice use the orthogonal projection
$P=(1\pm\Pi)/2$ for fermion parity $\Pi$ and
$p=\operatorname{Tr}P\rho'$. The odd probability has
$\log p=-N E_*+o(N)$ by physical threshold (1).
The even probability satisfies $\log p\ge-N E_*-o(N)$:
in the even argument of charged curvature §4 use the
magnetic mass on $0<-\log r<E_*+\epsilon'$ from physical
threshold (6) with any fixed $\epsilon'>0$. It is bounded
above by $2C\beta(1+e^{N(E_*+\epsilon')})p$ since every
transition has one even end. Send $\epsilon'$ to zero
after taking the rate. With $X=\Psi=P(\rho')^{1/2}$,
(4) now uses $Y=P(\rho')^{1/4}$. Therefore
$\|Y\|_4/\|\Psi\|_2=p^{-1/4}\le e^{N E_*/4+o(N)}$.
This proves (2) for $c=0$.

## 3. The support and which adjoint contributes

For momentum $l$ put $w_i'=1-\cos l_i$,
$w=\sum_{i\ {\rm spatial\ axes}}w_i'$, $D=1+m$ and
$H=D+w$. The dispersion in
[Fock limit (4)–(5)](../joint65_20261211/wilson_fock_limit_dec12.md)
**f16b0bda11775e81fbec2a49f78dcd4f758888c7**
gives

$$
 2H(\cosh E_m(l)-\cosh E_*)=
       (2+D-D^{-1})w
        +2\sum_{i<j\ {\rm spatial\ pairs}} w_i'w_j'\ge0 .
$$

Here $2+D-D^{-1}>0$ on the cap. For scalar momentum $k$
in the principal cube, $\omega(k)\ge c_1|k|$.
Consequently the free law has $|\log r|\ge E_*$
and mass at most $C u^4$ where
$|\log r|\le E_*+u$ for $0<u\le1$.
Indeed $|k|\le u/c_1$ there and both squared rows are
bounded by $C|k|$ as in sheet limit §5. This applies
also at arbitrary external momentum and $m=0$.

Take any sequence along which $E_*$ has a limit $e$.
Use compactness in $r/(1+r)$ for the two positive measures
and the free reference. By second current (3) their
limiting sum is the free limit, with no endpoint mass
and no mass on $|\log r|\le e$, including equality by
the $u^4$ bound. But (2) puts the direct limit on
$\log r\ge-e$ and the adjoint limit on $\log r\le e$.
Positivity therefore forces the direct part to be
exactly the restriction to $\log r>e$, and the adjoint
part the restriction to $\log r<-e$. This also separates
the two restrictions of the free measures since their
limit gives zero mass to $r=1$. This proves (1) by
subsequences.

In particular the individual norms
$\|R\Psi\|_2^2/\|\Psi\|_2^2$ and
$\|R^\dagger\Psi\|_2^2/\|\Psi\|_2^2$ have the respective
free upper and lower branch masses up to $o(1)$.
Both are bounded below by a positive constant for large
$N$ on every unit list of the eight additional constant
profile outputs, by the two nonvanishing results of
physical threshold §2. The argument permits exponentially small initial
norms. No ratio of distinct initial norms follows.

[Exact checks](check_wilson_charged_orders_dec13.py)
test the splitting of the four powers, both signs of the
interval, parity, variable-mass dispersion and the
separation of the two positive measures.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
