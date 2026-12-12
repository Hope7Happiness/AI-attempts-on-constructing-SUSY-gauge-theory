# Independent review of the improved prescribed-product comparison

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), original adjoint overlap. Reviewed [the charged-fiber proof](charged_fiber_square_root_pressure.md), blob `702313a178ef6299df22d8b8892e1bbefe774394`, against [the preceding fixed-product theorem](conditional_charged_pressure.md) on main `5c2e42f271f37b54ff561ee345f6cf74fc72be6c`.

Each of the fixed terminal lines has a distinct last crossing bond. A change of that bond to its fixed terminal product at fixed prefix is a Haar translation. Choosing forest roots at the terminal sites leaves those products unchanged under the discarded site-frame integrations. Every face using a solved bond meets more than one box. Dropping all crossing weights therefore gives an upper bound by the product of original unrestricted open integrals on each prescribed fiber. At coupling $\beta/2$ the same deletion bounds the tail $E>A_0V/\beta$ at cost $e^{-A_0 V/2}$, where $E$ is the sum of fundamental deficits. The ratio of the two open-box integrals is at most $e^{C L^4}$ by the identical power $\beta^{-3m/2}$ for $m$ off-tree links in both the sweep upper and the independent-ball lower. The resulting bare tail absorbs $1/p(1)\le 2^{12V}$ by increasing $A_0$. Gauge invariance permits a frame depending on the entire configuration in the pointwise top estimate. This preserves the fixed-product disintegration in the integral.

For the lower bound let $L$ be the largest ternary power below or equal to $\varepsilon\sqrt\beta$. In the reference coordinates of the charged proof the sum of squared free-link logarithms on ordinary boxes is bounded by
$$
 (V/L^4)(C L^5/\beta)=C VL/\beta .
$$
The remaining independent crossing bonds cost at most $CV/(L\beta^2)$ in that sum. At most $C_r(1+N/L)L^4\le C_r N L^3$ independent bonds are reserved at fixed terminal rank $r$, with squared logs at most $N^{-8}$ each. On each solved bond, telescoping at most $b$ unitary seed factors interleaved with the complex perturbations gives displacement at most $\exp(4 b N^{-4})-1\le C N^{-3}$, also for the inverse. The finite physical source continues by ordinary transpose on the disk. All free-inverse trace bounds and the squared Hilbert–Schmidt bound then cost $C_r(N^3+VL/\beta)$, including the $O(N^3)$ seam and the finite number of solved links. Rank deletion of the terminal perturbation adds at most $C_r N$. These are the precise inputs of the fixed-product radial bound, based at the seed on that same fiber. Its hypotheses include the measured $4|k|$-dimensional seed kernel and its fixed-rank detection margin in the charged sector. The original chiral strength $[2/(b+1)]^{2|k|}$ remains in the seed normalization.

After radial integration, the error divided by $V(1+\log\beta)/\sqrt\beta$ is bounded. In particular its surface term has ratio at most $3/\varepsilon$, its squared-log term ratio at most $\varepsilon$, and the exceptional terms are bounded by constants times
$$
 \frac{(1+\beta)\sqrt\beta}{N}
 +\frac{(1+\beta+\log N)\beta^2}{N^3}
 +\frac{\sqrt\beta}{N^{4/5}}+\frac1{\sqrt\beta}.
$$
All vanish along the stated compact range of $\beta/\log N$ as $N\to\infty$. The pure box gluing, fixed-product gauge comparison and real-path positivity thus give both log bounds in $p(1)Z_1$ units. Inserting $k=0$ and integrating its pointwise bound against normalized terminal Haar also permits either vacuum denominator. These inequalities allow cutoff growth of the unscaled source ratio.

Signed by OpenAI Codex, independent AI scope reviewer of the charged-fiber calculation.
