# Independent technical review of rectangular overlap words

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5) at the corrected revision with the cited many-line input.** The initial definition of the Gaussian supremum used the final penalty coefficient. This gave an extra factor $\sqrt{\pi/2}$ in the claimed identity. The revised definition resolves the issue. No blocking, major or minor error remains. One admissible choice in (1) is $C_0=5\sqrt{\pi/2}$ and $C=56$.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `d835acd92f2a99c03047687a6575687e7d0065c0` | `2441cdcfff1e82c0cc10da17c2843f706a783c5b` |
| Parent of initial submission | `572890e32f736f690c845e03ad71bcab255eef8c` | `a2575a09a87432236530dbb84b119961e3694f91` |
| First submission | `f5a1e7ec3bcde71a99e552fe9e0b78a5b9f74800` | `6c63d0eb83c7fe524ca246e0d2c6875b6bd40a8e` |
| Reviewed correction | `62781bbed3d4039a8db6b3a723a9a6426ee26f7f` | `e675883a429e152a278801c4c3cf062fc5f9b7f9` |

The input main is an ancestor. The last three commits form a direct chain. The first submission adds the proof and checker. The correction only changes the definition at the start of §3 of the proof. Its original proof blob was `d97ef7ccfcc32380d02324a747d5443d68525e6f` with SHA-256 `2728b7b937c1937fc11d792559239234f211ab1bced3df817bc4c1ef7297fefd`. The checker is identical in both submissions.

Paths below are relative to `n1/research/overlap_adjoint_20261205` at the reviewed correction. Both direct proof citations match their stated blobs. All supplier entries are unchanged across the last three commits. All except the trace-sign pair were also checked at the input main.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_rectangular_words_dec13.md` | `9414c32ae065763a6d87404ae670722b04e347a6` | `fad23a64a3a1ccff0baf390d23517479e30788fb35ceeabecb1f880b9b03d171` |
| `check_overlap_rectangular_words_dec13.py` | `e543bd819933524341cf0bbf178dc495015088bb` | `f62fd089002a6c3b24eee4ef8fb99e18e4a4abdd207815392ca4d7a117f40b17` |
| `overlap_sign_variance_dec13.md` | `e6f834fd697e2ae401ebe5343cc22cca387a9234` | `a89480f6a8f857af4ff2d79655f45b44d0f69cdc229f8f9618aeef6269874cb8` |
| `check_overlap_sign_variance_dec13.py` | `07a67e2107b304942d1216ba26a15b01cbaacbb9` | `37144074a1c734202b183e4152bd75e1ce2d32b6219c5d77df40603adc3c565a` |
| `overlap_trace_signs_dec13.md` | `1e03771a36a76d845320f71224e99c9e764d6a64` | `6204528fff727d7f21b7a9bdd8bc309f12d01c82caa91136a8234e03533343ce` |
| `check_overlap_trace_signs_dec13.py` | `8195ed15b53248a1405cd980cc0557f04c4a2c0c` | `d670cc6de71061fbea65ad26db057aa07d43122cd07f610a4bfc7b9bae6018f8` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `check_overlap_coefficient_laws_dec13.py` | `e8940130eb5904e2a52df430dcd64de81ea8a48d` | `5029f0502ef77cfb3f9c8d21984aa300e75b72110f108933bf7482ede36160da` |
| `overlap_translated_frames_dec13.md` | `b148ebff2e2eaeef515ed56939e415a8c227c4b7` | `96759574a81c340b332d484e4f1cea225a307469a02d3cc99b8d49b0842d97c4` |
| `check_overlap_translated_frames_dec13.py` | `bb9cf8a19ac0ba5c6740c9ad66c2c436e4398156` | `38d0fddd5bb26dc84c9949d6cd40bf7d5c127cc22af29cda39f472f04b0b61e8` |
| `many_line_cancellation_dec12.md` | `9d13ac721afe9b4e173afa9430683a304a91c39b` | `2da43ed45a42fae8202c439ae4babbb7ef711bc93cb30d63cfb63871d3a7664f` |
| `check_many_line_cancellation_dec12.py` | `d79344d4aadc505acc677dff4aa7d0fc429ea0ab` | `4daedef21bbedfbc988915d016db16e8f7e056084070ba1de74e847dd75e96a4` |
| `full_terminal_haar_dec12.md` | `e3c12f78d3b3c29bb815af8a47605907b6b4899a` | `b4adecd40c42ff93936b2cf83eb5a8cf2dd64791d07043701588ccc318872145` |
| `check_full_terminal_haar_dec12.py` | `e87c7176620a1dc06c89a4bc783ad63df8abd37c` | `e3e08db31132bf22caa26ed11002688f1403f45b87ad4e03270bcde8a3b83e4b` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` | `2c5f16f6f0785e966a2e7cea92aa8c064eb5b0356a16655db034529e13bff10d` |
| `massless_terminal_transport_dec12.md` | `453e5748fd98ae7d925353a405645d78278970ac` | `af304604c0ae723fc9bbd39eea9d8d38bef52a9d4f8b3978ecc51389c72526c4` |

## 1. Gaussian matrix bound

Condition on the exterior $\mathcal F$ of unselected links throughout §§1–3. For rectangular $A_j$, the Hermitian dilation and its square are

$$
 \begin{pmatrix}0&A_j\\ A_j^\dagger&0\end{pmatrix},
 \qquad
 \begin{pmatrix}A_j A_j^\dagger&0\\0&A_j^\dagger A_j\end{pmatrix}.
$$

The sum of the squares is bounded by $v1$ with $v$ the larger of the two operator norms in (2). The total dimension is $d$. For independent standard real Gaussians $g_j$, use the Gaussian step of §3 of `overlap_sign_variance_dec13.md` with these dilations multiplied by $\theta>0$. The expected trace of the compensated exponential is at most $d$. In that step the second trace derivative is bounded by inserting the square of the direction, by convexity of the scalar exponential between each pair of eigenvalues. Gaussian integration by parts cancels this upper bound against the derivative of the compensator.

The largest eigenvalue of the dilated sum before scaling is $\|\sum_{j\ {\rm words}}g_j A_j\|$. When this exceeds $t$, testing a leading unit vector bounds the largest eigenvalue after compensation below by $\theta t-\theta^2v/2$. Exponential Markov and minimization at $\theta=t/v$ give the first inequality of (2) for $v,t>0$. At $t=0$ the bound is immediate. For $v>0$ the squared norm has expectation at most

$$
 \int_0^{2v\log d}1\,dx+\int_{2v\log d}^\infty d e^{-x/(2v)}dx
 =2v(1+\log d).
$$

At $v=0$ all $A_j$ vanish. On the physical lattice $V=N^4$, $N=32\cdot3^i$, so $1+\log(24V)\le2\log(2V)$. The dilations below have dimension at most $24V$, including the diagonal test of $M$ Gaussians since there are at most $4V$ distinct positive links and each word uses at least one.

## 2. Rescaling, rotation and the two square sums

For the exterior-measurable $T_j$ of §1 of the submission, the input square is $H=\sum_{j\ {\rm words}}T_j^\dagger T_j$ and the output bound is $\sum_{j\ {\rm words}}T_jT_j^\dagger\le h1$, $h>0$. With $\lambda=h\log^2(2V)$ and $W=(H+\lambda1)^{-1/2}$, one has $W^2\le\lambda^{-1}1$. For $B(z)=\sum_{j\ {\rm words}}z_jT_j$, $R_j=T_j W$ and $X=B(g)W$,

$$
 \begin{aligned}
 \mathbb E X^\dagger X
 &=\sum_{j\ {\rm words}}R_j^\dagger R_j=W H W=1-\lambda W^2\le1,\\
 \sum_{j\ {\rm words}}R_jR_j^\dagger
 &\le (h/\lambda)1\le1,\\
 \mathbb E\|X\|^2&\le4\log(2V),\qquad
 \mathbb E\max_{j\ {\rm words}}g_j^2\le4\log(2V).
 \end{aligned}
$$

The last bound uses (2) on $\operatorname{diag}(g_1,\ldots,g_M)$. Let $X'$ be an independent copy. Conditional Jensen replaces $W H W$ inside the expected norm by $X'^\dagger X'$. The pair $(X+X',X-X')/\sqrt2$ has the same joint law as $(X,X')$ by orthogonal rotation of the underlying Gaussian pair. Direct multiplication gives

$$
 \frac{(X+X')^\dagger(X+X')-(X-X')^\dagger(X-X')}{2}
 =X^\dagger X'+X'^\dagger X .
$$

This gives (3) by the triangle inequality. Conditional on $X$, use (2) on $A_j=X^\dagger R_j$ with independent coefficients from $X'$. The first square sum satisfies

$$
 \sum_{j\ {\rm words}} A_j A_j^\dagger
 =X^\dagger\left(\sum_{j\ {\rm words}}R_j R_j^\dagger\right)X
 \le (h/\lambda)X^\dagger X.
$$

For each output block projection $P$, the unscaled relation $T_iT_j^\dagger=0$ for distinct words in this block gives

$$
 P X X^\dagger P
 \le\lambda^{-1}P B(g)B(g)^\dagger P
 =\lambda^{-1}\sum_{\substack{j\ {\rm words}\\P T_j=T_j}}
 g_j^2 T_jT_j^\dagger
 \le (h/\lambda)\max_{j\ {\rm words}}g_j^2\,P .
$$

This order of operations is essential. Distinct rescaled matrices in that block can have $R_iR_j^\dagger=T_iW^2T_j^\dagger\ne0$. Each $R_j$ still has its range in its assigned block. Insert that block projection on each side of $X X^\dagger$ in the corresponding summand to obtain

$$
 \sum_{j\ {\rm words}} A_j^\dagger A_j
 =\sum_{j\ {\rm words}}R_j^\dagger X X^\dagger R_j
 \le (h/\lambda)\max_{j\ {\rm words}}g_j^2\,W H W.
$$

The conditional variance in (2) is bounded by $(h/\lambda)(\|X\|^2+\max_{j\ {\rm words}}g_j^2)$. Thus

$$
 \begin{aligned}
 \mathbb E\|X^\dagger X'\|^2
 &\le4\log(2V)(h/\lambda)\,8\log(2V)=32,\\
 \mathbb E\|X^\dagger X-W H W\|
 &\le 2\sqrt{32}=8\sqrt2.
 \end{aligned}
$$

By Markov, $X^\dagger X\le(1+16\sqrt2)1\le25\,1$ on an event of probability at least $1/2$. Conjugate by $W^{-1}$ to obtain $B(g)^\dagger B(g)\le25(H+\lambda1)$. On this one event, every positive contraction $F$ with $\operatorname{Tr} F\le K$ satisfies

$$
 \|B(g)F^{1/2}\|_{\rm HS}^2
 \le25\operatorname{Tr}(FH)+25K\lambda .
$$

Taking the square root proves (5) with $C_1=5$. This comparison does not require $F$ to commute with $H$.

## 3. Gaussian and fair sign coefficients

The corrected §3 defines

$$
 f(z)=\sup_F\left[\|B(z) F^{1/2}\|_{\rm HS}
                      - C_1\sqrt{\operatorname{Tr}(FH)}\right].
$$

This is nonnegative since zero is feasible. Each term is convex in $z$ and the supremum preserves convexity. Orthogonal output blocks give zero Hilbert–Schmidt pairing between distinct blocks. Within a block, $\operatorname{Tr}(T_i^\dagger T_j)=\operatorname{Tr}(T_jT_i^\dagger)=0$ for distinct words. Since every $\|T_j\|_{\rm HS}^2\le12$,

$$
 |f(z)-f(z')|^2
 \le \|B(z-z')\|_{\rm HS}^2
 =\sum_{j\ {\rm words}}(z_j-z_j')^2\|T_j\|_{\rm HS}^2
 \le12\|z-z'\|_2^2 .
$$

The rotation of §2 of `overlap_trace_signs_dec13.md` applies to this Lipschitz function for real $t$. Its Gaussian exponential and two one-sided tail estimates for $x\ge0$ are

$$
 \mathbb E e^{t(f(g)-\mathbb E f(g))}\le e^{3\pi^2 t^2/2},
 \qquad
 \Pr(\pm(f(g)-\mathbb E f(g))\ge x)\le e^{-x^2/(6\pi^2)}.
$$

By (5), $\Pr(f(g)\le5\sqrt{K\lambda})\ge1/2$. Applying the lower tail if the mean is larger gives $\mathbb E f(g)\le5\sqrt{K\lambda}+\pi\sqrt{6\log2}$.

Let $\epsilon$ be the signs of $g$ and $a=\sqrt{\pi/2}$. Then $\mathbb E[g\mid\epsilon]=\epsilon/a$. Conditional Jensen for $e^{tf}$, $t>0$, and the exact identity

$$
 a f(\epsilon/a)=\sup_F\left[
 \|B(\epsilon) F^{1/2}\|_{\rm HS}
 -a C_1\sqrt{\operatorname{Tr}(FH)}\right]
$$

give a fair probability at most $e^{-u}$ above the threshold

$$
 a\left[5\sqrt{K\lambda}+\pi\sqrt{6\log2}+\pi\sqrt{6u}\right],
 \qquad u\ge1.
$$

**Resolved finding.** The first submission defined $f$ using $C_0$ already. The left side would then carry $a C_0=a^2 C_1$, inconsistent with the stated $a C_1$. For example, take $144$ coordinate rows $T_j$ mapping into one scalar block, with zeros on unused input coordinates. Then $h=144$, $H$ is the projection onto those coordinates, and $K=1$. For any sign vector, Cauchy–Schwarz gives $\|B(\epsilon)F^{1/2}\|_{\rm HS}\le12\sqrt{\operatorname{Tr}(FH)}$. The projection onto $\epsilon/12$ attains equality with $\operatorname{Tr}(FH)=1$. Thus for $C_1=5$ the original identity would compare $12-5a^2$ with $12-5a$. Both are positive and unequal. Lines 161–162 of the corrected proof now use $C_1$ in $f$, leaving exactly $C_0=a C_1$ in (1).

## 4. Original law and exterior-dependent events

The input is the full thermal adjoint half overlap $D$, positive Majorana exponent, periodic gauge and spatial spin fields, antiperiodic time spin, original smooth collar and $\beta/\log N$ in a fixed compact positive interval. Keep $s=\beta^{-221/220}$ and $\eta=\beta s$. The three positive probabilities in `overlap_sign_variance_dec13.md` §1 and `overlap_translated_frames_dec13.md` §1 are the following.

* The physical gauge marginal for $D_m=D+m(1-D)$, $0\le m\le1$.
* The homogeneous mass-coefficient density $p_{2j}/P_{2j}$ against the gauge measure. These are the coefficients of $m^{2j}$ in the Pfaffian and its integral, respectively. The integer $j$ runs from zero through the free expected quartet count $j_{\rm f}(1/2)$ of the coefficient proof.
* The massless terminal top $T_b$ at fixed source origin, $b=N/32$, divided by its own integral. With $Z_0$ the massless partition integral and $r=12\cdot32^4$ terminal coordinates, the lower bound $\int T_b\,d\mu_\beta\ge3^{-r/2}Z_0$ from §3 of `massless_terminal_transport_dec12.md` absorbs the normalization change into the many-line constant for sufficiently large $N$.

There are $1\le M\le Vs$ words $W_j$. Each contains $L\ge C\beta$ selected positive links used once. All selected links are distinct, no two share a plaquette, and the remaining factors use only $\mathcal F$. Each real $G_j(W_j,\mathcal F)$ has modulus at most one and is Haar centered in its own word. The matrices $T_j$ and hence $H$ are fixed at fixed $\mathcal F$. The supremum over $F$ can use a fixed countable dense subset of the compact contraction set by continuity. Thus the fair tail bound applies to an exterior-dependent measurable event.

Use auxiliary signs $\xi_j$ independent conditional on all links with means $G_j$. The Walsh coefficient of their density relative to fair signs at fixed exterior, on a nonempty subset $S$, is $\mathbb E[\prod_{j\in S}G_j\mid\mathcal F]$. The many-line bound and coefficient extension (7), tested with the exterior sign of this coefficient, bound its mean absolute value by $\exp(CVs-c|S|L/\beta)$. With $k_0=\lceil A V\eta/L\rceil$ and $cA\ge C+\log2+1$, the integrated supremum norm of the part of degree at least $k_0$ is at most

$$
 2^M\exp(CVs-c k_0 L/\beta)\le e^{-Vs}.
$$

It is zero if $k_0>M$. For the lower degrees, (4) of the centered proof bounds the fair $L^2$ norm by $3^{k_0}$ times the fair $L^1$ norm. The latter has exterior expectation at most $1+e^{-Vs}$ by positivity and normalization of the full density. Cauchy–Schwarz on the event of §3 therefore bounds its auxiliary probability by

$$
 2\cdot3^{k_0}e^{-u/2}+e^{-Vs}\le e^{-y}+e^{-Vs}
 \qquad (u=8(k_0+y),\ y\ge0),
$$

using $k_0\ge1$ and $6<e^4$. This is an integrated bound. Conditional independence at fixed exterior is unnecessary.

## 5. Integrating the two tails

The supremum at sign inputs is bounded by $\sqrt{12M}$ by orthogonality. Its $q$th moment from the constant probability error is at most $(12M)^{q/2}e^{-Vs}$ by truncation at that bound. Taking the root,

$$
 \sqrt{12M}e^{-Vs/q}\le\sqrt{6q/e}
$$

since the maximum of $x e^{-2x}$ for $x\ge0$ is $1/(2e)$ and $M\le Vs$. For the first tail take $y$ exponentially distributed with mean one in the threshold of §3. For $1\le q\le2$, concavity gives $\mathbb E(k_0+y)^{q/2}\le(k_0+1)^{q/2}$. For $q\ge2$,

$$
 \|k_0+y\|_{L^{q/2}}\le k_0+
  (\lceil q/2\rceil !)^{1/\lceil q/2\rceil}\le k_0+q .
$$

The first tail therefore costs at most the moment norm of the threshold, with $\|\sqrt{k_0+y}\|_{L^q}\le\sqrt{k_0+q}$. Combining terms and using $\pi<4$, $a<\sqrt2$, $\log2<1$ gives

$$
 \begin{aligned}
 &5a\sqrt{Kh}\log(2V)+a\pi\sqrt{6\log2}
 +a\pi\sqrt{48}\sqrt{k_0+q}+\sqrt{6q/e}\\
 &\qquad\le56\left(\sqrt{Kh}\log(2V)+\sqrt{k_0+q}\right).
 \end{aligned}
$$

The nonnegative supremum with coefficient $C_0=5a$ is convex and so is its $q$th power. Jensen conditional on all links replaces $\xi$ by $G$ on the left of the moment inequality. This proves (1) without a logarithm or a trace factor on the subtracted input term.

## 6. Reproduction

From the repository root, run the following in one Bash session.

```sh
initial=f5a1e7ec3bcde71a99e552fe9e0b78a5b9f74800
sub=n1/research/overlap_adjoint_20261205
base=d835acd92f2a99c03047687a6575687e7d0065c0
rev=62781bbed3d4039a8db6b3a723a9a6426ee26f7f
set -eo pipefail
git merge-base --is-ancestor "$base" "$rev"
test "$(git rev-parse "$rev^")" = "$initial"
test "$(git rev-parse "$initial^")" = 572890e32f736f690c845e03ad71bcab255eef8c
git diff --check "$initial^" "$rev"
git diff --name-status "$initial^" "$initial"
git diff --name-status "$rev^" "$rev"
git diff --exit-code "$initial" "$rev" -- "$sub/check_overlap_rectangular_words_dec13.py"
for f in "$sub"/check_overlap_{rectangular_words,sign_variance,trace_signs,coefficient_laws,translated_frames}_dec13.py "$sub"/check_{many_line_cancellation,full_terminal_haar}_dec12.py; do
 git show "$rev:$f" | python3 -I -B -
done
```

```text
A	n1/research/overlap_adjoint_20261205/check_overlap_rectangular_words_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_rectangular_words_dec13.md
M	n1/research/overlap_adjoint_20261205/overlap_rectangular_words_dec13.md
Overlap rectangular words: 8413 exact checks
16513 exact assertions
Overlap trace signs: 2566 exact checks
50423 exact assertions
336562 exact assertions
37455 finite assertions passed
77492 finite assertions passed
```

The submitted checker counts $22+5634+257+2500=8413$ assertions on the hypotheses, variance tests, sign averages and rotation, and conditional signs, respectively. Including both direct supplier checkers gives 27,492. The seven-checker total is 529,424.

The author reported a float conversion in an unpublished version of the sign weights. In the reviewed checker each factor is multiplied by `F(1, 2)`. The sole true division is by a Fraction determinant. The following in-memory audit checks the actual types without changing the pinned file.

```sh
python3 -I -B - "$rev" "$sub" <<'PY'
from fractions import Fraction
from subprocess import check_output
import sys
rev,sub=sys.argv[1:]
s = check_output(['git','show',rev+':'+sub+'/check_overlap_rectangular_words_dec13.py'],text=True)
assert s.count("probs.append(pr)") == s.count("1/det(a)") == 1
counts = [0,0]
def audit(x,kind):
    assert type(x) is Fraction
    counts[kind] += 1
    return x
s = s.replace("probs.append(pr)", "probs.append(audit(pr,0))")
s = s.replace("1/det(a)", "audit(1/det(a),1)")
exec(compile(s,'<type audit>','exec'))
assert counts == [10000,3]
print("Fraction weights and inverse determinants",*counts)
PY
```

```text
Overlap rectangular words: 8413 exact checks
Fraction weights and inverse determinants 10000 3
```

I count neither the repeated checker run nor the type probes as independent mathematical checks.

## 7. Independent complex rectangular checks

The following SymPy 1.14.0 calculation uses three complex $3$-by-$2$ matrices with output blocks of dimensions two and one. It tests both variance sums after congruence by $W^{-1}$, block bounds and the dilation identity. Here `D` in the script denotes $W^2$ only. Positive semidefiniteness is tested by all principal minors.

```sh
python3 -I -B - <<'PY'
import sympy as s
from itertools import combinations, product
n = 0
def check(v):
    global n
    assert v
    n += 1
def psd(A):
    if A != A.H:
        return False
    for r in range(1,A.rows+1):
        for J in combinations(range(A.rows),r):
            if A.extract(J,J).det() < 0:
                return False
    return True
i = s.I
T = [s.Matrix([[1,0],[i,0],[0,0]]),s.Matrix([[0,i],[0,0],[0,0]]),
     s.Matrix([[0,0],[0,0],[1,i]])]
H = sum((t.H*t for t in T),s.zeros(2))
h = 3
check(H == s.Matrix([[3,i],[-i,2]]))
check(T[0]*T[1].H == s.zeros(3))
check(psd(h*s.eye(3)-sum((t*t.H for t in T),s.zeros(3))))
for t in T:
    check((t.H*t).trace() <= 12)
P = [s.diag(1,1,0),s.diag(0,0,1)]
for lam in [3,12]:
    D = (H+lam*s.eye(2)).inv()
    check(T[0]*D*T[1].H != s.zeros(3))
    R = sum((t*D*t.H for t in T),s.zeros(3))
    check(psd(s.Rational(h,lam)*s.eye(3)-R))
    for z in product([-2,0,1],repeat=3):
        B = sum((x*t for x,t in zip(z,T)),s.zeros(3,2))
        Y = B*D*B.H
        cap = s.Rational(h,lam)*max(x*x for x in z)
        check((B.H*B).trace() == sum(x*x*(t.H*t).trace() for x,t in zip(z,T)))
        for p in P:
            check(psd(cap*p-p*Y*p))
        check(psd(cap*H-sum((t.H*Y*t for t in T),s.zeros(2))))
        check(psd(s.Rational(h,lam)*B.H*B-B.H*R*B))
        A = s.zeros(5)
        A[:3,3:] = B
        A[3:,:3] = B.H
        check(A*A == s.diag(B*B.H,B.H*B))
print(n, "complex rectangular assertions")
PY
```

```text
334 complex rectangular assertions
```

The 334 independent assertions bring the counted total to 529,758. These finite calculations test the algebra. The probability estimates follow from §§1–5.

## Scope

The result holds for deterministic $h>0$, $1\le K\le12V$, $1\le q\le V$, and the given exterior-measurable block maps. The contraction inside the supremum may depend on every link. The estimate keeps the cost $k_0$ from many-line cancellation and assumes the stated block hypotheses in each application. It establishes neither a repeated estimate over all scales nor a terminal upper bound. Full physical C14 and C18 remain open.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
