# Independent review: physical-mass overlap counts and contact comparison

Issue #305, adjoint-overlap C14/C18. Reviewed proof commit
`0b08707bf842c2404c00d5ca23c2d0c6a89cef65`, tree
`38e838ac189d89bcae8b1181c85892535fcc8846`, parent
`4ee6e1d42c851a8ad26b6a65f754e0a16f6b7087`, proof blob
`926a664bb8c2013cafa9882c3a033bad1b1b42b9`, and checker blob
`2642a033363ab987eb28817bf79fe47ac06e62d9`.

The input main is `d835acd92f2a99c03047687a6575687e7d0065c0`, with tree
`2441cdcfff1e82c0cc10da17c2843f706a783c5b` and parents
`0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727`,
`0db1286a3cfa7ebf58878639c0086f7a6b97b384`.

Direct supplier pins:

| supplier | blob | commit | tree | parent |
|---|---|---|---|---|
| absolute counts | `2814d09204ee2e969a8bedd9978b0345f462bcb8` | `4ee6e1d42c851a8ad26b6a65f754e0a16f6b7087` | `ea5f16e2b153a6ff1dd5aaf6e96e543bd491cf10` | `554139b6423449b00b90e1a6571efda02a1e3765` |
| calibrated sea | `59bf085ff794429fb746a0aa82717348afa39556` | `314133a4247e187e32cd9b7b7a84310961c4528b` | `5aab0f7e782d0a557855ad8291011ab3656bb623` | `ff3389f4d36da2b25c70f2e2769b2c53a4c66992` |
| positive parity | `f5797f932f97a270f5c3004fd7a3e1e85243bf88` | `6b3aa264212f5a2131875eb85a876710edb2f711` | `d722c41ddcd55e4c45762780c40fead79073ddc2` | `09efb4606cab7a28f3a515156fdd31ea9806aaa3` |
| coefficient laws | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `f1bdb3b2c080a8cce7deff7c4cdb87c084bf6128` | `92f6517856d5131b07abe88093af48bf537751d6` | `f7e23429565effe6242ca931b554ac2e5fa05def` |

The coefficient-laws blob is present in the supplier tree and HEAD and was
verified directly.

## Object-integrity record

The following are SHA-256 digests of the bytes emitted by
`git cat-file -p OBJECT`; for blobs this is the exact text payload,
and for commits and trees it is the pretty-printed payload. The listed
40-character values are Git object IDs.

| object | SHA-256 |
|---|---|
| physical-count commit | `929cc5bd30a76b44f1a004d0c7512da85c55ba46f5c5d4f60c6cf05cf205822b` |
| physical-count tree | `5402a8640c5d7d7f9117b7f1d88653b1664b0c9a2224e3529215356105c4ad72` |
| physical-count proof | `56ee93ae2b574fb8a3528c8bd2a0bca7fd3c7752ffbe6890e0b149663703d8ac` |
| physical-count checker | `89a04687cd88efd445f76908c06302afc0673cc8a50c5a599068a61517affcb6` |
| absolute-counts commit | `f8a77d3ecd1fc6aadfa976ab0cc3eef2c1c2ec64d5eba1962005bdc33269ae41` |
| absolute-counts tree | `cb7ce2c3edf3af01ca5a42403eceac05096bf06cf796c11a774dbc1e27d6e58b` |
| absolute-counts blob | `6722b69e19f37fb70bf2ab46fb4d6985c033cf3ef3d1176d8542081412d7a4d6` |
| calibrated-sea commit | `c0e84f349c04c82ce4bf4617bb3bf5c3a0dcd7f6c19c3a12d4ca14b803306802` |
| calibrated-sea blob | `96af21f49ad30570873cf75ce329b2f08c340f0f189f4a573be954bf2c18070c` |
| positive-parity commit | `dfbf0bce5f4189cd2b48eca8933352eca8f256933efb0a122ba4b3d99d8c1737` |
| positive-parity blob | `d23da9be9948a35410ef6310e20eb5da78fb773e4a09578a7dd3eb182cf954d2` |
| coefficient-laws blob | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| input commit | `86b16db79a67df63c6c7dc4d053845e4c654d532edcd9b49b6c091afad1241c3` |
| input tree | `e919b1ea5c484dafefc04d7fc13726625ed6834fe32251754c91d384a02d8eb3` |
| input parent 1 | `831173276055c88e35db89eaa56ad115f0537409f249f6390e9d272bbe4f837c` |
| input parent 2 | `bb344966e11997e7b8a46164a9d56d676420e24c5cfb854a517e2dd75bd3aa49` |

## Exact replay

The pinned checker ran in Python isolated mode without source edits:

`Overlap physical counts: 9272 exact checks`

The checker verifies the terminal insertion identities, contact sign factors,
quartet inequalities, deletion bounds, finite count-law comparisons, and the
simultaneous-event algebra. It does not reproduce the pressure estimate or
the asymptotic absolute-count supplier.

## Contact sign and ordered covariance

The terminal constants are

$$
c_b=\frac{1-b^{-1}}2,\qquad
s_b=\frac{1+b^{-1}}2,\qquad
x_b=\frac{2}{b+1},\qquad
R=6\cdot32^4.
$$

The exact identities checked are

$$
c_b\left(1+\frac1{bc_b}\right)=s_b,\qquad
x_bs_b=\frac1b.
$$

Since \(R\) is even and the original terminal orientation has
\(\operatorname{Pf}C=1\),

$$
\operatorname{Pf}(-s_bC^{-1})=s_b^R.
$$

The actual ordered covariance is

$$
\Sigma_m=-s_b\left[1+(1-m)x_bQ_bL_mQ_b^T\right]C^{-1},
\qquad L_m=(1-D)D_m^{-1},
$$

and the contact covariance is \(-s_bC^{-1}\). The difference therefore has
the sign and order displayed in the proof. With

$$
R_m=m^2L_m^\dagger L_m
 =\frac{m^2(1-D^\dagger D)}
        {D^\dagger D+m^2(1-D^\dagger D)},
\qquad
a_U=\frac12\operatorname{Tr}(P R_m),
$$

normality of the half-overlap and \(P=Q_b^TQ_b\) give

$$
m^2\|Q_bL_mQ_b^T\|_{\mathrm{HS}}^2\le2a_U.
$$

Telescoping the \((2j-1)!!\) pairings of any even list of \(2j\le r\) rows
then gives a fieldwise \(C\sqrt{a_U}\) bound, uniformly before gauge
integration. Jensen yields \(E_m\le C'\sqrt a\), with
\(a=\mathbb E_{t,t}A\).

For the oriented terminal top, the top formula has the factor
\(s_b^R H_U(1+(1-x_b)t,t)\). Relative to \(s_b^RZ_m\), its excess is
\(\mathbb E_{t,t}y^A-1\), where

$$
y=1+\frac{(1-m)x_b}{m}.
$$

The fixed physical interval \(0<c_1\le Nm\le c_2\) makes \(y-1\) bounded
above and below by positive constants. The binomial and chord inequalities

$$
(y-1)A\le y^A-1\le\frac{y^R-1}{R}A
$$

give the two-sided lower comparison of the averaged top with \(a\) and
\(E_m\).

## Physical-mass pressure and common event

For \(m'=\beta^{-1}\), positivity gives

$$
0\le\log\frac{Z_{m'}}{Z_m}
\le\log\frac{Z_{m'}}{Z_0}
\le C\left(V(m')^2+\frac{Vm'}\beta+M\right)
\le C'M,
\qquad M=V\beta^{-221/220}.
$$

At fixed links, the quartet ratio for \(v\le H^2m^2\) obeys

$$
\frac{v+(m')^2(1-v)}
     {v+m^2(1-v)}
\ge\frac{(m')^2}{2(1+H^2)m^2}.
$$

Because \(m\) is of order \(N^{-1}\) and \(m'=\beta^{-1}\), both the
mass-ratio logarithm and this low-mode ratio have a uniform lower bound
\(c\beta\). Exponential Markov therefore gives, for
\(1\le H\le\eta^{-1/2}\),

$$
\mathbb P_{t,t}(S>D_*\ \text{or}\ d_H>D_*)\le2e^{-M},
\qquad D_*=C_0V\beta^{-441/220}.
$$

No derivative of the pressure error is used. This step uses the verified
coefficient-laws pressure bound.

For \(K=\lfloor N^{4-\epsilon}/2\rfloor\), a covariant orthogonal
\(J\le\Pi_H\) of rank at most \(N^{4-\epsilon}\), and
\(W_H=\operatorname{Tr}(P(\Pi_H-J))\), the common event is

$$
\mathcal E=
\{K<S\le D_*,\quad K<d_H\le D_*,\quad W_H>\gamma\}.
$$

The proof controls the complement by

$$
0\le a-\mathbb E_{t,t}[A\mathbf1_{\mathcal E}]
\le C_\epsilon\eta+\frac{\gamma}{2}+\frac{r}{2H^2}+2Re^{-M}.
$$

The event is common across the three displayed conditions for a fixed
covariant choice of \(J\); the proof does not claim one event works
simultaneously for every possible \(J\). The terms arise respectively from
the absolute count below \(K\), the two \(D_*\) tails, the deleted
visibility \(W_H\), and the high-mode \(H^{-2}\) contribution.

With \(H=\eta^{-1/2}\), \(\gamma=\eta\), and a positive lower limit for
\(E_m\), one can instead fix \(H\) large and \(\gamma\) small to obtain
\(\mathbb P_{t,t}(\mathcal E,A>0)\ge a_0/(2R)\) eventually. Conversely, to
deduce \(E_m\to0\), it is enough that either one of the tails
\(S>K\) or \(d_{\eta^{-1/2}}>K\) tends to zero: since \(\mathcal E\) is an
intersection, its probability is bounded by either tail probability, and
then \(\mathbb E[A\mathbf1_{\mathcal E}]\le R\mathbb P(\mathcal E)\to0\).

## Review conclusion

The terminal contact sign, ordered covariance, physical-mass pressure
comparison, actual common event, and deletion bounds are algebraically
consistent. The 9,272 exact checks pass. The result is accepted
conditionally on the absolute-count, calibrated-sea, positive-parity, and
verified coefficient-laws suppliers.

Signed by OpenAI Codex GPT-6 /root/scope under Li Botao.
