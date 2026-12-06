# `ample_strict` gauge-side fields: donor leaves, classes, transfer verdicts

Issue #305, route `adjoint_overlap`, C15 row 'one-step interface' (`ample_strict` gauge-side fields). Human operator: Li Botao. Author: Claude subagent W40 (Anthropic); host spot-check of the SU(5) and fermion-content pins ([Matter/Rep:18–21], [Cubes/Refine:14], [Stake/Spruce:30]) and of [centre_anchored_block.md:117] (L6'); closure outputs `g*.json` (2.8 MB) not committed, SHA-256 in `gauge_side_ample/outputs_sha256.txt`; the fetched donor file `YM/Lattice/Site.lean` (blob 8f1fbf59) is not committed. Proposed for distinct non-Claude review; no gate claimed.

## 0. Sources, tags

Donor `yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`; paths relative to `YM/CF/` unless prefixed `ext:` (= `YM/`, non-CF). Local copies: `w34/src`, `w34/ext`, `c15_map/src`; `YM/Lattice/Site.lean` fetched to `w40/fetched/YM/Lattice/Site.lean`, git blob `8f1fbf59a4036a3796f600b3023f8a3c27f0d6b0` (= `git hash-object`).
Route notes (R = `n1/research/overlap_adjoint_20261205/claude_donor_transfer/`): [st] `shop_to_treaty.md`, [cab] `centre_anchored_block.md`, [osi] `one_step_identity.md`, [gwa] `gauge_weight_analyticity.md`, [gric] `gauge_remainder_input_class.md`, [agsl] `adjoint_gap_slack_locality.md`, [si] `shop_inputs.md`, [sw] `sweep_uses_and_thermal_group.md`.
Classes: (g) gauge group + lattice geometry; (k) donor blocking kernel / bare weight; (f) fermion content; (r) route choice / request input.
Scripts: `gauge_side_ample/depgraph.py` (identifier closure, namespace/`open`/import-filtered; over-approximate), `gauge_side_ample/classify.py` (marker flags SU5/FERM/KERN/GEN; `--why NAME` path).

| closure | root | decls | CF | non-CF | FERM | SU5 | KERN | GEN |
|---|---|---|---|---|---|---|---|---|
| g1.json | `Stake/Fair.lean:rootWide` | 798 | 630 | 168 | 107 | 57 | 19 | 42 |
| g2.json | `Stake/Vows.lean:gates` | 3717 | | | 738 | 94 | 30 | 76 |
| g2b.json | `Stake/Vows.lean:granted` | 2282 | | | | | | |
| g3.json | `Hest/Poet.lean:bound_δ` | 3550 | | | 783 | | | |
| g3b.json | `Hest/Vera.lean:prism_h` | 2575 | | | | | | |
| g4.json | `Scion/Rye.lean:cropsI` | 1035 | | | 73 | 46 | 7 | 30 |

## 1. Fixing sites

| object | site |
|---|---|
| \(SU(5)\) | `Matter/Rep.lean`:18 `abbrev F := Fin 5`; :35–39 `def group : Gauge where n := 4, imageGroup := image` (\(\det=1\)); :41 `E := group.El`; :42 `fund` |
| fermion content | `Matter/Rep.lean`:19–21 `Ten := ExTwo.Idx F`, `Sheet := Ten ⊕ F`, `Slot := Fin 3 × Sheet`; `Peaks/Guide.lean`:57 `Iota := (Site N× St G.count)×Slot` |
| generic group | `Gauge` structure, `ext:Gauge/MatrixGroup.lean`:30–33 |
| geometry | `fetched YM/Lattice/Site.lean`:17–19 `Side := ℕ+`, `Site n := Four (ZMod n)` (one period, all axes); `Cubes/Refine.lean`:13–14 `More N := N*2` ("doubled so the fermion plane is through a gauge slice"); `Lattice/Frame.lean`:26–27, 37 seam in every axis [cab 117] |
| chart region (f) | `Cubes/Refine.lean`:57 `firstF`, :62 `Guard U e := PlaqBound firstF U e ∧ PlaqBound matter U e`; `Peaks/Guide.lean`:24–27 `JointB` (`follow`: `brand` distance to straight path `pathL` :12) |

## 2. Field sources in `ample_strict` [`Stake/Spruce.lean`:30–49]

| fields | binding |
|---|---|
| `a`,`born`,`quota` | `T`,`t'`,`H'` from `H d hp` [Spruce:39], `H` from `rootWide (by omega) R.L` [Spruce:31] |
| `fine`,`era` | `K' := max k2 2`, `hK` [Spruce:32] |
| `r0`,`r1`,`ramp`,`mare` | `a`,`u`,`x`,`i` from `gates p V.gate …` [Spruce:36]; `p : CutZ A K.j n` hypothesis of `ample_strict` [Spruce:30], supplied by `Stake.granted` [`Vp929/Ledger/Economy.lean`:81, 94] |
| `X`,`Y`,`call` | `U₁`,`U₂`,`Z` from `B … (by rw [r]; exact hx)` [Spruce:46]; `hx` (= `Hops`) from `cost_c`'s `F'` [Spruce:43] |
| `song`,`oath`,`saga`,`jade` | `a₁`,`f`,`x₁`,`y` from `bound_δ (Y:=V.U) R.L k K' hK …` [Spruce:35] |
| `fame`,`joinB` | `F₁`,`Q₂` from `Z … hx` [Spruce:44] (uses `Hops`) |
| `band`,`hill`,`glow`,`core` | `R'`,`b`,`hb`,`hd` from `cropsI (D:=Q₁) k ha (by linarith) hC` [Spruce:39], `Q₁` = `auric` \(K_0\) [Spruce:36] |
| `dyes`,`dark` | `Vw`,`hW` from `D P' B₁ d L.I A.leanJ.2` [Spruce:48]; `L.I : Pride` request input |

## 3. Group 1: `a`, `born`, `quota`, `fine`, `era`

`rootWide` [`Stake/Fair.lean`:13–14]: \(\exists K\ge1\ \forall e>0\ \exists r>0\ \forall F:\)`Forest T.ratio`, \(G\) with `G.count = L`: `Fleck G b F r a n`; proof `gleanA n`, `windA L b hn h`.
`Fleck` [`Cour/Route.lean`:42–44]: `onP (y:Snap F)(h:‖y‖<s): hats F y ∈ Broc.Rent0 G e`; `mark: (Jet.LineE n G A e).test (Snap F) (ball 0 s) (frameT G p F)`; `frameT` [Route:40]; consumer `sleeve` [Route:51].

| leaf | file:line | class | group | route counterpart |
|---|---|---|---|---|
| `PaintSupply`, `paint_supply` | ext:`Push/STATIONARY_UNIFORM/Array.lean`:141, 144 | (g) | generic `G : Gauge` | specialize \(G=SU(2)\) |
| `outerCost`, `fineCost` (supply) | ext:Array.lean:148, 160 | (g) | generic | specialize |
| `outer = represent (paint B G v).1` | ext:Array.lean:121 | (g) | generic | specialize; `represent` internals open |
| `fine = lifting B (outer …) (paint …).2` | ext:Array.lean:123 | (k) | generic | route: \(U_y=\Theta'(\exp y_f,V_y)\) [cab Thm 2] |
| `Forest` | ext:`Tree/Pines.lean`:24 | (k) | generic | route: none (trivial frames, [osi T2]) |
| `RG.StepData (More m) (More n)` | ext:`RG/Block.lean`:17; `Cour/Frame.lean`:13, 18, 27 | (k) | generic | route \(\Phi'_j\) [cab Thm 2] |
| `Snap F := Positions (Push.Uniform.Joint F SU.group)` | `Laic/Tan.lean`:8 | (g) | SU(5) inst. (Rep:35) | `Joint F SU(2)` |
| `hats` | `Laic/Tan.lean`:9 | (k)+(g) | SU(5) inst. | route chart |
| `entry_F`, `dGray` | `Laic/Tan.lean`:18–24 | (g) | `Fin SU.group.repDim` | `Fin 2` |
| `sleek` (`fine SU.group`) | `Cour/Frame.lean`:13 | (g)+(k) | SU(5) inst. of generic `paint_supply` | specialize |
| `gleanA` (`Jet.TransK`, `fine SU.group`) | `Cour/Frame.lean`:18; `Jet/Quasar.lean`:10 (`SU.fund`) | (g)+(k) | SU(5) inst. | specialize |
| `land_u` (`‖fund x-1‖<u → ‖brand x-1‖≤a`) | `Cour/Frame.lean`:23 | (f) definitional | SU(5) (`fund`, `brand`) | route: fund and Ad of SU(2) |
| `windA` (\(a=e/(L+8)\)) | `Cour/Frame.lean`:27 | (g)+(f) | SU(5) | route Adm region |
| `Rent0 G e = {U | JointB G U e}` | `Broc/Mint.lean`:21 | (f) definitional (`Guard`: `firstF`, `matter`) | SU(5)+Slot | route Adm (fund, Ad) |
| `JointB.follow`, `pathL` | `Peaks/Guide.lean`:27, 12 | (g) geometry + (f) `brand` | SU(5) | route: coarse link vs \(\Phi'\) path |
| `L = R.L`, `k`, `d` | Spruce:31, 36 | (r) | | route choice |

Verdict: route statement needed.
(G1-R) \(\exists K\ge1\ \forall e>0\ \exists r>0\): for \(y=(y_f,y_c)\), \(\|y\|<r\), \(V_y=\exp y_c\), \(U_y=\Theta'(\exp y_f,V_y)\) [cab Thm 2]: \(U_y\in\mathrm{Adm}_e\) (fund and Ad plaquette bounds, coarse link within \(e\) of \(\Phi'(U_y)\)), \(\Phi'(U_y)=V_y\), and the \(n\)-jets of \(y\mapsto(U_y,V_y)\) bounded by \(K\) (`LineE n G K e` test).
Generic-G part (`paint_supply`, cost supplies) transfers by specialization; `lifting`/`Forest` (k) are replaced by \(\Theta'\); not proved: open.

## 4. Group 2: `r0`, `ramp`, `r1`, `mare`, `X`, `Y`, `call`

`CutP` [`Stake/Vows.lean`:20]: `Street (badge _) (pinH G x true) (pinH G x false) n (G.count)⁻¹ z (fun _=>c*followV [] G.count) (mineB G h x …)`; `CutZ` [Vows:21]; `granted` [Vows:22–24] ← `legWide` [`Stake/Stance.lean`:68] ← `priceX` [Stance:61] ← `Urn.giantL` [Stance:20], `workBB` [Stance:48]; `gates` [Vows:25–30] uses `legC` [`Stake/Male.lean`:31], `picture` [`Levier/CrestD.lean`:30], `end_a` [`Stake/Gate.lean`:31].
`GuideB` [Gate:20–26]: `lead`, `meter` (`OccuS`), `cost` (`Bisca` of `heal`), `worn: Levier.aura G e U'`, `gone: Levier.hue G e V`, `issue … fulfills`.

| leaf | file:line | class | group | route counterpart |
|---|---|---|---|---|
| `mineB = Ash …`, `mineC = ember …` (`Raw (cro G e) (Iota G)`) | `Levier/Soup.lean`:25–26 | (f) | Slot, SU(5) | route fine–coarse transport activities on Majorana space |
| `Ash = smoke * Sky`, `ember = smoke * meet * vane`; `vane`/`smoke` = `foot G (cope …)`/`(icyS …)` | `Urn/Shaft.lean`:12–15 | (f) overlap projector | SU(5) | route \(P_f\), pine/lake |
| `enKind` (`IsStarProjection (foot G (funde …))`, `Along …`, `IsUnit (1+nuke …)`) | `Levier/Soup.lean`:38 | (f) | | route Along [along_all_levels, along_levels_uniform T] |
| `Urn.giantL` (`Lively K`, `K i n 1=0`) | `Stake/Stance.lean`:20 | (f) tremendous | | route tremendous [along_consumers P] |
| `end_a` hyp. `Hops G j t …` | `Stake/Gate.lean`:31; `Cour/Tul.lean`:16 | (f) | | `cost_c` group (not this note) |
| `end_a` uses `R.cap G rfl … .chart` | `Stake/Gate.lean`:34 | (f)+(k) | | route Along chart |
| `aura` (`∀ k : Sweep`, `toSpin G k`, `toWish`) | `Levier/Hymn.lean`:22; `Levier/Manse.lean`:17, 19 | (g) symmetry | full `Sweep` | blocked: [cab 117] (L6') |
| `hue` (`toSpin G k`, `flingX`, `accent k = detX k.s`) | `Levier/CrestD.lean`:28; `Levier/Ion.lean`:35; `Levier/Ville.lean`:25 | (g) symmetry | full `Sweep` | blocked: (L6') |
| `fulfills`, `picture` (Street/Crown → Meter) | `Levier/CrestD.lean`:29–30 | combinatorial | | specialize; internals open |
| `pinH` region; `cro G e = legal × Openc` | `Urn/Room.lean`:21, 13 | (f) definitional | | route Adm |
| `Pricing j L k (Thread j)`, `Grasp`, `Stamped`, `Pearl` | Vows:25 | (k)+(f) | | route shop data |
| `L`, `j` even \(\ge2\), `r s f g` (`alum`) | Vows:22–26; `Cour/Culm.lean`:29 | (r) | | route choice |

Verdict: route statement needed; `worn`/`gone` blocked under the current route BC.
(G2-R) For the route fine–coarse transport activities \(\Xi_i,\Upsilon_i\) built from \(P_f\), route pine/lake and \(X_A\) on the Majorana space: `Street` bound with \(\gamma=(L^c)^{-1}\), cost \(c\cdot\)`followV`, and `Crown` bound [`Levier/CrestD.lean`:30 hypotheses `hp`, `hq`], uniformly in \(L\) odd, \(e\le e_0\); nearest proved: [si] Theorem I1 (Plum for cue∘X). Needs `Hops` (cost_c group) and route Along.
`worn`/`gone`: covariance under all `Sweep`; route density covariant only under \(\mathcal P_{\rm th}\times\)transl.\(\times\)charge [cab 117]. Unblocked only by the regulator of [sw 132–142] (equal periods, antiperiodic in all four axes; open items there) or a \(\mathcal P_{\rm th}\)-restricted donor predicate (open).
[st 232] label "large-field": not supported; the objects are fermion transport activities (Soup:25–26, Shaft:12–15).

## 5. Group 3: `fame`, `joinB`, `song`, `oath`, `saga`, `jade`

`questA = prism − cropL` [`Hest/Poet.lean`:18]; `bound_δ` [Poet:20–37]; `cropL` [`Hest/Vera.lean`:16], `hP` [Vera:17], `Budget f v G M j i = era L j h G M i (f i.1) − partM L j h m B M v i.2 : Op (Single (CSide m B))` [Vera:19], `central` [Vera:22], `prism_h` [Vera:32–40].
`Ind G F a b K n D` [`Hest/Foy.lean`:22–25]: `port` (Filer/Ledger), `meet` (\(\sum_SF\,S\,x=D\,x\)), `motion (k: Sweep …): F (toRoar G k⁻¹ S) (male e G k x) = yank k.charge (castX k) (spinU …) (F S x)`.

| leaf | file:line | class | group | route counterpart |
|---|---|---|---|---|
| `partM = capT (spar j (upMale L ho M) x) (X x)` | `Laic/Warm.lean`:16 | (f) overlap projector | Single (Slot) | route fine \((1-P_f)\,\mathrm{den}\,P_f\) |
| `era = fruit … (crux …)`, `crux = capT (foal …) (foot G C)` | `Kennel/Fire.lean`:17, 15 | (f) Along transport | | route Along [along_levels_uniform T] |
| `leftN` (`pine`, `wh`, `ticketT`) | `Kennel/Fire.lean`:21 | (f) | | cost_c group |
| `cropL = capT (wh …) (endorse …)` | `Hest/Vera.lean`:16 | (f) | | route |
| `Aim = (x : Toy 1, y : Toy 2)`, `Toy m n = Emit m n (TaxX m SU.group)` | `Laic/Hope.lean`:9–11; `Font/Moss.lean`:10 | (f)+(g) | SU(5) colour tensors | route `Aim` missing [st 201] |
| `Ample T.den`, `Reef.Cry T` | `Laic/Dune.lean`:10; `Reef/Bronze.lean`:14 | (f) | | route `Aim` |
| `peak_f` (`X.den (stir …) = yank b a U (X.den V)`) | `Cour/EdgeC.lean`:26, `yank` :15 | (g) symmetry | all `Shape`/`JetS` | \(\mathcal P_{\rm th}\) part only |
| `Ind.motion` (`k : Sweep`) | `Hest/Foy.lean`:25 | (g) symmetry | full `Sweep` | blocked: [cab 117] (L6') |
| `stanza` | `Scroll/Sheer.lean`:32 | (g) symmetry | | as `motion` |
| `prism_s`, `prime`, `nuke` | `Proa/Pylon.lean`:22–24, 32 | (f) | | route `prime` coefficient [si 240] |
| `Grasp`, `Stamped`, `Pearl`, `Dress = Bkg (More N) → Op (Single N)` | Poet:20; `Kennel/Alive.lean`:31 | (k)+(f)+`More` | | `More` → identity [agsl 95–99] |
| `K = K'` (from group 1), `j` even, `a b r s` | Spruce:35 | (r) | | |

Verdict: route statement needed; `motion` blocked under the current route BC.
(G3-R) For route \(\mathrm{Budget}=\mathrm{era}^{\rm route}-\mathrm{partM}^{\rm route}\) (coarse \((1-P)X_AP\) transported by route Along minus fine \((1-P_f)\,\mathrm{den}\,P_f\)), an `Ind` decomposition over `mSeal X B` with `Filer G S (W S) K' n` and `Ledger a W b` bounds, uniform in \(L\), \(e\le d\). Requires route `Aim` [st 201] and `Hops` (cost_c group).
`motion`: full-`Sweep` covariance; blocked by (L6') [cab 117]; options as §4 [sw 132–142]. \(\mathcal P_{\rm th}\)-restricted version: open.
[st 233] label "gauge Dress expansion": the expanded object is fermion-operator valued (Vera:19).

## 6. Group 4: `band`, `hill`, `glow`, `core`, `dyes`, `dark`

`cropsI` [`Scion/Rye.lean`:34–43]: \(\exists a,b\ \forall m,B,e,\ R:\)`Pride (mid m B)`, `Lac R v t` \(\Rightarrow\exists K:\)`Tints`, `Dyes`; `Tints` [Rye:30], `hoopI = exp(pigment J (x.val false) − pigment J (x.val true))` [Rye:31], `Dyes` [Rye:32–33].

| leaf | file:line | class | group | route counterpart |
|---|---|---|---|---|
| `silt x p U = G.curvature (travel U x (boot x p))`, `silt_g` | `Nacre/Dice.lean`:20, 27; ext:`Gauge/Colors.lean`:173 | (g) | generic `G` | specialize |
| `curvatureCost (G : Gauge)` | ext:`AnalyticBridge/SECTOR_AFFINE_JETS/Ingredients.lean`:38 | (g) | generic | specialize |
| `Esti.arc_b`, `Esti.grantB`, `Esti.trekP` | `Esti/Axis.lean`:39; `Esti/Hope.lean`:25; `Esti/Zen.lean`:32 | (g) | generic | specialize |
| `brow`, `jade`, `payCurve`, `siltC`, `jasmine`, `yolk` | `Cour/Hue.lean`:16, 17, 20, 24, 28, 30 | (g) | SU(5) inst. (`SU.F`, `group`) | SU(2) |
| `ventAllow` (`travelCost SU.group`) | `Laic/Pock.lean`:11 | (g) | SU(5) inst. | SU(2) |
| `clipW : SU.group.Color`, `bead`, `shore_P`, `wagon`, `brassA` | `Cour/Salt.lean`:20, 25, 26, 30, 37 | (g) | SU(5) inst. | SU(2) |
| `Pride = Site n → Dues n`, `pigment = lexn (zinger W)`, `pinG` | `Pec/Fizz.lean`:14, 34, 38 | (g) | | route `Pride` |
| `lexn` = \(|\mathrm{Signed}|^{-1}\sum_{s:\mathrm{Signed}}\) | `Pec/Fizz.lean`:33 | (g) geometry | needs equal periods (Site.lean:19) | \(\mathcal P_{\rm th}\) average, or [sw 132–142] regulator |
| `lumpP`, `Cash.off`, `worth`/`one_w` | `Cour/Monet.lean`:31; `Acorn/Lola.lean`:26; `Acorn/Maze.lean`:27 | combinatorial | generic | specialize |
| `CapX = {x : Skin m B // Guard x e}`, `Skin = Bkg (Domain m B)`, `Domain = More …` | `Spire/Thick.lean`:10; `Phase/Design.lean`:21; `Cubes/Axis.lean`:10 | (f) definitional + `More` | SU(5)+Slot | route Adm; `More` → identity [agsl 99] |
| `Lac R v t` (`lead: WordK`, `code: merit`, `pay: cents ≤ b`) | `Pec/Ora.lean`:24–27 | (r) request input | | `Interest.I` [`Cascade/May.lean`:17–20], `InterestX` [`Hom/Sally.lean`:26] |
| `D := Q₁` (\(K_0\)), `k` | Spruce:39 | (r) | | \(K_0=2\), \(k=8\) [st 221–223] |

Verdict: by specialization \(SU(5)\to SU(2)\), with: `Guard` → route Adm (fund and Ad); `More` → identity [agsl 95–99]; `lexn` over `Signed` requires equal periods: route either uses the [sw 132–142] regulator or replaces `lexn` by a \(\mathcal P_{\rm th}\) average (route statement: `Tints`/`Dyes` for \(\mathcal P_{\rm th}\)-averaged `pigment`, proof unchanged up to the averaging constant; not checked: open). `Lac` supplied by the request; C14-type if the route `Pride` carries the physical source sector [st 237]. (k) not involved.

## 7. Bare weight / kernel

| group | donor kernel (k) leaves | bare weight [gwa], [gric] |
|---|---|---|
| 1 | `StepData`, `Forest`, `lifting`, `Roam` | not used (chart only) |
| 2 | `Pricing`, `Grasp`, `R.cap … .chart` | not used in traced leaves |
| 3 | `Grasp`, `Dress` on `More` | not used in traced leaves |
| 4 | none | not used |
[gric 133–150] (no input class at \(x_0\)) does not enter these four groups' traced leaves.

## 8. Open / not traced

1. Closures over-approximate (structure field names create false edges, e.g. `Light.frame` → `Lat.frame`); FERM counts are upper bounds.
2. Internals of `represent`, `lifting` (ext:Array.lean:121, 123), `picture`, `legWide`, `Urn/Age.lean:earnD`, `fulfills`.
3. Whether `Esti.*` constants in group 4 depend on `repDim` only through `shade G = 1 + lieDim` (ext:Array.lean:70): not checked.
4. \(\mathcal P_{\rm th}\)-restricted `aura`, `hue`, `Ind.motion`, `lexn`: not proved.
5. (G1-R), (G2-R), (G3-R): stated, not proved.
