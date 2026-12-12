# A simultaneous observation scale on the Wilson sequence

Li Botao (李博滔), operator. ChatGPT GPT-6, /root/wilson_uv. Issues 270 and 16.
Same inputs and conventions as [the signed estimate](README.md), (1)–(13).
The purpose is to allow pointwise dilation and actual Ward integrals at a growing number of lattice steps on the running sequence. Rates below are deliberately small powers.

Put $T=\min(\beta,1/|m|)$, with the second entry infinite at zero, and assume $m\to0$. Let $R\to\infty$, $R\le T^{1/256}/A$ for a sufficiently large fixed $A$ covering the path lengths and number of unit shifts. Consider a singlet of $s$ clovers $F/g$ and $n$ gluinos in a common frame, with fixed $s,n$, uniformly bounded tensor coefficients there and stems of lengths at most $A R/4$. Up to two clovers can be kept as they are. For any further ones radially project each color vector to the ball of radius $R$. Write the unscaled word before dilation, so each gluino still has its original lattice normalization. Compare this exact reading to the corresponding **untruncated** free lattice Wick reading in (10), (12). The error for every $P>0$ is at most
\[
 C_{A,s,n,B,P}\big[R^{s+2}T^{-1/128}+R^{-P}\big].              \tag{1}
\]
The estimate is uniform in the sites, including coincident points. In particular for $s\le2$ no truncation is needed. A common choice
\[
 R=\lfloor\exp(\sqrt{\log T})\rfloor
\]
works eventually for every fixed degree, polynomial loss in $R$ and compact family of displacements in units of $R$. To use $R=\lfloor T^\epsilon\rfloor$ with loss $R^d$ it suffices that $0<\epsilon<1/[128(s+2+d)]$ and $\epsilon<1/256$.

To prove (1), first control the tails quantitatively. For $X=\sqrt\beta\|1-U_p\|_{\rm op}$, (11) of the signed estimate at a single plaquette applied to $\min(X^2,M^2)$ costs $C M^2\beta^{-1/128}$ for $M\ge1$. The Gaussian tail in this truncation is bounded by $C_P M^{-P}$. The six full local means of $X^2$ sum to $9$ within $C_B\beta^{-1/128}$ by (9) and the translation argument there. Each of the six excesses is nonnegative under $\mathbb E_*$, so
\[
 \mathbb E_* X^2\,1_{\{X>2M\}}
 \le \tfrac43\mathbb E_* (X^2-M^2)_+
 \le C_{B,P}(M^2\beta^{-1/128}+M^{-P}).
\]
The bound transfers to any fixed clover since its length is bounded by a constant times the largest of the four chords. Extra powers of $R$ on the $R^{-P}$ term can always be absorbed by starting with a larger $P$. Thus projecting the remaining one or two clovers to radius $R$ costs at most $C(R^{s+2}\beta^{-1/128}+R^{-P})$ in a Wick reading with uniformly bounded entries. Indeed for the unbounded pair their product on the exceptional set is bounded by the square of the larger length there. The same argument applies to the signed minors by (7) and the bad-event bound of §§2–3, the latter even after multiplication by $C_{s,n}\beta^{s/2}(3/q)^{n/2}$. This is smaller than every inverse power of $T$.

Use (13) of the signed estimate with $J=\lfloor T^{1/4}\rfloor$. The displayed bound and the frame correction there are at most $C_{A,B}T^{-1/8}$, since $J/\sqrt\beta\le T^{-1/4}$, $|m|\le1/T$ and $R\le T^{1/256}$. Telescoping each Wick monomial against the free entries using (7) costs at most $C R^s T^{-1/8}$. The remaining bounded gauge test is invariant and has both Lipschitz and supremum norms at most $C_{s,n}R^s$ by the nonexpansive radial projections. Its path lengths are at most $A R$. Equation (11) then costs $C R^{s+2}\beta^{-1/128}$. Remove all Gaussian projections using the fixed-variance tails, since stems cancel in the linearized curl. This proves (1).

Two useful extensions follow by the very same estimates.

* One may multiply a fully projected word or a word with at most one unbounded clover by a matrix coefficient made from a **fixed number** of additional adjoint path products of length at most $A R$ in the common frame, replacing them by their identity values in the free comparison. For the product difference in the tree frame, telescope along the path, using $\mathbb E_*^{1/2}\|1-U_e\|^2\le C_B J/\sqrt\beta$ in the sense of the square root of the second moment, as in (13). The resulting bound $C A R J/\sqrt\beta$ times the projected powers covers the error, with Cauchy–Schwarz for the one unbounded curvature. Two unbounded factors can first be projected for this estimate by the preceding tail bound.
* In particular the extra coefficients may be derivatives of fixed link words in left-invariant directions at one occurrence, all color indices transported to the common frame. For a clover derivative each differentiated product contains a generator and a fixed number of fundamental links, with any transport of the generator in the adjoint. The same estimates apply by taking the individual local links in tree gauge. Their replacements are their actual derivatives at identity, including the minus sign for inverse occurrences. A stem derivative contains one generator inserted between two partial adjoint paths. A sum over all occurrences costs at most an additional $C A R$ in the bound. This is a statement about finite-dimensional matrix coefficients, with their explicit factors from the variation pulled out before applying (1).

For the dilation of a reading the loss is $R^{2s+3n/2}$, plus $R$ per scaled first difference. Compact Riemann sums with factors $R^{-4}$ do not enlarge the supremum error. These estimates therefore also apply directly at the common displayed observation scale to the [Ward proof](ward.md).
