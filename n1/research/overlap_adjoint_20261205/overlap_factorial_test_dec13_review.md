# Independent technical review of the full terminal factorial-moment test

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. [Original proposal](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7674189655) by Li Botao and ChatGPT GPT-6.2. Verification, complementary estimate and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted the proposed factorial criterion and auxiliary comparison, and (1)–(3) of the final proof.** The initial statement of the four-spin factors needed a distinction between raw block signs and the factors of the complete polynomial. The final revision resolves this. No blocking, major or minor error remains. The physical uniform bound itself is open.

## Immutable inputs

The saved proposal `work/github_7674189655.txt` has 8,075 bytes and 43 lines. Its Git content hash is `194f62afbef573f22893696f51590d95fa170fc4` and its SHA-256 is `5790a4d60a10958330c10af74b94581c8245df00ad9a6d13c5393eec3f98f69d`.

| Revision | Commit | Tree |
|---|---|---|
| Proposal input | `a6bd444ca3bf59537b5a3920684ddb84b9fa277e` | `3ba6567e1fbddd1935c1c10b7db6078e862f370e` |
| Submission input | `d835acd92f2a99c03047687a6575687e7d0065c0` | `2441cdcfff1e82c0cc10da17c2843f706a783c5b` |
| First submission | `8eb27573bb47d95c91d0394bead3e72b9c45e559` | `828e19ca23b328457061dca987a39a2f2fc9d439` |
| Final orientation | `a9d726b904b47f3d0bef62a213bc6af76c2b4985` | `beacdd26b1f47f0bf7106c7150abc8d162a9a30a` |

The proposal input has parents `e5ee1838c405d909faaca2b7bbe1d19eccd61a8a` and `665ce479d25c5560abf95591006a68e507bf6b22`. The submission input has parents `0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727` and `0db1286a3cfa7ebf58878639c0086f7a6b97b384`. The first submission has only the submission input as parent. Its sole child in this review is the orientation revision, whose only change is the raw sign paragraph and citation in §3. The checker is identical. The original five supplier pins and the added sixth agree at both input commits and both reviewed revisions.

Paths in the tables are relative to `n1/research/overlap_adjoint_20261205`. The first proof row is at the first submission. The other rows use the final revision.

| Proofs and direct inputs | Git blob | SHA-256 |
|---|---|---|
| First `overlap_factorial_test_dec13.md` | `0aec9fd0677be94ffc535df2d884b90572ebad01` | `e42896cdfeab59d6f544e82d51dcd9b3aa503d7a38ea04de7313f41e2371dfc9` |
| `overlap_factorial_test_dec13.md` | `07e3017d2422e4beeb811f6c749926c4b64f39fa` | `109332b37eddd713ea823e18bbd4cc6755332f8f4aeba2addcb245b033f06cfc` |
| `check_overlap_factorial_test_dec13.py` | `5cece451c6133c40a4288af84a7df1faa423d133` | `92d5c2d7193306548638109f40ea990071f428df72fccc1f72c7554475045adf` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` | `c64c2a0869c3cdec9ba412ea789faab633e0c2ca133c820be9587e15aa597e5f` |
| `check_overlap_mark_covariance_dec13.py` | `90732ddbde57b0d44a96ad8a0296be4daf21dade` | `65f2e9fb5e46520a1d965d4552fdebca05dfb621d32d77d02d32ed794ed2512e` |
| `overlap_susceptibility_gain_dec13.md` | `593b04916c6f8c1c9209a09a82a5260fd583ff32` | `af62cb58b956655c979431a4f4c5cbf8e11b1dfb212f63c0821c32749f904a27` |
| `check_overlap_susceptibility_gain_dec13.py` | `d06bd77ed23abba03287b02f35f88612400bdc10` | `ccfff1bf5718d91e633c6ddef0f469f1ea1dff685a0f6c76ecc16dcecbc16c0b` |
| `overlap_calibrated_sea_dec13.md` | `59bf085ff794429fb746a0aa82717348afa39556` | `96af21f49ad30570873cf75ce329b2f08c340f0f189f4a573be954bf2c18070c` |
| `check_overlap_calibrated_sea_dec13.py` | `f281ba3ac26f53a3416d8f29ad68d43cf175e1ee` | `c979f99fe65ba9bf347f7fce423e7f0dcab1f6edf9f9674fd0ebfedc8a82dfd8` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` | `2c5f16f6f0785e966a2e7cea92aa8c064eb5b0356a16655db034529e13bff10d` |
| `overlap_neutral_repeated_marks_dec13.md` | `24844734a573390f5b6d2fae893c6aac1ea18e22` | `4a7c621ee7b0f40b7d01223ceea292389d62eac8e9c0c3b8f974676c9b2fbc3a` |
| `check_overlap_neutral_repeated_marks_dec13.py` | `dc0ed601eb99c22e892b877b2919ec733242dbbd` | `78ba88490b0f8f44c85ad596ad1907379301b862ef6e841edb3ca64b29834e17` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |

| Further checks of the physical input | Git blob | SHA-256 |
|---|---|---|
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `check_overlap_exterior_marks_dec13.py` | `7000b6846a04db2d527423ce609b627562325d34` | `172289962c9c71d2c8b553cf2cff28af0216afba5e5c85dd82c5ee63bcdd7f5c` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `massive_vacuum_bulk.md` | `4edc8e693b09c4f71a071c1a8e5c1aa959319a42` | `e306b92933d7cbd8c7bc1cef1bbb40a953bd6531b35c9a81a0084f001ed5dcb5` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `fixed_resolution_saturation.md` | `cc8b2e0e26c2a30a0c4daee11a8abca7ce5aaf52` | `9298c208cfa1bd24bdf3b1bea9fea203bf459339a89b32286e4091a617c482e0` |
| `physical_source_pfaffian_bound.md` | `91ce58e5271a3e42ddd12c4bb90feb6fa5d71b10` | `76f1d1fe5943d250276b0ce09885ee8e7152362c38b8a8ff420cd2f17ef722ef` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` | `735d09fa3caedfb9e79a33a42dcd8404c384b78c31d09933f346b359e91646a0` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |

## 1. What the coefficient measures

Keep $N=32b$ with $b=3^j\ge3$, $V=N^4$ and $\beta/\log N$ in a compact positive interval. The complete field has $12V$ coordinates and the fixed ordered terminal list has $r=12\cdot32^4=12{,}582{,}912$, so $R=r/2=6{,}291{,}456$. Use the positive Majorana exponent, periodic spatial spin and gauge links, antiperiodic temporal spin, the original smooth collar and the complete gauge measure $d\mu_\beta$. Write $D$ for the massless half overlap, $C$ for the oriented charge and $Q_b$ for the actual transported terminal coisometry. The projection $P=Q_b^T Q_b$ is spin trivial. The blocking has mean $b^{-1/2}Q_b\lambda$ on the fine Majorana field $\lambda$ and covariance $-c_b C^{-1}$ with $c_b=(1-b^{-1})/2$.

For $x_b=2/(b+1)$ and $s_b=(1+b^{-1})/2$, the mass polynomial of exterior marks (1) uses $p(M)$ at the matrix $M=x_b[sP+t(1-P)]$. Its integral is $H_b(s,t)$. To check the terminal factor without a commutation assumption on $D,P$, use

$$
 \begin{aligned}
 x_bP+(1-x_bP)^{1/2}D(1-x_bP)^{1/2}
 &=(1-x_bP)^{1/2}\left[D+\frac{x_b}{1-x_b}P\right](1-x_bP)^{1/2},\\
 \det(1-x_bP)^{1/2}&=(1-x_b)^R,\qquad
 \frac{x_b}{1-x_b}=(bc_b)^{-1},\qquad s_b(1-x_b)=c_b .
 \end{aligned}
$$

The congruence commutes with $C$. Hence the increasing terminal product, which extracts the constant term of the blocked density, has undivided value

$$
 T_b(U)=c_b^R\operatorname{Pf}(C[D+(bc_b)^{-1}P])
       =s_b^R p(x_bP),\qquad
 \int T_b\,d\mu_\beta=s_b^R H_b(1,0).
$$

For an ordered subset $J$ of $k$ terminal coordinates, contracting $l$ noise rows costs at most $c_b^{l/2}$. The remaining mean rows have Gram determinant $b^{-(k-l)}$. The source Pfaffian bound at additive argument $(bc_b)^{-1}$ supplies $(bc_b)^{(k-l)/2}b^{-(k-l)/2}$. Thus for the undivided coefficient $I_J$,

$$
 |I_J(U)|\le2^k c_b^{(k-r)/2}T_b(U)\le 2^r 3^{r/2} T_b(U).
$$

Exterior minors give the same cutoff independence for fixed bounded lists. A gauge spectator bounded by one preserves the integrated bound. Conversely the top itself is among these coefficients. This verifies the scope of `terminal_normalization_equivalence.md` including all contacts and vacuum-null fields.

The full mass expansion has nonnegative coefficients by exterior marks (1)–(2). The quartet product and untwisted index imply even total degree, so nonnegativity also excludes each odd-total multivariate term. Each four-spin block has degree at most two. Thus for terminal count $A$ and complementary count $B$,

$$
 A\le R,\qquad S=A+B\ \text{is even},\qquad
 \Pr_{v,v}(A=a,B=l)
 =\frac{v^{a+l}[s^a t^l]H_b(s,t)}{Z_{x_bv}},
 \qquad Z_{x_bv}=H_b(v,v).
$$

This is a joint law after integration over the original gauge field and summation over monomials. A zero fieldwise vacuum removes its constant term only. A singular field with nullity $4j$ has no homogeneous degree below $2j$ by the quartet product. Its allowed positive coefficients are retained wherever nonzero. This gives no existence assertion for a particular coefficient in every sector.

## 2. Factorial criterion and complementary mass

The homogeneous logarithmic derivative of $\mathbb E_{v,v}S$ in $v$ is $\operatorname{Var}_{v,v} S$. It is positive at positive mass because $Z_0>0$ and there is positive degree. By the bulk lower bound in calibrated sea §2 the mean at $v=1$ is at least $3Vx_b^2/128$, which exceeds one eventually. It tends to zero as $v\downarrow0$ at each fixed cutoff. At the unique calibrated $u$ the evenness of $S$ gives

$$
 1=\mathbb E_{u,u}S\ge2\Pr_{u,u}(S>0)
 =2(1-Z_0/Z_{x_bu}),\qquad 1\le Z_{x_bu}/Z_0\le2 .
$$

For even $2\le a\le R$, let $h_a=[s^a]H_b(s,0)$. On $S=a$, $\binom Aa$ equals one precisely at $A=a,B=0$, and vanishes otherwise. Consequently for any positive $v\le1$,

$$
 \begin{aligned}
 \mathbb E_{v,v}\!\left[\binom Aa\mathbf1_{\{S=a\}}\right]
    &=v^a h_a/Z_{x_bv},\\
 \frac{H_b(1,0)}{Z_0}
    &=1+\frac{Z_{x_bv}}{Z_0}
      \sum_{\substack{2\le a\le R\\\mathrm{even\ terminal\ counts}}}
       v^{-a}\mathbb E_{v,v}\!\left[\binom Aa\mathbf1_{\{S=a\}}\right].
 \end{aligned}
$$

In particular the proposal and final (1) are exact at $u$. For $1\le Z_{x_bv}/Z_0\le C_0$, positivity bounds each scaled moment by $H_b(1,0)/Z_0-1$. Conversely bounds $C_a$ on all scaled moments give $H_b(1,0)/Z_0\le1+C_0\sum_{a\ \mathrm{positive\ even\ counts}}C_a$. The list has $R/2$ fixed entries and $2^{-R}\le s_b^R\le1$. This proves both directions of the fixed-resolution criterion.

At even $a$, $B>0$ forces $B\ge2$. For $0<q\le1$,

$$
 \begin{aligned}
 v^{-a}\mathbb E_{v,v}[\mathbf1_{\{A=a\}}q^B]
   &=\frac{[s^a]H_b(s,vq)}{Z_{x_bv}},\\
 0\le v^{-a}\mathbb E_{v,v}[\mathbf1_{\{A=a\}}q^B]
             -\frac{h_a}{Z_{x_bv}}
   &=v^{-a}\mathbb E_{v,v}[\mathbf1_{\{A=a,\ B\ge2\}}q^B]
   \le v^{-a}q^2\Pr_{v,v}(A=a,B\ge2).
 \end{aligned}
$$

This verifies (2). The first line includes the prefactor $v^{-a}$. Without it the generating polynomial is $H_b(vs,vq)$. At $q=v^{a/2}$ the probability bound has coefficient one. For $v=u$ and $\delta=32^4\beta^{-1/220}(\log\beta)^4$, calibrated sea (4) bounds it by $\mathbb E_{u,u}A/a\le C\delta/a$.

At the single $q=u^{R/2}$, the even projection $H_b^{\rm ev}$ has the exact positive reading

$$
 \frac{H_b^{\rm ev}(1,uq)}{Z_{x_bu}}
 =\mathbb E_{u,u}[\mathbf1_{\{A\ \mathrm{even}\}}u^{-A}q^B].
$$

Subtracting $H_b(1,0)$ eliminates $B=0$. If $A=0$ the remaining weight is at most $q^2=u^R$. If $A>0$ is even it is at most $u^{R-A}\le1$. Thus

$$
 0\le\frac{H_b^{\rm ev}(1,u^{1+R/2})-H_b(1,0)}{Z_0}
 \le 2\big(u^R+\Pr_{u,u}(A>0)\big)
 \le 2(u^R+C\delta).
$$

This proves (3). Odd $A$ would permit $B=1$, so this argument needs the even projection. The homogeneous sampling mass is $x_b u$. The positive complementary argument in (3) corresponds to mass $x_b u^{1+R/2}$ while the terminal mass is $x_b$.

## 3. Auxiliary complete matrices and their orientation

In the donor spin order of `measure_and_chiral.md` let $e$ be the two-spin skew matrix with $e_{12}=1$. Use

$$
 \mathrm{spinJ}=\operatorname{diag}(e,e),\quad
 \mathrm{chir}=\operatorname{diag}(1_2,-1_2),\quad
 \gamma_4=\begin{pmatrix}0&1_2\\1_2&0\end{pmatrix},\quad
 C=-\mathrm{spinJ}\,\mathrm{chir}=\operatorname{diag}(-e,e).
$$

On the four-spin bulk block $(\gamma_4\mathrm{chir})^\dagger=-\gamma_4\mathrm{chir}$ and $(\gamma_4\mathrm{chir})^2=-1$. For $D=(1+\gamma_4\mathrm{chir})/2$ this gives $D^\dagger D=1/2$ and $\mathrm{chir}(2D-1)=-\gamma_4$. For $D=1,0$ the kernels are $\mathrm{chir},-\mathrm{chir}$ respectively. In all three cases

$$
 \begin{aligned}
 D+D^\dagger&=2D^\dagger D,\qquad
 D^\dagger=\mathrm{chir}\,D\,\mathrm{chir},\qquad
 D^TC=CD,\\
 D\,\mathrm{spinJ}&=\mathrm{spinJ}\,\overline D,\qquad
 [\mathrm{chir}(2D-1)]^2=1,\qquad
 \operatorname{Tr}[\mathrm{chir}(1-D)]=0 .
 \end{aligned}
$$

For the original continuation $D_m=m1+(1-m)D$ the bulk charge product and its four-coordinate Pfaffian are

$$
 CD_m=\frac12\begin{pmatrix}-(1+m)e&(1-m)e\\(1-m)e&(1+m)e\end{pmatrix},
 \qquad
 \operatorname{Pf}(CD_m)=-\frac{(1+m)^2+(1-m)^2}{4}
 =-\frac{1+m^2}{2}.
$$

For identity and zero the raw Pfaffians are $-1$ and $-m^2$. Thus the signs are fixed already by $\operatorname{Pf}(C)=-1$ per four-spin block. Exchanging spin and color within a site has sign $(-1)^{\binom42\binom32}=+1$. All $3V$ blocks together carry $(-1)^{3V}=+1$. This is the precise meaning of the positive full-polynomial factors in the proposal and the first proof. The final revision makes the individual raw signs explicit.

Of the $3V$ blocks, $R/2=3\cdot32^4$ are terminal. For $2\le k\le R/2$ distinguish $k$ terminal and $k$ complementary blocks. The $M=3V-R/2-k$ bulk blocks each contribute $4(1/2)(1-1/2)=1$ to the trace in the proposal. Hence

$$
 \operatorname{Tr}D^\dagger D(1-D^\dagger D)=M
 \ge3V(1-2/b^4)\ge 3V\,\frac{79}{81}>\frac{12V}{128}.
$$

The base has only identity blocks outside the bulk. In excited state $j$, $j$ terminal and $k-j$ complementary blocks have $D=0$, giving nullity $4k$ with two positive and two negative chiralities per zero block. All remaining nonbulk blocks have $D=1$. With terminal and complementary masses $x_b s,x_b t$, respectively, the base and excited polynomials are therefore

$$
 2^{-M}(1+x_b^2t^2)^M,\qquad
 2^{-M}(1+x_b^2t^2)^M(x_b s)^{2j}(x_b t)^{2(k-j)} .
$$

Every block and all Grassmann coordinates remain present. For an increasing source subset $J$ the coefficient is the Pfaffian on its complement times the sign of the shuffle $(J,J^c)$ to the fixed order. For a zero block at zero mass the full four-row insertion leaves the empty Pfaffian one. The distinction between zero vacuum and nonzero saturated sources survives.

## 4. Homogeneous indistinguishability

Let $w_0=x_b^{2k}\delta^2/(1+x_b^{2k}\delta^2)$ be the base probability. The excited weights have conditional distributions $\pi^\pm$ in §3 of the submission. The two binomial parity sums equal $2^{k-1}$, so both distributions have mass one. Their difference satisfies

$$
 \sum_{\substack{0\le j\le k\\\mathrm{terminal\ zero\ blocks}}}
 (\pi^+(j)-\pi^-(j))j^h
 =\delta\,2^{1-k}\left[(z\partial_z)^h(z-1)^k\right]_{z=1}=0
 \quad (0\le h<k).
$$

Their common first moment is $\delta k/2$, by averaging the two distributions. Only the plus law has $j=k$ with probability $\delta 2^{1-k}$. Since $(1-w_0)x_b^{2k}/w_0=\delta^{-2}$, direct multiplication gives $Z_0=w_0 2^{-M}$ and

$$
 \begin{aligned}
 H^\pm(s,t)/Z_0
 &=(1+x_b^2t^2)^M\left[1+\delta^{-2}
   \sum_{\substack{0\le j\le k\\\mathrm{terminal\ zero\ blocks}}}
      \pi^\pm(j)s^{2j}t^{2(k-j)}\right],\\
 H^\pm(t,t)/Z_0&=(1+x_b^2t^2)^M(1+\delta^{-2}t^{2k}).
 \end{aligned}
$$

For a bulk selection of $l$ mass squares, the base contributes $\binom Ml x_b^{2l}$ at $S=2l$ in the homogeneous ratio. The excited contribution is $\delta^{-2}\binom Ml x_b^{2l}$ at $S=2l+2k$. Both terms acquire the same homogeneous factor $t^S$ at a given $S$. Thus conditioning on any supported $S$ gives identical base and excited mixture weights, including where both occur. On the excited part $A=2j$ independently of $l$. On the base $A=0$. All conditional moments of degree below $k$, including factorial moments, agree and

$$
 \mathbb E[A\mid S]=\delta k\,\Pr(\mathrm{excited}\mid S)
 \le\delta S/2 .
$$

For the specified physical sequence of $\delta$ and $\beta$, $b^{-2}\beta^{221/220}\to0$ and $\log(1+\delta^{-2})\le\log2+(\log\beta)/110$ eventually. Thus

$$
 \log(H^\pm(1,1)/Z_0)
 \le Mx_b^2+\log(1+\delta^{-2})
 \le12V/b^2+\log2+(\log\beta)/110\le C V\beta^{-221/220}.
$$

This pressure comparison uses the specified rate for $\delta$. At $(1,0)$ the excited contribution requires $l=0,j=k$. Hence

$$
 H^+(1,0)/Z_0=1+2^{1-k}/\delta,\qquad H^-(1,0)/Z_0=1 .
$$

For every fixed admissible $k$ the first diverges as $\delta\downarrow0$, even after multiplication by $s_b^R\ge2^{-R}$. The distinction already occurs at pure degree $2k$. The complete homogeneous polynomial determines the common calibration and mean total response but does not determine this terminal coefficient from the indicated lower conditional moments.

## 5. Exact replays

I ran the following from the repository root on immutable Git blobs. The candidate checker is identical at the two reviewed revisions and was counted once.

```sh
rev=a9d726b904b47f3d0bef62a213bc6af76c2b4985
first=8eb27573bb47d95c91d0394bead3e72b9c45e559
base=d835acd92f2a99c03047687a6575687e7d0065c0
initial=a6bd444ca3bf59537b5a3920684ddb84b9fa277e
sub=n1/research/overlap_adjoint_20261205
set -eo pipefail
git merge-base --is-ancestor "$initial" "$base"
test "$(git rev-parse "$first^")" = "$base"
test "$(git rev-parse "$rev^")" = "$first"
git diff --check "$base" "$first"
git diff --check "$first" "$rev"
git diff --name-status "$base" "$first"
git diff --name-status "$first" "$rev"
for f in "$sub"/check_overlap_{factorial_test,mark_covariance,susceptibility_gain,calibrated_sea,neutral_repeated_marks,exterior_marks}_dec13.py; do
 git show "$rev:$f" | python3 -I -B -
done
```

```text
A	n1/research/overlap_adjoint_20261205/check_overlap_factorial_test_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_factorial_test_dec13.md
M	n1/research/overlap_adjoint_20261205/overlap_factorial_test_dec13.md
Overlap factorial test: 6099 exact checks
Overlap mark covariance: 36639 exact assertions
Overlap susceptibility gain: 22007 exact assertions
Overlap calibrated sea: 58992 exact assertions
quartet_identity 3184
literal_spin 21
full_sources 1041
conditional_response 43
null_fiber_cauchy 72
total 4361 exact assertions
41034 exact assertions
```

The submitted 6,099 checks split into 3,360 nonnegative-polynomial and complementary tests and 2,739 binomial and mixture tests. The submission and its four direct supplier scripts total 128,098 checks. The exterior checker raises the six-script count to 169,132.

I also ran the following independent exact calculation with SymPy 1.14.0. It computes signed Pfaffians by first-row expansion, compares every increasing even source on each of nine full eight-coordinate matrices with the direct exterior exponential, tests the terminal congruence on sixteen-coordinate matrices with $PD\ne DP$, and checks the conditional factorial sums after the bulk mixture.

```sh
python3 -I -B - <<'PY'
import sympy as s
from itertools import product
from math import comb
from fractions import Fraction as F
def pf(A):
    if A.rows==0:return s.Integer(1)
    v=0
    for j in range(1,A.rows):
        if A[0,j]==0:continue
        ix=[i for i in range(1,A.rows) if i!=j]
        v+=(-1)**(j+1)*A[0,j]*pf(A.extract(ix,ix))
    return s.expand(v)
def sign(i,j):
    return (-1)**sum((j%bit).bit_count() for bit in (1<<k for k in range(8)) if i&bit)
def expcoeff(A):
    p={0:1}
    for i in range(8):
        for j in range(i+1,8):
            if A[i,j]==0:continue
            mask=(1<<i)|(1<<j)
            for a,b in list(p.items()):
                if not (a&mask):
                    p[a|mask]=p.get(a|mask,0)+sign(a,mask)*b*A[i,j]
    return p
eps=s.Matrix([[0,1],[-1,0]])
J=s.diag(eps,eps)
chi=s.diag(1,1,-1,-1)
C=-J*chi
g=s.zeros(4)
for i in range(2):g[i,i+2]=g[i+2,i]=1
m=s.Symbol("m",real=True)
I=s.eye(4)
Ds=[I,s.zeros(4),(I+g*chi)/2]
raw=[-1,-m**2,-(1+m**2)/2]
n=0
for i,D in enumerate(Ds):
    H=chi*(2*D-I)
    assert D+D.H==2*D.H*D
    assert D.H==chi*D*chi
    assert D*J==J*D.conjugate()
    assert D.T*C==C*D
    assert H==H.H and H*H==I
    assert s.trace(chi*(I-D))==0
    assert 4-D.rank()==[0,4,0][i]
    assert s.trace(D.H*D*(I-D.H*D))==[0,0,1][i]
    assert pf(C*(D+m*(I-D)))==raw[i]
    n+=9
for i,j in product(range(3),repeat=2):
    A=s.diag(C*Ds[i],C*Ds[j])
    p=expcoeff(A)
    for q in range(256):
        if q.bit_count()%2:continue
        ids=[k for k in range(8) if not q&(1<<k)]
        assert sign(q,255^q)*p.get(255^q,0)==(-1)**sum(k-l for l,k in enumerate(
             a for a in range(8) if q&(1<<a)))*pf(A.extract(ids,ids))
        n+=1
    A=s.diag(C*(Ds[i]+m*(I-Ds[i])),C*(Ds[j]+m*(I-Ds[j])))
    assert s.expand(pf(A)-raw[i]*raw[j])==0
    n+=1
print("spin and ordered sources",n)
Q=s.Matrix.hstack(s.eye(8)*s.Rational(3,5),s.eye(8)*s.Rational(4,5))
P=Q.T*Q
C16=s.diag(C,C,C,C)
n=0
for b in [3,9,27]:
    c=(1-s.Rational(1,b))/2
    x=s.Rational(2,b+1)
    U=s.eye(16)+(s.sqrt(1-x)-1)*P
    for i,j in product(range(3),repeat=2):
        D=s.diag(Ds[i],Ds[1],Ds[j],Ds[2])
        assert P*D!=D*P
        assert s.simplify(c**4*pf(C16*(D+P/(b*c)))-
                          (1-c)**4*pf(C16*(x*P+U*D*U)))==0
        n+=2
print("terminal congruences",n)
n=0
for k in range(2,9):
    M=k+1
    x,d=F(2,5),F(1,7)
    def law(sign):
        D={}
        for l in range(M+1):
            p=comb(M,l)*x**(2*l)
            D[0,2*l]=D.get((0,2*l),0)+p
            for j in range(k+1):
                pi=(1-d)*(j==0)+d*F(comb(k,j),2**(k-1))*((-1)**(k-j)==sign)
                a,t=2*j,2*(l+k)
                D[a,t]=D.get((a,t),0)+pi*p/d**2
        return D
    u,v=law(1),law(-1)
    for S in range(0,2*(M+k)+1,2):
        for h in range(k):
            def moment(D):
                return sum(comb(a,h)*p for (a,t),p in D.items() if t==S)
            assert moment(u)==moment(v)
            n+=1
    assert sum(p for (a,t),p in u.items() if a==t)==1+F(1,2**(k-1))/d
    assert sum(p for (a,t),p in v.items() if a==t)==1
    n+=2
print("conditioned factorial sums",n)
PY
```

```text
spin and ordered sources 1188
terminal congruences 54
conditioned factorial sums 490
```

These 1,732 independent checks bring the counted total to 170,864. The joint author diagnostic `work/susy_weighted_commutator_marks.py` was already counted in #561. It contributes zero additional checks here.

## Scope

The factorial identities concern the original full physical law. The counterexample compares scalar information in two complete auxiliary matrix probabilities with the donor symmetries and gap. It supplies no realization by the original $\mathrm{SU}(2)$ Wilson kernel, transported terminal frame or smooth-collar gauge measure. It neither identifies all ordered source coefficients between the two probabilities nor disproves the physical terminal bound. The required uniform pure-terminal estimates, full off-diagonal physical covariance control and arbitrary-depth C15–C18 closure remain open.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
