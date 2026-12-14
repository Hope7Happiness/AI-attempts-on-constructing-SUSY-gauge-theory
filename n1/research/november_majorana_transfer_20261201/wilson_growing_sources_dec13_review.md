# Independent technical review of the growing Wilson sources

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at D01 and E07. Human operator Li Botao. Proposal and joint algebra diagnostic by Li Botao and ChatGPT GPT-6.2. Extended proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted the proposed (A)–(B) and the stronger (1)–(5). No correction required.** The comparison allows simultaneous color-singlet bulk and general complex site blocks with the stated skew constraints. The exterior columns may depend measurably on the field under a deterministic envelope. Division by the perturbed partition requires the separate smallness condition in (2). Critical mass tuning remains open.

I authored the upstream geometric transport argument and previously reviewed related Wilson results including the patch theorem, residual boxes, defect cost, exterior remainder, diffuse sources, scaled spectators, complex sources and block exponential. I checked the centered-minor identities and their application here independently.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Proposal input | `09354408b49420a6b1d13068710a6fbe1dc2d909` | `8ee9951121a55a45e6ed528322a2e055a1fe80ac` |
| Input main | `468ccf41cf0011d40676fa10e60f9961fd9c7ca2` | `998f7fea85b571074288244cd20fdd0b819875b9` |
| Block exponential | `8e60b23bc7ae670ce62b65d2ff3da515c99ec6da` | `132943add24717c4a3b4fc5a57e647fbeb0e1baf` |
| Centered minors and sole parent | `6105a6901c253298e4f5c42dfecce88ca8d6a68e` | `0360a4dece414057ae0d13b13fc8ab63e165e273` |
| Reviewed commit | `3952a74f954f151e4837978c42f21895d0cb029b` | `c320b247687d4df3dd9cb5be5c29038c6d30072b` |

The proposal input is the first parent of input main. Each later revision has the preceding revision as its sole parent. Both staged comment texts include their final line feeds.

| Comment | Git hash of text | SHA-256 |
|---|---|---|
| [7684368393](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7684368393) | `69ee8d7fd1e3bd9e8352e7e545df2f5ff21a89a3` | `40e61cbcfc7553ba09c7b8fac210ec5dd2b0935728cf76600889abc458ed5e74` |
| [7684401459](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7684401459) | `82e9cf1170474f4158259e26d96ba726eb643b40` | `c5e71fdf0c710b8d82fc5bbd7af48786277ab6ad1fb3eea5bb87f1e646d5869c` |

Only the first two files were added at the reviewed commit. Paths are relative to `n1/research/november_majorana_transfer_20261201`. The next four rows match the manuscript's four supplier pins. The six proposal pins agree with its own input and with input main. All thirteen suppliers agree with the reviewed commit's parent.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_growing_sources_dec13.md` | `7011019b62bf853c49965894522b4186cbbb1238` | `ba319d8bd43107c8c140fe11dc63c66a6012ff40ece69a4ba00b8697312c8335` |
| `check_wilson_growing_sources_dec13.py` | `8285aa4caf138c4ecbe0610fbd9bdfa339c9a139` | `c3ed5cd8dbfd368b1c2032ec10277c48ecfa0259e80a5f2b9371f8b2db56f624` |
| `wilson_complex_sources_dec13.md` | `f5c4f3025c4d417c96b28bc3a0792266db3b4af8` | `ce7c2c31c4736c4888a5dabb401c7b621bcb943790c52b92015086fb81a0e0eb` |
| `wilson_scaled_spectators_dec13.md` | `9e9a85cdeffc86036a063e461849d0be59a195cf` | `b8d7ae817ccf94051766ecd551a67cb51e0cb3ea77ecdef7fad4b3b01ee668c6` |
| `wilson_block_exponential_dec13.md` | `1ddc914dcef8b7f5bf3539853895dfb0b58d6347` | `aa17d651b17cce5709005ca3f7af925dde5684e0dbb114915717768031280622` |
| `wilson_centered_minors_dec13.md` | `16d1d9ce0d89d7eeba86d892b923a13f3e83f508` | `1dfa81e2abaef13a50828b7cf3f396ddc598bb372c63b930409f7a6eb5a859a2` |
| `wilson_localized_sources_dec13.md` | `5b20357f95401a8a7230d5d7bec8b9a125533472` | `4d1d077ad70849e65cc980fc96fe112f2ad33954e590357481b25044d62129e1` |
| `wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `wilson_residual_inverse_dec13.md` | `6d453ad30ab30b8d115e12e9153796c43f855654` | `8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255` |
| `wilson_residual_local_rows_dec13.md` | `ed33a822c6568f28a0dab68df37631abf69d9868` | `bfedd9066c10b90320300cfb5dbbb797fa0002bfb3f735098f09a05efc5216af` |
| `wilson_exterior_remainder_dec13.md` | `7da3123227c4ac05c641441b8b5232e962a77e7d` | `805cf15210a99a13513bfd53a869faa33cbc39493b0b4e198e6490f8134ad764` |
| `wilson_singlet_errors_dec13.md` | `91ef1e3b2dc17799ac2658ad32a3e46a5e605429` | `4d069f18d15f79b6b155325f67ed5b3b7f37bd3e300fd7d19e5a43c1f64aeeb8` |
| `wilson_inverse_moments_dec13.md` | `fda4b2906c2c1e2b73718868e30acaf7fb063b7d` | `b00c3a1a79accf1a3ca4d91cd4261cc879423c953f187ac8a2c1a852c77db41e` |
| `wilson_diffuse_sources_dec13.md` | `3ad8274b4ac47574d13d6dd2ed699f9055a93571` | `a958a4eb91b8b7760edca19481c13e27e15e626e092a597974da6115a1ddcf53` |
| `../joint65_20261211/wilson_patch_limit_dec12.md` | `626607a1cbf3dc60934ca61aba658e8ec6a4ce16` | `62b0084e864caf4f46eccb150b6789a0ec78a939dc9b9f4d2035f6224a9eb810` |

KaTeX 0.16.21 parsed all 13 displayed and 111 inline manuscript expressions in strict mode.

## The trace and the full polynomial

Use the manuscript's original thermal Wilson matrix $D=D_W(m)$ with charge $C$, negative exponent, left odd tags, denominator $\operatorname{Pf}(C)$ and gauge weight $d\mu_\beta$. With volume $V=N^4$, $\beta=4/g^2$ and $\beta/\log N$ in a compact positive interval, the strict band $-cg^2<m\le1/2592$, $0<c<c'<2G_0+4I_W$, is common to the four direct inputs.

For the local complex matrix $B_1$, the skew condition is $(CB_1)^T=-CB_1$. Centered minors (1) uses a unitary congruence at each site with pair sizes bounded by $b_x=\|B_1(x)\|_{\rm op}$ since $C$ is unitary. With $J$ the real standard skew pairs, this gives $CB_1=V_1 J V_1^T$ and $V_1(x)V_1(x)^\dagger\le b_x1$. Zero pairs are allowed. The transpose here is ordinary, also for complex color mixing.

Write $Q=[V_1,T]$ for the internal and external columns, with internal slots $I$. For any matrix $F$ and its skew compression $H_{\rm tr}=Q^T(FC^{-1}-(FC^{-1})^T)Q/2$, the internal trace of centered minors satisfies

$$
 \begin{aligned}
 c(H_{\rm tr})
 &=\tfrac12\operatorname{Tr}(J(H_{\rm tr})_{II})\\
 &=\tfrac14\operatorname{Tr}\!\left(
       [FC^{-1}-(FC^{-1})^T]CB_1\right)
 =\tfrac12\operatorname{Tr}(FB_1).
 \end{aligned}
$$

Indeed $\operatorname{Tr}((FC^{-1})^T CB_1)=-\operatorname{Tr}(FC^{-1}CB_1)$. For ordered transport $F(x,y)=U(x,y)D_{\rm f}^{-1}(x,y)$ only $F(x,x)=D_{\rm f}^{-1}(x,x)$ enters the trace against the site-diagonal source. Thus $c(H_{\rm tr})=\ell(B_1)$ in the free centering $\ell(B)=\operatorname{Tr}(D_{\rm f}^{-1}B)/2$. The other blocks still require both path orders. For the color-singlet bulk matrix $B_0$ where $D+B_0$ is invertible, its inverse followed by $C^{-1}$ is skew. Consequently

$$
 H=Q^T(D+B_0)^{-1}C^{-1}Q,\qquad
 c(H)-\ell(B_1)=\tfrac12\operatorname{Tr}
 \left([ (D+B_0)^{-1}-D_{\rm f}^{-1}]B_1\right).
$$

Each internal pair of left tags contributes $1-(V_1^T\lambda)_{2i-1}(V_1^T\lambda)_{2i}$ after extraction, with $i$ the pair label. Their product is the negative quadratic insertion of $CB_1$. Integrating the physical variables first instead produces the quadratic form with matrix $-H$. Centered minors (2) therefore gives for $B=B_0+B_1$ and nonzero original vacuum $P_m$,

$$
 \frac{e^{-\ell(B)} Z_B(T\eta;U)}{P_m}
 =\frac{e^{-\ell(B_0)}P_m(B_0;U)}{P_m}
   e^{c(H)-\ell(B_1)}\Phi(H).
$$

This uses the starting inverse only. Even when the final vacuum vanishes, extraction computes all higher coefficients.

I checked the norm input separately. For the doubled matrix $\mathcal B(H)$ of centered minors (3), the common matching sign for $n$ combined slots and an even selected size $k$ is $(-1)^{(n-k)(n-k-1)/2+k/2}=(-1)^{n(n-1)/2}$. The external identity joins leave all internal slots selected. With $X=\mathcal B(0)^{-1}\operatorname{diag}(-H,\bar H)$ and the full Hilbert coefficient norm $\|\cdot\|_1$,

$$
 e^{4\operatorname{Re}c(H)}\|\Phi(H)\|_1^4
 =|\det(1+X)|
 \le e^{\operatorname{Re}\operatorname{Tr}X+\|X\|_{\rm HS}^2/2}
 =e^{4\operatorname{Re}c(H)+\|H\|_{\rm HS}^2}.
$$

The determinant bound follows by $s^2\le e^{s^2-1}$ for each singular value $s$. Thus $\|\Phi(H)\|_1\le e^{\|H\|_{\rm HS}^2/4}$. Cauchy on the unit circle along a Hilbert–Schmidt unit skew direction gives centered minors (5) by segment integration. For the vacuum, $\operatorname{Pf}(J-zH_{II})^2=\det(1+zJH_{II})$ has derivative $2c(H)$ at zero. The derivative of the centered Pfaffian vanishes. Two integrations of the second derivative bound give the quadratic cost in the internal norm alone.

## Weighted estimates

For the deterministic external diagonal $W_{\rm ext}$ let $e_x$ be its largest squared entry at site $x$ and $M=\operatorname{Tr}W_{\rm ext}^2$. The bound $TT^\dagger\le W_{\rm ext}^2$ gives $QQ^\dagger\le W^2$ with $W(x)=\sqrt{b_x+e_x}\,1$. Zero rows vanish. Division on the others yields $Q=WU'$ with $U'$ and its transpose contractive. Since $W$ commutes with $C$, skew projection contracts the weighted Hilbert–Schmidt norm. With $J_2=\sum_{x\ {\rm sites}}b_x^2$,

$$
 \begin{aligned}
 \|H_{\rm tr}\|_{\rm HS}^2
 &\le\sum_{x,y\ {\rm ordered\ site\ pairs}}
      (b_x+e_x)(b_y+e_y)\|F(x,y)\|_{\rm HS}^2\\
 &\le C\sum_{x\ {\rm sites}}(b_x+e_x)^2
 \le 2C\left(J_2+\sum_{x\ {\rm sites}}e_x^2\right)\le2CR .
 \end{aligned}
$$

The middle bound uses $2uv\le u^2+v^2$ and both squared block sums, each bounded by $C\sum_{r\ge1\ {\rm shells}}r^{3-6}$ by block exponential §3. The internal compression costs $CJ_2$ in squared norm by omitting the external columns. This proves (3).

On the empty bad set $G$, block exponential §1 gives $d\nu_*=P_m\,d\mu_\beta/Z_m$ and $P_m>0$. With $q=(\log\beta)/\sqrt\beta$ and $t=\|B_0\|_{\rm op}$, (1) implies

$$
 \frac{t}{(c'-c)g^2/4}\le
       \frac{R\beta^2}{(c'-c)V(\log\beta)^2}\longrightarrow0 .
$$

Thus $B_0$ fits the inverse perturbation in block exponential (8) everywhere on $G$, also above the residual endpoint by accretivity. Write $L=\sum_{x\ {\rm sites}}b_x$. For the block-error supremum $X(x,x)$ of that source,

$$
 \begin{aligned}
 \|H-H_{\rm tr}\|_{\rm HS}
    &\le\|W((D+B_0)^{-1}-F)W\|_{\rm HS},\\
 |c(H)-\ell(B_1)|
    &\le\frac{\sqrt{12}}2\sum_{x\ {\rm sites}} b_x X(x,x).
 \end{aligned}
$$

The first line uses the skew part of the difference before compression. The second uses $\|B_1(x)\|_{\rm HS}\le\sqrt{12}b_x$. In block exponential (8) the respective weight totals are $\sum_{x\ {\rm sites}}(b_x+e_x)\le L+M$ and $L$. For $Y$ the sum of the two left sides, squaring costs twice each squared right side. Cauchy–Schwarz on the two exponentials therefore permits $\alpha$ at most one twelfth of the coefficient in block exponential (8). The resulting exponential moment in (4) implies the second moment by $u\le e^u$ for $u\ge0$. A vanishing weight total gives a zero term directly. No stationarity of $T$ or independence of the errors is required.

## Bulk and exceptional fields

On the intersection with the geometric event $\mathcal A$, inverse moments §3 uses the diagonal color-singlet test with chirality and the residual gap at either mass sign. It bounds $|\operatorname{Tr}[(D^{-1}-D_{\rm f}^{-1})B_0]|$ by $C Vq^2t$. This is the only color-singlet trace estimate needed. The Neumann radius is valid since $\|D^{-1}B_0\|_{\rm op}\le C\beta t\to0$. The nonlinear terms of the Pfaffian log continued from $B_0=0$ cost

$$
 C\|D^{-1}B_0\|_{\rm HS}^2
 \le C V(1+\log\beta)t^2\le C_R Vq^2 t
$$

by residual inverse (2) and (1) here. Exponentiating yields complex sources (6) since $Vq^2t\le R$. This step never tests $B_1$ against the bulk estimate.

In the polynomial identity subtract $\Phi(H_{\rm tr})$, first replacing the centered bulk ratio by one, then the local exponential by one, then $H$ by $H_{\rm tr}$. The respective linear costs are $C_R Vq^2t$, $Y$ and $Y$. All three remaining factors are bounded using

$$
 e^Y e^{(C\sqrt R+Y+1)^2/4}
 \le e^{1/2+(C\sqrt R+1)^2/2}e^{Y^2}.
$$

Thus (5) holds with $C_0=1$ in the exponent. Choose the fixed $a$ in (1) with $4a^2\le\alpha$. Then $4Y^2\le\alpha\beta Y^2/(L+M)^2$ for $L+M>0$. Scaled spectators (2) bounds the fourth moment of $S$ on $G$ since $\nu_*$ there equals $\nu=|P_m|d\mu_\beta/Z_m$. This also follows by applying block exponential (2) to individual faces and Hölder to the fixed roster. Hölder with $2,4,4$ for $Vq^2t+Y$, $e^{Y^2}$ and $|S|$ gives $C_{R,S}(Vq^2t+(L+M)/\sqrt\beta)$. At $L+M=0$ use $Y=0$. The comparison term is integrable on the full space under $|S|d\nu$ by (3) and centered minors (4).

On $G^c$, residual local rows (1) bounds the integral of the supremum of the unperturbed undivided length-$2j$ coefficient divided by $Z_m$ by $C^{j+1}V e^{-\kappa/g^4}$. This includes $j=0$. On $G\setminus\mathcal A$, the two energy factors in residual inverse (1) have bounded one-coordinate lengths after inversion by its §3. Exterior volume bounds on the two ends of a $2j$-row compression give determinant cost $C^{2j}$ and hence Pfaffian cost $C^j$. Above the residual endpoint the inverse norm is bounded directly. Diffuse sources §3 gives $\nu(G\setminus\mathcal A)\le C e^{-c_1 Vq^2}$ with $Vq^2g^4\to\infty$. This proves the same coefficient estimate on both exceptional sets, including repeated or overfull lists whose coefficients vanish.

Subtract the constant $P_m$ on both sides of the comparison. Each power of the bulk or local insertion costs at most $C Vt$ or $CL$ before the factorial, since a site has twelve slots even with color mixing. At external degree $2h$ the squared weights on increasing lists total at most $M^{2h}/(2h)!$. The coordinate supremum is taken before this norm and before integration. Every exterior power of the transpose of a contraction has norm at most one, so the estimate passes from $W_{\rm ext}$ to every allowed rectangular $T$. For insertion orders $j,k$ and external degree $2h$, the nonconstant terms cost at most

$$
 \begin{aligned}
 \sum_{\substack{j,k,h\ge0,\ j+k+h>0\\{\rm insertion\ and\ exterior\ orders}}}
 \frac{(CVt)^j(CL)^k(CM)^h}{j!\,k!\sqrt{(2h)!}}
 &\le e^{C(Vt+L+M)}-1\\
 &\le C(Vt+L+M)e^{C(Vt+L+M)} .
 \end{aligned}
$$

Here $\sqrt{(2h)!}\ge h!$. The constant difference costs $|e^{-\ell(B)}-1|\le C(Vt+L)e^{C(Vt+L)}$ by the free diagonal bound. On the comparison side centered minors (5) from zero gives $C_R(L+M)$ since $J_2+\sum_{x\ {\rm sites}}e_x^2\le (L+M)^2$. For fixed maximal face degree $d$, the deterministic spectator cost is $C_S\beta^{d/2}$. The absorption is uniform down to zero sources because

$$
 \begin{aligned}
 Vt+L+M
 &\le\max(q^{-2},\sqrt\beta)\left(Vq^2t+\frac{L+M}{\sqrt\beta}\right),\\
 \beta^{d/2}V e^{-\kappa/g^4} e^{C(Vt+L+M)}
            \max(q^{-2},\sqrt\beta)
 &\le \beta^{d/2+1}
 \exp\!\left[-\frac{\kappa\beta^2}{16}+C\beta
      +\frac{CR\beta}{(\log\beta)^2}+Ca\sqrt\beta\right]\longrightarrow0 .
 \end{aligned}
$$

This proves the first two lines of (2). For the third take no external columns and $S=1$. The centered scalar difference is bounded by $C_R J_2$ by the internal estimate and the vanishing first derivative. Integrating uses $\nu(1)\le2$ and $\int P_m\,d\mu_\beta/Z_m=1$. Under the resulting margin $|e^{-\ell(B)} Z_m(B)|\ge Z_m/2$, the same scalar factor cancels between numerator and divisor, giving $2C_{R,S}$. The first two lines remain valid through perturbed zeros.

## The staged proposal

With $B_0=0$, fixed external $M$ and $L$ bounded by a fixed multiple of $\log\beta$, the new hypotheses hold eventually for $R\ge J_2+M^2$. For the vacuum use $R=1$ and omit the external columns. The last line of (2) then costs $C(J_2+L/\sqrt\beta)$, with $\log\beta/\sqrt\beta\le C\beta^{-1/4}$. Choosing the proposal's squared budget small proves (A), and the second line proves (B). For the manuscript's larger example, $\lfloor\beta\rfloor$ sites give $L+M\le(|z|+s)\sqrt\beta$ and $J_2+\sum_{x\ {\rm sites}}e_x^2\le |z|^2+s^2$ for the stated scalar amplitudes $z,s$.

I also checked the proposed proof directly. Its enlarged diagonal envelope commutes with spin factors and has squared trace weight at most $12(L+M)$. Its fourth-power trace is at most $24(J_2+M^2)$. The free geometric kernel has both squared block sums bounded and the correct diagonal. Scaled spectators (4) and Markov at $h=\beta^{-1/4}$ give excluded mass $C(L+M)^p\beta^{-p/4}$ for $p=5/4$. On the retained set the internal weighted inverse $H_1$ has Hilbert–Schmidt norm at most $C\sqrt{J_2}+h$. The trace deviation is at most $h$ by the diagonal contraction. For $\|H_1\|_{\rm op}\le1/2$ the log remainder is at most $C(J_2+h^2)$. For the proposal's local weight $W_1$ and contraction $J$ in $B=W_1 J W_1$, multiplying out verifies the stated Woodbury order $J(1+H_1J)^{-1}$. The two mixed external factors are contractions of the full weighted inverse, giving the bounded exterior Gaussian by localized sources (2). On the excluded event the undivided expansion and Cauchy–Schwarz cost $C_{M,S}e^{CL}(1+L)^{p/2}\beta^{-p/8}$, vanishing for the proposed small logarithmic coefficient. The remaining exceptions are covered above. Cauchy differentiation uses fixed external substitutions on circles satisfying both budgets.

## Reproduction

Run this shell block at the repository root under Python 3.13.2.

```sh
set -e
rev=3952a74f954f151e4837978c42f21895d0cb029b
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev"
git diff-tree --no-commit-id --name-status -r "$rev"
for f in wilson_growing_sources_dec13.md check_wilson_growing_sources_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_growing_sources_dec13.py" | python3 -I -B -
```

```text
3952a74f954f151e4837978c42f21895d0cb029b c320b247687d4df3dd9cb5be5c29038c6d30072b 6105a6901c253298e4f5c42dfecce88ca8d6a68e
A	n1/research/november_majorana_transfer_20261201/check_wilson_growing_sources_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_growing_sources_dec13.md
7011019b62bf853c49965894522b4186cbbb1238
ba319d8bd43107c8c140fe11dc63c66a6012ff40ece69a4ba00b8697312c8335  -
8285aa4caf138c4ecbe0610fbd9bdfa339c9a139
c3ed5cd8dbfd368b1c2032ec10277c48ecfa0259e80a5f2b9371f8b2db56f624  -
Wilson growing sources: 54796 exact checks passed
```

The single JavaScript fence of the staged joint diagnostic ran with `node -` under Node 22.22.0. The Wilson count covers determinant, Woodbury and weighted arithmetic. The overlap count belongs to a separate proposal. Both counts are separate from the Python totals.

```text
{ Wilson: 2112, overlap: 69632, total: 71744 }
```

## Independent exact diagnostic

Run with `python3 -I -B -` and SymPy 1.14.0. The two-site auxiliary calculation uses four slots per site, complex color mixing, a simultaneous complex bulk source, asymmetric path orders and five external tags. It compares direct physical exterior multiplication with recursive compressed Pfaffians. It tests the trace subtraction and detects the incorrect conjugate transpose. In the singular initial and final fixtures, a zero vacuum coexists with two-tag coefficient $-6i$. The final checks cover vanishing weights and summation after deleting the constant.

```python
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import factorial, prod
from sympy import I, Matrix, QQ_I, diag, eye, zeros

counts = Counter()
def check(label, expr):
    if not expr:
        raise AssertionError((label, counts))
    counts[label] += 1

def clean(A):
    return A.applyfunc(lambda z: z.expand())
def g(z):
    return QQ_I.from_sympy(z.expand())
def hs(A):
    return sum((z*z.conjugate()).expand() for z in A)
def skew(A):
    return clean((A-A.T)/2)

# Physical integration by direct exterior multiplication, external tags first.
def integrate(T, *actions):
    m, n = T.cols, T.rows
    coeff = {0: QQ_I.one}
    def insert(i,j,z):
        if not z:
            return
        f = (1<<i) | (1<<j)
        for k,v in list(coeff.items()):
            if k & f:
                continue
            odd = ((k>>i).bit_count()+(k>>j).bit_count())%2
            coeff[k|f] = coeff.get(k|f, QQ_I.zero) + (-v if odd else v)*z
    for i in range(m):
        for j in range(n):
            insert(i,m+j,g(T[j,i]))
    for A in actions:
        for i,j in combinations(range(n),2):
            insert(m+i,m+j,g(A[i,j]))
    return [coeff.get(u | (((1<<n)-1)<<m), QQ_I.zero) for u in range(1<<m)]

# On the compressed side use Laplace recursion instead.
def minors(Y,internal):
    @cache
    def pf(idx):
        if not idx:
            return QQ_I.one
        if len(idx)%2:
            return QQ_I.zero
        return sum(((-1)**(j+1)*g(Y[idx[0],idx[j]])*
                    pf(idx[1:j]+idx[j+1:]) for j in range(1,len(idx))),
                   QQ_I.zero)
    return [pf(tuple(range(internal))+
               tuple(i for i in range(internal,Y.rows) if k>>(i-internal)&1))
            for k in range(1<<(Y.rows-internal))]

P = Matrix([[0,1],[-1,0]])
J = diag(P,P)
C = diag(J,J)
G = diag(2*eye(4),3*eye(4))
G[0:4,4:8] = eye(4)
G[4:8,0:4] = eye(4)
F = G.copy()
F[0:4,4:8] = zeros(4)
F[0:2,6:8] = eye(2)
F[2:4,4:6] = -eye(2)
check("path orders", F*C != -(F*C).T)
v = (1+I)*Matrix([[1,0],[0,1],[I,0],[0,-I]])/2
A = clean(-C*G)
A[0,6],A[6,0] = 1,-1
A[4,3],A[3,4] = 2*I,-2*I
singular = diag(zeros(2),P,2*P,3*P)
B0 = diag(I*eye(4),(1-I)*eye(4))/7
for r,s in product((0,1,2),(0,1)):
    V = diag(v,r*v)
    B1 = clean(-C*V*J*V.T)
    check("color", B1[:2,2:4] != zeros(2) and (C*B1).T == -C*B1)
    check("pair sizes", clean(V.H*V)==diag(1,1,r*r,r*r))
    T = eye(8)[:,[0,1,4,5,7]]*diag(I,1,1,I,1)*s
    T[5,3],T[6,3] = s*(1+I)/2,s*(1-I)/2
    Q = V.row_join(T)
    w = [1+s*s]*4+[r*r+s*s]*4
    check("envelope", clean(diag(*w)-Q*Q.H).is_positive_semidefinite)
    Htr = clean(Q.T*skew(-F*C)*Q)
    ell = (G*B1).trace().expand()/2
    check("transport trace", (J*Htr[:4,:4]).trace().expand()/2 == ell)
    check("wrong transpose", (J*(V.H*skew(-F*C)*V)).trace().expand()/2 != ell)
    plus,minus = (minors(clean(J-k*Htr[:4,:4]),4)[0] for k in (1,-1))
    check("transport derivative", plus-minus == g(2*ell))
    for kind,base in enumerate((A,singular,clean(singular+C*(B0+B1)))):
        bulk = clean(base-C*B0)
        full = clean(bulk-C*B1)
        Dinv = clean(-bulk.inv()*C)
        H = clean(-Q.T*Dinv*C*Q)
        delta = (J*H[:4,:4]).trace().expand()/2-ell
        check("centering", delta == ((Dinv-G)*B1).trace().expand()/2)
        check("trace error", (delta*delta.conjugate()).expand() <=
              (1+r*r)*(hs((Dinv-G)[:4,:4])+r*r*hs((Dinv-G)[4:,4:])))
        if kind==0:
            co = [minors(clean(base-k*C*B0),8)[0] for k in range(-2,3)]
            diff = co[0]-8*co[1]+8*co[3]-co[4]
            check("bulk derivative", diff == co[2]*g(6*(-base.inv()*C*B0).trace()))
        check("skew", H.T == -H and Htr.T == -Htr)
        cost = sum(w[i]*w[j]*hs((Dinv-F)[i:i+1,j:j+1])
                   for i,j in product(range(8),repeat=2))
        check("weighted error", hs(H-Htr)<=cost)
        left = integrate(T,full)
        split = integrate(T,base,-C*B0,-C*B1)
        normal = minors(bulk,8)[0]
        check("bulk", normal != QQ_I.zero)
        right = minors(clean(diag(J,zeros(T.cols))-H),4)
        for a,b,c in zip(left,split,right):
            check("expansion", a==b)
            check("internal extraction", a==normal*c)
        if kind in (1,2) and s:
            out = integrate(T,base) if kind==1 else left
            check("zero vacuum", out[0]==QQ_I.zero and out[3]==g(-6*I))

# Bound the sum of all nonconstant orders by its linear prefactor.
for b in product(range(3),repeat=5):
    M = sum(b)
    for h in range(3):
        ext = sum(prod(z) for z in combinations(b,2*h))
        check("external", ext*factorial(h)**2 <= M**(2*h))
    for i,j in product(range(4),repeat=2):
        n = i+j+1
        num = sum(factorial(n)*i**k*j**l*M**(n-k-l)//
                  (factorial(k)*factorial(l)*factorial(n-k-l))
                  for k in range(n+1) for l in range(n-k+1))
        check("exception", num==(i+j+M)**n and
              num<=n*(i+j+M)*(i+j+M)**(n-1))
print(dict(counts))
print("Independent exact checks", sum(counts.values()))
```

```text
{'path orders': 1, 'color': 6, 'pair sizes': 6, 'envelope': 6, 'transport trace': 6, 'wrong transpose': 6, 'transport derivative': 6, 'centering': 18, 'trace error': 18, 'bulk derivative': 6, 'skew': 18, 'weighted error': 18, 'bulk': 18, 'expansion': 576, 'internal extraction': 576, 'zero vacuum': 6, 'external': 729, 'exception': 3888}
Independent exact checks 5908
```

The 54,796 submitted and 5,908 independent Python checks total 60,704. These finite calculations supplement the analytic argument. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
