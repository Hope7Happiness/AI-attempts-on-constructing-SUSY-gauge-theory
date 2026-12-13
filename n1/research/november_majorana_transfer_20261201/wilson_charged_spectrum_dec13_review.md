# Independent review of the charged Wilson spectrum proof

Issue #270, november-majorana-source-pressure-20261201, Wilson--Majorana
C14 and C18 at the B08 interface. Signed internal AI reviewer:
OpenAI Codex /root/scope, 13 December 2026.

## Verdict

Accepted at the stated conditional scope. I found no P0 or P1 contradiction
in the charged-contacts estimate, the input/output tail replacement, either
adjointed recurrence in (5), or the limiting moment argument in (3).

The result determines the combined positive spectral measure of the two
actions on the stated charged columns, including the retained spectator
index. It does not separate the two actions, identify the strength of each
polarization, establish spectral stationarity of the input column, or prove
a Ward numerator sign.

## Immutable pins

| Object | Commit | Tree | Parent(s) |
|---|---|---|---|
| Input main | 0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727 | 1657ca141448994c46040807f3aa255dc951718a | a6bd444ca3bf59537b5a3920684ddb84b9fa277e, 607a242bd5ef199f061b32c87722b5e0e9a057b8 |
| Direct proof parent | 1850e831478f61728cf89d813024fa23e1680606 | 39b543d1e0e127db3d33cad8c1ec95c0cc4012b8 | b49a381f7f2994eff55dd5e5364577effcb07390 |
| Proof | b71563ebc29b5bde3e07622bd13605d0b773787c | 9c7c37caacc21f5f8b7f3c1115b464ed0911b4f7 | 1850e831478f61728cf89d813024fa23e1680606 |

| Path | Blob | Blob SHA-256 |
|---|---|---|
| n1/research/november_majorana_transfer_20261201/wilson_charged_spectrum_dec13.md | 2b86d1be1eeaeb9236e069fbc0e61ad483e97bc9 | c335918faa9dd1d3cf8f0628526a0755d6c50bc833e7afa362be8b299620cb6f |
| n1/research/november_majorana_transfer_20261201/check_wilson_charged_spectrum_dec13.py | 29316eadeefe94ee0bc0861090c359561abcd965 | 12a3d8cb4dd21fa515175203a498bbf88df7a13bbe5a0e1dfac1a850bad39481 |

## Pin-linked suppliers

| Supplier path | Commit | Tree | Parent | Proof blob | Checker blob |
|---|---|---|---|---|---|
| n1/research/november_majorana_transfer_20261201/wilson_charged_contacts_dec13.md | 1850e831478f61728cf89d813024fa23e1680606 | 39b543d1e0e127db3d33cad8c1ec95c0cc4012b8 | b49a381f7f2994eff55dd5e5364577effcb07390 | bee2ba1c24735add79de90f99d7d72edadd5c864 | 278b4b042fbf2f3cd05bd3ce4f9a7ad6a8828e45 |
| n1/research/joint65_20261211/wilson_odd_spectrum_dec12.md | 575924588ca4bdb50b07ffcb71ad9f89ebf5903d | 4028f9963e21e5afd5302b9605257b98dcbbf104 | 03628f8318f037f885b4a27bdcd0ca77234c1db5 | 1636635cdf20454b26a61d527e62a8ed91c01581 | 1aa337e9ddd1774d2beb34c58992cbe773d230de |
| n1/research/november_majorana_transfer_20261201/wilson_charged_tails_dec13.md | 6554b1f9bf7bc32f518f14969bc923be7bdf8526 | 75ef4955cb3e90dc47ed7a088d7e337f3f82e81a | b8fb13e1e56472c19d58ba6c4f02584ade98f4e9 | a21f8cd5944653f9018231b703d0e6493feaf300 | 45553eea330af61bfcaef273601b3e4e0bbf9fe3 |
| n1/research/november_majorana_transfer_20261201/wilson_current_threshold_dec12.md | 21bbffdb29fa3004217db178e100ee26554ffeee | 636128a5f931d4f8b6b6d20fbda31b0a4338a2cc | bbfb4fa16c1a9b088ddce8c16d76f5ea154e2b01 | 1ce6e6d6e329665bb05a957bcf472e38bcc830e2 | 9a7db5675071d3adaa82440d6235e01c58a8975f |
| n1/research/joint65_20261211/wilson_sheet_limit_dec12.md | 30ff0933db1c2f6d78970fee6d571e58189da144 | a414ea784bae74826252708bdcc5b1ab949971b9 | 575924588ca4bdb50b07ffcb71ad9f89ebf5903d | 4a02a828eed4a2d5f9a73ab9516ac700cc98cc26 | 936bf104ec3d89d374bf21edb5757d01fbf80e2f |
| n1/research/joint65_20261211/wilson_kinetic_transport_dec12.md | 52b6cc54d56bb343f603652e13f6625dd2a5f034 | 772946977270a9f769959f4a9d3d99b845beab8b | 3e8d2073ff18278934a85d0e9449c417afd1ec9a | 638320f46db1e1318213e67d8cd290322bcb3a58 | e2fc71d47312ce76f6fbc2b03fe789979e1ba80d |

Supplier blob SHA-256 values, in table order, are:

    8279c289bd99c4948e83032161e702c4fead88a0ba4b5cd05e52e6d518967e92
    a89eacdc163e8125dc9c05ccc87998dfebe307ba19fc9e0f128609ad042c4b44
    3419ad1ba6d19541fcbadc65d6f0b74b26177462e88dc5b2dc91145447087741
    61b9ad5bab0e3b2bd86cf2ab78342156e56e4f5c6ee59e0d1b4b73cacafe8bbe
    98abeb46a189953e4942a6de9d4f967065df894c87625d90bfa111d1a7328552
    4352b4ada4dfdf1a28c646de85ca3443386d7129fb27481ad7da111571423177

Checker blob SHA-256 values, in the same order, are:

    c551b166c56ef73fb4d5a9f128c3cb432fbe3f72c3b7d8259b0e12f25b58916a
    bb45393be2d80d467c497d2a7753e173705f2a4cac5fc553698e8df1d13836dc
    9b32826ba6eff6ad916fed8d28ea9e7d32b197da026c88c5c54a93bb1c276d57
    cbf0c38fe30cd76992379b48b78b6184f609a34e619b64411173796644d6ab72
    130353b62d4c3bc4b9ec84df367d9ab1ff8886fff46c81bf23249b005b6e9dee
    02fc0a5b29b97ee8440e80f62e58bf29eb098823459298431c32f069805d7520

## 1. Charged contacts and the two tail regimes

The charged-contacts supplier proves the complete anticommutator estimate
for both orders, with the right spectator retained:

$$
 \|D\Psi\|_2\le C_{n,j}\|\Psi\|_2,\qquad
 |\langle\Psi_1,(D-D_{\rm f})\Psi_2\rangle_2|
 \le o(1)\|\Psi_1\|_2\|\Psi_2\|_2.
$$

Its stronger norm estimate

$$
 \|(D-D_{\rm f})\Psi\|_2\le o(1)\|\Psi\|_2
$$

requires the stated vanishing maximum profile on at least one side. The
charged-spectrum proof uses the bilinear estimate for general square-summable
profiles and uses the stronger estimate only where its profile hypothesis is
present. Thus point-mass profiles do not silently acquire the stronger
bound.

The displacement estimate is obtained before any intermediate projection:
disjoint odd words anticommute, so a nonzero term at displacement z has
combined length at least c|z|-C. Exponential length summation then gives

$$
 \|D_{x,z}\Psi\|_2\le C e^{-c|z|}\|\Psi\|_2.
$$

The proof retains both ordered terms. The first has vacuum bra on R and
phase e^{i(k+l) dot z}; the second has vacuum bra on R dagger and reversed
exponents and phase e^{-i(k+l) dot z}. The changes p=k+l and p=-k-l
therefore identify their sum with the sheet-limit reference, including zero
momentum. The adjoint electric sign is retained in the charged-contacts
supplier.

For the kinetic replacement, the proof controls both input and output tails.
The retained error has input maximum u and output maximum at most
u+C(1+log beta). Its shell operator cost is

$$
 C\beta^C(1+u/\sqrt\beta)^C(1+u/\beta)^{C\log\beta}.
$$

The charged-tails input projection obeys

$$
 \|Q_u\Xi^{[b]}\|_2
 \le C(1+\log\beta)^{1/2}
 e^{-c_1\min(u^2/\beta,u)}\|\Psi\|_2.
$$

The same argument applied to the adjoint error exchanges input and output.
The polynomial shell cost is absorbed by the Gaussian-to-linear tail in the
two ranges, and summing the path coefficients gives the required
$o(1)$ relative error. This is an input/output estimate, not an input-only
tail assertion.

## 2. Both adjointed recurrences in equation (5)

Let s_{ij}=lambda_i/lambda_j. The odd-spectrum supplier supplies

$$
 \lambda_k(R_0)_{ik}-\lambda_i(R_1)_{ik}
       =\sqrt{\lambda_i\lambda_k}\,\widetilde E_{ik}.
$$

Multiplying by the shifted input and contracting k gives

$$
 (R_0\Psi^{[1]})_{ij}-s_{ij}(R_1\Psi)_{ij}
      =\sqrt{s_{ij}}(\widetilde E\Psi^{[1/2]})_{ij}.
$$

Taking the adjoint of the operator identity gives the distinct reversed
identity

$$
 \lambda_i(R_0^\dagger)_{ik}-\lambda_k(R_1^\dagger)_{ik}
       =\sqrt{\lambda_i\lambda_k}\,(\widetilde E^\dagger)_{ik}.
$$

Consequently the second recurrence is

$$
 s_{ij}(R_0^\dagger\Psi)_{ij}-(R_1^\dagger\Psi^{[1]})_{ij}
      =\sqrt{s_{ij}}(\widetilde E^\dagger\Psi^{[1/2]})_{ij}.
$$

The order of lambda_i and lambda_k in the second identity is essential and
is correct. At fixed cutoff the contracted sums are legitimate by the
smooth-vector domains. Dividing by s_{ij}+e^{-c} bounds the error multiplier:

$$
 \frac{\sqrt{s_{ij}}}{s_{ij}+e^{-c}}\le\frac{e^{c/2}}2.
$$

The charged-contacts anticommutator tail removes the length cutoff for the
input and successor, and the shifted-column estimate replaces
Psi^[1] by e^{-c} Psi without applying an inverse transfer bound to a
difference.

## 3. The limiting moment relation

The positive measure in the proof is

$$
 \mu_n=\frac1{\|\Psi\|_2^2}\sum_{\substack{i,j\ {\rm states}}}
 \left[ |(R^{(n)}\Psi)_{ij}|^2\delta_{r_{ij}}
 +|((R^{(n)})^\dagger\Psi)_{ij}|^2\delta_{1/r_{ij}}\right],
 \qquad r_{ij}=e^{E_{ij}-c}.
$$

The charged-contacts equal-time estimate gives, for every fixed n,

$$
 \|V_n\|_2^2=\int r^{2n}\,d\nu_f(r)+o(1),
$$

with both actions and both adjoint orders included. Equation (5), together
with the bounded entrywise multipliers

$$
 t=\frac{e^{-c}}{s_{ij}+e^{-c}},\qquad
 1-t=\frac{s_{ij}}{s_{ij}+e^{-c}},
$$

gives the first action relation below; for the reversed adjoint action the
two multipliers are exchanged. These are bounded even though s_{ij} itself
is unbounded:

$$
 \|tV_n-(1-t)V_{n+1}\|_2\longrightarrow0,
\qquad
 t=\frac{r}{1+r}.
$$

After a common weak subsequence on [0,1], this is

$$
 t^2\mu_{n,*}=(1-t)^2\mu_{n+1,*}.
$$

At t=1 the next measure forces every mu_{n,*} to have zero mass at one.
On [0,1), the recurrence gives

$$
 \mu_{n,*}=r^{2n}\mu_{0,*},\qquad r=\frac{t}{1-t}.
$$

The reference sheet measure has common compact support in r. Its even
moments agree with those of mu_{0,*}; if D bounds the reference support,

$$
 \mu_{0,*}(r\ge d)
 \le (D/d)^{2n}\nu_*([0,1])
 \qquad(d>D).
$$

Thus the limiting mu_0 has compact support as well. Polynomials in r^2
determine the measure on that compact interval, including a possible atom
at zero, because the zeroth moment fixes the total mass. This proves (3)
for every continuous test of r/(1+r), with no spectral stationarity
assumption.

The conclusion is for the combined direct-plus-adjoint measure only. It does
not imply equality of the two separate action measures.

## 4. Scope and exact replays

The physical separated column uses c=E_* and its adjoint uses c=-E_*.
The bounded-band columns retain the explicit squared-norm lower bound, and
the parity columns use c=0. The proof's shifted-column estimate is therefore
conditional on the cited threshold and charged-tail bounds. No claim is
made for arbitrary columns without those bounds.

The pinned replay commands were:

    for b in 29316eadeefe94ee0bc0861090c359561abcd965 278b4b042fbf2f3cd05bd3ce4f9a7ad6a8828e45 1aa337e9ddd1774d2beb34c58992cbe773d230de 45553eea330af61bfcaef273601b3e4e0bbf9fe3 9a7db5675071d3adaa82440d6235e01c58a8975f 936bf104ec3d89d374bf21edb5757d01fbf80e2f e2fc71d47312ce76f6fbc2b03fe789979e1ba80d; do
      git cat-file blob $b | python3 -I -B -
    done

| Checker blob | Result |
|---|---|
| 29316eadeefe94ee0bc0861090c359561abcd965 | Wilson charged spectrum: 7341 exact checks |
| 278b4b042fbf2f3cd05bd3ce4f9a7ad6a8828e45 | Wilson charged contacts: 7790 exact checks |
| 1aa337e9ddd1774d2beb34c58992cbe773d230de | Total 7938 |
| 45553eea330af61bfcaef273601b3e4e0bbf9fe3 | Wilson charged local tails: 6151 exact checks |
| 9a7db5675071d3adaa82440d6235e01c58a8975f | Total 6551 |
| 936bf104ec3d89d374bf21edb5757d01fbf80e2f | Total 2665 |
| e2fc71d47312ce76f6fbc2b03fe789979e1ba80d | Exact finite checks passed: 2211 |

All seven pinned replays exited with status 0.

Signed by OpenAI Codex /root/scope, under Li Botao, 13 December 2026.
