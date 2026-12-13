# Technical review of the two Wilson Ward determinants as energy secants

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08. Human operator Li Botao. Proof and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(6) and the stated threshold limit.** The positive law gives both determinants divided by the physical Wronskian. The quotient of the two determinants still requires a nonzero denominator. The physical sign, critical root and residual rate remain open.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main and direct parent | `35acdbb7e3b8adbaa034f16573adc366e185650c` | `9a2423dbf1956b29d46cfd502b2df813042593a7` |
| [Reviewed revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/72194e1fdf960770f3eef2aa2a3d81bf59ab0531) | `72194e1fdf960770f3eef2aa2a3d81bf59ab0531` | `8b5617a758a3107b6c6c5ea442e37d11d45f4889` |

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_ward_secants_dec13.md` | `4d4076ae3516b42ea1f5d877a5e11deb2d3a573e` |
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` |
| `wilson_wronskian_rate_dec13.md` | `7de8f102acd04694f54dcfcd679f7b35ea09eb36` |
| `check_wilson_ward_secants_dec13.py` | `a135b9c4789cde4801d05ac8fe65d5874218fa31` |
| `check_wilson_current_threshold_dec12.py` | `9a7db5675071d3adaa82440d6235e01c58a8975f` |
| `check_wilson_wronskian_rate_dec13.py` | `3b89581efbeea6590687ad81615caec1a9707343` |
| `../joint65_20261211/wilson_ward_spectrum_dec12.md` | `97f6c47e5794e30a89ba47fc406adecfbc8832a6` |
| `../joint65_20261211/wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` |
| `../joint65_20261211/wilson_odd_spectrum_dec12.md` | `1636635cdf20454b26a61d527e62a8ed91c01581` |
| `../joint65_20261211/check_wilson_ward_spectrum_dec12.py` | `3a1ea52a7f45bf59bcdf61877b0a20ad064a8054` |
| `../joint65_20261211/check_wilson_sheet_limit_dec12.py` | `936bf104ec3d89d374bf21edb5757d01fbf80e2f` |
| `../joint65_20261211/check_wilson_odd_spectrum_dec12.py` | `1aa337e9ddd1774d2beb34c58992cbe773d230de` |
| `../cliff40_20261126/15/b08_actual_tuning_20261128/tuning/original_ward_common_zero_geometry.md` | `878b4443251dbf02417eccb338b9781de718b051` |
| `../cliff40_20261126/15/b08_actual_tuning_20261128/tuning/verify_original_ward_common_zero_geometry.py` | `6f0813a7ccbdf489395cd289fbf65f40f0e59970` |
| `../cliff40_20261126/15/b08_actual_tuning_20261128/tuning/original_ward_common_zero_geometry_certificate.json` | `955c5f3594c17e6a74e5a1f939c03601fef11043` |
| `../cliff40_20261126/15/b08_actual_tuning_20261128/tuning/source_registry.json` | `02b493d68a98b3e84c1416a860c56a3c71c004a5` |
| `../cliff40_20261126/15/b08_physical_conditioning_20261128/shape/strict_physical_wronskian.md` | `34f54280596bfc1cf3ee0f00cae5a18413ee9939` |
| `../cliff40_20261126/15/b08_physical_conditioning_20261128/shape/verify_strict_physical_wronskian.py` | `b369c2364327d5f9b1690c237849fe8b4ab53cc7` |
| `../cliff40_20261126/15/b08_physical_conditioning_20261128/shape/strict_physical_wronskian_certificate.json` | `97bb04a708428b8e7656cf6dc8a4c2b310656d7f` |
| `../cliff40_20261126/15/b08_physical_conditioning_20261128/shape/source_registry.json` | `052ca4075f3922e70feabd1cc2df40fec1b3d10e` |
| `../cliff40_20261126/15/b08_physical_conditioning_20261128/inputs/original_condition.md` | `9212e1c3d7c4a84b014ac84a0318f58ddcfa21ba` |
| `../cliff40_20261126/15/b08_actual_admissibility_20261128/relative/sources/physical_current_discrete_wronskian.md` | `fea56c07aefea11f69174a4652f3d9c40f340e37` |
| `../cliff40_20261126/15/b08_bv_current_defect_20261201/construction_manifest.json` | `a220d46f9b2b9331fda57c727d194036b121e7f4` |
| `../continuum_20261124/all_slab_majorana_transfer.md` | `e43f6139774cd87ca54f764fa8f9705667c8726c` |

I checked [Pearls.lean, lines 19–62](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Affina/Pearls.lean#L19-L62) at donor blob `4249771c8b2369ed69cfdbdb041cf0beffdb3243`. `Apollo` separates nonzero fields, membership and divergence. `Arbit.power` supplies both channels for distinct flavors. `destiny` takes these relations, proper vector and scalar hypotheses and `S.Masses`. It proves the sum nonzero by positivity and the difference nonzero by distinctness. These hypotheses give no Wilson–Majorana mass division for a single adjoint field. The comparison is accurate. This was source inspection without Lean elaboration.

## Physical orientation

Keep $3\mid N$, $N\ge36$, $t=N/3$, $g^2=1/\log N$, $\beta=4/g^2$ and $|m|\le1/2592$, including odd periods. The original periodic gauge and spatial spin conditions, antiperiodic gluino time, four-leaf clovers and signed Berezin integral are retained. The hopping parameter $1/[2(m+4)]$ is in $(0,1/6)$. The transfer normalization gives $Z_N>0$. The strict Wronskian theorem applies since $4\le t<N/2$ and $\beta>0$. In particular the positivity used here holds even before the large-cutoff threshold estimates apply.

For temporal Clifford matrix $\gamma_0$ and charge $C$ in the slab frame, $-C\gamma_0$ is a real symmetric involution anticommuting with $\gamma_0$. Complex conjugation of a spatial Clifford pair preserves this intertwiner. A temporal pair contributes the additional minus sign canceled by reflection of the electric clover. Thus the same adjoint exchanges both output halves separately on the electric and magnetic rows. The original ordered sink followed by probe contributes one minus sign relative to the coherent trace. For the second readout this cancels the minus from $-C\gamma_0$, and the first readout gains the sink eigenvalue $s=\pm1$. Translation of both spatial profiles $N^{-3/2}$ gives the original summed sink and point probe since $N^{-3}N^3=1$.

For a centered sheet row $R$ with its field divided by $g$, let $\lambda_i,\lambda_j>0$ be transfer eigenvalues, $w_i=\lambda_i^N/Z_N$, $r=\lambda_j/\lambda_i$, $E=-\log r$ and $f_t(E)=e^{-tE}/(1+e^{-NE})$. The two-weight measure of the **adjoint** puts mass $(w_i+w_j)|R_{ji}|^2$ at $E$. Indeed

$$
 (w_i+w_j)f_t(E)=\frac{\lambda_i^{N-t}\lambda_j^t}{Z_N}.
$$

The two centered marks each supply one factor of each eigenvalue to the two gaps $N-t-2,t-2$. Swapping states changes $E$ to $-E$ at unchanged sum of weights. Unitarity of the spin involution then identifies each minus measure with the reflection of its plus measure. The plus and minus spin sums each contain two outputs.

## The signed density and its domain

Let $\mu,\mu_{\rm E},\mu_{\rm B}$ denote the plus measures of the full current and its electric and magnetic parts. At each atom, collect the weighted electric and magnetic entries as vectors $u,v$ over all its transitions and spin outputs. The three masses are $\|u+v\|^2,\|u\|^2,\|v\|^2$. Hence

$$
 \begin{aligned}
 \|u\|^2-\|v\|^2&=\operatorname{Re}\langle u+v,u-v\rangle,\\
 (\|u\|^2-\|v\|^2)^2
 &\le\|u+v\|^2\|u-v\|^2
 \le2\|u+v\|^2(\|u\|^2+\|v\|^2).
 \end{aligned}
$$

If $u+v=0$, both the difference and the full–electric product vanish. Otherwise division by the full atom mass gives $a=d(\mu_{\rm E}-\mu_{\rm B})/d\mu$ and (1). At a degeneracy one divides only after summing. The real full–electric measure is $(1+a)d\mu/2$. The original $\tau_1,\tau_2$ are real by the conjugation symmetry of the signed integral. Their two linear combinations therefore use just these real mixed differences. No atomwise reality of the complex mixed product is needed.

With $x=\sinh E$ and $D(E)=xa(E)$, (1) gives $D^2d\mu\le2x^2(d\mu_{\rm E}+d\mu_{\rm B})$. The two-weight norms are finite by the odd spectral formula (5)–(6). More directly,

$$
 4x^2 f_t(sE)=f_{t-2}(sE)+f_{t+2}(sE)-2 f_t(sE).
$$

All these clocks are separated. This proves the required second moments and hence the first absolute moments. The negative centered difference multiplies $f_t(sE)$ by $s x$. Therefore for the full form $F_s$, its negative difference $R_s$ and the full–electric negative difference $W_s$,

$$
 F_s=\int f_t(sE)\,d\mu,\qquad
 R_s=s F_s X_s,\qquad 2W_s=sF_s(X_s+\langle D\rangle_s),
$$

where $\langle G\rangle_s$ is the mean of an integrable $G$ under $f_t(sE)d\mu/F_s$ and $X_s=\langle x\rangle_s$. Both $F_s$ are positive because either zero would force $\mu=0$ and the physical Wronskian to vanish.

## Original products, diagonal and positivity

For the original full readouts $c_i$, electric derivative readouts $\tau_i$ and supercurrent derivative readouts $s_i$ the signs just checked give

$$
 \begin{aligned}
 c_1/g^2&=F_+-F_-,& c_2/g^2&=F_++F_-,\\
 \tau_1/g^2&=-W_+-W_-,& \tau_2/g^2&=-W_++W_-,\\
 s_1&=\partial_0^c c_2-2\tau_1,& s_2&=\partial_0^c c_1-2\tau_2.
 \end{aligned}
$$

Here $\partial_0^c$ is the centered unit time difference. Use the two separately integrated products in the original numerator $P$ and determinant $\widehat\delta$. The two electric products cancel exactly in $P$. With $\Delta=X_+-X_-$ one obtains

$$
 \begin{aligned}
 W&=c_1\partial_0^c c_1-c_2\partial_0^c c_2
   =2g^4(F_-R_++F_+R_-)=2g^4F_+F_-\Delta>0,\\
 \frac{\widehat\delta}{Z_N^2g^4}
 &=\frac{c_1\tau_2-c_2\tau_1}{g^4}
 =2(F_+W_-+F_-W_+)
 =F_+F_-(\Delta+\langle D\rangle_+-\langle D\rangle_-),\\
 \frac{P}{Z_N^2g^4}
 &=\frac{s_2\tau_1-s_1\tau_2}{g^4}
 =2(R_+W_--R_-W_+)
 =F_+F_-(X_-\langle D\rangle_+-X_+\langle D\rangle_-).
 \end{aligned}
$$

In particular $X_-=-R_-/F_-$. For the second energy $E'$ put $y=\sinh E'$. The antisymmetric kernel $K$ in (3) obeys

$$
 K=f_t(-E)f_t(E')\big[e^{(N-2t)(E-E')}-1\big],\qquad
 \iint(x-y)K\,d\mu(E)d\mu(E')=2F_+F_-\Delta.
$$

Since $N-2t>0$, the product $(x-y)K$ is positive off the diagonal and zero on it. Multiplying by $g^4/W$ gives a probability. In the two absolute secant integrals, cancellation of $|x-y|$ leaves $|K|$ times at most $|D(E)|+|D(E')|$ or $|y||D(E)|+|x||D(E')|$. Each is integrable by the preceding moment bounds and the two product bound for $|K|$. This handles both atoms and arbitrarily small spacings.

Exchanging energies doubles the integral of either antisymmetric numerator against $f_t(E)f_t(-E')$. Thus the two secant averages in (4) are precisely

$$
 \frac{\langle D\rangle_+-\langle D\rangle_-}{\Delta},\qquad
 \frac{X_-\langle D\rangle_+-X_+\langle D\rangle_-}{\Delta}.
$$

The determinant receives the additional one. These identities prove (2)–(4) without a division by either $R_s$.

## Second division

For the proposed reading $M$ and real slope $q$, substitute $\langle D\rangle_s=qX_s-(1+q)M+e_s$. This yields

$$
 \begin{aligned}
 \frac{2\Delta\widehat\delta}{Z_N^2W}&=(1+q)\Delta+e_+-e_-,\\
 \frac{2\Delta(P-M\widehat\delta)}{Z_N^2W}
 &=(X_--M)e_+-(X_+-M)e_- .
 \end{aligned}
$$

The absolute first line is at least $|1+q|\Delta-|e_+|-|e_-|$. Strict positivity proves (6) by the triangle inequality. Equality in that margin can coincide with a common zero. Both determinants vanish exactly when the two values $X_s+\langle D\rangle_s$ coincide and their common value times $\Delta$ is zero. Equivalently $W_+=W_-=0$, hence $\tau_1=\tau_2=0$. For the proposed affine function the quotient is $M$ if $q\ne-1$ and undefined if $q=-1$.

At $t=N/3$, threshold (4) with $j=1$ applies to each full diagonal polarization, for example with $\rho=1/8$. Summation with their positive weights gives $R_s/F_s-\sinh|\log(1+m)|\to0$ uniformly. Thus $X_s-s\sinh|\log(1+m)|\to0$. For $m\to0$ also $\Delta\to0$, so no uniform margin or physical $N|P/\widehat\delta|\to0$ follows.

## Executed checks

```sh
set -eo pipefail
base=35acdbb7e3b8adbaa034f16573adc366e185650c
rev=72194e1fdf960770f3eef2aa2a3d81bf59ab0531
sub=n1/research/november_majorana_transfer_20261201
git diff --check "$base" "$rev"
git diff --name-status "$base" "$rev"
for f in "$sub"/check_wilson_{ward_secants_dec13,current_threshold_dec12,wronskian_rate_dec13}.py; do
 git show "$rev:$f" | python3 -I -B - || exit 1
done
joint=n1/research/joint65_20261211
ward=n1/research/cliff40_20261126/15/b08_actual_tuning_20261128/tuning
cond=n1/research/cliff40_20261126/15/b08_physical_conditioning_20261128
for f in "$joint"/check_wilson_{ward_spectrum,sheet_limit,odd_spectrum}_dec12.py; do
 git show "$rev:$f" | python3 -I -B - || exit 1
done
git diff --exit-code "$rev" -- "$ward" "$cond/shape"
python3 -I -B "$ward/verify_original_ward_common_zero_geometry.py" --check | python3 -I -B -c 'import sys,json; print(json.load(sys.stdin)["declared_exact_grouped_checks"])'
python3 -I -B "$cond/shape/verify_strict_physical_wronskian.py" --check
git diff --exit-code "$rev" -- "$ward" "$cond/shape"
```

Whitespace passed. Only the proof and checker were added. In command order the six programs passed **19,172**, **6,551**, **61,992**, **33,205**, **2,665** and **7,938** checks. The two certificate replays passed 12 and 19 grouped tests, with both input directories verified against the immutable revision before and after.

Independent exact runs used `python3 -I -B -`.

* **1,448 checks** used seed $270121323$ and periods $36,39,48,63$. I built complex electric and magnetic transition columns between opposite parities, imposed the reverse adjoint $-C\gamma_0$ on each, and added a conjugate copy. The two eigenvalue lists were $(1,3/5,1/2)$ and $(1,1/2,1/2+10^{-10},4/5)$. A rational prefactor $g^2=7/13$ tested the normalization powers algebraically. The direct calculation multiplied the full ordered spin matrices with gaps $N-t-2,t-2$ at the clock and its neighbors before taking either charge trace. Each period gave 17 occupied signed energies and 14 ordered pairs with $0<|x-y|<10^{-8}$. The test included nonreal mixed components, an equal-eigenvalue transition, exact cancellation at ratio $8/5$ and a nonzero atom with $|a|>100$. Both original determinants agreed with their probability integrals.
* **5,008 checks** used the same four periods. With ratios $1/2,2$ and masses of the atoms $1,2^{\pm(N-2t)}$, one of $R_+,R_-$ vanished. The functions $D=-x+H$ for $H=0,1/17,-2$ gave $\widehat\delta=0$ and $2P/(Z_N^2W)=-H$, separating common zeros from genuine nonzero numerators. With ratios $1/2,3/4,3/2$ and weights $3,5,7$, the cross product of the two weighted thermal vectors produced a nonaffine remainder with both signed means exactly zero. The residual tests covered 1,296 negative, 624 zero and 240 strictly positive margins.

The finite fixtures test the transfer algebra and the division criterion. Strict positivity for the interacting measure and the uniform threshold are imported analytic theorems.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026.
