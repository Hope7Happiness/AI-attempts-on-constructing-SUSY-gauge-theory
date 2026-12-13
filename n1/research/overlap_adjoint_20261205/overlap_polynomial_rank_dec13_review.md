# Independent review: polynomial ranks in the translated overlap frame

Issue #305, adjoint-overlap C14/C18. Reviewed the pinned proof commit
`caaa5162358256050d0d45e311e55cc9068dcd2b`, tree
`d8edf5f3998bb82b6470912feabf9e3a1e36adf1`, parent
`62781bbed3d4039a8db6b3a723a9a6426ee26f7f`, proof blob
`bd0fa872a77c65f6248e49812027060c6e28bc6b`, and checker blob
`3cf9f7f0fbb52ba0cf99b3b9219e5c8362b50db4`.

The proof input main is `d835acd92f2a99c03047687a6575687e7d0065c0`, with
tree `2441cdcfff1e82c0cc10da17c2843f706a783c5b` and parents
`0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727`,
`0db1286a3cfa7ebf58878639c0086f7a6b97b384`.

The direct supplier pins are:

| supplier | blob | commit | tree | parent |
|---|---|---|---|---|
| translated frames | `b148ebff2e2eaeef515ed56939e415a8c227c4b7` | `55a98946fd4bd057a13f4e49cb33bd99e38c7aee` | `ad6e2d50ff5920b5e5238090ea0ba040ca2f3b74` | `f1bdb3b2c080a8cce7deff7c4cdb87c084bf6128` |
| rectangular words | `9414c32ae065763a6d87404ae670722b04e347a6` | `62781bbed3d4039a8db6b3a723a9a6426ee26f7f` | `e675883a429e152a278801c4c3cf062fc5f9b7f9` | `f5a1e7ec3bcde71a99e552fe9e0b78a5b9f74800` |
| actual concatenated blocking | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `61242d2e5dd580fce85cf9ba88379de67981b388` | `528964506040b1bef11c08ca36254450be26c9ae` | `cb21183508cb783bdaf09cd3ba66e7a25328bf19` |

The proof also uses the growing-trace projection blob
`aacb1fa9cafc54c09cba0104eb0d60d9c26d19b1`.

## Object-integrity record

The following are SHA-256 digests of the bytes emitted by
`git cat-file -p OBJECT`; for blobs this is the exact text payload,
and for commits and trees it is the pretty-printed payload. The
40-character values above are Git object IDs.

| object | SHA-256 |
|---|---|
| polynomial-rank commit | `2958fa694db91a8dcf222946b1ccd5ec1dccc4da23ab64faf7e4b213bbf3c0fb` |
| polynomial-rank tree | `dd5b3ea6c360a66ff5a881be2351084fd5ef81b6a449bae8892fe8d0a4c14c6b` |
| polynomial-rank proof | `7647c8c05af22ac46df93ea4f7bac6aa49e27c6cfa60aa2dc833696708ca234f` |
| polynomial-rank checker | `908fc635b09fce6fd510775dc4d380ddaaf9050552351324f8845f9850ba4618` |
| rectangular-words commit | `d8c02757d707eb84e854714dfa317d1901188ad1758b9a914e1ff190cac68ba2` |
| rectangular-words tree | `39d0c020c5d213d0992288b0f0b7a342e33d476baa353b7af3f61950f6064961` |
| rectangular-words blob | `fad23a64a3a1ccff0baf390d23517479e30788fb35ceeabecb1f880b9b03d171` |
| rectangular-words checker | `f62fd089002a6c3b24eee4ef8fb99e18e4a4abdd207815392ca4d7a117f40b17` |
| translated-frames commit | `6bfc9b54d1784eea8b8f0b8d634d7bf014997eb985a6df7ff25484b2e02daf93` |
| translated-frames tree | `97efe6e93e6f9a4d16a7620a0ca5c557300faed83d58a3c58507f67be0350e41` |
| translated-frames blob | `96759574a81c340b332d484e4f1cea225a307469a02d3cc99b8d49b0842d97c4` |
| translated-frames checker | `38d0fddd5bb26dc84c9949d6cd40bf7d5c127cc22af29cda39f472f04b0b61e8` |
| actual-blocking commit | `100e8b9c5ae4e35d073a43f04ba641666d7e92705422e7342629e301ef451351` |
| actual-blocking tree | `0a2230532f104f3d0372907a409daae080a910a21a56ba4db5212e788b45c5e1` |
| actual-blocking blob | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| growing-trace blob | `299dc5d7a8076bfb549e1508ffd666178ba204dd6b340555da198e9f10c93f97` |
| input commit | `86b16db79a67df63c6c7dc4d053845e4c654d532edcd9b49b6c091afad1241c3` |
| input tree | `e919b1ea5c484dafefc04d7fc13726625ed6834fe32251754c91d384a02d8eb3` |
| input parent 1 | `831173276055c88e35db89eaa56ad115f0537409f249f6390e9d272bbe4f837c` |
| input parent 2 | `bb344966e11997e7b8a46164a9d56d676420e24c5cfb854a517e2dd75bd3aa49` |

## Exact replays

The pinned checker payloads were executed in Python isolated mode without
source edits:

| checker | result |
|---|---|
| polynomial rank | `Overlap polynomial rank: 158652 exact checks` |
| rectangular words | `Overlap rectangular words: 8413 exact checks` |
| translated frames | `336562 exact assertions` |

The polynomial checker tests the exponent choices
\(\epsilon=1/10,2/7,1,2,29/10\) at \(i=420,630,840\), including the
width-drop and error inequalities. It has no \(i=40\) case; the conclusion
therefore uses the stated sufficiently-large-\(N\) regime, not a finite
\(i=40\) strict-jump claim.

## Variational rank target

The common fine space has \(12V\) coordinates. Each \(P_{a,x}=Q_{a,x}^{T}Q_{a,x}\)
is a projection on this same space, so

$$
0\le\overline P_a\le1,\qquad
\operatorname{Tr}\overline P_a=12n^4.
$$

For \(0\le F\le1\) with \(\operatorname{Tr}F\le K\), diagonalizing
\(\overline P_a\) gives the leading-eigenvalue variational identity

$$
\sup_F\operatorname{Tr}(F\overline P_a)
=\sum_{\substack{j\in\{1,\ldots,K\}\\\mathrm{leading\ eigenvalues}}}
  \lambda_j(\overline P_a).
$$

The same field-dependent \(F\) is used over all fine origins. No independent
maximizer is selected at each origin, and no translation invariance of the
probability law is invoked.

## Actual two-step transport and grid exclusions

The actual blocking source concatenates the increasing-coordinate tree at
the width-\(3\ell\) step with the width-\(\ell\) tree. For an offset
\(Y\in\{0,\ldots,8\}^4\), the checker’s `steps` routine reads the ternary
digits at scales \(3\) and \(1\), in the source axis order and its reverse.
It verifies the endpoint, the last-edge axis, monotonicity, and distinct
site-edge pairs. The proof therefore uses the actual concatenated tree rather
than a replacement axial path.

There are exactly

$$
1+4\cdot8=33
$$

offsets supported on at most one axis. The remaining offsets have at least two
nonzero coordinates. For such a \(Y\), the last path edge has axis \(\mu\),
and the checker verifies that every other final coordinate agrees with \(Y\)
and that one transverse coordinate is nonzero. The selected final \(\ell\)
links have longitudinal interval

$$
[(Y_\mu-1)\ell,Y_\mu\ell)
$$

relative to the width-\(9\ell\) parent root.

The \(p=(\ell/3)^3\) shifts have transverse components
\(0,3,\ldots,\ell-3\). Distinct shifts differ by at least \(3\) on the
period-\(\ell\) grid. For a fixed \(Y\), the selected lines therefore remain
distinct. Different parents have either transverse separation \(9\ell\) or
disjoint longitudinal intervals. The selected links are distinct and share
no plaquette.

The lower paths to width-\(9\ell\) roots lie on the transverse \(9\ell\) grid.
The nonzero transverse offset \(Y_\nu\ell\), combined with a shift difference
of magnitude less than \(\ell\), cannot equal \(0\) modulo \(9\ell\).
The next two upper levels lie on transverse \(\ell\) grids; at a fixed shift
parent interiors are disjoint. Below the chosen child root, longitudinal
displacements lie in

$$
[Y_\mu\ell,(Y_\mu+1)\ell),
$$

which is disjoint from the selected interval. These statements are modulo
the torus and include the seam. The checker explicitly tests the shifted
line disjointness and selected/lower interval separation.

The word count is

$$
p=\left(\frac{\ell}{3}\right)^3,\qquad
D=\left(\frac{a}{9\ell}\right)^4,\qquad
M=pn^4D=\frac{V}{27\cdot9^4\ell}.
$$

Here \(M\) counts the \(D\) width-\(9\ell\) parents for every shift and
the word-counting measure is unnormalized.

## Restricted-site partition and geometric factor

For \(t<J\), let \(\ell=9^t w\) and
\(\rho_t=(33/9^4)^t\). The first \(t\) paired offsets are supported on at
most one axis, and the next offset is a fixed multi-axis \(Y\). The retained
site fraction is \(\rho_t\), and

$$
Q_{\ell,E_t}Q_{\ell,E_t}^{T}=\rho_t\,1_{12}.
$$

The two-step map is a sum over the \(33^t\) single-axis offset histories.
By Cauchy--Schwarz on the values of the transported maps, followed by the
origin average,

$$
\overline P_{\ell,E_t}\le\rho_t^2\overline P_w.
$$

The count ratio is

$$
\frac{(N/w)^4}{(N/\ell)^4}=9^{4t},
$$

so the normalized restricted trace satisfies

$$
\frac{1}{12(N/\ell)^4}
\sup_F\operatorname{Tr}(F\overline P_{\ell,E_t})
\le(33/81)^{2t}X_w.
$$

The exact checker verifies \(\rho_t^2 9^{4t}=(33/81)^{2t}\), the geometric
partition of the retained and residual fractions, and the width/root factors.

## Rectangular estimate and origin averaging

For one fixed real adjoint entry, remove
\(\sqrt{\rho_t}/(81\sqrt D)\) from the stacked map. The coefficient \(T_j\)
has

$$
\|T_j\|_{\mathrm{HS}}^2\le12,\qquad
\sum_{\substack{j\in\{\mathrm{selected\ words}\}\\\mathrm{word\ counting}}}
T_jT_j^\dagger\le D\,1,\qquad
T_j^\dagger T_j\le\rho_t^{-1}Q_{\ell,E_t}^{T}Q_{\ell,E_t}.
$$

The output blocks are orthogonal, and each block contains the \(D\) disjoint
parent input supports. The rectangular supplier therefore applies with
\(h=D\). With \(H\) the input square, the origin count is

$$
\frac{\langle H\rangle}{M}
\le\frac{\overline P_{\ell,E_t}}
        {\rho_t(N/\ell)^4}.
$$

The \(p\) shifts permute the base-origin average. Each fixed child position
has uniformly distributed roots, while the full fine projection has
\((N/\ell)^4\) roots. This is a fieldwise identity, not a probability-law
invariance statement.

Taking \(q=2r_b\), the supplier cost after division by \(\sqrt M\) is

$$
\left\|Z\right\|_{L^{2r_b}}
\le C\left(\sqrt\eta+
\frac{\sqrt K\log(2V)}{n^2\ell^{3/2}}\right),
$$

because \(M=V/(27\cdot9^4\ell)\),
\(k_0=\lceil A V\eta/\ell\rceil\), \(M\le V\eta/\beta\), and
\((k_0+q)/M\le C\eta\) in the iteration range. The first rectangular term
is controlled by the same \(F\) across all origins. After the nine adjoint
entries, the restricted group obeys

$$
\begin{aligned}
&\left\|\sup_F
\left(\frac1{12n^4V}\sum_{\substack{x\in\{\mathrm{fine\ origins}\}\\
\mathrm{origin\ counting}}}
\|Q_{a,x;t,Y}F^{1/2}\|_{\mathrm{HS}}^2\right)^{1/2}
\right\|_{L^{2r_b}}\\
&\qquad\le C(33/81)^t\sqrt{M_w}
+C\sqrt{\rho_t}
\left(\sqrt\eta+
\frac{\sqrt K\log(2V)}{n^2w^{3/2}}\right).
\end{aligned}
$$

The same \(F\) remains outside the origin sum. The \(1/p\) shift average,
the factor \(\sqrt{\rho_t}/(81\sqrt{12})\), and
\(M=pn^4D\) give the displayed normalization.

## Scale induction

Summing over fewer than \(9^4\) choices of \(Y\), over \(t<J\), and over the
residual set gives

$$
\sqrt{M_a}\le C\left(\sqrt{M_w}+\sqrt\eta+
\frac{\sqrt K\log(2V)}{n^2w^{3/2}}\right).
$$

If \(n^4\ge K/\eta\), the elementary trace bound gives \(M_a\le\eta/12\).
Otherwise, \(K\le N^{3-\epsilon}\) implies

$$
a>N^{(1+\epsilon)/4}\eta^{1/4}.
$$

Choose the least ternary \(w\ge aN^{-\epsilon/6}\). For sufficiently large
\(N\), \(w\ge N^{1/4}\), \(w<3aN^{-\epsilon/6}\), and \(9^Jw\le a\).
Moreover

$$
n^4w^3\ge N^{3-\epsilon/2},
\qquad
\frac{K\log^2(2V)}{n^4w^3}
\le N^{-\epsilon/2}\log^2(2V)\le\eta.
$$

Thus every nontrivial comparison decreases the width by at least
\(N^{\epsilon/7}\) eventually. After at most
\(\lceil7/\epsilon\rceil\) comparisons the elementary case applies. The
geometric factors sum to constants, and hence

$$
\left\|\frac{1}{12n^4}
\sum_{\substack{j\in\{1,\ldots,K\}\\\mathrm{leading\ eigenvalues}}}
\lambda_j(\overline P_a)\right\|_{L^{r_b}}
\le C_\epsilon\eta.
$$

This is the stated bound for all ternary \(a\le b\) and
\(1\le K\le N^{3-\epsilon}\), subject to the three declared probability
classes and the pinned rectangular/many-line estimates.

## Review conclusion

No blocking algebraic, transport-tree, grid-exclusion, normalization, or
scale-induction error was found. The actual successive tree is used, the
33 one-axis offsets are exactly excluded from the centered groups, and the
selected words are disjoint with the stated torus-seam conditions. The
origin average is taken before the common test supremum, and the rectangular
estimate supplies the required \(L^{2r_b}\) error for the square-root
induction.

The result is accepted conditionally on the pinned rectangular estimate and
its many-line probabilistic input. The exact checkers certify the finite
path, counting, spectral-cutoff, and induction reductions; they do not by
themselves prove the asymptotic Haar concentration. No \(i=40\) assertion is
used.

Signed by OpenAI Codex GPT-6 /root/scope under Li Botao.
