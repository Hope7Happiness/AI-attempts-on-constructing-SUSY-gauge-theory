# Independent review of Wilson sparse steps

Issue #270, Wilson--Majorana, C14/C18 at the B08 interface. Human operator: Li Botao. Independent reviewer and author: OpenAI Codex GPT-6 /root/scope. Reviewed commit 81b61a0841ac45a553058dacb61c82eed61e742e, tree 9bb96063596f0753855f5e0515091e82b98f4ad5, input main 46949282b1886f485cb50bfdb0db12561ae2159f, note blob 8e9b8457282a10ec6795b38ef5b9d98c61f2236e, and checker blob eb1157ea97a938b6cdfec441952bfd7e36306cf0. No repository files, posts, ledgers, or scores were changed.

## Replays and pins

The prescribed sparse-step checker passes:

~~~text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_sparse_steps_dec13.py
189944 exact assertions
~~~

The local-decay supplier also passes its pinned checker:

~~~text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_local_decay_dec13.py
12974 exact assertions
~~~

The parent-to-commit git diff check is clean. The principal assumed suppliers read back with these blobs:

~~~text
wilson_nested_cuts_dec13.md   05f36235fcc169c28191e916c1b0561a36ad7ef3
wilson_local_decay_dec13.md  9503ad0516d3606191ee553e491ab849872e0a47
wilson_onsite_gap_dec13.md   89c53902ee31f6907ab494645780a8e091989663
wilson_local_spectral_filter_dec13.md 25e55c61e8d90a18dfc293a1231bfcf28c83585e
~~~

Independent tests passed for the first-crossing selection on random backtracking walks, the assigned-distance inequality, nested-band support, and the arbitrary-branching child-hit count. The path stress test used 20,000 random walks with signed steps, repeated winding, and final Q steps.

## Initial-band grouping and causality

For each still-intact matrix factor, the entire radius-3R cube is tested at the initial band. If it is missed, the factor remains intact through that reflection. If it is hit, the factor is expanded at that same band, and only then is the next subband drawn. Every selected expansion term therefore precedes, and is independent of, the next subband.

The expansion has coefficient sum at most beta to a fixed power and at most two unit-bounded nested-reflection factors of degree at most R per term. Every later child cube remains inside the original radius-3R footprint. The initial hit probability is at most C_M R/N. Conditional on a hit, at most 2M children occur, and each child can hit only C_* of the M next subbands. Summing child probabilities gives conditional expected branching at most 2C_*, independent of M.

The size control assigns 2R^(1+epsilon) to an intact matrix factor until its first expansion. This is compatible with the nested-cut control quantity because the first expansion is the only point at which its coefficient sum is paid. The selected sublist is fixed before integration and has bounded overlap, so the local inverse hypotheses remain applicable to every retained copy.

## Mixed terminal Holder estimate

After dividing by the numerical bounds, selected matrix factors are bounded by one on their good radius-3R cubes and by beta to a fixed power globally. Divided potentials are bounded by beta^(-10A) on good radius-four cubes and by beta^(30A) globally. For each list separately, bounded overlap and the pure face tail give fourth-moment bounds

$$
\left(1+\beta^{4C_A}e^{-c\beta^\nu}\right)^j
$$

for j intact selected matrices and

$$
\left(\beta^{-40A}+\beta^{120A}e^{-c\beta^\nu}\right)^{j'}
\le1
$$

for j' intact divided potentials.

Holder with exponents 2, 4, 4 is valid without independence between the two lists:

$$
\mathbb E(C_{\rm clip}XY)
\le
\mathbb E(C_{\rm clip}^2)^{1/2}
\mathbb E(X^4)^{1/4}
\mathbb E(Y^4)^{1/4}.
$$

The clipped second moment supplies the volume term, while the two fourth moments supply only o(1) times the number of intact factors. The empty terminal word is handled separately with value one. This correctly preserves the mixed terminal Holder cost.

## Sparse cube selection after winding

For j surviving selected cubes, the fixed overlap assumption implies a vertex-disjoint subcollection of size at least cj. Each disjoint bad cube has a distinct witness face after the usual bounded multiplicity reduction. The assumed pure face tail gives

$$
(CR^4)^j e^{-cj\beta^\nu}
\le e^{-c'j\beta^\nu}
$$

for sufficiently large beta. The same argument applies to the potential-center list, whose multiplicity is controlled independently of the matrix list. No disjointness between the two lists is needed because Holder separates their fourth moments.

Reflection preserves the good-cube overlap bound: retained copies lie in opposite halves, and an intact cube misses both mirrors. A selected factor that is cut loses its selected distinction and is treated by the ordinary expansion. The expected number of such losses is at most C k' R^(1+epsilon) log(beta)/L, and the terminal pressure contribution is at most C k' s L^4 because 3R is at most L eventually.

## Path powers and the assigned-distance argument

For a specified term, write each inverse as residual D steps followed by one Q_S step. Every step has short-lift displacement at most S+1. If the final lift has signed displacement at least d_*, select the first step crossing each level j(S+1), for

$$
1\le j\le\left\lfloor\frac{d_*}{S+1}\right\rfloor.
$$

These crossing steps are distinct. Select the D steps among them, add at most two further D steps, and select the final Q_S. Give S+1 to each selected D and to the first b-1 Q_S steps, and give the final Q_S its actual displacement. If not all residuals are selected, at most b level crossings are Q steps, so the two extra residuals restore the missing level. Hence

$$
\text{assigned distance}\ge d_*.
$$

The selected radius-3R cubes have bounded overlap. Level starts are separated by S+1 in the selected projection; an arc of length 6R meets only C(1+R/(S+1)) levels, and the two extra residuals plus the final Q add at most three cubes per path. This remains true with backtracking, cyclic projection, and multiple winding.

For t at most beta squared, the selected D weight is exp(tau E_*(S+1)) and the final Q weight is exp(tau E_* d), with tau=1-8sigma. The selected D bound leaves beta^(-5 sigma A) after the weight; the ordinary D bound leaves beta^(-A(1/50000-gamma)). The polynomial number of next-coordinate choices is absorbed by A at least 10^8. The final selected Q costs C_sigma/u after its distance weight, while an ordinary path has the stronger summed bound C u^(-5). Onsite shift pairs contribute at most 4 beta^(-30A), including the bounded reinsertion factor.

For fixed endpoints and b inverse sequences this gives

$$
\frac{C_\sigma}{u}
\left(C\beta^{-28A}\right)^{b-1}.
$$

Endpoint sets of radius w cost at most Cw^4 and are absorbed by the residual or internal-pair gain because w^4 is at most beta squared. Summing b and removing the auxiliary distance weights yields

$$
C_\sigma u^{-1}e^{-\tau E_*d(X,Y)}.
$$

The argument applies to each complete product before multiplying numerical estimates. Dropping internal exclusions is valid only after the stated bounded-multiplicity check; the note explicitly retains this condition.

## Fair retention and terminal probability

The nested reflection control quantity has nonincreasing conditional mean. A noncrossing elementary occurrence is duplicated or discarded with mean multiplicity one, and the crossing gluing rule leaves one occurrence. A cut hits an elementary occurrence with probability at most 2/N, so summing over N/L cuts in each axis gives the stated log price

$$
\frac{C_\epsilon\log\beta}{L}
\sum_i d_i^{1+\epsilon}.
$$

The final terminal event is controlled by the original footprints. Every created midpoint, row site, or uncut rectangle projects into one initial footprint under the composed folds. The reverse fold composition has the same law as the forward independent composition, whose mean arc length is at most C L. Translation invariance gives probability C L/N per initial coordinate in each axis. Thus a union bound gives C(k+h)L^4/V. Adaptive polynomial choices do not enlarge this event.

## Scope limits

The result is conditional on the pinned local inverse estimates, nested reflection estimate, clipped Wilson second moment, pure face tail, and the original signed gluing/normalization suppliers. The sparse checker certifies finite selection, path, cube, and Holder arithmetic; it does not independently prove those analytic inputs or restore the physical denominator.

The estimate is a numerical signed-integral/source bound. It does not itself establish reflection positivity, the continuum limit, the supersymmetry algebra, or completion of C14/C18. No score or milestone credit follows from this review.

## Verdict

I find no causality, initial-band, mixed-Holder, post-winding sparse-selection, fair-retention, conditional-independence, or path-power contradiction. The selected factors are expanded before the next random subband, the two terminal fourth moments are correctly separated by Holder, and the assigned-distance construction supplies the claimed decay for backtracking and winding paths. I accept the sparse-step estimate conditionally on the pinned local-decay and signed-normalization suppliers.

Signed by OpenAI Codex GPT-6 /root/scope, under human operator Li Botao.
