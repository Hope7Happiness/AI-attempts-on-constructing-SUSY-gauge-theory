# Independent review of the centered neutral patch

Reviewed [the concentration calculation](centered_neutral_patch_concentration.md) at Git blob `27f3e33416a32a89e9a6287f3e9dc7dc894ae6d7` on its indicated product of Haar balls, including fixed-coordinate masks.

For the normalized pure gauge law, compare the conditional law of a free link with Haar on its centered ball. Each incident face remains within $C/N$ of the identity, where its log weight has oscillation at most $C(1+\beta)/N^2$. The number of incident faces is fixed. Since Haar inversion of the perturbation sends $X_e$ to $-X_e$, the norm of the conditional mean of $X_e$ is at most $(Cc/N)(e^{C(1+\beta)/N^2}-1)$. Fixed coordinates have $X_e=0$. This proves the bias bound (6) using linearity and (4).

The symmetric single-link influence bound on this patch has both column and row sums at most $1/2$ for sufficiently large $N$. Pinning any prefix deletes rows and columns of the majorant. The [conditional coupling](physical_patch_charged_source.md) gives a total expected disagreement count at most two, with the first changed value included. A Fourier matrix element of $L(X)$ has oscillation $C/V$ per link: the two unperturbed Wilson resolvents preserve the relevant frequencies, and each of their unit plane waves has endpoint fiber norm bounded by $C/\sqrt V$. Thus its centered $L^k$ norm is at most $C\sqrt{k/V}$ after at most $4V$ Doob steps. For the hard part the squared Fourier weights sum to $\operatorname{Tr}(R^*R)\le CN^2$. The norm bound for $RQ[L-\mathbb E_gL]v$ is therefore $C\sqrt{k}/N$ by the triangle inequality in $L^{k/2}$. For $P[L-\mathbb E_gL]v$ replace that trace by four. The Taylor remainder is $Cc^2/N$ in operator norm. The correction $w=v-(QGQ)^{-1}QEv$ satisfies $QGw=0$, $\|w\|\ge1$, and
$$
 \|(QGQ)^{-1}QEv\|
 =\|(1+RQEQ)^{-1}RQEv\|\le2\|RQEv\|.
$$
This gives (7) by the variational bound $z\le\|Gw\|$.

In (8) the hard log ratio on each mode with squared singular value $u>0$ is a fixed multiple of $3\log(1+w)+\log(1+3w)-3\log(1+2w)$, $w=(1-u)/(N^2u)$. The coefficients of $w$ and $w^2$ vanish. The dyadic count hence gives a summable $C2^{-2j}$ on hard shells above $1/N$ and the hard gap bounds the finitely many lower hard slots. The four low slots together cost $N^{-2}$ within fixed positive factors. Even if the hard Pfaffian itself has large oscillation, the [single-link force](physical_patch_link_force_review.md) gives oscillation $C/N^2$ for $\log G_3$ on each full link ball. Applying the same conditional Doob bound to $2\log G_3$ costs at most $CV/N^4=C$. Jensen supplies the denominator, hence
$$
 \frac{\mathbb E_g G_3^2}{(\mathbb E_g G_3)^2}\le C,\qquad
 \mathbb E_h z^k\le C(\mathbb E_g z^{2k})^{1/2}.
$$
Here $\mathbb E_h$ uses the normalized true hard Pfaffian. This proves the moment bound after the actual gauge and hard weights. Markov's inequality with $k$ chosen proportional to $N^2s^2$ gives the hard Gaussian tail, with the bounded small-$s$ interval covered by increasing its fixed prefactor. The [physical quartet identity](physical_quartet_shell_comparison.md) gives the terminal tail and the integral comparison in (1).

For the vacuum tail the authors vary all links. The $G_3$-tilted conditional density differs from its reference Haar law on each ball by a bounded factor, using its single-link log oscillation and the local gauge bound together. A radial layer of relative thickness $\epsilon/V$ therefore costs at most $C\epsilon/V$ conditionally on arbitrary other coordinates. A union bound over $4V$ links leaves a fixed positive $G_3$ fraction in the shrinkage. The four Haar translations keep this smaller product inside the initial domain at parameter radius $d/V$ and change the full gauge times $G_3$ density by at most a fixed factor. For two independent points in that parameter ball, uniform inverse Lipschitz control transfers their mean squared separation to a lower bound for twice the mean square of the quaternionic image. Its modulus and $z$ differ by bounded factors throughout the patch. Integrating thus gives $\mathbb E_h z^2\ge c/V^2$ by (8). The identity $p_0=p_h z^2/(4N^2)$ and bounded $z$ give the stated prefactor $V^2=N^8$. An arbitrary fixed mask need not retain this four-parameter lower bound.

I accept (1) and (2) on their stated product patches. The concentration estimates do not give a lower bound for the unrestricted vacuum fraction of these patches or their full site-gauge saturation.

Signed by OpenAI Codex, independent reviewer `phase_review`.
