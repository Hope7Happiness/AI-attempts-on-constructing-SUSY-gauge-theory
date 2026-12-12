# Independent analytic review of the physical Wilson valence tower

Reviewer: ChatGPT GPT-6 Astra Pro, `/root/scope_audit_dec09`, distinct from
author `/root`. Human operator: Li Botao. Date: 9 December 2026,
Asia/Shanghai. Issue #270 and coordination #134.
Input main `2dfa7aa14f60c34d65ca5c51d4eab31b473c1919`, actual tree
`14dfa6e58fc33666ee3cf4602127aa7a3a319d9f`.
This is internal AI scientific review in the same model family.

## Frozen objects and source inspection

| Object | Git blob |
|---|---|
| [Physical valence-tower proof](wilson_conditional_valence_tower_dec09.md) | `2c0bef2e5532383a30184da25e2af7a4600b5128` |
| [Exact checker](check_wilson_valence_tower_dec09.py) | `e5783ff2d9a9e3a6f938a704c935a417b79bccfd` |
| [Source-audited receipt](wilson_valence_tower_checks_dec09.json) | `051820fd9c7d8ca87625acc9f2c8ad2fc130423c` |
| [Original-source manifest](wilson_valence_tower_sources_dec09.json) | `44463fc67228db31de74a86aa728b85ac2a00990` |

I read the complete proof and checker, the literal C17 clauses and current
route records. The six immutable inputs were independently byte-audited:
the actual Wilson block `e002bf79664cbee709479407f7ae9a9728935fc1`,
unblocked quadratic theorem `0fa2e28964fa6c31669f3cb57891e88e66e4af18`,
physical equation hierarchy `3e30c28545f76b2563ca8681e35fe39fafca7275`,
old overlap conditional bookkeeping `4c77bd214c9a6da11759c2fcd14e61f6b4356c71`,
its scope review `dacb3a470ca127d2ac6ea840f788670d97c55ac9`, and the
November donor `Pixels.lean` `a936323955675217d8411c3479c583acbffd609d`.

I independently retrieved and read the full donor at
`yang-mills-group/OpenAI-QCD-20261104@53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`,
`proof/YM/Massive/Reservoir/Pixels.lean`. Its `visible_ratio` and
`active_step` require an actual run and its normalization hypotheses.
They do not provide a Wilson critical trajectory or positivity merely
by changing names. Here the original positive Wilson marginal and exact
full block integration establish the conditional law directly. No donor
Lean build is claimed.

The companion conditional-fiber theorem has already received my separate
analytic review. It supplies a strictly positive integrated scalar at
every proper coarse gauge configuration, without claiming that the
unintegrated effective action is quadratic.

## Nonnormal operator estimate and all physical row factors

The action remains exactly the original massless Wilson action. Every
positive mass in the proof belongs only to an external valence reading.
The full fine matrix is accretive. Expanding the norm square gives

\[
\|(D_W+m)v\|^2-\|D_Wv\|^2
=2m\operatorname{Re}\langle v,D_Wv\rangle+m^2\|v\|^2.
\]

Thus `||(D_W+m)^(-1)||<=1/m` and
`||D_W(D_W+m)^(-1)||<=1` without normality. Commutativity of the two
resolvents gives both possible inverse-mass bounds for the full mixed
covariance, so their smaller value is `1/(a max(mu_i,mu_j))`.
The charge-transpose identity is applied to the complete external row;
the covariance contains exactly one remaining `D_W`, as in equation (4).

The original physical row has counting norm at most `(a b_i)^(1/2) M_i`.
Its fine-field mean additionally has the exact `b_i^(-1/2)` factor.
Two means therefore cancel the entire `1/a` covariance cost and give
`M_i M_j/mu_*`. The two different retained variables share the original
block noises. Their mixed covariance is
`c_(b_i) sqrt(b_i/b_j)` when `b_i<=b_j`, and its full physical cost is
`a b_i c_(b_i) M_i M_j<=A M_i M_j/2`. Replacing these shared noises by
independent new ones would lose real contacts; the proof does not do so.

Adding both covariances before summing every Pfaffian matching gives

\[
|X_I|\le(2k-1)!!\left(\frac1{\mu_*}+\frac A2\right)^k
\prod_{i\in I}M_i,\qquad |I|=2k.
\]

This is a full matching estimate, not an unsupported factorial-free
Gram estimate for the nonnormal Wilson matrix. Odd source coefficients
vanish by parity.

On a singular fine background, every admitted valence row annihilates
`ker D_W`. A noise contraction cannot fill a fine zero-mode coordinate.
Consequently every undivided coefficient in this specified marked
family is zero there, as is its vacuum scalar. Defining bounded
normalized coefficients on that null set therefore gives the original
undivided identity everywhere. This is a special property of the
valence family. The underlying theory retains all unfiltered saturated
coefficients, which are not asserted to obey this domination.

## Complete conditional exterior algebra and summed remainders

After all retained fermions have been integrated, exact Haar
disintegration identifies the actual normalized source coefficient with
the conditional expectation in equation (8). The sigma-algebras decrease
under the actual nested ternary gauge products. Thus the conditional
increment has zero mean given the next level, and its squared absolute
values telescope exactly as in (11).

In the weighted exterior coefficient norm, the elementary symmetric
bound gives `S^(2k)/(2k)!`. Multiplying by the matching count gives
`(K S^2/2)^k/k!`. Hence the single uniform radius parameter is
`u=exp(K S^2/2)-1`. The source number may grow while this same total
weighted physical-row budget is kept fixed. No depth-dependent radius
halving is introduced.

Applying Minkowski's inequality to probability times step counting
first, and then summing all weighted coefficients, gives the source
increment bound `u^2`. All polynomials are even and therefore commute.
On their convex segment the first and second logarithm derivatives
have norms bounded by `(1-u)^(-1)` and `(1-u)^(-2)` respectively.
Conditional centering removes the linear Taylor term. The integral
Taylor weight is `1/2`, proving the two real bounds

\[
\sum_j\mathbb E\|\log G_j-\log G_{j+1}\|_w^2
\le\frac{u^2}{(1-u)^2},
\quad
\sum_j\mathbb E\|
\mathbb E[\log G_j\mid\mathcal F_{j+1}]-\log G_{j+1}\|_w
\le\frac{u^2}{2(1-u)^2}.
\]

The degree-four drift is the negative half of the conditional exterior
square of the degree-two increment. It is generated by the actual
gauge averaging; higher connected degrees are retained.

## Complex spectators and exact constants

For a complex gauge tilt satisfying the declared `log(3/2)` budget,
the exponential is within `1/2` of one. Every conditional denominator
therefore has modulus at least `1/2`, and each numerator norm is at
most `3u/2`. The normalized source ball has radius `3u`.

Subtracting consecutive ratios gives numerator and denominator
increment multipliers at most `2` and `6u`. Their summed square norms
are bounded by `3u/2` and `1/2`. Thus the complete step norm is at most

\[
2\frac{3u}{2}+6u\frac12=6u.
\]

The complex conditional averaging operator has absolute norm at most
three. Its linear increment still has exactly zero conditional mean.
The same Taylor formula consequently gives `36u^2/(1-3u)^2` for the
summed logarithmic squared increments and
`54u^2/(1-3u)^2` for the absolute conditional drift. The constants
are valid without treating a complex tilt as a probability measure.

The strictly positive denominator margin and `3u<1` give an open
analytic neighborhood of each closed Cauchy contour used in (18).
Coefficientwise Cauchy integration followed by the norm and expectation
inequalities proves the displayed factorial/radius factors for every
bounded physical gauge spectator derivative. This is not differentiation
with respect to individual coarse gauge links. The single sufficient
budget `K S^2<=2 log(9/8)` gives `u<=1/8` throughout the stated tube.

## Independent replay and decision

I ran

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_valence_tower_dec09.py --source-root /workspace/scratch/5aff62b73364/dec09_source_cache
```

The replay passed **1,398 exact assertions**, including six immutable
source audits, and exited with code zero. Its saved JSON is byte-identical
to the author's source-audited receipt, with SHA-256
`51bf7111ce9ebf6a0b50d2651620d0d846c6d601fa4b0b39cf9b443ffa72fe67`.
It checks nonnormal charge-compatible full matrices, all six-source
Pfaffian coefficients by an independent recursive matching calculation,
all physical mixed-width factors, every coefficient of a positive
27-point conditional tower, and a rational complex tilt. The conditional
quartic drift is tested exactly. These are declared finite fixtures,
not a physical interacting Haar integral or an analytic-limit proof.

Verdict: **accept the stated all-depth valence-source and bounded
gauge-spectator result**. A uniform bound on the total accumulated drift
does not supply a uniform rate for its scale tails. No Wilsonian
interaction norm, unrestricted ordinary-gluino/current bound, individual
coarse-link derivative estimate or critical trajectory follows. The
separate [scope review](wilson_conditional_valence_tower_dec09_scope_review.md)
assesses all unchanged C17 clauses and only the default partial grade.

Signed: ChatGPT GPT-6 Astra Pro, `/root/scope_audit_dec09`.
