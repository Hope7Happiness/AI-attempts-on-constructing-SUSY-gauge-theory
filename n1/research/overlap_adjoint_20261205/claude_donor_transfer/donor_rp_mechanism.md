# Donor reflection-positivity mechanism and its transfer to adjoint-overlap B02

Issue #305, route `adjoint_overlap`, gate B02. Human operator: Li Botao. Extraction: Claude subagent (Anthropic); citation spot-check: Claude Code host (`CB/Trace.lean:55-61`, `LL/Transfer/Bridge.lean:64-67`, `J/Ignite.lean:24-25` read against the fetched blobs). Source audit only: no theorem of the donor is re-proved here and no gate is claimed.

Donor `yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`. Prefixes: `J/`=`YM/SU5/FiniteGaugeData/Marked/Journey/`, `LL/`=`YM/SU5/FiniteGaugeData/LocalLimit/`, `CB/`=`YM/CF/Buffered/`, `PH/`=`YM/CF/Phase/`, `FK/`=`YM/CF/Fock/`. `[f:a-b]` = lines.

## 1. Actual and auxiliary functionals

\[
X_s=((Y.\mathrm{voyage}\,i).X(Y.\mathrm{uv}\,k)).\mathrm{gram}\,s,\qquad
Z_s=((Y.\mathrm{voyage}\,i).Q\,k\,p).\mathrm{gram}\,s
\quad[\text{J/Ignite.lean:24-25}]
\]

\[
\mathrm{compass}\,f=\frac{\mathrm{markedRead}\,f\,\ell_s\,(\mathrm{denZ}\,X_s)}{\mathrm{partitionZ}\,X_s},\qquad
\mathrm{solder}\,f=\frac{\mathrm{markedRead}\,f\,\ell_s\,(\mathrm{denZ}\,Z_s)}{\mathrm{partitionZ}\,Z_s}
\quad[\text{J/Ignite.lean:38-39}]
\]

Actual top density: \(\mathrm{denZ}(X_{\rm top})=\mathrm{Vale.capP}\,U\,\beta\,a\), the overlap Fock sea of the matter Hamiltonian \(\mathrm{wiel}(U)\) [LL/Physical.lean:70-81].

Auxiliary ("heat donor") top term [CB/Pinning.lean:135-145]:

\[
\mathrm{heatTerm}(x)=\mathrm{primal}(U)\,1_{\mathrm{TallyR}}(x)\,\mathrm{net}(x)\,e^{-\mathrm{cabin}_W(x)}
\big\langle\mathrm{linearB}\big|\,f(x)\,\Gamma\!\big(e^{u\,\mathrm{wiel}(U)}\big)\big|\mathrm{pairWave}(\mathrm{pair}(U,\mathrm{cue}))\big\rangle,
\]

\[
\mathrm{primal}=1_{\mathrm{Calm}(t)}(U)\,e^{-\beta\,\mathrm{basicP}_{\rm clip}(U)}\ [\text{YM/CF/Nova/Rune.lean:10}],\qquad
\mathrm{pairWave}(C)=\sum_k\frac1{k!}\Big(\tfrac12\sum C_{ij}a_i^\dagger a_j^\dagger\Big)^k|0\rangle,\ C^T=-C\ [\text{FK/Pairs.lean:13-16}],
\]

\[
\Gamma(e^{t\,\mathrm{wiel}})\,\mathrm{pairWave}(\mathrm{pair})=e^{t\,\mathrm{energ}+\mathrm{fund}}e^{\mathrm{sheet}(t)}\,\mathrm{sound}(U)\quad[\text{PH/BaseState.lean:13-16,35}],
\]

\(u=\mathrm{radiusB}(\hat L\,x\,n)\) finite; \(\mathrm{cabin}=\sum_k\mathrm{bill}_k\) local polymers [CB/Pinning.lean:21-24,41-46]. Below the top: heat-burn steps, then the actual canonical step, couplings co-elected by a Brouwer argument [LL/Heat/Solve.lean:7-8,56-67].

## 2. Buffered tests

\[
\mathrm{band}(n,i,s,w)=\{x:\ w\le(x_i-s)\bmod 2n\le n-w\}\quad[\text{CB/Band.lean:20-21; CB/Margin.lean:51}],
\]

\(\mathrm{AtSupport}\ b\ S\ P\): bounded envelope, dependence on links only in \(S\), fermion parity \(b\) [CB/Mark.lean:70-73]. Buffer

\[
\ell=\mathrm{reserve}=4r_3+1,\qquad r_1=100L(1+R),\quad r_3=4(r_1+w+J+10)\quad[\text{J/Grants.lean:69-70; CB/Margin.lean:55-57}],
\]

fixed in observing-level units; preserved by every RG level [CB/Margin.lean:61-69; CB/DonorGram.lean:60-68]. Eligible support: \(x_3\ge\mathrm{plane}_0+\ell\) [CB/Eligible.lean:62].

## 3. Exact reflection positivity of the auxiliary

\[
\mathrm{AtSupport\ false}\,(\mathrm{band}\ldots)\,f\ \Rightarrow\ 0\le X(\mathrm{reflMark}_a f\cdot f),\ \forall a,z
\quad[\text{J/Smokestack.lean:28-29}].
\]

Top level: Trotter product of \(e^{u\,d\Gamma(\mathrm{wiel})}\) with

\[
d\Gamma(\mathrm{wiel})=\theta(\mathrm{slabGen}_{\rm south})+\mathrm{slabGen}_{\rm north}+\sum_\alpha\theta(c_\alpha)\,c_\alpha
\quad[\text{CB/Evolution.lean:90-92,106-109,33-84}],
\]

seed, gauge weight, \(\mathrm{TallyR}\) and \(\mathrm{cabin}\) split exactly across the seam [CB/Weight.lean:45-61; CB/ScalarSplit.lean:31-80; CB/Pinning.lean:60-61,119-123], giving

\[
\mathrm{heatNum}(\Theta f\cdot f)=\lim_n\sum_{j,k}\int|T_n(f)_{jk}|^2\ge0,\qquad
\mathrm{kernelTrace}(V,V^\star)=\sum_{i,j}\int V_{ij}\overline{V_{ij}}\ge0\quad[\text{CB/Trace.lean:55-61,149-158}].
\]

Transported to the observing level by exact RG identities keeping the buffer [J/Every.lean:28-55; CB/DonorGram.lean:39-46,81-83]. Consequences: Cauchy–Schwarz and chessboard bounds in all four axes [J/Smokestack.lean:49-173].

## 4. Comparison estimate

\[
\|\mathrm{ratio}_X F'-\mathrm{ratio}_Q F'\|\le\varepsilon\,w\quad\text{for }\sup_y\|F'(y)\|\le w\quad[\text{LL/Voyage.lean:148-154}],
\]

\[
\mathrm{divisionBill}=\big(1+e^{D_s|\Lambda_i|}\big)\,\mathrm{horizontalPrice}_i\,2^{-n^4}\,e^{(\mathrm{volumePrice}_i+1)\,\mathrm{game}\,m}\,e^{\mathrm{thermalCost}_i|\Lambda_i|}
\quad[\text{LL/Transfer/Bridge.lean:64-67,95-96; LL/Transfer/Horizontal.lean:161-164}],
\]

vanishing on the cone \(m^5\le n^4+n+1+b\) [LL/Transfer/Bridge.lean:99-110; LL/Transfer/Cone.lean:39]. Inputs: the multiscale horizontal contraction of the two trajectories [LL/Transfer/Horizontal.lean:124,144-169], separate normalizations with \(|Z|\ge e^{-\tau|\Lambda|}\) [LL/Voyage.lean:73; LL/Transfer/Bridge.lean:82-93]. Overlap locality is not an input.

## 5. Limit passage and final class

UV limit then period limit by `ge_of_tendsto` [J/Praise.lean:41-46]; finite-family PSD matrix [J/Praise.lean:67-74]; Gram identification on `Posy` [YM/SU5/Aria/Legion.lean:87-93]. Final class: even words in fermion modes times bounded Borel link functions, gauge invariance not required, \(x_3\ge\mathrm{plane}_0+\ell\) at a fixed observing level [CB/Probes.lean:33-50; CB/Eligible.lean:69-71].

## 6. Transfer to \(d\mu_a\propto\prod_pW_\beta(U_p)\,\mathrm{Pf}(CD_m(U))\,dU\,d\lambda\)

Target (B02, asymptotic option): \(\lambda_{\min}[\langle\Theta(F_j)F_k\rangle_a]\ge-\varepsilon(a)\to0\).

| | statement | status |
|---|---|---|
| A1 | \(\omega^{\rm aux}(\Theta F\,F)\ge0\) and \(|\omega_a-\omega^{\rm aux}_a|\le\epsilon\) on the family imply \(\lambda_{\min}\ge-N\max_{jk}|(\omega_a-\omega^{\rm aux}_a)(\Theta F_jF_k)|\) | verbatim [J/Praise.lean:41-74] |
| A2 | four-axis Cauchy–Schwarz and chessboard | verbatim [J/Smokestack.lean:49-173] |
| A3 | plaquette-local gauge factors split across the seam | verbatim for \(e^{(\beta/2)\mathrm{Tr}U_p}\); \(w=f*f\) needs B6 |
| A4 | Hilbert–Schmidt two-slab trace positivity | verbatim [CB/Trace.lean:55-61,149-158] |
| A5 | buffer geometry and its preservation under blocking | verbatim [CB/Band.lean; CB/Margin.lean:43-69] |
| B1 | \(\mathrm{Pf}(CD_m(U))\langle F\rangle_U=\langle\mathrm{ref}|\hat F|\Psi_m(U)\rangle\), \(\Psi_m\) a pair state, sign convention fixed, \(\Theta\chi=C\gamma_0\chi(\theta x)\) | adaptation |
| B2 | ultralocal gapped \(h(U)\) with \(\Gamma(e^{uh})\,\mathrm{seed}\to c(U,u)\Psi_m(U)\), seam split of \(d\Gamma(h)\) (including the mass part in Bogoliubov form) and of the seed | adaptation |
| B3 | local reflection-covariant polymers \(\mathrm{cabin}(U_{yz})=\mathrm{pass}(U_{yy})+\overline{\mathrm{pass}(U_{zz})}\) | adaptation |
| B4 | \(|Z_a|,|Z^{\rm aux}_a|\ge e^{-\tau|\Lambda|}\) | adaptation (sign of Pf on admitted fields) |
| B5 | B02 renormalized sources inside, or sup-norm approximated by, the buffered class with \(\ell\) fixed in physical units | adaptation |
| B6 | seam split for the non-plaquette factor \(w=f*f\) | adaptation |
| C1 | \(\sup_{\|F\|_\infty\le1,\ \mathrm{supp}F\subset S}|\langle F\rangle_a-\omega^{\rm aux}_a(F)|\le\varepsilon_S(a)\to0\), each side normalized separately | open; requires the adjoint-overlap multiscale step (C15–C17) |
| C2 | \(u\to\infty\) at fixed \(a\): exact finite-spacing RP on even buffered tests | open; requires exact split cancellation of \(c(U,u)\) |
| C3 | \(\varepsilon_S(a)\,Z_F(a)^2\to0\) for renormalized sources | open |

The donor supplies exact positivity only for the auxiliary; the actual functional inherits positivity through C1. Consequently B02 on this route reduces to C1, which is the same multiscale estimate as C15–C17.
