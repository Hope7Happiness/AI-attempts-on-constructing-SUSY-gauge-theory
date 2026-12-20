# Long spatial transports in the original signed Wilson vacuum

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **01602283ec553cf90ba41e1f79f72ce05f74328b**.

Use the [spatial representation (1),(5)](wilson_thermal_lift_dec20.md)
at **a07b01aab1667d8b1ae3e366500b565050f3fda5** and
[spin comparison (1)](wilson_twist_pressure_dec20.md)
at **2f626efe95020667e18d03e3536e85b36c67519a**.
Keep $\beta=4/g^2$ with $\beta/\log N$ in a compact positive
interval, $m\in J\Subset(-1,\infty)$, periodic links and spatial
spin, antiperiodic time, negative Majorana exponent and charge
divisor on $N^4$. Divide by the original thermal $Z_1$.

## 1. The path and its unselected links

Let $P$ be any straight spatial path of $1\le L\le N$ consecutive
bonds on one slice, including a winding path when $L=N$. Use the
ordered transport $U(P)$ and let $U_{\rm out}$ contain **every**
other spatial bond of that slice. Insert any ordered product of
$p$ original Majorana rows of Euclidean norms at most one on the
slice, with coefficients measurable in $U_{\rm out}$. Write $\nu$
for the resulting measure of $(U_{\rm out},U(P))$ and $\nu_{\rm out}$
for its first marginal. No signed integrand is replaced by its
absolute value. In the total variation norm, testing by all complex
Borel functions of modulus at most one,
$$
 \boxed{\displaystyle
 \|\nu-\nu_{\rm out}\otimes dg\|_{\rm TV}
 \le C C_J^p\left(e^{-cL/\beta}+
                         \sqrt{\frac{\beta^{31/32}}N}\right) .}      \tag{1}
$$
Here $dg$ is $SU(2)$ probability Haar. The statement includes
$p=0$, arbitrary coincident rows and the entire mass interval.
It allows unselected links immediately next to each path bond.
For several disjoint straight paths replace the right side by
the sum of their bounds when the rows depend only on the
remaining links. This follows by removing one argument at a time.

## 2. A circle on the spatial state

Let $P_{\rm G}$ be the gauge projection on spatial links and Fock
space. With $W$ as in spatial representation §4 and the original
kinetic convolution $K$, put
$$
   G=W K^{1/2}P_{\rm G},\qquad T=G^\dagger G,\qquad
   T'=GG^\dagger,\qquad \rho_s=(T')^N/Z_1.
$$
Use $T$ on the invariant input space. Its trace of order $N$ is
$Z_1$ since $W^\dagger W=B$. Work on the **full** enlarged output
space for $T'$. Its range is in the simultaneous invariants for
$U,Y$ and Fock. The output expectation of any bounded spatial
multiplier and the matrix of the rows in spatial representation
(1) equals the original insertion by cycling $G,G^\dagger$.
This works for open entries too, with projections on the two
neighboring kinetic cuts.

For a traceless anti-Hermitian $X$ of fundamental norm one and
real $t$, use the [prefix change (2)](wilson_weighted_lines_dec12.md).
For the actual oriented links $V_j$ of $P$ and prefixes
$P_j=V_1\cdots V_j$, $P_0=1$, it is
$$
 V_j(t)=P_{j-1}^{-1}e^{tX}P_{j-1}V_j,\qquad
                       P_j(t)=e^{jtX}P_j .
$$
The inverse is used for the positive link at a backward occurrence.
The prefix coordinates carry product Haar by triangular invariance.
This is therefore a unitary circle action by pullback $C_X(t)$ on
functions of $U$, leaving $Y$ and Fock fixed. Write
$C_X(t)=e^{\mathrm i t D_X}$ for its self-adjoint integer-frequency
generator. A site rotation conjugates $X$ at the start of the path,
including when the path winds. The spectral law of $D_X$ under
$\rho_s$ is independent of $X$ and the path translate by the
simultaneous covariance. Disjoint paths give commuting circles,
even when their endpoints meet.

For $|u|\le1$ and $z>0$ we prove, for fixed uniform constants
$A,C>0$,
$$
 \boxed{\displaystyle
 \operatorname{Tr}\rho_s\log(1+z\,e^{-A\beta u^2L-2uD_X})
        \le\log(1+z)+\frac{CL}{N\beta^{1/32}} .}                    \tag{2}
$$
Both signs of $u$ are allowed. This estimate will use only a
logarithmic moment, without inferring an exponential moment
from a tail probability.

## 3. The positive insertion before closing the trace

In every spatial line parallel to $P$ take $\lfloor N/L\rfloor$
disjoint translates. The collection $\mathcal P$ has
$d=N^2\lfloor N/L\rfloor\ge N^3/(2L)$ paths. Give them independent
directions uniform on the conjugacy sphere. For a subset $S$
write $C_S$ for the product of their pullbacks at $t=\mathrm i u$
on the original spatial variables, acting also on the enlarged
space by leaving $Y$ fixed. Form the positive operator
$$
 T_S=(C_S K^{1/2}P_{\rm G})^\dagger B(C_S K^{1/2}P_{\rm G}),
 \qquad
 \widehat T=\mathbb E_X\sum_{S\subset\mathcal P}
                 (z e^{-a\beta u^2 L})^{|S|}T_S ,
                                                                         \tag{3}
$$
where $a$ is a sufficiently large fixed constant. In particular
$T_\emptyset=T$.

At fixed cutoff these formulas are defined by analytic evaluation.
The kernel of $K^{1/2}$ converges locally uniformly on complexified
links with all derivatives. Indeed each one-link multiplier is the
square root of $2e^{-\beta}I_{j+1}(\beta)/\beta$ in doubled spin
$j$, with factorial decay before the square root by the Bessel
series. Representation entries on compact sets grow at most
exponentially in $j$, by symmetric powers, and dimensions are
polynomial. Products and Haar averaging retain locally uniform
bounds at fixed cutoff. The same holds for $G$ by the two scalar
exponentials in $W$. Thus the continued maps are Hilbert–Schmidt.
They agree with spectral continuation of the circles on their
inputs by shifting the periodic integration contour for each
Fourier coefficient. In particular all the positive forms
on these vectors are finite and arrows with daggers in (3)
denote adjoints of the continued operators.

At the deformed links the Fock factor of $W$ is fixed. Therefore
by (5) of the spatial representation, on the input space
$$
 \begin{aligned}
  T_S &\ge e^{-C_J\beta u^2 L|S|}G^\dagger C_S^\dagger C_S G,\\
  \widehat T &\ge G^\dagger\,\mathbb E_X
        \prod_{R\in\mathcal P}
            (1+z e^{-A\beta u^2L-2uD_{X_R}})\,G,
                  \qquad A=a+C_J .                                  \tag{4}
 \end{aligned}
$$
In the first line read the right side as a square on $G$.
Indeed $C_S G$ has the same continued input vector as in $T_S$
and the scalar weight $|v(U')w(U',Y)|$ instead of $v(U)w(U,Y)$.
Integrating the latter against $\widetilde F(Y)$ gives $B$.
No commutation between a Fock density and a translation is used.

Put $h=\lfloor N/2\rfloor$, $b=N-2h$ and
$$
    Q=Z_1^{-1}\operatorname{Tr}
               T^b(T^{1/2}\widehat T T^{1/2})^h .
$$
For the unit eigenvectors $\psi_i$ of $T$ at positive eigenvalues
$\lambda_i$ set $\phi_i=G\psi_i/\sqrt{\lambda_i}$. Jensen for the
power in each vector, followed by log concavity, yields
$$
 \begin{aligned}
 Q&\ge\sum_{i\ {\rm states}}\frac{\lambda_i^N}{Z_1}
       \left(\frac{\langle\psi_i,\widehat T\psi_i\rangle}
                        {\lambda_i}\right)^h,\\
 \log Q&\ge h d\operatorname{Tr}\rho_s
                      \log(1+z e^{-A\beta u^2L-2uD_X}) .             \tag{5}
 \end{aligned}
$$
For the last line apply scalar log concavity to the average
over directions and the joint spectral probability of the
disjoint circles in $\phi_i$ in (4). Sum the logs of their
factors and use translation and conjugation invariance after
the thermal mixture. The logs are nonnegative. This argument
does not assign a joint spectral law to different directions
on a single path.

## 4. Transverse transfer with the original temporal integrations

Cycle the powers in $Q$ to alternate $h$ marked spatial slices
with $h$ ordinary slices, with one more ordinary slice for odd
$N$. In each term of (3) the $X$-average commutes with site
rotations on the original space, by independent conjugation at
the starting vertices. More explicitly each continued pullback
is carried into the one for the conjugated directions, and $B$
is equivariant. Thus the two neighboring $K^{1/2}$ factors at
any intervening kinetic cut give one $K$ with a single Haar
projection. The projection commutes with $K^{1/2}$. It can
be written as the integral of the simultaneous site rotation
on the spatial links and Fock space.

In the kernel from an ordinary slice to a marked one the resulting
factor at the marked end is $K(U',U_-)$ instead of $K(U,U_-)$,
where $U_-$ includes the site rotation on the neighboring links.
For the other side it is $\overline{K(U',U_+)}$ instead of
$K(U,U_+)$. Indeed composing the two half kernels gives this
identity at real rotation parameter, hence for each continued
half separately. This is the reason for leaving unmarked neighbors.
Both rotations can be placed on the neighboring ends of the
kernels. In the coherent trace these are precisely the original
temporal links by the [temporal Haar identity through (38)](../wilson_physical_flux_current/ward_compression.md).
The density at the marked slice in (3) is still $B(U)$, with
the real spatial links.

The scalar ratio on either side for one selected bond has form
$$
       \exp\{\tfrac\beta2
          \operatorname{tr}_{\mathbf2}[(e^{\mathrm i u X_e}-1)H]\}
$$
or its conjugate. Here $H\in SU(2)$ is the relative plaquette,
and the generator is a unitary conjugate of $X_R$ or its
negative, by the actual path prefix and link. The real part
of the exponent is at most $\beta(\cosh u-1)$ since
$\operatorname{tr}(X_e H)$ is real. Take $a=4$ in (3), so
$2(\cosh u-1)\le a u^2$ for $|u|\le1$. For every selected
path the product of ratios including its damping then has
modulus at most one. Averaging its direction makes this
a gauge invariant function since the initial frame is
integrated. The functions multiply over disjoint paths. No
change was made to the Fock or temporal Haar integrations.

Choose a spatial axis perpendicular to $P$. Each path, its
prefixes, both neighboring temporal strips and their temporal
links belong to a single slice for transfer in this axis.
The damped averaged functions are consequently bounded scalar
multiplications there. For any expanded selection of paths,
group them on their respective transverse slices. With $\Pi$
the parity unitary at the periodic seam and $T_\perp$ the
positive spatially centered transfer in that axis, the modulus
of the selected integral is bounded by
$$
  |\operatorname{Tr}\Pi\, H_1 T_\perp\cdots H_N T_\perp|
           \le \|T_\perp\|_N^N\le Z_4 .
$$
Here the $H_j$ are products of the bounded multiplications.
The first bound is Schatten Hölder. The second uses the
[axis rotation and change of a single spin sign](wilson_twist_kinetic_dec20.md),
§1, with [the parity rule (4)](../joint65_20261211/wilson_all_periods_dec12.md).
In particular changing the transfer sign leaves the untouched
signs fixed, and changing the remaining periodic signs can only
increase the partition. This argument takes moduli **after**
the signed trace. The number of possible selections is counted
with its exact polynomial weights, giving
$$
        Q\le (Z_4/Z_1)(1+z)^{hd}.
$$
Now $hd\ge N^4/(6L)$. Use the spin comparison
$\log(Z_4/Z_1)\le C N^3\beta^{-1/32}$ once and apply (5).
This proves (2).

## 5. Frequency separation without a sum over spins

For $k\ge1$ use $u=\kappa/\beta$ with
$0<\kappa\le \min(1,1/(4A))$ and $z=e^{-\kappa k L/(4\beta)}$.
On $D_X\le-kL/2$ the logarithm in (2) is at least
$\kappa kL/(2\beta)$. Reverse $u$ for the opposite side. Hence
$$
 \operatorname{Tr}\rho_s{\bf1}_{\{|D_X|\ge k L/2\}}
     \le C\left(\frac{\beta^{31/32}}{kN}
           +\frac{\beta}{k L}e^{-\kappa k L/(4\beta)}\right).       \tag{6}
$$
One can use the smaller of this bound and one.

For $g=e^{tX}$ and a bounded test $f$ of modulus at most one,
subtract $f(U_{\rm out},g U(P))$ from $f(U_{\rm out},U(P))$.
The difference as a multiplication along the circle has period
$2\pi/L$ and mean zero. Thus it connects only frequencies
differing by a **nonzero** multiple of $L$. This follows also by
integrating the conjugated operator between two frequency vectors
over a period. The normalized matrix of all the coherent rows in
(1) of the spatial representation is unchanged on the circle
since it depends only on $Y$ and $U_{\rm out}$. Denote the combined
multiplication by $H$. Then, for $P_0={\bf1}_{\{|D_X|<L/2\}}$,
$$
  P_0 H P_0=0,\qquad \|H\|\le2 C_J^p,\qquad
  |\operatorname{Tr}\rho_s H|
                 \le 2\|H\|\sqrt{\operatorname{Tr}\rho_s(1-P_0)}.
$$
The last inequality uses $H=(1-P_0)H+P_0 H(1-P_0)$ and
Cauchy–Schwarz. This is on the full enlarged space, before
any projection of intermediate colors. Every $g\in SU(2)$
has the indicated form. Integrate $g$ against Haar. Use (6)
with $k=1$ for $L\ge\beta$ and the norm bound for $L<\beta$.
This proves (1) without differentiating the test, expanding it
in characters or paying a dimension factor.

In particular for fixed terminal side $n$ and $N=nb$ the
$3n^3$ spatial edge products in a single root slice have total
variation distance in this norm at most
$C n^3(e^{-cb/\beta}+\sqrt{\beta^{31/32}/N})$ from independent
Haar, also jointly with the remaining spatial links as in (1).
This includes all Fourier labels at once. Temporal edge products,
many time slices without separation, and sums of physically
rescaled composite sources are separate questions. There is no
bound on the absolute Pfaffian relative to $Z_1$.

[Exact checks](check_wilson_thermal_path_dec20.py) test the prefix
action, the two continued kernels, the trace powers, path packing
and the frequency projections.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
