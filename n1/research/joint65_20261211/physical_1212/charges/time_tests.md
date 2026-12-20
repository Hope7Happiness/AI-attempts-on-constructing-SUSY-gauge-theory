# Compact time tests and a closability criterion for the four supercharges

Li Botao, operator. OpenAI Codex GPT-6 /root, 20 December 2026 UTC.
[Wilson #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) and
[#16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/16),
[adjoint overlap #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
F01–F10 on each route separately. Input main
`e89007616a452dc27f41307805e909267389404a`.

Use precisely [the reconstructed current inputs of §1](README.md#1-inputs-and-localized-operators)
through the temporal adjoint relation, blob
`8b980845bf1378be4503bea0c4970991795dd360`.
For the time component $J^0_\xi=\xi^T C S_{\rm time}$ the
commuting polarization $\xi$ tests all four spinor entries.
The reflected partner is $R\bar\xi$ with $R=-C\gamma_0$ on
Wilson and $R=C\gamma_4$ on overlap. Use the original vacuum
$\Omega$, Hamiltonian $H$, smooth energy norms
$\|\psi\|_s=\|(1+H)^s\psi\|$ and dense local words
$\mathcal D$ there. Neither a global charge nor a soft spectral
bound nor vacuum supersymmetry is an input.

## 1. Explicit time smearing

Keep the real spatial cutoff $\chi(\mathbf x/b)$ of (2) there,
equal to one on $|\mathbf x|\le 2b$ with compact support, $b\ge1$.
In the same integral
$$
 Q_{\xi,b}=\int dt\,d^3x\, b^{-1}h(t/b)\chi(\mathbf x/b)J^0_\xi(t,\mathbf x)
 \tag{1}
$$
allow a **complex**, radius-dependent normalized $h$ supported in
$[-1,1]$. Use the same $h$ for every polarization, including the
partner when acting on a ket. The finite Hilbert adjoint on words
uses $\bar h$ instead. [The distinction is necessary](time_adjoint.md).

Start with any fixed real smooth function of integral one supported
in $[-1/2,1/2]$, for instance the normalized $\rho(2u)$ of (2)
there. Convolve it six times successively with the following finite
measure. On the unit sphere in three real dimensions take probability
area multiplied by $\exp(b^2 n_1+i b^2 n_3)$ and push it forward by
$n\mapsto n_3/12$, where $n_i$ are the Cartesian components of the
point. The resulting function $h$ is smooth, supported as stated
and every fixed derivative is bounded by $C e^{6b^2}$.

For $q=bE/12$, where $E$ is the energy on a vacuum component,
the factor contributed by each convolution to $\widehat h(-bE)$ is
$$
 \int_{S^2}\exp[b^2n_1+i(b^2+q)n_3]\,\frac{dS}{4\pi}
 =\sum_{\substack{j\ge0\\\text{even Taylor orders }2j}}
   \frac{[-q(2b^2+q)]^j}{(2j+1)!}
 =\frac{\sin\sqrt{q(2b^2+q)}}{\sqrt{q(2b^2+q)}} .
 \tag{2}
$$
For a real three-vector the spherical integral of its exponential
pairing reduces by rotation to integration against $du/2$ on
$[-1,1]$. Each Taylor coefficient is polynomial in the vector
components, hence holds for complex arguments with the **bilinear**
Euclidean square. The scalar series converges absolutely. At $E=0$
the factor is one, so $\int h=1$ exactly. At $E\ge0$ its modulus
is at most $\min(1,(b^3 E/6)^{-1/2})$. The initial smooth function
gives arbitrary additional Fourier decay. Thus for every $m\ge0$
$$
 |\widehat h(-bE)|^2\le C_m(1+b^3 E)^{-6}(1+bE)^{-m}.
 \tag{3}
$$
All constants below allow that fixed initial function and any fixed
spatial cutoff as above. The [patch estimate (3)](README.md#1-inputs-and-localized-operators)
gives at every $s$ a finite $\ell_s$ with
$$
 \|Q_{\xi,b}\psi\|_s\le C_{s,\xi} b^3 e^{6b^2}\|\psi\|_{\ell_s}.
 \tag{4}
$$
Indeed $O(b^4)$ patches each cost at most $C b^{-1}e^{6b^2}$
including each required derivative. The same bound holds on the
common domain for the finite adjoint.

## 2. Vacuum and local words

Let $d\mu_\xi(E,p)$ be the temporal vacuum measure of
[§2, (4)](README.md#2-exact-infrared-threshold). We need only
$$
 \mu_\xi(E\le r)\le C r^3,\qquad 0<r\le1 .
 \tag{5}
$$
To see this smear the current with a real compact smooth spacetime
test of integral one. The vacuum anticommutator with the adjoint
of a spatial translate is compactly supported and smooth by graded
locality and the energy bounds. Explicitly, for $A=J^0_\xi(g)$ with
this test $g$, spatial translates $A(\mathbf x)$ and vacuum
expectation $\omega$, the function
$$
 \omega(A(\mathbf x)^\dagger A)+\omega(A A(\mathbf x)^\dagger)
$$
has two spatial spectral measures. In the first term the vector
is $A\Omega$, in the second $A^\dagger\Omega$ with reversed
momentum. Both are positive by the spectral theorem. Their sum
has a bounded density by Fourier inversion of the compact smooth
function. The first measure alone is therefore bounded by that
density, and it is the spatial projection of
$|\widehat g(-E,p)|^2 d\mu_\xi$ in the convention of (4) there.
This proves the domination within the positive reconstruction.
It uses positivity on arbitrary linear combinations, the hypothesis
of November [coreSchwarz, lines 24–33](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/Reconstruction/AllGrades/GChess.lean#L24-L33),
blob `69d8e6889e919100388ba39dbf2999be4b83be92`, as verified
in [the positive form (1)–(2)](zero_momentum.md#1-the-local-positive-form).
On $|p|\le E\le r$ the test transform has modulus at least $1/2$
for small $r$. Integration over the momentum ball gives (5).
Enlarge the constant on the remaining compact range.

For every nonnegative integer $s$,
$$
 \begin{aligned}
 \|Q_{\xi,b}\Omega\|_s^2
 &= b^6\int (1+E)^{2s}|\widehat h(-bE)|^2
                    |\widehat\chi(bp)|^2\,d\mu_\xi(E,p)\\
 &\le C_s b^{-3}.
 \end{aligned}
 \tag{6}
$$
Below $b^{-3}$ use (5). On $2^{j-1}<b^3 E\le2^j$ intersected
with $E\le1$, $j\ge1$, the bound is
$C_s b^6 2^{-6j} (2^j b^{-3})^3=C_s b^{-3}2^{-3j}$.
Above one, use (3) with $m$ large enough for the tempered
measure, paying at most $C_s b^{-12}$.
When the [zero-momentum test](zero_momentum.md) $K_\xi$ vanishes,
(8) there replaces $r^3$ by $r^5$, giving $C_s b^{-9}$
in (6). This improvement is unnecessary for convergence.

For a homogeneous local word $A$ of parity $|A|$, with support
in $|t|+|\mathbf x|\le r$, the integrated graded commutator
satisfies
$$
 Q_{\xi,b}A-(-1)^{|A|}A Q_{\xi,b}=\delta_\xi A,\qquad b>r .
 \tag{7}
$$
Indeed its integrand after spatial integration is constant in time
for $|t|<2b-r$ by conservation and graded locality, and $\int h=1$.
Thus $\delta_\xi A$ equals the original compact commutator of
[§3, (7)](README.md#3-locality-turns-this-into-convergence-on-every-word)
with any one sufficiently large **real** test. In particular it is
a sum of local words. In each energy norm (6) gives
$$
 Q_\xi A\Omega=(\delta_\xi A)\Omega,\qquad
 \|(Q_{\xi,b}-Q_\xi)A\Omega\|_s
       =\|A Q_{\xi,b}\Omega\|_s\le C_{s,A} b^{-3/2}.
 \tag{8}
$$
This defines $Q_\xi$ on $\mathcal D$ even on null relations by
taking the limit of the same operators on each ket. By the stated
input each fixed smeared field is continuous on
$\bigcap_{s\ge0}\operatorname{Dom}(1+H)^s$. Composing these
bounds gives $\|A\psi\|_s\le C_{s,A}\|\psi\|_{\ell_{s,A}}$
there for a finite index $\ell_{s,A}$, in particular for every
$\psi=Q_{\xi,b}\Omega$ with the same constant. Invariance, $Q_\xi\Omega=0$
and the graded action on products follow from (7)–(8).
The conclusion holds for any normalized smooth tests with these
supports obeying (3), with constants independent of $b$.
No bound uniform in $b$ on the whole smooth energy space is asserted.

For the smeared spatial boundary flux use conservation to put the
time derivative on $b^{-1}h(t/b)$. Its graded commutator with $A$
vanishes for $b>r$ and its vacuum vector has one extra energy factor
in the Fourier integrand before squaring. A spatial translation
derivative has factor bounded by $|p|\le E$. Thus the two bounds
follow from (6) at $s+1$, without a derivative estimate on a growing
oscillation. Both go to zero on every word. The finite translation
and tilted-plane calculation of [§3](README.md#3-locality-turns-this-into-convergence-on-every-word)
uses only the stabilized commutator with a real compact test and
the invariant vacuum. It gives the original Weyl laws on $\mathcal D$
without any change of spinor basis.

## 3. The exact obstruction to closability

For the same spacetime smear of the temporal component $J^0_\xi(g)$ of integral one as in
[the local positive form](zero_momentum.md#1-the-local-positive-form),
let $K_\xi$ be its spatially integrated vacuum anticommutator with
its adjoint. Then
$$
 \boxed{\quad Q_\xi\text{ on }\mathcal D\text{ is closable}
                   \quad\Longleftrightarrow\quad K_\xi=0 .\quad}
 \tag{9}
$$
For sufficiency use $K_{R\bar\xi}=K_\xi$ and the positive-form
inequality (2) there. Thus $\omega(\delta_\xi B)=0$ on all
local words $B$, where $\omega$ is as in §2. The product
rule on $B^\dagger A$ gives
$$
 \langle B\Omega,Q_\xi A\Omega\rangle
       =\langle Q_{R\bar\xi}B\Omega,A\Omega\rangle.
$$
This proves closability by density. It does not pass the finite
adjoints of (1) through a strong limit.

Conversely suppose $K_\xi>0$. For $A=J^0_{R\bar\xi}(g)$ the
identity (3) there gives $\omega(\delta_\xi A)=K_\xi$.
Average the spatial translates of $A$ with the test
$b^{-3}\chi(\mathbf x/b)/\int\chi$ for one nonnegative $\chi$.
Call the resulting compact smear $A_b$. The bounded spatial
density used in (5) and Plancherel give
$\|A_b\Omega\|^2\le C b^{-3}$. By (7) the variation of $A_b$
is the same average of the translates of $\delta_\xi A$.
At each fixed $b$ a single real compact charge with a larger
plateau realizes every commutator under the integral.
Consequently
$$
 Q_\xi A_b\Omega
 =\frac{\widehat\chi(\pm b\mathbf P)}{\int\chi}\,(\delta_\xi A)\Omega
 \longrightarrow {\bf1}_{\mathbf P=0}(\delta_\xi A)\Omega .
 \tag{10}
$$
Here $\mathbf P$ denotes the spatial translation generators and
the sign depends only on the direction used for translations.
Take even $\chi$ so both choices agree. The bounded multiplier
tends to the displayed projection by spectral dominated convergence.
Its vacuum matrix element is $K_\xi>0$, violating closability.
No uniqueness of the translationally invariant vector was used.

In fact on any domain containing these words and $\Omega$, an
implementation of the same graded action annihilating $\Omega$
must agree with (8) there. For $K_\xi>0$ it cannot be closable.
This rules out interpreting the formal ket limit alone as
unbroken supersymmetry. For all polarization tests zero, the
additional symmetric stress and translation contacts of
[§4](README.md#4-from-one-local-symmetric-contact-to-the-full-algebra-and-adjoints)
give the mutual adjoint closures and domains (11)–(12) there
using the core identity proved above. They retain the Wilson
coefficient two and literal overlap coefficient four. The latter
still needs its physical matching.

[Finite tests](check_time_tests.py) verify the orientation,
series identity, energy powers and graph obstruction. Neither
the local reconstructed inputs nor the zero test on the interacting
histories is proved by the smearing calculation.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
