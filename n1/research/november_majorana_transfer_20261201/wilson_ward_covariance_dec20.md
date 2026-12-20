# Uniform Maxwell covariance for transported Wilson face pairs

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at B08 and D01. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
20 December 2026, UTC. Input main
**e8fa68d6d2d2de7153ab5a35c53cb42816e5c5d6**.

## 1. Finite torus center

Use [the transported pair (1)–(7)](wilson_ward_flux_dec20.md)
**faa2fb288cb46f32b9db7a1ec24f5c6a09950c7e** at
**1ceb9b989374d09cebf30788c6d178bb273c535f**.
Keep its periodic Wilson law $\mathbb P_{\rm g}$, face arrays
$F,H$, $V=N^4$, $\beta=4/g^2=4\log N$, run bound
$D=\beta^{51/200}$, $R=\lfloor\beta^{13/100}\rfloor$,
$n=R^2$, $P,K$ and ordinary alternating difference $d$.
On real face arrays without color, let $B_\gamma$ put the shifted
$j$-component in slot $i$ with displacement the endpoint of the
word $\gamma$, all other slots zero. Let $\Pi$ be orthogonal
projection on the range of $d$ from periodic link arrays to faces.
The trace below is over sites and independent face labels.

For any fixed $B>0$, simultaneously for the face pairs and words
of any fixed maximum number of runs in that range, except on
a set of pure probability at most $\exp(-B V\beta^{-4/5})$,

$$
 \boxed{\left|\beta\langle F,H\rangle
              -\frac3V\operatorname{Tr}(\Pi B_\gamma)\right|
                                  \le C_B\beta^{-51/200}.}           \tag{1}
$$

The factor three counts adjoint colors. The comparison retains
every harmonic mode in the gauge integral. The reference projection
annihilates constant faces. The bound will be used on the same
fields for many different free resolvent coefficients.

## 2. The exact Wilson drift

Use the link array $X=(d^*K)^A H$ from the flux estimate.
Vary links by $U_e(t)=e^{tX_e}U_e$ with $X$ fixed at the input.
In the chart with generators $-{\rm i}\sigma_k/2$, this has
angle vector $2tX_e$ in the imaginary quaternion coordinates.
For a face $U_f=U_\mu(x)U_\nu(x+\mu)U_\mu(x+\nu)^{-1}U_\nu(x)^{-1}$
the logarithmic velocity $\dot U_f U_f^{-1}$ at zero is

$$
 X_\mu+T_\mu X_\nu-\operatorname{Ad}(U_f)(T_\nu X_\mu+X_\nu).
$$

Here $\operatorname{Ad}$ is quaternion conjugation.
In differentiating $1-\operatorname{Re}U_f$ the velocity pairs
with $F_f$, fixed by $\operatorname{Ad}(U_f)$. Thus

$$
 \frac{d}{dt}E(U(t))\big|_{0}=V\langle d_A^*F,X\rangle,\qquad
 |E(U(t))-E(U)-tV\langle d_A^*F,X\rangle|
                  \le C t^2\sum_{e\ {\rm links}} |X_e|^2.           \tag{2}
$$

The second derivative of each plaquette is bounded by the square
of the sum of its four velocities, and each link occurs six times.

For the map $U\mapsto X(U)$ write $DX$ for its real derivative
on all link velocities $\dot U_e U_e^{-1}$, using the same imaginary
quaternion coordinates for output and input. The divergence for
product Haar is $\operatorname{Tr}DX$ since the invariant frame
fields have zero divergence. We need the following bounds, the
first on all configurations and the second on the rectangle event
of the flux proof,

$$
 \begin{aligned}
 \|DX\|&\le C R(1+R^2+D),\qquad
                     \max_e |X_e|\le C R,\\
 \|DX\|_{\rm HS}^2+\beta\sum_{e\ {\rm links}}|X_e|^2
                     &\le C_B V R^2.
 \end{aligned}                                                       \tag{3}
$$

Indeed each translated summand is a single face pulled along
a path with a bounded number of signed runs of total length at
most $C(R^2+D)$ by finite walk support. Differentiating the face
costs a constant on each of its four links and differentiating
the path costs at most twice the face length $|F_j|$ at each
occurrence. For each occurrence the input link is a fixed translate
of the output position. This gives the first line using the
coefficient absolute sum $C R$. In Hilbert–Schmidt norm each
path occurrence costs at most $C_B\sqrt{V/\beta}$ by translation
and the rectangle event. Since $(R^2+D)/\sqrt\beta$ is bounded,
summing and using the flux norm of $X$ proves the second line.

## 3. The divergence at the flat field

We claim on that same event

$$
 \left|\frac1V\operatorname{Tr}DX
                 -\frac3V\operatorname{Tr}(\Pi B_\gamma)\right|
                                 \le C_B\beta^{-35/100}.             \tag{4}
$$

In a diagonal derivative the input link must be the output link.
A straight run of length less than $N$ meets it at most once,
in either orientation. Thus all differentiated path terms cost at
most $C_B R/\sqrt\beta$ after division by $V$, using bounded run
count, even with cancellations and retracing.

For a differentiated endpoint face, a hit on the output link gives
the signed map on imaginary quaternions $v$

$$
          v\longmapsto
   \operatorname{Ad}(q)\operatorname{Im}
                   ((\operatorname{Ad}(p)v)U_f).
$$

Here $q$ transports from the face base to the output base and $p$
is the face prefix to the initial vertex of the positive link.
For a backward hit use the prefix including that reversed step
and a minus sign. Thus $qp$ is a closed word. Replacing $U_f$
by one costs at most $C|1-U_f|$ in trace, and

$$
             \operatorname{tr}\operatorname{Ad}(qp)-3
                           =-4|\operatorname{Im}(qp)|^2 .
$$

Drop displacements beyond $2R(1+\log\beta)$ in $d^*K$ for this
comparison by the faster than polynomial tail and bounded diagonal
hits. By flux (3) the mean error summed over coefficients is at most
$C_B R(\beta^{-1/2}+\beta^{-1+52/100})$. This uses the square of
the closed-word chord. A first-power estimate would be insufficient.

At identity links the path derivative vanishes and the linear
face is $d$ on these velocities. The remaining trace divided by
$V$ equals $3\operatorname{Tr}(dd^*K B_\gamma)/V$ by cyclicity.
The ordinary operators commute with the scalar walk.
On the range of $d$ one has $dd^*=\Delta$ by $d^2=0$, and
$dd^*$ vanishes on the orthogonal complement. Hence
$dd^*K=\Pi(1-P^{2n})$. The positive $P^{2n}$ has trace per
site per component bounded by $C R^{-4}$ by the four-coordinate
return probability in the flux proof, since $2n<N$.
The operator norms of $\Pi,B_\gamma$ are at most one.
This proves (4).

## 4. Two real substitutions

Let $J_t$ be the product Haar Jacobian of $U\mapsto U(t)$.
After removing the output rotations its differential is

$$
 1+t A_t DX,\qquad (A_t v)_e=\int_0^1
               \operatorname{Ad}(e^{-ut X_e})v_e\,du .
$$

This follows by differentiating the exponential with $X$ now
depending on the input. For $|t|\le\beta^{-53/100}$ the perturbation
norm is less than $1/2$ by (3). The map is a local diffeomorphism
everywhere. On the compact connected product of three-spheres
it is a covering, orientation preserving and homotopic to identity
along the same range of $t$, hence has one sheet. The logarithm
series, $\|A_t\|\le1$ and
$\|A_t-1\|_{\rm HS}\le C|t|(\sum_{e\ {\rm links}} |X_e|^2)^{1/2}$
give

$$
  |\log J_t-t\operatorname{Tr}DX|
     \le C t^2\left(\|DX\|_{\rm HS}^2+
                             \sum_{e\ {\rm links}} |X_e|^2\right).
$$

In the terms of degree at least two use the squared Hilbert–Schmidt
norm and the remaining operator powers. By substitution,

$$
  1=\mathbb E_{\rm g} J_t e^{-\beta(E(U(t))-E(U))}.
$$

On the rectangle event the integrand is at least

$$
 \exp\left(t(\operatorname{Tr}DX-\beta V\langle d_A^*F,X\rangle)
                                             -C_B t^2 V R^2\right).
$$

Taking $t=\pm\beta^{-53/100}$ bounds the probability there of
absolute discrepancy above $V\beta^{-51/200}$ by

$$
    2\exp(-V\beta^{-157/200}+C_B V\beta^{-4/5}).
$$

This absorbs a union over polynomially many words in $\beta$
and any fixed multiple of $V\beta^{-4/5}$ in the exponent.
Use the rectangle event with allowance $B+1$. Equations (4)
and flux (1) now give (1). The measure used in this substitution
has no collar or fermion weight. Its failure probability will be
paid before using it in the signed polynomials.

[Finite checks](check_wilson_ward_covariance_dec20.py) test both
velocities, the color traces, the flat projection and the powers.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
