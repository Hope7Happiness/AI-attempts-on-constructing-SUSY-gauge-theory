# The second current spectrum inside a Wilson transfer column

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727**.


## 1. The two energies and both actions

Use [charged tails §§1–4](wilson_charged_tails_dec13.md)
**a21f8cd5944653f9018231b703d0e6493feaf300**,
[charged contacts (1)–(3)](wilson_charged_contacts_dec13.md)
**bee2ba1c24735add79de90f99d7d72edadd5c864** and the
[physical threshold §§1,4](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**.
Keep $\beta=4/g^2$ in the logarithmic regime there,
$|m|\le1/2592$, the signed Wilson law with periodic links
and space, antiperiodic temporal spin and the physical
Gauss space. For the spatial weight times Fock density
$B$ and gauge convolution $K$ put
$L=K^{1/2}$, $G=B^{1/2}L=UT^{1/2}$, $T=G^\dagger G$,
$T'=GG^\dagger$. Use the paired transfer eigenbases,
with eigenvalues $\lambda_i>0$ and
$E_{ij}=-\log(\lambda_i/\lambda_j)$. The right index
of a measured potential column $\Psi$ remains a spectator.
Write $\|\cdot\|_2$ for the Hilbert–Schmidt norm.
The following choices have an incoming energy $c$.

* For the physical separated column of charged tails §1
  take $c=E_*=|\log(1+m)|$ and for its adjoint $c=-E_*$.
* For a two-weight column supported on $|E_{ij}-c|\le h$
  take any bounded $c$ and $h\to0$, retaining the squared
  norm lower bound $e^{-C_0 N}$. Use this convention
  **after** any adjoint. Finite direct sums use one such
  band for all summands.
* For either parity column take $c=0$.

Fixed bounded shifts as in that proof are allowed.
For each fixed real $b$ let $\Psi^{[b]}$ multiply entries
by $e^{-b E_{ij}}$. For all these choices

$$
    \|\Psi^{[b]}-e^{-bc}\Psi\|_2=o(1)\|\Psi\|_2 .                    \tag{1}
$$

For the first case this uses the exponential tails
at the two displaced clocks in physical threshold §4,
including the real-clock extension of charged tails §2.
The other cases follow entrywise.

Take an additional centered current $R=R(f)$ of charged
contacts §1 with any spatial profile of squared sum at
most one. Use its successive rows $R^{(n)}$ there.
The variable for the direct action is
$r_{ij}=e^{E_{ij}-c}$ and for the adjoint it is
$1/r_{ij}$. Write $\delta_x$ for a point mass at $x$.
For $n\ge0$ form the positive measure

$$
 \mu_n=\frac{1}{\|\Psi\|_2^2}
       \sum_{i,j\ {\rm states}}
       \Big[ |(R^{(n)}\Psi)_{ij}|^2\delta_{r_{ij}}
           +|((R^{(n)})^\dagger\Psi)_{ij}|^2\delta_{1/r_{ij}}\Big] .
                                                                         \tag{2}
$$

A spectator multiplicity is included in the sum. In
particular one sums the **amplitudes** over the intermediate
transfer index before taking the modulus square.

Use exactly $\nu_f$ of the
[sheet limit (3)](../joint65_20261211/wilson_sheet_limit_dec12.md)
**4a02a828eed4a2d5f9a73ab9516ac700cc98cc26**,
with vacuum bra on $R$ for $r<1$ and on $R^\dagger$
for $r>1$. For every continuous $a$ on $[0,1]$,

$$
 \boxed{\displaystyle
  \int a\!\left(\frac{r}{1+r}\right)
          \big[d\mu_n(r)-r^{2n}d\nu_f(r)\big]\longrightarrow0 .}    \tag{3}
$$

The conclusion is uniform at each fixed $n$ under the stated
bounds, for all sequences with vanishing band widths.
No spectral stationarity of $\Psi\Psi^\dagger$ is assumed.

## 2. Kinetic replacement in the measured norm

At any one stage write $W$ for the uncentered input,
$R^{(n)}=B^{1/2}WB^{-1/2}$. Temporarily retain walks of
length at most $\log\beta$ in $W$, including the complete
coefficient and profile sums. Write $R_0,R_1$ for this
retained centered row and its corresponding successor.
The successor uses $B^{-1}\mathcal P(W)B$, with the
Casimir polynomial of
[kinetic transport (3)–(8)](../joint65_20261211/wilson_kinetic_transport_dec12.md)
**638320f46db1e1318213e67d8cd290322bcb3a58**.
For the error $E=L^{-1}WL-L\mathcal P(W)L^{-1}$
we need, with $\Xi^{[b]}=U^\dagger\Psi^{[b]}$,

$$
        \|E\Xi^{[b]}\|_2+\|E^\dagger\Xi^{[b]}\|_2
                    \le o(1)\|\Psi\|_2 .                            \tag{4}
$$

For one path at one site, take input doubled link spins
with maximum $u$ over its touched links, including the
derivative bonds. Each block shift has total size
$O(1+\log\beta)$. Below $u\le\sqrt\beta\log\beta$ the
two label sets are in the Bessel expansion range in
kinetic transport (6). Its block row and column count
and low-band proof apply to both the operator and adjoint
with that **same** polynomial, since in both cases the
scalar difference being bounded is (5) there with the
original ordering of the two labels. The low-band
operator norm can thus be made at most $C\beta^{-3}$
by a fixed choice of order. Take this order also high
enough for the free calculation in charged contacts.

For the remaining shells (8) there gives either input
shell operator bound

$$
    C\beta^C(1+u/\sqrt\beta)^C
                    (1+u/\beta)^{C\log\beta}.
$$

Indeed either of the two original maxima is at most
$u+C(1+\log\beta)$. If $Q_u$ is that input projection,
charged tails (1) and a union over the touched links give

$$
 \|Q_u\Xi^{[b]}\|_2
     \le C(1+\log\beta)^{1/2}
          e^{-c_1\min(u^2/\beta,u)}\|\Psi\|_2
$$

for some $c_1>0$, using (1) here. Between the band and
$\beta$ the polynomial cost is bounded by a fixed power
of $\beta$ against $e^{-c_1(\log\beta)^2}$. Above $\beta$,
$\log(1+u/\beta)\le u/\beta$ absorbs the last ratio cost
into half the linear exponent for all large $\beta$.
Summation proves the same $C\beta^{-3}$ relative bound
after summing path coefficients at a single site.

The resulting $E_x$ is odd and supported in radius
$C(1+\log\beta)$, since untouched factors of $L$ cancel.
At fixed cutoff the harmonic shifts are bounded and the
exact ratios have polynomial growth, so smooth vectors
admit both products. For the spatial sum use
$\|E\Xi^{[b]}\|_2^2+\|E^\dagger\Xi^{[b]}\|_2^2=
\langle\Xi^{[b]},\{E,E^\dagger\}\Xi^{[b]}\rangle_2$.
Disjoint terms cancel. Cauchy and the absolute profile
sum at each remaining displacement give the relative
squared bound $C(1+\log\beta)^3\beta^{-6}$. This proves
(4). The only period-dependent spin input was charged
tails, valid also for periods not divisible by eight.

## 3. Moving the marked step with the spectator intact

In the paired eigenbases,
[odd spectrum (9)](../joint65_20261211/wilson_odd_spectrum_dec12.md)
**1636635cdf20454b26a61d527e62a8ed91c01581**
gives, writing $\widetilde E=UEU^\dagger$,

$$
 \lambda_k(R_0)_{ik}-\lambda_i(R_1)_{ik}
                  =\sqrt{\lambda_i\lambda_k}\,\widetilde E_{ik}.
$$

Multiply by $\Psi_{kj}/\lambda_j$ and contract the
intermediate index. Apply the adjoint identity separately.
For $s_{ij}=\lambda_i/\lambda_j$ this gives

$$
\begin{aligned}
 (R_0\Psi^{[1]})_{ij}-s_{ij}(R_1\Psi)_{ij}
      &=\sqrt{s_{ij}}(\widetilde E\Psi^{[1/2]})_{ij},\\
 s_{ij}(R_0^\dagger\Psi)_{ij}-(R_1^\dagger\Psi^{[1]})_{ij}
      &=\sqrt{s_{ij}}(\widetilde E^\dagger\Psi^{[1/2]})_{ij}.
\end{aligned}                                                         \tag{5}
$$

At fixed cutoff and fixed outer indices each contracted
sum is legitimate by Cauchy. For example a row of each
error is square summable since the corresponding kinetic
eigenvector is smooth, and the same holds for the potential
differential terms. Each input column is in the relevant
domains by charged slice §2 and (4). This use of (5) does
not require bounding an inverse transfer on final states.

Divide by $s_{ij}+e^{-c}$, so the error multiplier is
at most $e^{c/2}/2$. Remove the length cutoff in $R_0,R_1$.
The discarded input and its successor have vanishing
relative action norms on each shifted column, by applying
the anticommutator tail of charged contacts §2 to the
discarded odd row with its own adjoint. The polynomial
order stays fixed. To replace each $\Psi^{[1]}$ in (5)
by $e^{-c}\Psi$ put $X=\Psi^{[1]}-e^{-c}\Psi$.
For either full odd row $A$ involved, (1) and charged
contacts (2) give

$$
 \|A X\|_2^2+\|A^\dagger X\|_2^2
    \le\|X\|_2\,\|\{A,A^\dagger\}X\|_2
    \le o(1)\|\Psi\|_2^2 .
$$

The second factor uses the two original columns separately.
This avoids applying any inverse norm bound to their difference.

## 4. Determining both endpoints

For each entry in the first action of (2) put
$t=r_{ij}/(1+r_{ij})=e^{-c}/(s_{ij}+e^{-c})$.
For the second action use $t=s_{ij}/(s_{ij}+e^{-c})$.
Let $V_n$ be the pair of action matrices in (2) divided
by $\|\Psi\|_2$. Multipliers act entrywise on this pair.
Then (4)–(5) give

$$
       \|tV_n-(1-t)V_{n+1}\|_2\longrightarrow0,\qquad
       \|V_n\|_2^2=\int r^{2n}d\nu_f(r)+o(1) .                        \tag{6}
$$

The second identity is charged contacts (1)–(2) with
the same row on both sides. In particular the masses
are uniformly bounded at fixed $n$.

Take weak limits on $[0,1]$ in $t$ along a common
subsequence for all $n$ and the reference measure.
The latter has support in a fixed compact subset of
$(0,1)$. Cauchy in (6) gives
$t^2\mu_{n,*}=(1-t)^2\mu_{n+1,*}$ for the limits.
Every $\mu_{n,*}$ therefore gives zero mass to $1$.
On the rest, $\mu_{n,*}=r^{2n}\mu_{0,*}$ with
$r=t/(1-t)$. The second identity of (6) identifies
every even moment of $\mu_{0,*}$ with the corresponding
reference moment. For a common reference upper bound
$D$ on $r$, the mass above $d>D$ is bounded by
$(D/d)^{2n}$ times the reference mass for every $n$.
On $[0,D]$ polynomials in $r^2$ determine the measure
including any atom at zero. This proves (3) along every
sequence.

Thus at the prescribed $N/3$ clock the full **second**
current has a determined combined spectral law even in
units of an exponentially small original signal.
Equation (3) alone does not separate the two actions
or assess the strengths of the original polarizations.

[Exact checks](check_wilson_charged_spectrum_dec13.py)
test (5)–(6) on dense nondiagonal spectator columns,
two transfer bases, inverse ratios and the shifted
difference estimate.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
