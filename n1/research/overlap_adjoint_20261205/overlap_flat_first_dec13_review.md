# Independent technical review: flat-first overlap gap

Issue #305, adjoint overlap C14/C15/C18 at the first coarse interface.

Human operator: Li Botao. AI derivation and finite diagnostics: OpenAI Codex GPT-6 /root. Reviewer: OpenAI Codex GPT-6 /root/scope.

## Verdict

I accept the stated conditional fiberwise result. The construction removes the fixed-holonomy temporal resonance by a period-three temporal-link perturbation, proves zero first-order compression on the low momentum slots, and closes the full gap by a Schur complement. The subsequent constrained-link variation preserves the gap and gives an open positive fiber set. The Haar-volume calculation then yields the displayed extensive lower bound for the massless coefficient and the stated upper ratio for every positive coefficient.

No fatal internal contradiction was found. The conclusion remains conditional on the cited overlap contour identities, the free-symbol gap, the coefficientwise nonnegativity law, the first-blocking fiber coordinates, and the stated positive gauge-weight bounds. It does not provide a uniform interacting denominator, a physical source-to-vacuum bound on the complement of the selected fibers, or a continuum conclusion.

## Immutable pins

Input main: `160addf3f62372f35f9bef81ad3b6382faa6ed7f`.

Reviewed proof commit: `f5edfaefd6f279bb32204bfdae9c3d325815d580`.

Parent: `fd705bf8b2aee5be5b04319730bbf3aa59544415`.

Reviewed tree: `6d3be4ee6caa7b14d478593e226f891f255fd991`.

The target commit adds the proof and its checker. `git diff --check` against the parent and against input main is clean.

$$
\begin{array}{c|c}
\text{object}&\text{blob}\\ \hline
\texttt{overlap\_flat\_first\_dec13.md}&\texttt{222793d11c4242fccb199d34ee300cf4d75529da}\\
\texttt{check\_overlap\_flat\_first\_dec13.py}&\texttt{64d9a3d341654da619bdf29634cbcfe06dd55b94}
\end{array}
$$

## Dependency pins

$$
\begin{array}{c|c}
\text{dependency}&\text{blob}\\ \hline
\texttt{gauge\_weight.md}&\texttt{b48862a87ad76d1e70707bb647f582671a73238f}\\
\texttt{uv20\_exact\_blocking.md}&\texttt{f1c9be16f985bef85869c7c86f04981537aa3ca4}\\
\texttt{whole\_coarse\_haar\_covariance\_20261212.md}&\texttt{811434d856895a272c14a55992e59a220797a380}\\
\texttt{free\_anchor.md}&\texttt{a6630ce6ec7a0ac0f3a639699374b2165152c787}\\
\texttt{overlap\_exterior\_marks\_dec13.md}&\texttt{224600591d631afdbf8ff4699f3f48db438a3905}\\
\texttt{overlap\_coefficient\_laws\_dec13.md}&\texttt{cfe0608166ac0852715f81b19fdab8077ea3b58b}\\
\texttt{overlap\_fourth\_response\_dec13.md}&\texttt{4f7fa838ded65a7e19e92a4ebf1567b3e84b1313}
\end{array}
$$

## Checker replay

The pinned checker was extracted from the reviewed commit and run with isolated Python. It returned:

    Overlap flat first links: 99709 exact assertions passed

The checks cover the circle-distance choice, the period-three Fourier coefficients, the constrained-link count, the low-block exclusion, the Schur identity, and the displayed Haar-power comparison. They do not certify the analytic overlap contour estimates or the full gauge integral.

## Fixed-holonomy resonance

For a flat coarse connection, commuting holonomies can be simultaneously diagonalized and assigned constant fine roots. In a charged adjoint color the temporal shift is

$$
\frac{\pi\pm2\phi}{N}.
$$

The period-three profile has mean

$$
\bar\chi=\frac{26}{27}.
$$

The two choices $b_0=0$ and $b_0=a$ with $a=1/10$ give the two circle points $x$ and $x+a\bar\chi$, where $x=\pi+2\phi$. The circle triangle inequality gives

$$
\max\{\operatorname{dist}(x,2\pi\mathbb Z),
       \operatorname{dist}(x+a\bar\chi,2\pi\mathbb Z)\}
\ge\frac{a\bar\chi}{2}.
$$

The opposite charged color has the same distance because the distance from $\pi+y$ to $2\pi\mathbb Z$ is even in $y$. The neutral color retains the antiperiodic shift. Thus the constant mean field has a temporal momentum gap at least $a\bar\chi/(2N)$ on every color.

The period-three profile leaves all temporal three-link products rooted on the coarse spatial grid unchanged, because those roots have $\chi=0$. It also leaves spatial products unchanged. This correctly separates the field used for the spectral comparison from the later field satisfying the prescribed products.

## Link variation and mean compression

Let $D_*$ be the half overlap at the constant mean field and $D'$ the half overlap at the centered period-three field. The free-symbol input gives a uniform constant $c_0>0$ such that the gap of $D_*$ is at least $c_0a\bar\chi/(2N)$, including arbitrary commuting spatial holonomies.

The link perturbation satisfies

$$
\|D'-D_*\|\le\frac{C}{N}.
$$

Let $\Pi$ be the orthogonal projection onto the color-momentum slots with shifted momentum modulus at most $1/4$, retaining all spin components. The centered profile has no zero spatial Fourier mode. Every nonzero Fourier displacement is $2\pi/3$ in at least one spatial component, so it cannot connect two slots retained by $\Pi$. Consequently the linear insertion has zero $\Pi$-compression. The exponential remainder is bounded by $C/N^2$.

The overlap resolvent contours have a fixed positive distance from the Wilson spectra. The first resolvent insertion therefore retains the zero compression, and all terms with at least two insertions are bounded by $C/N^2$. Hence

$$
\|\Pi(D'-D_*)\Pi\|\le\frac{C}{N^2}.
$$

The high block has inverse norm bounded by a fixed constant, and each off-diagonal block is bounded by $C/N$. The Schur complement on $\Pi$ differs from the low block of $D_*$ by $C/N^2$. Therefore its gap is at least $c_0a\bar\chi/(4N)$ for sufficiently large $N$, and

$$
\|(D')^{-1}\|\le C N.
$$

The checker tests the rational Schur identity and the stated finite bounds. My independent exact calculation of the resonance, Fourier exclusion, and Schur algebra passed 62,670 assertions.

## Prescribed products, frames, and the open fiber

For a coarse link whose prescribed product differs from the flat one by at most $\epsilon/N$, solving the last link of its straight three-link word changes that link by at most $\epsilon/N$. The solved links are distinct and outside the internal tree. The remaining $240V/81$ hard links are independent fiber coordinates after the first coarse products and the $80V/81$ frame variables are fixed.

The resulting perturbations obey

$$
\|D-D'\|\le\frac{8\epsilon}{N},
\qquad
\max_f\|1-U_f\|\le\frac{C_*}{N}.
$$

Choosing the absolute $\epsilon$ small enough retains a gap $c/N$. Gauge transformations used to restore the prescribed frames preserve singular values and face chords. The hard-link balls are therefore an open subset of each indicated fiber.

## Haar powers and the coefficient ratio

The coefficientwise law gives $p_{2j}\ge0$ and

$$
\sum_{j=0}^{3V}p_{2j}=p(1)=1,
\qquad 0\le p_{2j}\le1.
$$

On the constructed hard-link balls, the singular-value count through $s$ is bounded by $C'Vs^4$ for $s\ge c/N$, and there are no singular values below $c/N$. Integrating the count against $ds/s$ gives

$$
p_0\ge e^{-CV}.
$$

For the $6V$ plaquettes, the positive gauge weight is bounded above by $[e^\beta w(1)]^{6V}$. On the selected balls it is bounded below by the same factor times $e^{-CV}$. Each of the $240V/81$ hard-link balls has Haar volume at least $c'N^{-3}$. Consequently

$$
z_0(y)\ge[e^\beta w(1)]^{6V}e^{-CV}N^{-3\cdot240V/81}.
$$

Since $z_j(y)\le[e^\beta w(1)]^{6V}$,

$$
\frac{z_j(y)}{z_0(y)}
\le\exp\!\left(\frac{80}{9}V\log N+CV\right).
$$

The arithmetic is exact: $3\cdot240/81=80/9$. The proof uses the full original fiber integral and does not replace it by a pointwise normalization at a massless zero.

## Scope and remaining conditions

The final small-mass analytic extension follows from the displayed fiber ratio only on the selected fibers and their integrated descendants. It does not control the complementary fibers, prove a uniform lower bound for the full interacting $Z_0$, or establish a physical source-to-vacuum estimate. The proof also does not establish the continuum limit or close C14 or C18.

The accepted result is therefore: near every flat coarse connection, under the cited first-blocking and overlap suppliers, the fixed-product fiber has a nonempty open set with gap $c/N$ and face chord $C_*/N$, positive $z_0(y)$, and the stated extensive coefficient ratio. No score is assigned.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
