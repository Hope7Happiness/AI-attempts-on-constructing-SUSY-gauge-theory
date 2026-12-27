# A one-scale current estimate on every completed Euclidean word and slab

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2, E12.2 and E13.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **6de947949c5d315ea0881985a37ab59bda31f45f**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the November estimates of §§7–16 and 118–120 used
in the common schedule, in particular Proposition 118.6
and Lemma 118.7 on pp. 954–955, and the cited adjoint
inputs. Use the massless SU(2) adjoint Majorana overlap,
periodic fundamental links, antiperiodic spin in all four
directions, zero angle with trivial imposed center, all
saturated terms and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

* [Ends (1)–(8)](overlap_joint_stress_ends_dec27.md)
  **70b2c09524ae103d6f4f09968730a8ff6917d5c0**.
* [Strip (1)–(5)](overlap_joint_stress_strip_dec27.md)
  **40c69c612a2e1a577b0d0947da0c7f0fe7b9f679**.
* [Real (1)–(6)](overlap_joint_stress_real_dec27.md)
  **2963efb39779780601048ba6d19fcc145df15187**.
* [Stress (2), (9), (11)–(15) and (28)](overlap_stress_generators_dec26.md)
  **fab02bb6850cad013f7e8b148a10a9d72a59de5b**.
* [Charge limits Lemma 2, (6)–(7)](overlap_charge_limits_dec26.md)
  **1674ccac109997ba31e4f3eac881633488875086**.
* [Norm charges (4)–(5) and §4](overlap_norm_charges_dec26.md)
  **1e98715c10fbfb5ad50f63ccba0405e9e37b9994**.
* [Positive energy (1)–(6)](overlap_full_action_cone_dec26.md)
  **bcb145815c642316efb7af87b585df84a3adaf51**.
* [Ward (1)–(5)](overlap_full_action_ward_dec26.md)
  **607f2d52319db1f4cb2e03dc23d88e2f89852852**.
* [Charges (1)–(4)](overlap_diagonal_density_charges_dec26.md)
  **f0725bfdee9839073c1b6a4699f8b62d2b297e58**.
* [Slab (1)–(3)](overlap_diagonal_density_slab_dec26.md)
  **3baf44b89977cfbce4ebb808ea7e96fdb85e9341**.
* [Space (1)–(7)](overlap_joint_covariance_space_dec27.md)
  **dcce0ee26b06aea69c6e367e3b429ebc3ff73e83**.
* [Operators Theorems 1–4 and §7](overlap_schedule_operators_dec26.md)
  **5fdc4007b02847b5bae766d53876d553a19fee4e**.
* [Freedom (1)–(2)](overlap_joint_stress_freedom_dec27.md)
  **556ddf606ea744dcd424d074ad8f2401c87b7893**.

## 1. The error on one scale

Use the choice of Ends, with $E$ a compact
homogeneous completed polynomial product in
$0<x_4<\tau$, $A=\mathbf O(E,\tau)$ and
$[E]=A\Omega$. The energy density in this
selection is zero. In Real (1) fix the real
time test of integral one with support in
$[-\theta,\theta]$, $0<\theta<1/4$.
Thus $h_R(t,\mathbf x)=\eta_R(t)\chi_R(\mathbf x)$
with $\eta_R(t)=R^{-1}\eta(t/R)$ and the
spatial cutoff of Stress (15).

Use $Y_\mu$ for any one of the Euclidean
currents in the table. The frame components
of $Y_\mu(h_R)$ denote their real-time
smearings before any extra factors of
$\mathrm i$ in Stress (2). Write $G$ for
the corresponding global action,
$\gamma$ for the exponent in the last
column. Here $H$ and $P_j$ are the
translation generators, $Q_\alpha$ and
$\bar Q_{\dot\alpha}$ the two chiral rows
in the original normalization of Positive
energy, and $\mathcal C^1,\mathcal C^3$
the profile improvements of Freedom (1).
The labels $\alpha,\dot\alpha$ refer to
one Weyl component each.
$$
 \begin{array}{c|c|c}
       Y_\mu & G & \gamma \\ \hline
       \Theta_{\mu4} & -H & 0\\
       \Theta_{\mu j},\quad j=1,2,3 & -\mathrm i P_j & 0\\
       \mathcal C^1_{\mu\nu},\ \mathcal C^3_{\mu\nu} & 0 & 0\\
       J_{\mu\alpha} & Q_\alpha & 1/2\\
       \bar J_{\mu\dot\alpha} & \bar Q_{\dot\alpha} & 1/2
 \end{array}                                                        \tag{1}
$$

**Theorem.** For every fixed integer $k\ge0$,
with $|Y|,|E|$ denoting parities and $R$
sufficiently large,
$$
 \boxed{\displaystyle
   \left\|(1+H)^k
    \left((Y_4(h_R)-G)[E]
         -(-1)^{|Y||E|}A\,Y_4(h_R)\Omega\right)\right\|
          \le C_{E,\tau,k} R^{\gamma-1}.}                            \tag{2}
$$
The constant may also depend on the fixed
profiles, fields and the chosen physical
trajectory. The vacuum term is explicit.
In particular the estimate for an odd
current does not bound that term by a
quantity tending to zero.

## 2. Spectral inputs and the power of the spatial derivative

For each component of (1), let $m$ denote
mass and write $E_{\mathbf p}=(m^2+|\mathbf p|^2)^{1/2}$
for the energy at spatial momentum $\mathbf p$,
to distinguish it from the product $E$. There
is a positive measure $\nu$ on $[0,\infty)$
of polynomial growth such that
$$
 \|Y_\mu(h)\Omega\|^2\le
    C\int d\nu(m)\int d^3\mathbf p\
      E_{\mathbf p}^{\,3-2\gamma}
      |\widehat h(E_{\mathbf p},\mathbf p)|^2 .                     \tag{3}
$$
For $\Theta$ this is Stress (12).
For the improvements its proof gives the
same bound for every row. Indeed the
axial vector spectral weight at positive
mass costs at most $E_{\mathbf p}^2/m^2$
under the boost, with the inverse square
already in its locally finite polynomially
bounded mass measure. At mass zero the
vector is along the null momentum and
each component is bounded in modulus by
the energy times the scalar amplitude.
A derivative, including $\partial_4$,
costs at most another $E_{\mathbf p}$ in
the amplitude and kills any origin atom.
The shell measure divides the square
by $E_{\mathbf p}$. This gives (3).

For a supercurrent use Charge limits Lemma 2.
At positive mass in (6) there the bound on
the spin sum has the boost factors
$E_{\mathbf p}/m$ and $E_{\mathbf p}^2/m^2$.
The two nonnegative rest weights enter as
$(4s+2s')/(3m^3)$ after removing the energy
cube, exactly the density in Norm charges
(4)–(5). At mass zero the surviving
spinor-vector line in that lemma carries
a factor at most $C E_{\mathbf p}^3$
in the square and there is no separate
origin term. Dividing by $E_{\mathbf p}$
gives (3) with exponent two. The same
estimate holds for the reflected current.
All these single-field vacuum laws carry
over by the common-space identifications
in Operators §7, Space §4 and Real §§2–3.

For $j\ge0$ time derivatives and either
$l=0$ with $g_R=\chi_R$ or $l=1$ with
$g_R=\partial_i\chi_R$ along a spatial
axis $i$, one obtains
$$
      \|Y_\mu(\eta_R^{(j)}\otimes g_R)\Omega\|
                    \le C_j R^{\gamma-l-j}.                          \tag{4}
$$
Indeed differentiation gives $R^{-j}$
times the transform of the fixed derivative
at $RE_{\mathbf p}$. The spatial transform
is $R^{3-l}$ times the fixed transform at
$R\mathbf p$. Bound
$E_{\mathbf p}^{3-2\gamma}
|\widehat{\eta^{(j)}}(RE_{\mathbf p})|^2$
by $C_bR^{-3+2\gamma}(1+m)^{-b}$ for
$b$ large. The spatial integral gives
another $R^{-3}$. Thus the squared power
is
$$
       6-2l-2j-3+2\gamma-3=2\gamma-2l-2j .
$$
These estimates survive any fixed energy
graph weight by increasing the transform
decay order, with no lower mass cutoff.

## 3. Continue the closed surface as a vector

Use $b_-,b_+$ of Ends (3) with $n=4$.
Their integrals are one. Put
$$
               b(s)=\int_{-\infty}^{s}(b_-(u)-b_+(u))\,du .
$$
This is smooth compact in positive time and
one on a neighborhood of all times of $E$.
For all sufficiently large $R$ use the
Euclidean profile $b(x_4-w)\chi_R(\mathbf x)$
for real $w$ near zero. It encloses $E$
in the positive half and stays away from
every reflected positive class. Pairing the
resulting vector against these classes,
Ward (1)–(2), Positive energy §§1, 4 and
Charges (2), (4) identify it with $G[E]$.
Indeed the translation flux is minus the
common positive profile derivative, whose
time and spatial classes are $H[E]$ and
$\mathrm iP_j[E]$. Each improvement gives
zero by the Hessian cancellation of Freedom.
The two odd fluxes have exactly the indicated
order and normalization.

Use $L,U$ of Ends (1) with $Y_4$ and
$g_R=\chi_R$. For each spatial component
$i=1,2,3$ let $v_{R,i}$ be Strip (1)
for $Y_i$, $g_R=\partial_i\chi_R$ and
the time profile $b$. Separating the terms
of the differentiated enclosing profile
now gives
$$
       \int b_-(s)L(s+w)\,ds
       -\int b_+(s)U(s+w)\,ds
       +\sum_{\substack{i=1,2,3\\\mathrm{spatial\ frame}}}
                      v_{R,i}(w) = G[E] .                           \tag{5}
$$
The upper-end parity sign is already in $U$.
For the real $w$ under consideration (5)
is equality of vectors by the preceding
test and density. Each endpoint is holomorphic
for $|\operatorname{Re}w|$ small and all
imaginary parts by its fixed heat margin.
The side terms are holomorphic for the same
real range and $|\operatorname{Im}w|<R/4$
by Strip, reducing the real range if needed.
Use holomorphic uniqueness on this rectangle.
In particular (5) holds for $w=-\mathrm i t$
at all times used by $\eta_R$.

Integrate (5) against $\eta_R$. The two end
errors in Ends (4) are at most $C R^{3-4}$
in each graph norm. For a side term use
Ends (5)–(7) with $l=1$ and exponent
$\gamma-1$ there by (4) here. Choose
the interval for Strip (1) to contain
the fixed shift $L_0$ of Ends §3.
The side bound is
$$
              C_k(R^{\gamma-1}+R^{3-1-4}).
$$
This proves (2). The movement through the
times of $E$ used only the spatially distant
supports of the side terms. The two ends
were always continued within their respective
time gaps.

## 4. Commutators with a completed slab

Let $F$ be another homogeneous completed positive
word in a slab of width $\tau'$ with strict
margins and $B=\mathbf O(F,\tau')$. Its class
is $[F]=B\Omega$. Use the graded commutator
$[X,A\}=XA-(-1)^{|X||E|}AX$. There is a
one-scale estimate with **no** vacuum term:
$$
   \boxed{\displaystyle
      \|(1+H)^k([Y_4(h_R),A\}-[G,A\})[F]\|
                    \le C_{E,F,\tau,\tau',k}R^{\gamma-1}.}           \tag{6}
$$
Indeed $A[F]$ is the class of
$E\,T_{\tau e_4}F$ and the corresponding
slab operator is $AB$ by composition.
Apply (2) to this product and to $F$ alone.
In the first application the vacuum term is
$(-1)^{|Y|(|E|+|F|)}AB\,Y_4(h_R)\Omega$.
The second, multiplied on the left by
$(-1)^{|Y||E|}A$, has exactly the same term.
Subtract. The remaining second error is
controlled by boundedness of $(1+H)^k A$.
Both commutators are defined on the stated
vectors by Slab (3), Operators (5) and
Positive energy (4)–(5).

By Charges (2) the limiting actions in (6)
are the bounded operators of the actual
enclosing Ward actions, including the
incident contacts inside $E$. The estimate
is per fixed pair of products, with no
assumed uniformity on the Hilbert unit
ball. For real tests the reflected current
combination gives the adjoint action on
the common smooth energy domain by Operators
Theorem 2. No convergence of individual real
odd charges on the vacuum has been inferred.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
