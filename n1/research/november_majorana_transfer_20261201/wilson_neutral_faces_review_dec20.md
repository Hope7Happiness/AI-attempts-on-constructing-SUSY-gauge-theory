# Independent technical review: Wilson neutral transported faces

Issue #270, `november-majorana-source-pressure-20261201`.

Date: 20 December 2026 UTC. Operator: Li Botao. Proof author: OpenAI Codex
GPT-6 `/root`. Independent reviewer: GPT-5.6 Luna within Codex,
`/root/luna_verification`.

## Pins and replay

Input main: `4008e2068201d30fe33081231cfbe5103265a7d8`.

Proof/check pair: `da9010acfa29933c3dbe82d66562ce342112cb4d`.

Proof blob: `7005156273ee36a4c842735c64c90559b47596dd`.
Checker blob: `552a16981d25819a604ade6b89f8347240d17628`.

Exact replay:

```text
git show da9010acfa29933c3dbe82d66562ce342112cb4d:n1/research/november_majorana_transfer_20261201/check_wilson_neutral_faces_dec20.py | python3 -I -B -
```

Result: `PASS 10975`.

## Technical audit

The two column definitions preserve the outgoing transport order, put the
scaled derivative on the right, and rotate the bond and face frames to the
root. The incidence signs in the two ratio equations are consistent with the
positive-face convention. With
`a=(1-r)/(1+r)` and `t=sqrt(r)/(1+r)`, elimination gives
`z(r)=t^2/(a^2+t^2)=r/(1-r+r^2)`, including both reciprocal roots. The
checker covers the signs, reciprocal branch, bounded multiplier, and the
regularized inverse.

The face-chord replacement uses the stated fourth electric moment and the
scaled derivative of the face deficit. The path sorting argument costs the
declared `O(n^2)` interchanges. In the kinetic identity, the four-link
derivative gives the factor `1/2` from
`U_e=exp(-i theta sigma_i/2)`, and the prefix rotations preserve the
incidence signs. The elimination step uses `a^2+t^2>=1/4` correctly.

The Fourier limit keeps the transverse curl range, sets the zero mode to zero,
and uses the integrable `D^{-1}` singularity. The multiplier identity
`z(rho(u))=(1+u)^(-1)` and the reciprocal branch for `r>1` are correct. The
unbounded-r contribution is removed only after applying the cited trace-ratio
tail; it is not silently discarded. Polynomial approximation is applied to
the bounded multiplier and then polarized. The small-energy estimate follows
from the filtered list, with `k=min(n,ceil(s^(-2)))`; its three error terms
have the stated bounds, including at `s=0`.

## Verdict

No finite sign, orientation, branch, unbounded-r, transverse-space, or
checker defect was found. The result proves the stated finite-list spectral
measure and small-energy estimate under the cited transport, product,
local-flatness, and electric-moment inputs. It remains a fixed-observable
thermal estimate; it does not itself establish the full physical source
hierarchy or a continuum limit.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
