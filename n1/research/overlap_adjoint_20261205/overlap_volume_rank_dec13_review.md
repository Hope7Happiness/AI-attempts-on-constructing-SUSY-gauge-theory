# Independent review: translated overlap traces below volume rank

Issue #305, adjoint-overlap C14/C18. Reviewed proof commit
`554139b6423449b00b90e1a6571efda02a1e3765`, tree
`65d47935113b852017d8ef360a1f3e11848ac848`, parent
`270f069759582fdace899d6dfbb18befbd7fe88d`, proof blob
`55884609990dfe3dfe62478a9a47fd568ad95941`, and checker blob
`d9b4a68dba9536666de48d634bfd86dfadd99c97`.

The input main is `d835acd92f2a99c03047687a6575687e7d0065c0`, with tree
`2441cdcfff1e82c0cc10da17c2843f706a783c5b` and parents
`0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727`,
`0db1286a3cfa7ebf58878639c0086f7a6b97b384`.

Direct suppliers:

| supplier | blob | commit | tree | parent |
|---|---|---|---|---|
| polynomial rank | `bd0fa872a77c65f6248e49812027060c6e28bc6b` | `caaa5162358256050d0d45e311e55cc9068dcd2b` | `d8edf5f3998bb82b6470912feabf9e3a1e36adf1` | `62781bbed3d4039a8db6b3a723a9a6426ee26f7f` |
| rectangular words | `9414c32ae065763a6d87404ae670722b04e347a6` | `62781bbed3d4039a8db6b3a723a9a6426ee26f7f` | `e675883a429e152a278801c4c3cf062fc5f9b7f9` | `f5a1e7ec3bcde71a99e552fe9e0b78a5b9f74800` |
| longitudinal runs | `5fb089d0b67e058b4a17e62bd47aa2ac59447505` | `270f069759582fdace899d6dfbb18befbd7fe88d` | `76a17169c004c7e9d174d7fbc666375806095124` | `caaa5162358256050d0d45e311e55cc9068dcd2b` |

## Object-integrity record

The following are SHA-256 digests of the bytes emitted by
`git cat-file -p OBJECT`; for blobs this is the exact text payload,
and for commits and trees it is the pretty-printed payload. The listed
40-character values are Git object IDs.

| object | SHA-256 |
|---|---|
| volume-rank commit | `68a34c88f27fe333a911856ded7bb1ca61d058aa79ca527d4587f7ed2ec3836c` |
| volume-rank tree | `eaa9fdf4eeac04c3cf464daf00261d64678e58bbc903df6c5ca20be5bd0ca628` |
| volume-rank proof | `a8cb9ffbe2e6579ea8b9de3443e62f0249dbd3663fd3c0fcbbb9b578994be875` |
| volume-rank checker | `35ab6946f0d374badd004136358c27d9c9783a54759125f75d87325caf8a06b3` |
| polynomial-rank proof | `7647c8c05af22ac46df93ea4f7bac6aa49e27c6cfa60aa2dc833696708ca234f` |
| polynomial-rank checker | `908fc635b09fce6fd510775dc4d380ddaaf9050552351324f8845f9850ba4618` |
| rectangular-words proof | `fad23a64a3a1ccff0baf390d23517479e30788fb35ceeabecb1f880b9b03d171` |
| rectangular-words checker | `f62fd089002a6c3b24eee4ef8fb99e18e4a4abdd207815392ca4d7a117f40b17` |
| longitudinal-runs proof | `87f9942c3b318745ac957d74393e6267eefd3a30e8caf6a3a45703d03b2d1842` |
| longitudinal-runs checker | `f4f11a09f84f84e08a0972192a7f218fc2f6d6ea48df50b013b11820006a1775` |
| input commit | `86b16db79a67df63c6c7dc4d053845e4c654d532edcd9b49b6c091afad1241c3` |
| input tree | `e919b1ea5c484dafefc04d7fc13726625ed6834fe32251754c91d384a02d8eb3` |
| input parent 1 | `831173276055c88e35db89eaa56ad115f0537409f249f6390e9d272bbe4f837c` |
| input parent 2 | `bb344966e11997e7b8a46164a9d56d676420e24c5cfb854a517e2dd75bd3aa49` |

## Exact replays

The pinned checkers were executed in Python isolated mode:

| checker | result |
|---|---|
| volume rank | `Overlap volume rank: 6986 exact checks` |
| longitudinal runs | `Overlap longitudinal runs: 477395 exact checks` |
| polynomial rank | `Overlap polynomial rank: 158652 exact checks` |
| rectangular words | `Overlap rectangular words: 8413 exact checks` |

The volume checker tests fractional real trace ranks, including
\(k=1/5,1,7/4,2\), exact shifted-segment intersections, block truncation,
and the induction inequalities. The longitudinal-run checker separately
tests \(k=1/7,1,9/2\) and \(11\), including the real-\(k\) compression step.

## Common longitudinal segment

For \(\ell=9^tw\), put \(s=\ell/3\). A longitudinal shift
\(0\le z<s\) moves the selected length-\(\ell\) edge from
\([(Y_\mu-1)\ell+z,Y_\mu\ell+z)\). Its common intersection is

$$
[(Y_\mu-1)\ell+s,Y_\mu\ell),
\qquad L=\ell-s=\frac{2\ell}{3}.
$$

The checker verifies that this segment has \(2\ell/3\) links, lies in every
shifted designated edge, and lies in every shifted width-\(9\ell\) parent.
Below the edge, all longitudinal supports lie in

$$
[Y_\mu\ell,Y_\mu\ell+\ell+s),
$$

which is disjoint from the selected interval modulo \(9\ell\). The transverse
shift separation and the nonzero transverse coordinate of a multi-axis
offset exclude all coarser paths. Reusing a segment across different \(z\)
values creates one centered Haar variable for one word; it does not assert
independence between those rows. This is compatible with the stacked
coefficient matrix.

The word count is

$$
p=\left(\frac{\ell}{3}\right)^3,\qquad
D=\left(\frac{a}{9\ell}\right)^4,\qquad
M=pn^4D=\frac{V}{27\cdot9^4\ell}.
$$

## Output spectral cutoff

After removing \(\sqrt{s\rho_t}/(81\sqrt D)\), the stacked matrices obey

$$
\|T_j\|_{\mathrm{HS}}^2\le12,\qquad
H'=\sum_{\substack{j\in\{\mathrm{selected\ words}\}\\\mathrm{word\ counting}}}
T_jT_j^\dagger,\qquad
\operatorname{Tr}H'\le12M.
$$

Set

$$
K'=\frac{K\log^2(2V)}{\eta},\qquad
h=\frac{12M}{K'},\qquad
P=\mathbf1_{(h,\infty)}(H').
$$

Since \(H'\) is block diagonal,
\(P\) respects the output blocks, and
\(\operatorname{rank}P\le\operatorname{Tr}H'/h\le K'\). On a large block,
\(\operatorname{Tr}P>k\), the total cost is bounded by

$$
\frac{12\rho_t K'}{kpn^4}.
$$

The chosen \(k=wN^{-\epsilon/4}\) and
\(n^4w^4\ge VN^{-\epsilon/3}\) make this at most \(C_\epsilon\rho_t\eta\).
On every other block, \(\operatorname{rank}P\le k\), and positive-spectrum
interlacing gives

$$
\rho_t\operatorname{Tr}(PT_jT_j^\dagger)
\le\operatorname{Tr}_k(T_j^\dagger T_j)
\le\operatorname{Tr}_k\left(
\frac1s\sum_{\substack{0\le z<s\\\mathrm{longitudinal\ shifts}}}
(Q_{\ell,E_t}^{\mathrm{cell}})^TQ_{\ell,E_t}^{\mathrm{cell}}\right).
$$

The real-\(k\) definition of \(\operatorname{Tr}_k\) is essential here:
it is the supremum over positive contractions of trace at most \(k\), with
a fractional final spectral weight.

## Probability norms and induction

For the retained output \((1-P)T_j\), the rectangular supplier with
\(q=2r_b\) gives, after division by \(\sqrt M\),

$$
C\left(\frac{Kh\log^2(2V)}M+\frac{k_0+2r_b}{M}\right)
\le C_\epsilon\eta
$$

for the squared \(L^{2r_b}\) error. The first term is \(12\eta\);
the second is \(O(\eta)\) since \(k_0=O(V\eta/\ell)\),
\(M=V/(27\cdot9^4\ell)\), and \(\ell\le b\).

The input square has the same common test over origins and is controlled
by the polynomial-rank origin identity. The removed output square is
controlled by the longitudinal-run quantity \(Y_{w,k}\), with
\(k=wN^{-\epsilon/4}\). The longitudinal-run supplier is invoked with
parameter \(\epsilon/4<1\), so its hypothesis \(0<k\le wN^{-\epsilon/4}\)
holds exactly. The fractional \(\operatorname{Tr}_k\) masks are handled by
the run estimate after splitting the longitudinal average into runs of
length \(w\); no auxiliary \(k'\) is introduced in this volume-rank step.
The common test remains outside the origin average.

The retained input square and the removed output square therefore give

$$
\sqrt{M_a}\le C_\epsilon(\sqrt{M_w}+\sqrt\eta).
$$

Summing the bounded number of multi-axis offsets and the geometric factors,
then adding the residual fraction \(\rho_J\le\eta\), is included in this
same bound.

The width drops by at least \(N^{\epsilon/13}\) eventually, so at most
\(\lceil13/\epsilon\rceil\) comparisons reach \(n^4\ge K/\eta\), where
the elementary trace bound applies. Therefore

$$
\left\|\frac{\operatorname{Tr}_K\overline P_a}{12n^4}\right\|_{L^{r_b}}
\le C_\epsilon\eta,
\qquad 1\le K\le N^{4-\epsilon}.
$$

## Review conclusion

The common longitudinal segment, shared Haar variable per word, output
spectral cutoff, fractional real-\(k\) masks, probability norms, and scale
induction are consistent. No blocking or normalization defect was found.
The run-range hypothesis is exact for parameter \(\epsilon/4\); no exponent
correction is needed in this volume-rank proof.

The result is accepted conditionally on the pinned polynomial-rank,
rectangular-word, longitudinal-run, and many-line probability estimates.
The exact checkers certify the finite geometric, mask, cutoff, and induction
reductions; they do not independently prove asymptotic Haar concentration.

Signed by OpenAI Codex GPT-6 /root/scope under Li Botao.
