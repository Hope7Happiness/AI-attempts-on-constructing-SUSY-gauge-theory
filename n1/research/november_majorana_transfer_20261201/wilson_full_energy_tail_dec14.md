# Large energy transfers by either complete Wilson current

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at B08 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
14 December 2026, Los Angeles.
Input main **f073dbaf3f3caefe03f11efa0e5420c6e93fbf92**.

## 1. The actual energy variable

Use [charged tails §§1–3](wilson_charged_tails_dec13.md)
**a21f8cd5944653f9018231b703d0e6493feaf300**.
Keep the signed Wilson–Majorana law, negative exponent,
periodic gauge and spatial spin fields, antiperiodic
spin time, $|m|\le1/2592$, $\beta=4/g^2$ with
$\beta/\log N$ in a fixed compact positive interval.
Use the full Gauss space, the spatial weight times
Fock density $B$, temporal gauge convolution $K$,
$L=K^{1/2}$, $G=B^{1/2}L=UT^{1/2}$, $T=G^\dagger G$,
$T'=GG^\dagger$ and $\rho'=(T')^N/Z_N$ with the
original partition $Z_N$.

Let $\Psi$ be either potential arc, either parity column
or a two-weight interval column there. Include their
allowed finite sums with separate spectators. Use the
original sizes, in particular interval squared norm at
least $e^{-C_0N}$ on a fixed compact energy range.
At eigenvalues $\lambda_i>0$ of $T'$ put

$$
 E_{ij}=-\log(\lambda_i/\lambda_j),\qquad
     \Psi^{[z]}_{ij}=e^{-zE_{ij}}\Psi_{ij},\qquad
     \Xi^{[z]}=U^\dagger\Psi^{[z]} .
$$

Allow $|\operatorname{Re}z|\le D$ for each fixed $D$.
These shifts retain the right index $j$ as a spectator.
Let $A=R(f)=B^{1/2}W(f)B^{-1/2}$ be an additional
centered current of [sheet limit (1)](../joint65_20261211/wilson_sheet_limit_dec12.md)
**4a02a828eed4a2d5f9a73ab9516ac700cc98cc26**,
with the original $1/g$, spatial squared profile sum
at most one and bounded output coefficients. Include
all clover leaves, both temporal placements and either
adjoint order. Use $\|\cdot\|_2$ for Hilbert–Schmidt
norm with all spectators. The energy indicators below
multiply entries **after** the current acts.

For all sufficiently large $N$ there are constants
$C,c>0$ independent of the columns and $z$ such that

$$
 \boxed{\begin{aligned}
 \|\mathbf1_{\{E_{ij}>d\}}(A\Psi^{[z]})_{ij}\|_2
       &\le C e^{-c d/\log(2+d)}\|\Psi\|_2
                                    &&(d\ge0),\\
 \|\mathbf1_{\{E_{ij}<-d\}}(A\Psi^{[z]})_{ij}\|_2
       &\le C e^{-cNd}\|\Psi\|_2 &&(d\ge C).
 \end{aligned}}                                                       \tag{1}
$$

In particular **every fixed polynomial moment** in the
actual signed energy of this action has uniformly integrable
tails in the squared signal units. The weak convergence of
[second current (3)](wilson_charged_spectrum_dec13.md)
**2b86d1be1eeaeb9236e069fbc0e61ad483e97bc9**
alone gave no such conclusion. Its successor norms
are moments of different operators at finite cutoff.

## 2. Shifts and the negative tail

On every bounded strip of real parts,
$\|\Psi^{[z]}\|_2\le C_D\|\Psi\|_2$ by charged tails §2,
with the reverse inequality by shifting back.
The estimate (3) there retains its constant at complex
shifts. Indeed the imaginary factors are left and right
unitaries commuting with the respective transfer powers.
Simultaneous translation invariance of the left marginal
is unchanged. Consequently charged tails (1) and
[charged slice §2](wilson_charged_slice_dec13.md)
**e65b5da4bf61f47c6f7d603de25c3ee90eea92cd**
hold for the moment **bounds**. The paired shifts by
$\pm1/2$ in charged slice (3)–(4) still use the very
same spectator eigenvalue. This supplies every local
product estimate of [charged contacts §2](wilson_charged_contacts_dec13.md)
**bee2ba1c24735add79de90f99d7d72edadd5c864**
by the same odd disjoint cancellation. In particular the
norm of $A\Psi^{[z]}$ is at most $C_D\|\Psi\|_2$.

For an arc, let $a$ be its left power of $\rho'$ after
the real shift, $S$ its initial sheet. Both $a,1/2-a$
stay uniformly positive. For fixed sufficiently small
$u>0$, [four currents §3](wilson_charged_four_dec13.md)
**ca18500ae322f6f0ae9d0fad9f754e265adbbd78**
gives

$$
 \|(\rho')^u A\Psi^{[z]}(\rho')^{-u}\|_2\le C .
$$

Indeed split the middle power $a$ into equal parts
between $A$ and $S$, commute its imaginary power to
the right boundary of the first factor and keep the
other imaginary power at the right end. The two
Schatten bounds are unchanged. For an interval use
[charged orders (3)–(5)](wilson_charged_orders_dec13.md)
**c767084bce627318464c6d635c9e4ca95cdbe3b5**
with $u=1/4-2/N$. Its multiplier for the real shift
has variation at most $C e^{CN}$ on the fixed compact
interval. Apply the imaginary powers outside the
resulting masked second matrix, avoiding their
variation entirely. For a parity column use the
projection times $(\rho')^{1/4}$ there. These bounds
cost at most $C e^{CN}\|\Psi\|_2$ by the lower signal
bounds of charged tails §2. As the two outside factors
act by $e^{-uNE_{ij}}$, this proves the second line of (1).

## 3. A finite walk against the exact kinetic ratios

For a positive integer $H$ retain the walks through
length $H$ in the uncentered $W$, writing $W_H$ for
their spatial sum. Use the expansion of sheet limit §1
and [mixed moments §5](../joint65_20261211/wilson_mixed_moments_dec12.md)
**aba50ca419663d79fbac18cbc42ea8bcfc620948**.
The absolute coefficient sum at length $n$ per site
is at most $C e^{-c n}$. On moving derivatives to the
right, a piece has bounded canonical rows and transports
and at most **one** scaled face or **one** scaled
derivative. Indeed a magnetic component has one scaled
face. The temporal term has the derivative, its spatial
log derivative with one incident scaled face, or the
scaled derivative of the Fock density with no face.
A derivative hitting an unscaled transport costs
$C(1+n)/\sqrt\beta$. The uncentered adjoint
$B^{-1} W^\dagger B$ has the same alternatives by
mixed moments (8). Polynomial length costs can be
absorbed by decreasing $c$.

Keep the following difference intact on kinetic variables,

$$
         E=L^{-1}W_H L-L W_H L^{-1} .
$$

Here $E$ is an operator, distinct from the numbers $E_{ij}$.
We prove
$$
   \|E\Xi^{[z]}\|_2+\|E^\dagger\Xi^{[z]}\|_2
                   \le e^{C H\log(2+H)}\|\Psi\|_2 .                 \tag{2}
$$

Use the doubled link spins of
[kinetic transport (3)–(5)](../joint65_20261211/wilson_kinetic_transport_dec12.md)
**638320f46db1e1318213e67d8cd290322bcb3a58**.
On one piece write $l_e,l'_e$ for the input and output
labels on the touched links. The number of such links and
the sum of the individual shift bounds are at most $CH$,
by counting all fundamental factors with repeats and
each adjoint hop twice. This applies at arbitrary $H$
by the tensor product rule, including walks winding
around the torus. Fixing every shift leaves orthogonal
input blocks and orthogonal output blocks. There are
at most $(1+CH)^{CH}$ shift choices.

Let $\lambda,\lambda'$ be the products of the one-link
convolution eigenvalues on these labels and put
$Y=1+\max_e l_e/\sqrt\beta$ on the input, with empty
maximum zero. For $\Delta=\log(\lambda/\lambda')$ use
the adjacent bounds of [kinetic cut §3](wilson_kinetic_cut_dec13.md)
**6f98eefc66519ada12048b3d934343d7c0b5b9ad**.
Each step at label $l$ costs at most
$\operatorname{arsinh}((l+2)/\beta)$, bounded both by
$(l+2)/\beta$ and $\log(1+2(l+2)/\beta)$. Thus

$$
   |\Delta|\le C H^2Y/\sqrt\beta,\qquad
   e^{|\Delta|/2}\le(C H Y)^{C H}.
$$

The scalar multiplying this block is
$e^{\Delta/2}-e^{-\Delta/2}$. Its modulus is at most
$|\Delta|e^{|\Delta|/2}$. The original block has norm
at most $C(1+H)^C\sqrt\beta\,Y$ by the one-face or
one-derivative alternatives. The first bound on
$\Delta$ cancels the entire $\sqrt\beta$. The same
argument applies with input and output exchanged
for the adjoint, using $Y$ on its own input.

In the squared kinetic column law, charged tails (1)
bounds $\Pr(Y>y)\le CH e^{-c y}$ for $y\ge2$.
Indeed for $l_e\ge\sqrt\beta$ both $l_e^2/\beta$
and $l_e$ dominate $l_e/\sqrt\beta$. Integrating
this tail bounds $\mathbb E Y^p\le CH(Cp)^p$ for
all integers $p\ge1$. Squaring the block bounds,
summing the orthogonal inputs and then summing shifts
and pieces proves (2) for a single base site.

In the spatial sum the untouched factors cancel
from $E$, so each site term has support of radius
$CH$ and is odd. At each fixed cutoff and length
all ratios grow at most polynomially in the labels.
One can work on smooth columns. In the sum of the
two squared norms the anticommutator vanishes for
disjoint supports before any Gauss projection.
For each of at most $C(1+H)^3$ displacements $y$
the sum of $|f_x f_{x-y}|$ over sites is at most one.
Cauchy on the two single-site actions now proves (2).
This argument has no count of the other link labels.

## 4. One transfer identity and optimization

Set $A_H=B^{1/2}W_H B^{-1/2}$,
$A_1=B^{-1/2}W_H B^{1/2}$ here. Both are centered
odd rows of exponentially summable walks since
$B^{-1}W_H B$ obeys mixed moments §5. Charged contacts
§2 and the bounds of §2 above imply

$$
 \|(A-A_H)\Psi^{[z]}\|_2\le Ce^{-cH}\|\Psi\|_2,\qquad
 \|A_1\Psi^{[z]}\|_2\le C\|\Psi\|_2 .                               \tag{3}
$$

Use [odd spectrum (9)](../joint65_20261211/wilson_odd_spectrum_dec12.md)
**1636635cdf20454b26a61d527e62a8ed91c01581**
with the identity polynomial. Its equality is algebraic
for any finite walk cutoff. In particular
$T E T=G^\dagger A_H G T-TG^\dagger A_1G$.
As in second current (5), contract with $\Psi^{[z-1]}$
divided columnwise by $\lambda_j$. This gives exactly

$$
 (A_H\Psi^{[z]})_{ij}
   =e^{-E_{ij}}(A_1\Psi^{[z-1]})_{ij}
    +e^{-E_{ij}/2}(UE\Xi^{[z-1/2]})_{ij}.
$$

The summations at fixed outer indices converge by
smoothness and Cauchy, using the polynomial block growth
and fixed shifts. No bare inverse transfer is estimated.
By (2)–(3) the relative norm on $E_{ij}>d$ costs at most

$$
       Ce^{-cH}+C e^{-d}+\exp[-d/2+C H\log(2+H)] .
$$

For large $d$ take $H=\lfloor\epsilon d/\log(2+d)\rfloor$
with sufficiently small fixed $\epsilon>0$. Enlarge
the constant on the remaining bounded interval.
This proves (1), for the original interacting transfer
and the full unsplit sheet. It controls large energy
changes by an additional current. It leaves the first
threshold polarizations in the Ward sign unresolved.

[Exact checks](check_wilson_full_energy_tail_dec14.py)
test the contracted identity, spin displacements,
odd cancellation and the two rates.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
