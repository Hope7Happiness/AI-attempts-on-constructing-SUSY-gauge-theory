# Two neighboring continued Wilson kernels in a physical thermal norm

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**2723903ba33b75e43ae681bba77096e6dc7b3405**.

## 1. The two endpoints of each transition

Keep the signed law of [reflection (1)](wilson_holonomy_reflection_dec20.md)
at **26ef2d364215a65cc6d75472b714515bb294f336** on $N^4$.
Use periodic links and spatial spin, antiperiodic time, the negative
Majorana exponent and original divisor $\operatorname{Pf}(C)$,
real $m\in J\Subset(-1,\infty)$ and $h=1/\beta=g^2/4$ with
$\beta/\log N$ in a compact positive interval. Write $Z_1$ for
the physical vacuum and $Z_2$ for that with one spatial sign also
antiperiodic. By proper rotations of the cube the choice of this
spatial axis does not affect $Z_2$.

Use the kinetic convolution $K$ and spatial multiplication $B=vF$
of [the spatial representation (1)](wilson_thermal_lift_dec20.md)
at **a07b01aab1667d8b1ae3e366500b565050f3fda5**.
On a kinetic cut let $l$ denote a list of doubled spins, one per
site, $|l|$ their sum, $d_l$ the product of their dimensions.
Let $P_{{\rm G},l}$ be the joint Gauss projector with those static
slots and write $Z_l^{\rm stat}$ for the trace with this projector.
The empty case is $Z_1$ in vacuum notation. Use the Schatten norms
$\|\cdot\|_q$. Thus
$$
 \|B^{1/2}K^{1/2}P_{{\rm G},l}\|_{2N}^{2N}
            =Z_l^{\rm stat}\le Z_2 e^{-4cNh|l|}.                  \tag{1}
$$
In particular the left side is exactly $Z_1$ at $l=0$.

Select disjoint straight oriented segments on one spatial slice,
all perpendicular to a common spatial axis. Require disjoint
**bonds**, allowing common sites. For each segment use the
[original prefix substitution (2)](wilson_weighted_lines_dec12.md)
at **022b584bda8c01afe9a41f028151e2496a562d4b**.
For an oriented link $V_e$, its original prefix $P_e$, and a
fixed fundamental generator $X$ of eigenvalues $\mathrm i,-\mathrm i$
on that segment, substitute
$$
          V_e(z)=P_e^{-1} e^{z u_e X}P_e V_e,\qquad |u_e|\le1 .
$$
Here $X$ is anti-Hermitian, $u_e$ is real, and the new positive
link for a backward occurrence is the inverse of $V_e(z)$.
At real $z$ the triangular change preserves product probability
Haar. Let $\mathcal C_z$ denote the pullback acting only on these
spatial variables. Then for either sign,
$$
 \boxed{\displaystyle
 \big\|B^{1/2}\mathcal C_{\pm\mathrm i}K^{1/2}P_{{\rm G},l}
                                                      \big\|_{2N}
 \le (d_l Z_2)^{1/(2N)}
       \exp\left(C\beta\sum_{e\ {\rm selected\ bonds}}u_e^2\right).} \tag{2}
$$
The factor involving the extra sign is taken to power $1/(2N)$
on **one** half. The estimate allows a fixed choice of directions
on all the segments.

To prove (2), put $A=B^{1/2}\mathcal C_{\mathrm i}K^{1/2}P_{{\rm G},l}$.
Use $\operatorname{Tr}(AA^\dagger)^N$. The two cuts in the
kernel of $AA^\dagger$ combine by
$$
 K^{1/2} P_{{\rm G},l} P_{{\rm G},l} K^{1/2}
                =K P_{{\rm G},l}.
$$
No projector has been commuted through $\mathcal C_z$.
Write the projector as the Haar integral of the simultaneous
rotation on spatial links, Fock space and the static tensor. For
each fixed array of rotations the original link kernel has one
factor $\exp(\beta[\operatorname{tr}_{\mathbf2}H/2-1])$ per
spatial bond. Here $H$ is the relative plaquette joining two
slices, with their intervening rotations. Its two endpoints in
the new kernel are evaluated at $U(\mathrm i)$ and
$V(-\mathrm i)$, using the substitutions in the two independent
spatial arrays $U,V$. Indeed this kernel formula holds for two
independent real arguments in the two halves. It continues in
both arguments separately, with the adjoint evaluated at the
conjugate argument. The locally uniform convergence of the
half kernels follows from the factorial decay in
[the spatial path proof §3](wilson_thermal_path_dec20.md)
at **2bcde819154a86d15390a706eab59620652c1d04**. Prefixes are
evaluated only at the original compact links. All these
operators are Hilbert–Schmidt at fixed cutoff. This calculation
also applies when every slice in the trace carries the substitution.

For a selected bond write $f(t)$ for the half trace of this
plaquette with endpoint arguments $t,-t$. All prefixes are
fixed in $f$. For real $t$ the plaquette is unitary and $f(t)$
real. Thus $\operatorname{Re}(\mathrm i f'(0))=0$. Each
of the two exponentials or its inverse has norm at most
$e^{|u_e|}$ for $|t|\le1$, and differentiation costs $|u_e|$
each time. Consequently
$$
 |\operatorname{Re} f(\mathrm i)-f(0)|
 \le\tfrac12\sup_{0\le s\le1}|f''(\mathrm i s)|
 \le 2e^2u_e^2.                                                      \tag{3}
$$
The same bound holds at $-\mathrm i$. The ratio between new
and original kinetic kernels therefore contributes at most
$\exp(2e^2\beta N\sum_{e\ {\rm selected\ bonds}}u_e^2)$ in modulus.

For the use of this modulus bound the order of integrations
matters. In the cyclic product all real $B^{1/2}$ halves meet
to give $B$. Expand the projectors and take the finite static
trace. This gives the original ordered holonomy characters,
one per site, by [the static formula (1)](wilson_twist_charge_dec20.md)
at **53fdebba9f4738e347f6ccc1afb36fca0d40a4ff**. The Fock rotations
and $B$ give the original coherent integral at **real** links
with the changed kernel ratios as additional scalars. The product
of characters has modulus at most $d_l$. Every temporal character
and each individual kernel ratio, including its prefixes, belongs
to a single slice for transfer in the chosen perpendicular axis.
In that transfer the factors are bounded scalar multiplications.
The full scalar need not be invariant under site rotations. Place
the Gauss projection between slices, or compress each multiplication
to the invariant space, at no increase in norm. The periodic
spin in this axis inserts fermion parity of norm one.

Apply Schatten Hölder in that direction with exponent $N$ on
each transfer power of length one and operator norms on the
multipliers. The positive transfer trace is $Z_2$ by
[rotation and parity](wilson_twist_kinetic_dec20.md) §1 since
only the transferred sign changes. Hence
$$
  \operatorname{Tr}(AA^\dagger)^N
       \le d_l Z_2
         \exp\left(2e^2\beta N\sum_{e\ {\rm selected\ bonds}}u_e^2\right).
$$
Taking roots proves (2). Taking the absolute value inside the
original gauge integral would instead have introduced the
absolute Pfaffian.

## 2. A whole slice with insertions

Take ordered original Majorana rows on this slice with product
of Euclidean norms at most one and coefficients independent
of the selected links. They may depend measurably on all
other spatial links of the slice. Include one scalar of norm at
most one independent of the selected links. Let $p_t$ count the
rows. With the [joint insertion formula (1),(5)](wilson_thermal_lift_dec20.md),
$$
 \left\|B(U)^{-1/2} B[{\cal O}](U(\mathrm i)) B(U)^{-1/2}\right\|
 \le C_J^{p_t}
       \exp\left(C_J\beta\sum_{e\ {\rm selected\ bonds}}u_e^2\right). \tag{4}
$$
Indeed the scalar kernel $v w$ at $U(\mathrm i)$ has this ratio
bound relative to its value at $U$. The representation identity
continues by holomorphy at fixed exterior, using the polynomial
coherent coefficients and the compact auxiliary integration.
For a matrix element use the joint insertion bound at $Y$ and
Cauchy–Schwarz on the two lengths
$\|\widetilde F(Y)^{1/2}\xi\|,\|\widetilde F(Y)^{1/2}\zeta\|$
integrated against $v(U)w(U,Y)dY$. Their integrated squares
are the real $B$ forms. This proves (4) including all coincident
rows. The same proof works at $-\mathrm i$.

The adjacent half on one side of (4) has the sign opposite to
that on the other when written with the dagger outside, as in
[the spatial continuation (3)](wilson_static_forest_dec20.md)
at **e605e17ed70e48b96070dbd8d7f6aad2931402ae**. Its static
list can differ from its neighbor's. Equations (2) and (4)
thus allow adjacent marked slices with no intervening empty
time interval.

[Exact tests](check_wilson_holonomy_halves_dec20.py) cover the
two arguments, projection order, trace multiplicities, rotations
of the prefixes and the squared shift cost.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
