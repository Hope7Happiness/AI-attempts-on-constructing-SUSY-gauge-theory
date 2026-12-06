# Four-dimensional density from the Hessian of a fixed-plane Schur entry

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Input main `09adaa8444b7288438968e8df0dbdfe5625c39de`. In the [real Haar opening calculation](higher_order_real_fiber_opening.md), fix its neutral quartet projection, paired frames, and exterior of $M$ links. The $d=3M$ coordinates $z$ are the raw Lie coordinates of those links, with $M$ bounded independently of the volume $V=N^4$. Let $F(z)=V y(z)$, the four real components of the off-diagonal quaternion in the fixed-plane Schur Cayley transform $Y=S(1-S)^{-1}$. The cited calculation bounds $VY$ uniformly on a fixed complex polydisc about zero. The four real components on the real slice are restrictions of holomorphic functions on this polydisc. Indeed quaternionic entries in a paired complex matrix occur with their conjugates on the real slice, so their real and imaginary parts there are fixed complex-linear combinations of matrix entries. Cauchy's formula bounds every fixed-order real derivative uniformly on a smaller neighborhood.

**Hypothesis.** For every unit vector $\omega$ in the four-dimensional Euclidean target, the real symmetric Hessian of $\langle\omega,F\rangle$ at zero has at least nine eigenvalues of absolute value $\ge c>0$. The constant $c$ is independent of $N$ and of the eligible reference. This admits mixed signatures, arbitrary first derivatives and $d-9$ uncontrolled eigenvalues.

**Proposition.** For $0<h\le h_0$ and normalized Haar measure conditioned on the coordinate cube $[-h,h]^d$, the pushforward by $F$ has density at most $C h^{-8}$ with respect to four-dimensional Lebesgue measure. Here $h_0,C$ depend only on $c$, the polydisc, its bound, and the mask-size bound. For the original unnormalized product Haar measure $dU_M$, every target center $u$ and radius $s>0$ obey
$$
 \int_{[-h,h]^d} {\bf1}_{\{|F-u|\le s\}}\,dU_M
 \le C h^d\min\{1,h^{-8}s^4\}.                                      \tag{1}
$$

**Proof.** Write $z=h x$ and choose a fixed smooth, nonnegative radial function $\psi$ equal to one on the ball of radius $\sqrt d$ and supported in the ball of radius $2\sqrt d$. The exponential-coordinate Haar Jacobian is bounded above and below by fixed positive constants on the cube. Therefore the normalized cube probability in the $x$ variables is dominated as a measure by $C\psi(x)\,d^d x$. It suffices to bound the density of the latter smooth measure pushed forward by $F(hx)$.

At nonzero Fourier frequency $\xi$, put $\omega=\xi/|\xi|$ and $\lambda=h^2|\xi|$. Choose nine orthonormal eigenvectors of the Hessian at zero as in the hypothesis, and write $E$ for their span. In the induced Euclidean metric its restriction $H$ obeys $|Ht|\ge c|t|$ for $t\in E$. This choice is used pointwise at the single frequency $\xi$. Split $x=v+w$ orthogonally, with $v\in E$ and $w\in E^\perp$. At fixed $w$ let
$$
 \Phi(v)=h^{-2}\langle\omega,F(h(v+w))-F(0)\rangle,
 \qquad I(w)=\int_E e^{i\lambda\Phi(v)}\psi(v+w)\,d^9v .
$$
In the ball $|v+w|\le 3\sqrt d$ the bounded third derivative gives
$$
 \|D_v^2\Phi(v)-H\|\le C h\le c/2 .
$$
All derivatives of $\Phi$ of orders two through twelve are bounded independently of $h$ and $w$ on this ball. Its first derivative may grow as $h^{-1}$.

Squaring the integral and changing variables in its first factor gives
$$
 |I(w)|^2=\int_E d^9t\int_E e^{i\lambda[\Phi(v+t)-\Phi(v)]}
          \psi(v+t+w)\psi(v+w)\,d^9v .
$$
For $t\ne0$ differentiate the phase difference along the fixed unit vector $Ht/|Ht|$. On a neighborhood of the product support the segment from $v+w$ to $v+t+w$ lies in the larger convex ball. The directional derivative satisfies
$$
 D_{Ht/|Ht|}[\Phi(v+t)-\Phi(v)]
 =\int_0^1 \left\langle\frac{Ht}{|Ht|},D_v^2\Phi(v+rt)t\right\rangle dr
 \ge |Ht|-(c/2)|t|\ge (c/2)|t|.
$$
The derivatives in $v$ of orders one through eleven of the phase difference cost at most $C|t|$, by integration on the same segment. The reciprocal of the displayed directional derivative and its first ten derivatives are consequently bounded by $C/|t|$. Integrate by parts ten times in this direction, dividing by $i\lambda$ times this directional derivative at each step on the product support. The amplitude and its derivatives have uniformly bounded support and suprema. Combining the resulting bound with the trivial estimate, the inner integral is bounded by $C(1+\lambda|t|)^{-10}$ and vanishes for $|t|>4\sqrt d$. The nine-dimensional integral of this bound over that ball is at most $C(1+\lambda)^{-9}$, using the substitution $t\mapsto\lambda t$ for $\lambda\ge1$. Taking square roots and integrating over $|w|\le2\sqrt d$ gives
$$
 \left|\int e^{i\langle\xi,F(hx)\rangle}\psi(x)\,d^d x\right|
 \le C(1+h^2|\xi|)^{-9/2}.
$$
The same bound at $\xi=0$ follows by enlarging $C$. The integral over $\mathbb R^4$ of the right hand side is $C' h^{-8}$ since $9/2>4$. Fourier inversion for a finite measure with integrable Fourier transform gives the smooth-cutoff pushforward a bounded continuous density. Domination gives the normalized Haar pushforward an essentially bounded density with the same upper bound up to a fixed factor. Multiplying by the Haar volume of the cube, then integrating on a target ball, proves (1).

### Vacuum and undivided sources on this cube

The same fixed-plane identity gives $|\det S|^{1/2}=|F|^2/(V^2+|F|^2)$ exactly. The determinant of the hard block to power $1/2$ lies between $p_h e^{-Ch}$ and $p_h e^{Ch}$ by the trace-log bound in the cited calculation, where $p_h$ is its value at the reference. On the original gauge-energy window $E_R\le C\eta$ take $h=\beta^{-1/2}$ and use its [gauge comparison](local_index_change_probability.md). The original gauge density $w$ differs from $w(U_0)$ on the cube by factors between $\exp[-C(1+\sqrt{\beta\eta})]$ and $\exp[C(1+\sqrt{\beta\eta})]$. For the original vacuum $p_0=|\det D|^{1/2}$ equation (1) at the origin yields
$$
 \int_{[-h,h]^d}{\bf1}_{\{|F|\le s\}}p_0w\,dU_M
 \le C w(U_0)e^{C(1+\sqrt{\beta\eta})}p_h V^{-2}h^{d-8}s^6 .
$$
Conversely, choose $s=\delta h^2$ with a fixed $\delta>0$ small enough that the normalized cube probability of $|F|\le s$ is at most $1/2$. On its complement $|F|^2\ge\delta^2 h^4$, and everywhere $|F|\le C$ by the holomorphic bound. Thus
$$
 \int_{[-h,h]^d}p_0w\,dU_M
 \ge c' w(U_0)e^{-C(1+\sqrt{\beta\eta})}p_h V^{-2}h^{d+4}.
$$
More generally if $0\le J(U)\le A_N$ on the cube, where $J$ is any undivided source weight, its integral against $w\,dU_M$ on $|F-u|\le s$ is at most $C A_N w(U_0)e^{C(1+\sqrt{\beta\eta})}h^{d-8}s^4$. Dividing by the last vacuum lower bound costs at most
$$
 C\frac{A_N V^2}{p_h}e^{C(1+\sqrt{\beta\eta})}\,\beta^6 s^4.
$$
Using this last inequality for physical small poles requires an upper bound on the actual source and an implication from the physical-pole condition to a bound on $|F|$. The nine-eigenvalue hypothesis at eligible references is an independent input to (1).

Signed by OpenAI Codex, independent calculation `spatial_review`.
