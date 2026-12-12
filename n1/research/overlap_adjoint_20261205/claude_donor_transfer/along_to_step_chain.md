# Donor dependency chain: `Along` → step theorem

Issue #305, route `adjoint_overlap`, C15 row 'one-step interface' (donor dependency chain from `Along` to the step theorem). Human operator: Li Botao. Author: Claude subagent W34 (Anthropic); host spot-check of `Shop.worn` [Vp929/Stage/Issue:80–86], `Weather.inLobby` [Vp929/Stage/Stores:118], `ample_strict`/`totemVolume`/`Treaty`/`appoint` [Vp929/Ledger/Economy:94, 113, 115, 117], `prop_L` [Hype/Rona:92–95] against the fetched blobs. Source audit only; no gate claimed.

## 0. Sources, tags, method

| item | value |
|---|---|
| donor | `yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0` |
| fetch | GitHub GraphQL `object(expression:"<SHA>:<path>")`; 4566 `YM/CF/**` + 3123 non-CF closure files = 7689 blobs; each re-hashed with `git hash-object --no-filters`, 0 mismatches; list in [along_to_step_chain/fetched_blobs.txt](along_to_step_chain/fetched_blobs.txt) |
| closure | every site file below lies in the import closure of `YM/CF/Vp929/Stage/*`; no fetched non-CF file imports `YM.CF` |
| paths | `[F:n]` = `YM/CF/F.lean` line n; `A[F:d; :u]` = lemma A declared at line d, uses the previous link at line u |
| [R] | edge confirmed by reading line u at the pinned SHA |
| [B] | edge found by identifier search, name unambiguous, line not re-read |
| [U] | not verified / not traced |
| method | identifier-level user search over the reverse import closure, cut at Stage/Economy; edges where the short name is also declared in a visible file, or carries a foreign namespace qualifier, are not followed (marked [U]) |

## 1. Step-theorem objects and clause → Lobby map

| object | location | decoded |
|---|---|---|
| `Location` | [Vp929/Stage/API:61–71] | one-step location record `u` |
| `Location.Request` | [Vp929/Stage/API:91–106] | fields rocket, roof, fineSize, sound (`InterestX W.C`), statv (`StatV V … U W`), boot, boot', size, size₂, frequency, pole, pole', isle, isle' |
| `Certified` | [Vp929/Stage/API:122–141] | cost :124–125; analytic :126–128; real :129–135; stars :136–141 |
| `Service` | [Vp929/Stage/API:145–151] | provides: `Request → Certified`; compare |
| `Appointed` / `appoint` | [Vp929/Stage/Institute:44–49] / [Institute:51–57] | ∃ Prescription with `Service`; built from `globalF` :54 and `supplyΛ` :56 |
| `supplyΛ` | [Vp929/Stage/Plant:56–71] | `Service.provides` from `T.worn` :64 |
| `globalF` | [Vp929/Stage/Manufacture:82–90] | `ready`: Request → ∃ Shop ∧ Ready, via `assemble` :90 |
| `assemble` | [Vp929/Stage/Manufacture:63–75] | `Lp := Weather.inLobby Ty T` :69; `A0 := Z0.request` :71; Shop `S` :74 |
| `Shop.Ready` | [Vp929/Stage/Issue:68–72] | maxU, maxV ≤ dleaf/1000; maxΔ ≤ δ; maxC ≤ C |
| `Shop.worn` | [Vp929/Stage/Issue:80–86] | `Certified … w t.operate` |
| `Shop.qL : Lobby` | [Vp929/Stage/Factory:63] | |
| `Lobby` | [Vp929/Stage/Depot:49–52] | hires :50; lens :51; looks :52 |
| `Weather.inLobby` | [Vp929/Stage/Stores:118] | ⟨salute, insole, chartμ⟩ |

| Certified clause | worn | Stage chain to Lobby field | field |
|---|---|---|---|
| cost | bΨ [Issue:81]: taxed [Bundle:120], careτ [Bolts:102] | careτ → house_r [Bolts:105] → qL.lens [Preview:88]; inkwell → qL.lens [Epic:100] | lens |
| analytic | bA [Issue:82]: RepTrail [Bundle:98], move_ζ [Bolts:120] | move_ζ → house_query [Bolts:123] → arcs_front [Preview:91] → qL.looks, qL.lens [Epic:83] | looks, lens |
| real | [Issue:84]: RepReal [Bundle:114] | RepReal → robe_s [Bundle:115] → house_real [Bundle:83] → earn_R [Preview:99] → qL.hires [Epic:79] | hires |
| stars | [Issue:86]: fractions [Stars:90] on bΨ, bA | as cost and analytic | lens, looks |

| Lobby field | source in `Weather.inLobby` [Stores:118] |
|---|---|
| hires | salute [Stores:113–116] → Weather.still [Stores:116] → Weather.pReal [Stitch:143] → T.portrait [Forecast:123] |
| lens | insole [Stitch:123–124] → T.portrait [Stitch:124] |
| looks | chartμ [Stitch:151–153] → T.pathGrant [Stitch:152] (Along dependence of pathGrant [U]) |

Two entry routes for Along content:

| route | carrier | Stage entry |
|---|---|---|
| R1 | ambient `V : Grace` [Vale/Basil:10–37]: `U : Pricing` :13 (cap → Tender.chart), `sp : Spack` :22 (AlongC), F1,f,F2,g,pos*,width*,aura :23–32 | `V` (and `W : GivenX V U` from `V.aura`) index every Stage object: `Certified V U W J q …`, `Request V U W J q …` [API:146] |
| R2 | `Treaty` [Vp929/Stage/Treaty:34–51] built in `pivotalLedger` [Vp929/Ledger/Economy:115], passed to `appoint (D:=t_)` [Economy:117] | Treaty.provisions [Plight:31–55] → Pitching o [Plight:45] (SheepR, vista; `Sheet.isle SheepR = D.I` [Treaty:92]) → Cellar o [Vp929/Kinematic/Cellar:52–56] (`request : Location.Request` :53) → assemble (Z0 : Cellar; A0 := Z0.request :71) |

## 2. Chain table: Along consumer → step-theorem clause

| # | Along consumer (site) | chain | step-theorem entry | clause / field |
|---|---|---|---|---|
| 1 | prop_L [Hype/Rona:92; V.U.cap…chart :95] | grow_P[Hype/Rome:120; :126] → lunar_t[Pso/Sentry:121; :125] → dew_z[Pso/Chest:130; :134] → Focus.sharp[Vp929/Pre/Eligibility:124; :131] → master[Vp929/Pre/Stipple:113; :114] → economy[Vp929/Pre/Cordial:98; :99] → ration[Cordial:108; :110] → roughBill[Vp929/Pre/Preamble:121; :125] → triumph[Vp929/Pre/Portrait:207; :209] → Weather.portrait[Forecast:108; :111] [R] | (a) Weather.pReal[Forecast:122; :123] → still[Stitch:143] → salute[Stores:116] → inLobby.hires; (b) insole[Stitch:124] → inLobby.lens; → assemble Lp [Manufacture:69] → Shop.qL → worn | real (hires); cost, stars (lens); analytic (lens at [Epic:83]) |
| 2 | claimE [Proa/Surf:33; massive :35] | shop[Surf:54; :55] → grams[Hive/Gets:27; :28] → auric[Atala/Zork:22; :23] → ample_strict[Stake/Spruce:30; :36] → pivotalLedger [Economy:94; ⟨I,g',m,R⟩ :102] [R] | Treaty t_ [Economy:115]: I := I, fine := g'; R → totemVolume [Economy:113] → Z := Z', E := E₁; budget := riverUpgrade(… I …) → appoint [Economy:117] → (R2) Pitching.SheepR → Cellar → assemble | no single clause: Treaty/Pitching are section parameters of all Certified clauses and of `Request`; explicit `o.SheepR` uses: dew_z arg [Eligibility:131] (→ row 1 tail: hires, lens), trustO/trustI [Stage/Banker:100–101], Cellar.region [Vp929/Kinematic/Cellar:71] |
| 2' | shop [Proa/Surf:54] | as row 2 from grams [R] (`shop` also declared in Broc/Surge; call shape at [Gets:28] matches Surf.shop) | as row 2 | as row 2 |
| 3 | tremendous [Proa/Plan:17; joined :28] | giantL[Stake/Stance:20; :23] → priceX[Stance:61; :62] → legWide[Stance:68; :69] → granted[Stake/Vows:22; :23] → pivotalLedger ⟨A',hA'⟩ [Economy:81] [R] | (a) `CutZ` hypothesis of ample_strict [Economy:94] → row 2; (b) Treaty parameter A := A', Treaty.cost := hA'.1 [Economy:115]; (c) totemVolume hA'.1 [Economy:113] | as row 2 |
| 4 | joined [Peaks/Elysian:63–68] | marginH[Dial/Spur:14] → prices[Paige/Bound:41; :50] (Tender.chart := f M :60); sparkling[Vault/Horse:19; marginH :27]; peach[Kennel/Dove:34; :39] (Spack.AlongC [Dove:31]); massive (row 2); tremendous (row 3) [R] | sun[Vale/Basil:40]: U, note ← sparkling :44; sp ← peach :44 → Grace V (R1) | all clauses via R1 |
| 4' | prices [Paige/Bound:41] | vehicles[Vol/Trip:27; :44] → commercial[Vol/Shop:13; :39] → sant[Tarn/Wage:47; :49] → sausage[Facet/Prima:43; :47] → stakeWide[Stake/Spruce:90; :95] → plan_B[Pso/Lore:52; :53] → totemVolume[Vp929/Grant/Trough:71; :73] → [Economy:113] [R] | Treaty.Z, Treaty.E [Economy:115] → appoint | as row 2 |
| 5 | hymn [Paige/Region:58; Tender.chart :61] | chant_price[Paige/Acre:17; :22] → penny[Spire/Siren:15; :23] → chain_sym[Siren:50; :57] → duty[Reef/Bice:30; :33] → shimmering[Bice:36; :39] → printsG[Hom/Sally:40; :57] → peace_price[Sally:77; :84] → sun[Basil:40; :42] [R] | Grace F1,f,F2,g,pos1,pos2,width1,width2,aura [Basil:45] → blessed[Vale/Archer:43; V.aura :44] → GivenX W [Archer:28–41] → score[Archer:72; :75] → pivotalLedger W [Economy:102] → Stage parameter W | all clauses via W (R1); `sound : InterestX W.C` [API:95] |
| 6 | fortune [Paige/Vacate:22; Tender.chart :27, :29] | capperL[Paige/Kit:45; :46] → relevant[Kit:53; :63] (no users) [R] | — | does not reach (§4) |
| 7 | token [Proa/Wings:30; Tender.chart :38, :48] | shone[Stilo/Hype:52; :55] → oZ[Scion/Omen:23; :26] → beamT[Scion/Facet:34; :35] → wages_s[Scion/Owl:31; :34] → [U]; shone → yellow[Stake/Patch:84; :89] → aboard[Stake/Loom:109; :113] → [U] | not reached within traced edges | [U] |
| 8 | shuttle [Spire/City:25; Tender.chart :30, :32] | relay_F[Bloom/Flux:21; `Spire.shuttle` :26] → balance_F[Flux:31; :40] [R] | Request.balance [Vp929/Stage/Spine:88–97; balance_F :97] (lemma on `Location.Request`, uses t.isle) → partition [Vp929/Stage/Real:87; :92] | Location.Request (isle); Stage |
| 8' | charter [Spire/City:23] | → shuttle (row 8) [B] | as row 8 | as row 8 |
| 9 | laser [Thera/Palm:42; Tender.chart :50] | no users [R] | — | does not reach (§4) |
| 10 | blaze_X [Vault/Horse:53; B.chart true :56] | wage_m[Spire/Siren:31; :48] → chain_sym[Siren:57] → row 5 tail [R] | as row 5 | as row 5 |
| 11 | unitedX [Thera/Ticket:16; Tender.chart :20–21] | (a) heed[Reef/Bronze:21; :26] → mood[Bronze:66; :70] → printsG[Sally:57] → row 5 tail; (b) coast[Cour/Tul:17; :23] → ship_t[Cour/Thrush:17; :19] → cost_c[Cour/Culm:45; :64] → ample_strict[Spruce:34] → row 2 tail; (c) coast → prism_h[Hest/Vera:32; :34] → bound_δ[Hest/Poet:20; :36] → ample_strict[Spruce:35] → row 2 tail; (d) duelX[Kennel/Porch:15; :27] → row 12 [R; (b),(c) `coast` also declared in Vault/Sage, call shape matches Tul.coast] | (a) R1 via W; (b),(c) R2 | (a) as row 5; (b),(c) as row 2 |
| 12 | duelX [Kennel/Porch:15; Tender.chart :19] | ranger[Kennel/Terre:52; :55] → Hull.glen[Terre:67; :69] → attica[Kennel/Torus:25; H.glen :27] → natal[Kennel/Lan:11; :31] → paidW[Laic/Horizons:13; :14] → travelW[Laic/Hope:26; :27] → peace_price[Sally:77; :78] → sun[Basil:42]; ranger → Hull.breeze[Terre:70; :73] → decor[Kennel/Cask:50; H.breeze :55–56] → attica[Torus:31] [R] | as row 5 | as row 5 |
| 13 | headed [Laic/Dune:39; Spack.AlongC :41] | mender[Dune:50; :56] → synergy[Laic/Horizons:28; :31] → travelW[Laic/Hope:26; :42] → peace_price[Sally:78] → sun[Basil:42] [R] | as row 5 | as row 5 |
| 14 | heed [Reef/Bronze:21; Spack.AlongC :25] | mood[Bronze:66; :70] → printsG[Sally:57]; duty[Reef/Bice:30; :32] → shimmering[Bice:39] → printsG [R] | as row 5 | as row 5 |
| 15 | breach [Kennel/Balm:17; Spack.AlongC :35–36] | decor[Kennel/Cask:50; :58–59] → attica[Torus:31]; attica[Kennel/Torus:25; :29, :31] → natal[Lan:31] → row 12 tail [R] | as row 5 | as row 5 |
| 16 | SpanX [Vault/Standing:18] | age_val[Standing:19] → clap[Standing:34; :45] → stand_roar[Standing:52; :53] → blaze_X[Horse:56] → row 10; turn_pt[Standing:25] → flare[Standing:30; :31] → stand_roar[:55] [R] | as row 5 | as row 5 |
| 17 | flagged [Peaks/Mantle:56–62], Peer [Mantle:48–50], reaches [Mantle:51] | no users outside Mantle [R] | — | does not reach (§4) |
| 18 | court [Peaks/Mantle:46] (Along → Clad) | used at every Tender.chart site of rows 5–9 and at enKind [Levier/Soup:38; :40] → end_a [Stake/Gate:31; :42] → gates [Stake/Vows:25; :30] → ample_strict [Spruce:36] → row 2 tail [R] | as rows 2, 5–9 | as rows 2, 5–9 |

## 3. Construction of `Tender` and `Spack`

| object | constructed at | Along supplied by | originating call |
|---|---|---|---|
| `Tender` (chart :17) | `Pricing.cap` [Paige/Bound:39]; prices [Bound:41–60], `chart := f M` :60 | `f` from plus-chain [Bound:50] incl. marginH | marginH [Dial/Spur:14] := joined [Peaks/Elysian:63] |
| `Pricing` used as `Grace.U` | sun [Vale/Basil:44] via sparkling [Vault/Horse:19] | plus-chain incl. marginH [Horse:27] | joined |
| `Spack` (AlongC :31) | peach [Kennel/Dove:34–42] | `joined` [Dove:39] | joined |
| `Grace V` | sun [Basil:40–45]: U, note ← sparkling :44; sp ← peach :44; F1…aura ← peace_price :42, :45 | U.cap, sp.AlongC | sun ← score [Vale/Archer:73] ← pivotalLedger [Economy:79] |
| `Hull.tape : Spack` (Dune:41, Bronze:25, Balm:35) | Spack argument of peace_price, passed `L` = peach output [Basil:45] → travelW / printsG | peach | joined |
| direct `V.sp` consumers | blessed sum_cost [Archer:44]; cost_c [Spruce:34] | — | — |

`joined` [Elysian:63–68] = `massive` [Elysian:44–62] at u = true, false.

## 4. Along-dependent lemmas not reaching the step theorem

| lemma | location | reason |
|---|---|---|
| flagged, Peer, reaches | [Peaks/Mantle:48–62] | no users |
| laser | [Thera/Palm:42] | no users |
| fortune → capperL → relevant | [Paige/Vacate:22] → [Paige/Kit:45] → [Kit:53] | `relevant` has no users |
| relay_v → balanceX | [Scree/Tune:12] → [Tune:21] | `balanceX` has no users |
| refrain, par4, flake_par, chargeR | [Paige/Acre:41–57] | no Stage path found [U] |
| vale → worth | [Spire/Elys:38] → [Elys:43] | users of `worth` ambiguous (Acorn.worth) [U] |
| token branch beyond wages_s, aboard | [Scion/Owl:31], [Stake/Loom:109] | name collisions; not traced [U] |
| relayQ → balanceBa → sales → braidL | [Py/Balance:11–21] → [Py/Fuse:85–95] | `balance` ambiguous beyond braidL [U] |
| giant | [Urn/Glass:34] | users ambiguous (Tap.giant) [U] |
| dew_z → luma → mat_T → tree_PS | [Paxos/Pen:109] → [Paxos/Wheel:114] → [Paxos/Trio:76] → [Economy:123] | consumed after `appoint` [Economy:117]; not an input of Service |

Tender.chart sites not in the W32 list: Cour/Tul:21 (in coast, row 11), Proa/Wings:48 (in token, row 7), Stake/Gate:34 (in end_a, row 18), Thera/Palm:25 (in voice [Palm:20], used by token [Wings:39] and headed [Dune:42]). `u.chart` at [Vp929/Stage/Sole:85] is the `Outlook` field (Pre/Mosaic:104), not `Tender`.

## 5. Unverified

| item | status |
|---|---|
| Along dependence inside `Weather.pathGrant` (looks/analytic) | [U] |
| internal Along use in riverUpgrade [Vp929/Grant/River:61] (Treaty.budget) | [U] |
| 134 lemma lines in the RATE closure taking `Along` as hypothesis (Arena, Cay, Cloak, Corne, Lor, Reine, Rink, Tarn, Tye, …) | not traced individually; their Along argument is supplied from the sites above |
| `Service.compare` dependence | not traced separately |
