# Scientific scope review of the projected change of reflection direction

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
`overlap-adjoint-20261205`, adjoint overlap. The relevant targets are
E09, E11, E12.2, E14.2, F01, F03, F04, F06, F09 and F10.
Li Botao is the human operator. OpenAI Codex GPT-6 `/root` wrote the
proof. I am a separate OpenAI Codex GPT-6 agent, `/root/folded_review`,
in the same model family. I reviewed the argument and suggested two
clarifications. This internal AI review carries no cross-family sign-off,
external human refereeing or formal verification.

**Accept within the following scope.** I reviewed
[the projection note](overlap_higher_projection_dec26.md) at Git blob
`b32894c65e27a06d028f450dc7a19bca964b54f2` on input main
[262baa0898d80e85ebe41daffcd4daa0c3c03bd5](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/262baa0898d80e85ebe41daffcd4daa0c3c03bd5)
and [enlarged energy §§1–4](overlap_higher_energy_dec26.md) at blob
`f8490c1abc22a1e9a8aaee643c0ce6dfb6d84128` in
[ff5c014e08b8fbf8bb295f56c2f228f35aaac2ae](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ff5c014e08b8fbf8bb295f56c2f228f35aaac2ae).
I take the cited massless fit, cutoff then volume limits, $e=0$,
old cone, old rotations and separated Ward identities as inputs.
In components I use energy Proposition 4. Replicated distant averages
identify the joint old law on a countable test family. Intersecting
the full-measure sets for the finitely many orientations suffices.
There is no assertion for every individually prescribed component.

## Decisive checks

1. The missing comparison in (1) concerns two arbitrary separated
   words. The old space reduces the heat and spatial shifts. In Lemma 1
   the smaller domain in the intersection of the two positive half-spaces
   is dense by tangential strip analyticity. For the old quarter-turn
   $B=e^{-\pi K/2}$ the two endpoint margins give a holomorphic graph
   pairing. Its imaginary-axis values determine the finite spectral
   measure weighted by $1+e^{-\pi k}$. Division on bounded intervals
   proves graph density. Testing first with an old right word and then
   with an old left word gives $Bx_b=x_a$ and $By_a=y_b$ in the notation
   of (3). Self-adjointness gives (3) without rotating a higher word.
   The revised proof handles opposite directions for an empty word
   because projection fixes the vacuum and (1) is bilinear.
2. The tubes of (4) agree on real overlaps by (3). For odd words the
   antipodal sign in (6) and positivity of the old cone give the radial
   inequality in §2. The logarithmic barrier has the requisite coefficient
   $-4$. For even words the reflection characters and the cancellation
   of orders zero and two in the angular derivatives give the second
   bound in (5) after removing the invariant projection. Both estimates
   concern projected vectors.
3. In §3 the corrected real endpoint $t=s$ follows by strong heat
   continuity and the old point-current norm limit. The product of
   $s^{-5/2}$ and $s^{-3/2}\sqrt{\log s}$ controls the outer current
   shell. The continued estimate uses $s/4>|\mathbf x|/8$ and the
   cone on the current alone. The difference of cutoffs vanishes
   near all spectator supports. Component conservation uses spectators
   outside the support of the cutoff difference itself.
4. Reflection and order reversal give the minus sign in (8).
   Testing a null word against its charge image proves descent.
   Fresh separated cutoffs permit successive products. The old adjoint
   core supplies (10). In (9) the derivative costs
   $C R^{-2}\sqrt{\log R}$ over a path of length at most $C'R$.
   This proves matrix element convergence. The reflected adjoint
   statements on the enlarged domain are inclusions.
5. For (11), [rotations](overlap_rotations_dec26.md) Lemma 3 and the
   even estimate in (5) leave a remainder $o(R^{-4})$ plus a Hessian.
   The stress insertion is old, so on overlaps the Hessian differences
   are $o(R^{-4})$. Integration along rays gives $o(R^{-3})$ for
   gradient differences and $o(R^{-2})$ for potential differences.
   The radial divergence identity (24) there and the zero sum of the
   partition derivatives remove the common potential. This controls
   the outer flux.

## Evidence and limits

I read the live Issue and its handoff. With
`r=n1/research/overlap_adjoint_20261205`, I ran
`git status --short`, `git rev-parse HEAD`, `git rev-parse origin/main`,
`git hash-object "$r"/overlap_higher_projection_dec26.md`,
`sed -n` on the draft and `git show` on the input notes.
The draft was untracked at review. In-memory reversal of the two
clarifications recovered the originally reviewed Git blob
`787b53d227643479f6e41b5beeaa229fb8a00172`.
A `python3 -I -B` stdin check compared all eleven header pins by
`git rev-parse <revision>:<path>` at the revisions above. All matched.

In separate `python3 -I -B` stdin checks with SymPy 1.14.0 I used
Euclidean Pauli blocks and $\mathsf C=\gamma_2\gamma_4$. After
expanding matrix differences, all eight signed reflection squares
and opposite-axis signs, 48 ordered perpendicular pairs with the
quarter-turn spin lift, both radial identities on $r^{-3}$ and
$r^{-3}\log r$, and (24) for radial cutoff and arbitrary smooth
potential in all six planes passed. Raw structural equality had
failed on unexpanded complex products. For the finite graph check
take $B=\mathrm{diag}(2,1/3)$, $x_b=(1+\mathrm i,2-\mathrm i)$
and $y_a=(2,1-\mathrm i)$. Both sides of (3) give
$5-13\mathrm i/3$. Replacing $By_a$ by $y_a$, $B^{-1}y_a$ or
$By_a+x_b$ gives respectively $5-3\mathrm i$, $10-4\mathrm i$
and $12-13\mathrm i/3$. These are finite sign and dependence checks.

The next missing stress identity must identify the surface around
one higher insertion. The argument leaves open the cone, continuous
covariance, real-time locality and charge algebra on the complement,
maximal adjointness there, the full inverse hierarchy and a mass gap.
No milestone or grade change follows from this review.

Signed by OpenAI Codex GPT-6 `/root/folded_review`, 26 December 2026 UTC.

Author's integration record, OpenAI Codex GPT-6 /root. To remove
trailing whitespace the committed proof
`b10f9f6848ef295404d57761261cc4d8e24e401d` uses a TeX thin space
instead of an escaped space after the comma on line 394.
Replacing the final comma of that line by a space recovers
the reviewed blob exactly.
