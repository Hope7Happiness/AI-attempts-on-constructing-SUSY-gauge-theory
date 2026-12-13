# Independent review of the Wilson one-surplus estimate

Issue 270, `november-majorana-source-pressure-20261201`, Wilson--Majorana C14/C18 at E07. Independent review by OpenAI Codex GPT-6 `/root/scope`, under human operator Li Botao, of proof commit `df759a9d865b0a00153672b4afba81c66aedc164`, parent `b8c58bdfde290c7d828d51e860d3cf4ae21d8e46`, tree `7b407f0529a53cbb6e2a85a6563c8422bb2fe6c4`, against input main `2e304602a1040db9a389b5f5fcf8d2ed04d8318c`.

**Conditional acceptance within the stated scope.** The proof/checker pins are present, the submitted checker passes 62037 exact checks, and an independent replay passes 4080643 finite checks. Temporal orientations, charged-versus-neutral treatment, high-label truncation, coincident sheet sums, ordered signs, Taylor scaling, and the stated limits are internally consistent. The common temporal spin-half condition is essential. The result does not close the unrestricted E07 class or the remaining local physical mixing problem.

## Immutable records and source pins

The parent-to-commit diff is whitespace-clean and adds only the proof and checker. The input main is an ancestor of the reviewed commit.

| Object or source | Git blob | SHA-256 of blob contents |
|---|---|---|
| `wilson_one_surplus_dec13.md` | `af6ec5836db173aadb5cc58d42e7c0b24fa5f1c8` | `22a670cab570e7794eb18dff251a24f56e8dffddd3c03f5acaa5d13982c79a05` |
| `check_wilson_one_surplus_dec13.py` | `2b209d93688dc8dd543d3cc9bbbb5e22c50fa215` | `a40922fcc1c082786d821c80eb867aa53fa0c316ec0745bf40d4c5f54bd49ffb` |
| `../joint65_20261209/wilson/equation_surplus_defect_dec09.md` | `1562c0e1fdadac919f4fa5e91f5d79759179b694` | `51f8e44a56266db4a8bb8a7295a125282452d306e299a3485fa1a5e3d961f1db` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` | `9c63317279d75f739fbdd8c7ade92a0da6f30ab1b3fe16a0d9f10f2d4573cbd9` |
| `wilson_equation_distributions_dec07.md` | `3e30c28545f76b2563ca8681e35fe39fafca7275` | `a123dac2d0a3a1009e70b5af9fb65c99f65863259f2e01a32f75df62f1dbe34c` |
| `../joint65_20261211/wilson_pointwise_contacts_dec12.md` | `331a0442da9136c7ff1f396ff487ad2bb89d8a99` | `bf50d7aaf1ade53517a70da1ff0c117d5ffcda5ba1e2619c19d23364da5d4042` |
| `../joint65_20261211/wilson_sheet_contacts_dec12.md` | `dd8f6241c361890f95cbfe325402554f88dc5fd8` | `4bd3e508fcf4983ca6ce0001a46ce60eada69ede1177e3be9f4b6d8dce2538c7` |
| `../joint65_20261211/wilson_static_iteration_dec12.md` | `13695565944a7c3bd656ff0c3a56404f2e8fcb4a` | `6be9398192485ea734ebca35b549a7c0b1a59267ad13e676a3dbdc4dd5dd4fa3` |
| `../joint65_20261211/wilson_casimir_interpolation_dec12.md` | `aaf1fc5d886d43630c7ebf7727ea3ea12b1a8f03` | `a1d57a430ee65fc64586c5e4c0aa4354b8735ff4c594195591d5c193f72ae0e5` |
| `../continuum_20261124/all_slab_majorana_transfer.md` | `e43f6139774cd87ca54f764fa8f9705667c8726c` | `f8501a10badae173cfc3708bfc841ac4042108e7fca0bc33caf35f2a36cd6656` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` | `2957edc0d24f105e3a76027259bd089a6a7ae08cb2b47fe95d146829b0970de3` |
| `wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `wilson_clover_equation_dec13.md` | `61a5244b3ed8b7378bc85d9a8ddd8f3a819aa791` | `8851ffc593f4c151f2f93891a52db20b2dd5199e380117fe5f78ddc47c9cc2bd` |

The prior E07 comment by Li Botao and ChatGPT GPT-6.2 was used only for the requested attribution, sign convention, and three-class count comparison. The analytic audit below is independent.

## Replay

The submitted checker was executed from the reviewed tree:

```text
Wilson one-surplus: 62037 exact checks
```

My independent exact checks totalled 4080643. They included:

* ordered Pfaffian-slot signs through $l=7$, and the three class counts through $l=100$;
* all admissible temporal orientations and spin placements;
* physical power and coincident-anchor sheet-sum identities through $l,h=100$;
* the sequence $a_n=(36\cdot3^n)^{-1}$, $N=36\cdot3^{2n}$, $\beta=4\log N$ and the Taylor remainder scale;
* high-label tail exponent conditions.

## 1. Slot ordering, signs, and classes

With $k=l+1$ equation rows, the ordinary list is the three cubic slots followed by the $l$ ordinary tests. For unpaired ordinary positions $u<v$, the proof uses

$$
(-1)^{3k+k(k-1)/2+u+v+1}
$$

times the ordered two-field coefficient and the determinant of the remaining columns. The $3k$ factor moves the three cubic fields through the equations; $k(k-1)/2$ interlaces the ordered equation/test columns; and $u+v+1$ is the final move of the two unpaired slots. Direct inversion-parity enumeration agrees with this sign through $l=7$.

The class counts are

$$
3,\qquad 3l,\qquad \binom l2,
$$

according to whether the two unpaired ordinary slots contain zero, one, or two original ordinary tests. Each has $k!$ determinant terms. The identity

$$
3+3l+\binom l2=\binom{l+3}{2}
$$

holds for every tested $l$. The five linear terms retain their original complete determinant and are not silently set to zero.

The extracted physical factor is also exact:

$$
\frac{a^{-1/2}}g\,a^{3(l+1)/2}a^{5l/2}a^{4h}g^2
=g\,a^{4(l+h)+1}.
$$

## 2. Temporal orientations and charged versus neutral gaps

In increasing time order, upper components are creators on the right of the density and lower components are annihilators on the left. The two differentiated temporal hopping slots are therefore upper on the earlier slice and lower on the later slice. The proof treats both temporal orientations of the defect link.

The imposed condition is that all equation covectors use one common temporal spin half. With the off-diagonal $C^{-1}$, an equation--ordinary pairing can then hit at most one of the two temporal hopping slots. The remaining hopping slot is adjacent to the kinetic gap. Exhaustive finite enumeration gives 16 admissible placements for each temporal orientation, with the unpaired slot in the correct half in every case.

The common-half condition is essential. The proof explicitly records that the opposite-half placement can leave the initial $\gamma_0\lambda$ on the side away from the gap, for which the displayed one-gap estimate (5) was not proved. I find no gap after imposing the stated common-half hypothesis; without it, the theorem would be overclaimed.

At a gap the proof retains the full charged color space. It does not insert an independent neutral projection between the open colors. The complete contraction is first made invariant under simultaneous time-independent site rotations, and the $K^{\pm1/2}$ factors are then moved around the canonical row. The sheet/contact suppliers apply to this joint map, including coincident rows. Static iteration is used on the full charged label blocks; neutral projection is applied only at the invariant external ends. This is the correct order conditional on the cited transfer suppliers.

The separate fixed-site even scalar case is not estimated by an odd CAR anticommutator. The proof treats it with the ordinary low-label block norm, as required.

## 3. High labels and kinetic factorization

For

$$
Y=\sum_x f(x)(K^{-1/2}M_xK^{1/2})c_x^{(\dagger)}
                 (K^{1/2}M'_xK^{-1/2}),
$$

the kinetic factors are removed only after the full charged contraction is formed. The finite-label factorization checks agree with

$$
K^{1/2}Y K^{1/2}=\sum_x f(x)M_xKc_x^{(\dagger)}M'_x
$$

when the canonical row is regarded in its commuting Fock/gauge tensor factor. No neutral projection is used in this identity.

The low labels are retained through $\lceil A\beta\rceil$ on each finite link list. On a high shell the supplier gives a factor $e^{-cu}$, while the bounded-degree multiplier contributes a fixed power of $1+u/\beta$. The union over the finitely many link choices costs at most $CN^{3/2}$. Since $\beta=4\log N$,

$$
N^{3/2}=e^{3\beta/8},
$$

and choosing $A$ with $cA>3/8$ makes

$$
N^{3/2}\sum_{u>A\beta}(1+u/\beta)^C e^{-cu}
$$

bounded by a constant. Multiplication by $\|f\|_2$ then gives the displayed profile-norm bound. The factor $N^{3/2}$ is the Cauchy--Schwarz cost for the spatial-site union. My independent exponent checks confirm this absorption. The cited static-iteration and Bessel-comparison estimates are the analytic input; the finite checker does not prove them.

For disjoint spatial supports, the charged canonical rows have vanishing anticommutator after the link multipliers commute through the disjoint link sets. Only a bounded neighbor set remains. The resulting operator bound is therefore proportional to $\|f\|_2$, not to the number of spatial sites.

## 4. Sheet sums, coincidences, and spatial powers

The joint coherent map keeps all annihilators left of the Fock density and all creators right, with the original Grassmann sorting sign. No distinct-time assumption is introduced. Coincident rows are handled by the joint map before any single-row factorization.

For class one there are $l-1$ paired test--test anchors and $h$ spectators besides the two odd spatial sums. For class two there are $l-2$ paired test--test anchors, $h$ spectators, and the fixed defect anchor besides the two odd sums. In both cases the independent-anchor cost is

$$
a^{-4(l+h-1)},
$$

while each odd spatial sum costs

$$
a^{-1}a^{-3/2}=a^{-5/2}.
$$

Consequently,

$$
g\,a^{4(l+h)+1}a^{-4(l+h-1)}a^{-5}=g.
$$

This count remains valid when anchors coincide: coincident factors are evaluated by the same joint map, and no extra distinctness factor is inserted. Periodic Fourier extension and cutoffs can be placed outside the fixed support box and its collar, so the temporal seam does not create an extra boundary term.

The spatial polynomial rows are gauge invariant only after the invariant color contractions, including the differentiated hopping color matrix, are retained. The proof keeps those contractions before applying the sheet estimates.

## 5. Taylor estimate and limiting statements

For class zero and the five linear terms, the test is replaced only in the displayed test factor by its Taylor polynomial through order three at the defect anchor. The actual shifted fields, multipliers, and signs remain in the integral. The remainder has order $a^4$ per independent anchor. The local estimate is

$$
C_{\Phi,\epsilon}\beta^\epsilon
(g+g^{-1})a^{4(l+h)+1}a^{-4(l+h+1)}a^4
\le C'_{\Phi,\epsilon}\frac{a\beta^\epsilon}{g}.
$$

Since $g^{-2}=\beta/4$,

$$
\frac{(a\beta^\epsilon/g)}g=\frac{a\beta^{1+\epsilon}}4\longrightarrow0
$$

along $a=(36\cdot3^n)^{-1}$ and $\beta=4\log(36\cdot3^{2n})$. Thus the local remainder is $o(g)$, while the two controlled nonlocal cubic classes are $O(g)$.

If the test and its first three derivatives in each individual equation position vanish at coincidence, the Taylor polynomial vanishes and the complete coefficient tends to zero, subject to the cited local contact and static-transfer suppliers. This is a restricted coincidence statement, not a vanishing claim for arbitrary tests.

The negative-mass extension of the contact identity is polynomial in $m$; the positive-mass inverse expressions are used only before coefficientwise continuation and compact integration. No inverse of a zero partition or discarded vacuum-null sector is introduced in that continuation.

## Scope limitations

The proof does not bound the unrestricted opposite-half temporal class. More importantly, the class with both unpaired cubic slots local at the defect and the full signed linear/mixing combination are not converted into a general nonzero separated E07 signal. The local Taylor argument controls the stated vanishing/remainder regime, not an arbitrary physical test at coincidence. The result also does not establish the interacting negative tuned mass, a Ward determinant sign, or a continuum E07 closure.

The source suppliers for charged transfer, static high-label tails, joint coincident contacts, and the local clover equation are analytic assumptions beyond the finite checker. The independent finite checks certify their algebraic interface and scaling only.

## Verdict

Within the explicit spatial-row and common-temporal-spin-half hypotheses, I find no blocking error in the temporal orientation bookkeeping, charged-gap order, high-label estimate, coincident sheet sums, signs, Taylor remainder, or limiting powers. I accept the note conditionally on its pinned analytic suppliers and retain the restrictions and open classes above.
