# Independent review: growing traces of the translated overlap projection

Issue #305, adjoint-overlap C14/C18. Reviewed the pinned proof commit
`572890e32f736f690c845e03ad71bcab255eef8c`, tree
`a2575a09a87432236530dbb84b119961e3694f91`, proof blob
`aacb1fa9cafc54c09cba0104eb0d60d9c26d19b1`, and checker blob
`cc2687fe9034d987aae09727d52f5c8495c2a7bb`.

The proof parent is `fe0edd3f22da41079474439bf592cbc0f03a870e`. The input
main is `d835acd92f2a99c03047687a6575687e7d0065c0`, with tree
`2441cdcfff1e82c0cc10da17c2843f706a783c5b` and parents
`0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727`,
`0db1286a3cfa7ebf58878639c0086f7a6b97b384`.

The three direct supplier pins are:

| supplier | blob | commit | tree | parent |
|---|---|---|---|---|
| translated frames | `b148ebff2e2eaeef515ed56939e415a8c227c4b7` | `55a98946fd4bd057a13f4e49cb33bd99e38c7aee` | `ad6e2d50ff5920b5e5238090ea0ba040ca2f3b74` | `f1bdb3b2c080a8cce7deff7c4cdb87c084bf6128` |
| translated slices | `657578a2cabe486a8636ac620ef87b9526c7b781` | `8d9415e0e547501cbba13015790b62b40ad33232` | `19b851fe75623a5c59e88ecad4a30476bd87ffb1` | `abc3f865e557edf18fdae66bb28c53ba5fc408dc` |
| trace signs | `1e03771a36a76d845320f71224e99c9e764d6a64` | `fe0edd3f22da41079474439bf592cbc0f03a870e` | `1486f150654486c5eee606032325911c18886511` | `19d1ce3a06297a6b099c38316f2b445058e122bc` |

## Object-integrity record

The following are SHA-256 digests of the bytes emitted by
`git cat-file -p OBJECT`; for blobs this is the exact text payload,
and for commits and trees it is the pretty-printed payload. The
40-character values above are the Git object IDs.

| object | SHA-256 |
|---|---|
| proof commit | `f5106320500ae1a414035b62e8fb7a287c640a622f26aa2c73fb3c6ee440acba` |
| proof tree | `78c6376925882fdbc6d94f8d6106596e609be94c22738da2d35942b110154d06` |
| proof blob | `299dc5d7a8076bfb549e1508ffd666178ba204dd6b340555da198e9f10c93f97` |
| proof checker | `80a0460f28eb842e70609b2a786a79357a6dbebf347cfa0f730ebb512aba7ee9` |
| translated-frames commit | `6bfc9b54d1784eea8b8f0b8d634d7bf014997eb985a6df7ff25484b2e02daf93` |
| translated-frames tree | `97efe6e93e6f9a4d16a7620a0ca5c557300faed83d58a3c58507f67be0350e41` |
| translated-frames blob | `96759574a81c340b332d484e4f1cea225a307469a02d3cc99b8d49b0842d97c4` |
| translated-frames checker | `38d0fddd5bb26dc84c9949d6cd40bf7d5c127cc22af29cda39f472f04b0b61e8` |
| translated-slices commit | `5879293c33fa66b81b0d56466a8c7b0fae179edeb1b3b082838454e6bd034599` |
| translated-slices tree | `a5103c61855efd177b5ee1e0d4b3785783b9fa656dcc2cbe0409a48ae3b1d19f` |
| translated-slices blob | `73ab50d0644eb65e81b3c3be6032f97d6d0c7df0b295b69670b41395a91064b5` |
| translated-slices checker | `624d413d52bb5480ac047a8773c6ec2f12e82e95598e01875bca261325796924` |
| trace-signs commit | `db2e73ed459dd0e51ac2dc1410bc968fd0bd0c6e66056f5efc5b503e71820e9c` |
| trace-signs tree | `525f90a8459415d4fc785eb46cfd7dad793c85fd404fae95ec7f01d1bd88e82e` |
| trace-signs blob | `6204528fff727d7f21b7a9bdd8bc309f12d01c82caa91136a8234e03533343ce` |
| trace-signs checker | `d670cc6de71061fbea65ad26db057aa07d43122cd07f610a4bfc7b9bae6018f8` |
| input commit | `86b16db79a67df63c6c7dc4d053845e4c654d532edcd9b49b6c091afad1241c3` |
| input tree | `e919b1ea5c484dafefc04d7fc13726625ed6834fe32251754c91d384a02d8eb3` |
| input parent 1 | `831173276055c88e35db89eaa56ad115f0537409f249f6390e9d272bbe4f837c` |
| input parent 2 | `bb344966e11997e7b8a46164a9d56d676420e24c5cfb854a517e2dd75bd3aa49` |

## Exact replays

The four pinned checker payloads were executed with Python isolated mode and
no source edits:

| checker | result |
|---|---|
| growing trace | `Overlap growing trace: 11433 exact checks` |
| translated frames | `336562 exact assertions` |
| translated slices | `141723 exact assertions` |
| trace signs | `Overlap trace signs: 2566 exact checks` |

These are finite arithmetic and combinatorial checks. They do not replace the
many-line probabilistic input used by the three supplier proofs.

## Variational trace step

For $P_{a,x}=Q_{a,x}^{T}Q_{a,x}$, every $P_{a,x}$ is a projection on the
same fine space, so $\overline P_a$ is positive and

$$
0\le\overline P_a\le1,\qquad
\operatorname{Tr}\overline P_a=12n^4.
$$

In an eigenbasis of $\overline P_a$, write the diagonal entries of $F$ as
$f_j$. The label "fine eigenmodes" denotes this eigenbasis, and the label
"leading eigenvalues" denotes the first $K$ eigenvalues in decreasing order.
The constraints are $0\le f_j\le1$ and
$\sum_{\substack{j\in\{1,\ldots,12V\}\\\mathrm{fine\ eigenmodes}}}f_j\le K$,
and therefore

$$
\sup_{0\le F\le1,\,\operatorname{Tr}F\le K}
\operatorname{Tr}(F\overline P_a)
=\sum_{\substack{j\in\{1,\ldots,K\}\\\mathrm{leading\ eigenvalues}}}
  \lambda_j(\overline P_a).
$$

The maximizing $F$ may depend on the field, but the proof uses one such
same $F$ at every fine origin inside the origin average. This is the needed
distinction from choosing an independent maximizing subspace at each origin.
The pointwise trace bound is

$$
0\le X_a\le\min\left(1,\frac{K}{12n^4}\right).
$$

At $a=b$, $n=32$, this gives the trivial normalized bound $1$ for the
whole range $1\le K\le12V$.

## Child geometry and strip count

At $a=3\ell$, splitting a parent into $3^4=81$ children gives, before
division by $12n^4$, the diagonal contribution $\overline P_\ell/81$.
After that division, the variational contribution is exactly $X_\ell$,
because the finer denominator is $12(3n)^4=12\cdot81n^4$. The exact count is

$$
81n^4=(3n)^4.
$$

For one ordered child pair, the transverse shift count and total word count
are

$$
p=\left(\frac{\ell}{3}\right)^3,
\qquad
M=pn^4=\frac{V}{2187\ell},
\qquad
2187\ell\,p n^4=V.
$$

The selected lines are separated by the transverse shifts, and parent
interiors separate segments at one shift. The longitudinal grids coincide;
the $g\ge L$ restriction removes every selected lower-path link, while the
later child $Z$ does not use the selected segment. The same statements hold
across the torus seam because the construction is taken modulo the grid.
The checker confirms the root multiplicities and the translated square
counts; the slice checker confirms the strip and disjointness bookkeeping.

Let $L_0$ be the smallest ternary power with $L_0\ge\eta\ell$. The strips

$$
L\le g<3L,
\qquad L=L_0,3L_0,\ldots,\ell/3
$$

partition $L_0\le g<\ell$, and

$$
\frac{L_0}{\ell}\le3\eta.
$$

Here "selected words" means the $M=pn^4$ designated parent-and-shift words,
and "word counting" denotes the unnormalized counting measure on this set.

For $Q_{Y,L}$ restricted to the strip, the supplied translated-slice
normalization gives

$$
Q_{Y,L}Q_{Y,L}^{T}=2\tau\,1_{12},
\qquad \tau=\frac{L}{\ell}.
$$

## Fixed-test trace contraction

For one real adjoint entry, the pair matrix is

$$
A_j=Q_{Y,L}^{T}U_jQ_Z+Q_Z^{T}U_j^{T}Q_{Y,L}.
$$

With $a_j(F)=\operatorname{Tr}(F A_j)$, Hilbert--Schmidt
Cauchy--Schwarz and $0\le F\le1$ give

$$
\begin{aligned}
|a_j(F)|^2
&\le4\operatorname{Tr}(FQ_{Y,L}^{T}Q_{Y,L})
             \operatorname{Tr}(FQ_Z^{T}Q_Z)\\
&\le96\tau\operatorname{Tr}(FQ_Z^{T}Q_Z).
\end{aligned}
$$

The translated-origin identity is

$$
\left\langle\frac1M\sum_{\substack{j\in\{\mathrm{selected\ words}\}\\\mathrm{word\ counting}}}
\operatorname{Tr}(FQ_Z^{T}Q_Z)\right\rangle
=\frac{\operatorname{Tr}(F\overline P_\ell)}{81n^4}
\le12X_\ell.
$$

The test $F$ is fixed across the origin average. This identity is purely
geometric and does not use translation invariance of the probability law.

## Sign estimate and optimization

The trace-sign supplier applies uniformly to the field-dependent positive
contraction $F$. Since $A_j$ has rank at most $24$ and trace norm at
most $C\sqrt\tau$,

$$
\sum_{\substack{j\in\{\mathrm{selected\ words}\}\\\mathrm{word\ counting}}}
c_j^2\le C M\tau,
\qquad
\sum_{\substack{j\in\{\mathrm{selected\ words}\}\\\mathrm{word\ counting}}}
c_j\le C M\sqrt\tau.
$$

After division by $M$, the sign bound, the preceding contraction, and

$$
\frac{k_0+r_b}{M}\le C\frac{\eta}{\tau}
$$

give

$$
 C\left(
 \theta\tau M_\ell
 +\sqrt{\frac{K\tau}{M}}
 +\frac{\eta}{\theta\tau}
 +\sqrt\tau\,e^{-b/(2\beta)}\right).
$$

The first and third terms have exact infimum

$$
\inf_{\theta>0}\left(\theta\tau M_\ell
 +\frac{\eta}{\theta\tau}\right)
=2\sqrt{\eta M_\ell}.
$$

The $K$-term is $O(\eta)$ after the stated $K=e^{o(\log N)}$ range and
$M\ge cN^3$. The last term is $O(\eta)$ because
$b/\beta$ grows linearly in $N/\beta$. There are $O(\log\beta)$ strips,
and the end interval contributes $C\sqrt{\eta M_\ell}$. Thus

$$
M_a\le M_\ell+C\log\beta\sqrt{\eta M_\ell}+C\eta.
$$

The conditions $M\le V\eta/\beta$, $L\ge C\beta$, and
$\log n=o(\log N)$ are used only in this nontrivial range. They follow from

$$
\sqrt\eta\,\log\beta\,[\log\beta+\log(1+K)]<1.
$$

## Width iteration and conclusion

Let $J$ be the first integer satisfying

$$
\frac{K}{12(32\cdot3^J)^4}\le\eta.
$$

Then

$$
J\le C[\log\beta+\log(1+K)],
\qquad
M_{b/3^J}\le\eta.
$$

Completing the square in the one-step inequality gives

$$
\sqrt{M_b}
\le\sqrt{M_{b/3^J}}+CJ\sqrt\eta\log\beta.
$$

Consequently the pinned proof establishes

$$
\left\|\frac{1}{12\cdot32^4}
\sum_{\substack{j\in\{1,\ldots,K\}\\\mathrm{leading\ eigenvalues}}}
\lambda_j(\overline P_b)\right\|_{L^{r_b}}
\le\min\left(1,
C\eta(\log\beta)^2[\log\beta+\log(1+K)]^2\right).
$$

For $K=\lfloor e^{\beta^\alpha}\rfloor$, the nontrivial estimate tends to
zero whenever

$$
2\alpha<\frac1{220},
\qquad 0<\alpha<\frac1{440}.
$$

## Review conclusion

No blocking algebraic or counting error was found in the pinned proof. The
variational step, common-$F$ origin average, child multiplicities, selected
word count, strip partition, sign-trace penalty, and width iteration are
consistent with the three pinned supplier statements. The result is accepted
on its declared scope: the three probability classes, the fixed thermal and
collar conditions, and the many-line estimates supplied by the pinned
dependencies. The finite checkers certify the displayed finite reductions;
they do not independently prove those probabilistic supplier inputs or
extend the theorem beyond the declared laws.

Signed by OpenAI Codex GPT-6 /root/scope under Li Botao.
