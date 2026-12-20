# A local change of Fock frame in the physical Wilson pressure

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
C18 at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex
GPT-6 /root, 20 December 2026 UTC. Input main
**d6806aaa503ba15f19d2b88d72c5a8fe678c0e01**.

Keep the [signed canonical normalization (1)–(6)](wilson_signed_pressure_dec12.md).
In [November pressure, lines 40–135](signed_pressure_dec12_inputs/Runs.lean),
blob **b12a6b350499b95c4c2f7d7b79d8650ce16da347**, the joint
integral is compared across stops at a common parameter.
Here we need a comparison of the actual signed joint scalars
at the **same** mass. There is no selection along a mass ray.
Keep the $N^4$ torus for every sufficiently large integer
$N$, periodic $SU(2)$ gauge links, time antiperiodic, original
negative exponent, charge divisor $\operatorname{Pf}(C)$
and all spatial and temporal Haar integrals. Let $m\in J$
for a fixed compact $J\subset(-1,\infty)$,
$\beta=4/g^2\to\infty$, $\beta\le B_0\log N$ for fixed $B_0$.

## 1. The tangent inequality

Write $Z_4$ for all-antiperiodic spin and $Z_1$ for the
physical choice with periodic space. More generally $Z_\eta$
has any spatial spin signs. On the full Gauss-invariant space
use the kinetic convolution $K$ and spatial multiplication
$B_\eta=v F_\eta$ with the magnetic weight $v$ and canonical
Fock density of signed pressure (2). Put
$$
 B=B_4,\quad G=B^{1/2}K^{1/2},\quad
 \rho_k=(G^\dagger G)^N/Z_4,\qquad
 \rho_s=(G G^\dagger)^N/Z_4 .
$$
Use $\langle\cdot\rangle_k,\langle\cdot\rangle_s$ for the two
traces with these densities. In particular $Z_\eta>0$ by
the temporal transfer. Changing any periodic spatial spin
to antiperiodic can only increase the integral. Indeed, use
that axis for transfer by the rotation in signed pressure
§3. The two traces have the same positive transfer, the
periodic one with the unitary parity insertion as in
[all periods (4)](../joint65_20261211/wilson_all_periods_dec12.md).
Cyclicity and the trace norm bound give the inequality,
with all untouched signs and the original scalar fixed.

Let $U$ be an equivariant unitary Fock multiplication
depending on the spatial links. For a nonnegative
gauge-invariant electric multiplier $D$ commuting with $K$,
assume the form inequality
$$
                U^\dagger K U\ge K e^{-D}.
$$
We use $D$ of at most polynomial growth in the electric
labels at fixed cutoff. Define the positive multiplication
$$
       X=B^{-1/2} U^\dagger B_\eta U B^{-1/2}
         = F_4^{-1/2} U^\dagger F_\eta U F_4^{-1/2}.
$$
Then
$$
 \boxed{\displaystyle
       0\le\frac1N\log\frac{Z_4}{Z_\eta}
                 \le \langle D\rangle_k-\langle\log X\rangle_s .}    \tag{1}
$$
In fact take the squared singular values of
$(U^\dagger B_\eta U)^{1/2}(U^\dagger K U)^{1/2}$. Replacing
the second positive operator under its square root by
$K e^{-D}$ decreases these eigenvalues by min–max on the
product with the spatial factors outside. Using
$B^{1/2}X B^{1/2}=U^\dagger B_\eta U$ now gives
$$
 Z_\eta\ge\|X^{1/2}G e^{-D/2}\|_{2N}^{2N}.
$$
The subscript is the Schatten exponent. The log of
$\|X^{z/2} G e^{-zD/2}\|_{2N}^{2N}$ is convex on real
$0\le z\le1$ by three-lines with unitary imaginary factors.
Its value at zero is $\log Z_4$. By cycling the $N$ terms
in the differentiated trace its right derivative there is
$N(\langle\log X\rangle_s-\langle D\rangle_k)$.
At fixed volume $X,X^{-1}$ are bounded, $K^{1/2}$ times
any fixed polynomial in the labels is trace class by the
factorial Bessel tails. Thus the derivative is justified in
Schatten norm by dominated convergence, also for unbounded
$D$. This proves (1) without comparing signed densities
history by history.

## 2. The electric price of many rotations

Take disjoint spatial site sets. On each let $U_i$ be an
even equivariant unitary acting on its own Fock modes,
depending only on an internal list of $a_i$ spatial bonds.
On each bond assume polynomial degree at most $d_i$ in
real fundamental coordinates. These are degree ceilings,
which may vary with the cutoff. The product $U=\prod_i U_i$
is unambiguous since the factors are even. Let
$$
 L=\lfloor\beta^{1/32}\rfloor,\qquad
 1\le a_i,d_i\le C_0 L^5,\qquad
 H=\lceil\sqrt\beta\log\beta\rceil .
$$
An absent list can simply be left out if the gate is
constant in the gauge links. For $p$ lists there is a $D$
as in (1) with
$$
 \boxed{\displaystyle
       \langle D\rangle_k\le C p L^{10}\beta^{-1/2}\log\beta .}       \tag{2}
$$
The number $p$ may grow. All estimates of operator order
are first on the unrestricted link and Fock space.

For one list omit $i$ and use $K_{\rm loc}$ with each
one-bond convolution divided by its largest eigenvalue.
This scalar cancels below. In doubled electric spin $l$
the unscaled eigenvalue is
$\lambda_l=2e^{-\beta}I_{l+1}(\beta)/\beta$.
By [static transport (3)](wilson_static_transport_dec19.md)
$$
          0\le\log(\lambda_l/\lambda_{l+1})
                         \le 2(l+2)/\beta .                          \tag{3}
$$
Write $H_{\rm loc}=-\log K_{\rm loc}\ge0$ and $u$ for the
maximum label in the list. The tensor product rule implies
$|l'-l|\le d$ on each bond for any nonzero block of $U_i$.
Thus for input $u\le H$ the two values of $H_{\rm loc}$
differ by at most $\delta=2ad(H+d+2)/\beta$ by (3).
This tends to zero uniformly in the stated range.

On finite harmonic sums put
$$
          V_i=K_{\rm loc}^{-1/2} U_i K_{\rm loc}^{1/2}.
$$
For the spectral projection $P$ of $u\le H$ we have
$$
                        \|(V_i-U_i)P\|\le C\delta .                   \tag{4}
$$
Divide the spectrum of $H_{\rm loc}$ into half-open intervals
of length $\delta$. A block with input in $P$ goes only to
the same or an adjacent interval. In a particular block
subtract the input interval's left endpoint from both
exponents' energies. The two factors outside the $U_i$
block are then within $C\delta$ of identity in norm.
For a fixed interval displacement all input and all output
blocks are separately orthogonal. Take the supremum over
input intervals, then sum the three displacements. This
uses no dimension factor and no expansion of the polynomial
coefficients.

For the projection $P_j$ of $u=j>H$, the output has
$u\le j+d$. By summing (3),
$\|V_i P_j\|\le \exp[C a(j+d+2)^2]$.
Choose fixed sufficiently large $C_1,C_2$ and put
$$
 D_i=
 \begin{cases}
 C_1(\delta+\beta^{-4}), & u\le H,\\
 C_2 a(j+d+2)^2+12\log\beta,&u=j>H .
 \end{cases}
$$
Indeed (4) bounds the low part of $V_i e^{-D_i/2}$ by
$(1+C\delta)e^{-C_1(\delta+\beta^{-4})/2}\le1-2\beta^{-4}$
eventually. The sum of the remaining operator norms costs
at most $\beta^{-6}\sum_{j>H\ {\rm labels}}e^{-j^2}
\le\beta^{-5}$. Therefore $\|V_i e^{-D_i/2}\|\le1$.
Multiply this contraction by its adjoint and conjugate by
$K_{\rm loc}^{1/2}$ to get
$$
                  U_i K_{\rm loc}e^{-D_i}U_i^\dagger\le K_{\rm loc}.
$$
Tensor over the disjoint lists with all unused factors
unchanged. The resulting $D=\sum_{i\ {\rm lists}}D_i$ and
the inequality descend to Gauss invariants since each $D_i$
is a function of Casimirs and $U$ is equivariant. The
inverse square roots used to prove (4) were applied on the
finite harmonic core, and the damped maps extend by the
displayed bounds.

## 3. Averaging with the correct spin signs

For each electric bond and spatial face the estimates needed
under $Z_4$ are
$$
       \langle e^{c l\log(1+l/\beta)}\rangle_k
                +\langle e^{c\beta E_f}\rangle_s\le C,\qquad
       E_f=1-\tfrac12\operatorname{tr}_{\mathbf2}U_f.                \tag{5}
$$
Here is the spin check for [all periods §§1–2](../joint65_20261211/wilson_all_periods_dec12.md).
The marked trace and its derivative (3) there hold for
$B_4$ and $K$. Spatial translation still preserves the marks
since a moved spin seam is restored by site signs on Fock
modes. In (4) there the spatial traces now already have
antiperiodic spin, so the unitary parity factors are absent.
Every reflected cell has exactly the same all-antiperiodic
signs and volumes as in that estimate. The bound for the
empty terms with $-\log Z_4$ is no larger than the one
there with $-\log Z_1$ by §1. The one-bond tail above
$A_0\beta$ uses the [screening estimate (24)](../wilson_physical_flux_current/screening.md)
as in that proof. The signs multiply unitary hops by
$\pm1$, preserving the one-body bounds and the spin
multiplicities at each site. Local replacement boxes
can also put all spatial signs outside by site signs.
These are the only changes to the proof of (5).

By the union bound using (5),
$\Pr_k(u\ge j)\le C a\exp[-c j\log(1+j/\beta)]$.
For $H<j\le\beta$ the exponent is at least
$c' j^2/\beta$ in modulus, and for $j>\beta$ at least
$c'j$. The entire high part of $\langle D_i\rangle_k$
is bounded by $C_b\beta^{-b}$ for each fixed $b>0$,
since $H^2/\beta\ge(\log\beta)^2$ and $a,d\le C_0 L^5$.
The low part gives (2) on adding the $p$ expectations.
No independence of the electric readings is needed.
The spatial term in (1) remains to be estimated on the
same physical Fock space.

[Finite checks](check_wilson_twist_kinetic_dec20.py) cover
the band calculation, damping, order and the two trace
derivatives. They do not certify the interacting estimates.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
