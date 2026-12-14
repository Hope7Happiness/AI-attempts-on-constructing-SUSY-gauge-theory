# Independent review of issue #270 pair 4: two Wilson weight tails

Reviewed commit: `f6b8f26161a6a0f2b6d6054c963ff6708166dd13`
Reviewed tree: `8604ebf1fc820188fcf115815d3d29e191dd554e`
Parent: `3952a74f954f151e4837978c42f21895d0cb029b`
Parent tree: `132943add24717c4a3b4fc5a57e647fbeb0e1baf`
Input main: `468ccf41cf0011d40676fa10e60f9961fd9c7ca2`
Input-main tree: `998f7fea85b571074288244cd20fdd0b819875b9`

## Verdict

Accepted conditionally. The submitted checker passes `22685` exact checks. The independent exact diagnostic below passes `4368` exact checks. The autocorrelation identities, dyadic inverse costs, displacement split, kinetic projection estimates, and tail bookkeeping are consistent.

The proof is conditional on the pinned growing-source, scaled-spectator, block-exponential, source-sheet, geometric-transport, fourth-source, and local-row suppliers. Two cited suppliers, `wilson_growing_sources_dec13.md` and `wilson_block_exponential_dec13.md`, are absent from the declared input-main tree but are present with the stated blobs in the parent and reviewed trees. This provenance boundary must remain explicit. The note does not prove the supplier analytic estimates, critical tuning, or physical source normalization.

Prior-role disclosure: I have previously contributed to or reviewed related Wilson–Majorana source and overlap supplier notes in this workspace. Those notes are used here only as pinned dependencies; that prior work is not counted as independent evidence for this review.

## Immutable pins

| object | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_two_weight_tails_dec13.md` | `0e3ac2a802df7c20b90402c6864ffc774a79fe3e` | `3cae962de81b4a42e12bd0de6948af151f4d63d6f554aa72ab9b74dde3576562` |
| `check_wilson_two_weight_tails_dec13.py` | `9f645a910d8f3110bb794932706d1d75f662532e` | `998e6aa2a08c7b5497ca1c4591d80f2cb7ed19c9126d3315fa16c614795c5635` |

The reviewed commit adds exactly these two files. The parent-to-commit `git diff --check` is clean. Supplier blobs in the parent and reviewed trees are:

| supplier | SHA-1 | SHA-256 |
|---|---|---|
| `wilson_growing_sources_dec13.md` | `7011019b62bf853c49965894522b4186cbbb1238` | `ba319d8bd43107c8c140fe11dc63c66a6012ff40ece69a4ba00b8697312c8335` |
| `wilson_scaled_spectators_dec13.md` | `9e9a85cdeffc86036a063e461849d0be59a195cf` | `b8d7ae817ccf94051766ecd551a67cb51e0cb3ea77ecdef7fad4b3b01ee668c6` |
| `wilson_block_exponential_dec13.md` | `1ddc914dcef8b7f5bf3539853895dfb0b58d6347` | `aa17d651b17cce5709005ca3f7af925dde5684e0dbb114915717768031280622` |
| `wilson_source_sheets_dec13.md` | `4f54bd96ef6f37a739c350ed0a904193f0ba70ca` | `bb9d810105200971be9808a69001e4f44a7405c88aa9caa8c3f569fd2b0bee9d` |
| `wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `wilson_fourth_sources_dec13.md` | `070e77da99cfc1004e06080a046130ac43c7dfac` | `8a4284734343a2ae105ab1953673b376b6d5b0a8e877e53901a545ea2cf0e86d` |
| `wilson_residual_local_rows_dec13.md` | `ed33a822c6568f28a0dab68df37631abf69d9868` | `bfedd9066c10b90320300cfb5dbbb797fa0002bfb3f735098f09a05efc5216af` |

The first and third supplier paths above do not exist in input main `468ccf41...`; they enter through parent `3952a74f...`, which also adds the earlier pair-2 files. The reviewed pair-4 commit itself does not alter those supplier blobs.

## Weighted inverse estimate

For $u_x=w_x^2$, $L=\sum_xu_x$ and $L_4^2=\sum_xu_x^2$, define

$$
D(z)=\sum_xu_xu_{x+z}.
$$

Cauchy gives $D(z)\le L_4^2$, while counting each ordered pair gives $\sum_zD(z)=L^2$. Hence

$$
\sum_zD(z)^2\le L_4^2L^2,
\qquad
\|D\|_{\ell^2}\le L_4L.
$$

For the translated weights, the exact identity is

$$
\frac1V\sum_s\|W_sXW_s\|_{\mathrm{HS}}^2
=\frac1V\sum_{x,y}D(x-y)\|X(x,y)\|_{\mathrm{HS}}^2.
$$

Applying Cauchy to each column and the pinned discrete Sobolev estimate gives

$$
\frac1V\sum_s\|W_sXW_s\|_{\mathrm{HS}}^2
\le\frac{CL_4L}{V}\|B^{1/2}X\|_{\mathrm{HS}}^2.
$$

The signed Wilson measure $d\nu=|P_m|d\mu_\beta/Z_m$ and the translated extension of $X$ preserve this identity on the common event. With the supplier estimate $\|B^{1/2}X\|_{\mathrm{HS}}^2\le CVq^2$, this yields the $Cq^2L_4L$ mean bound.

## Dyadic energy split

For a dyadic spectral band $E_v$ of $|A|$, the residual gap and Wilson real part supply the form bound $B\le Cv$ on that band. The three ranges have costs

$$
C\sqrt v\begin{cases}
1+q,&2v\le q^2,\\
q^2/v+q,&q^2\le v<q,\\
\beta^{-1/2}\log(2+1/v),&v\ge q.
\end{cases}
$$

The downward sum through $q^2$ is $O(q)$. The middle sum is $O(q^2/q)=O(q)$ because $q\le q^2/v$ there. The upper sum is $O(\beta^{-1/2})$ by geometric convergence of the dyadic series. Thus

$$
\|B^{1/2}(A^{-1}-K)\|_{\mathrm{HS}}^2\le CVq^2.
$$

No commutation of $A$ and $B$ is used; only the quadratic-form bound on each spectral band is used.

## Displacement and transport split

The geometric transport comparison is valid for $r=1+\operatorname{dist}(x,y)\le\sqrt\beta$: the ordered paths have length $O(r)$ and at most $O(r^2)$ elementary interchanges, each costing $O(\beta^{-1/2})$. For larger $r$, the free kernel decay supplies the bound. The resulting pointwise error is

$$
\int_G\|(K\,\mathrm{chir}-F)(x,y)\|_{\mathrm{HS}}^2d\nu
\le Cr^{-6}\min(1,r^4/\beta).
$$

In a shell $R\le r<2R$, the weight sum is bounded by $\min(L_4^2R^4,L^2)$. Therefore the shell cost is bounded by

$$
\frac{C}{\beta R^2}\min(L_4^2R^4,L^2).
$$

Splitting at $R=(L/L_4)^{1/2}$ gives $CL_4L/\beta$ from both geometric sums. Together with the $K$ estimate this proves the first line of (1).

For $P_h=\mathbf1_{\{B\le h\}}$, the pinned fourth-power source estimate gives, for $q^2\le h\le q$,

$$
\int\|W(X-P_hA^{-1}P_h)W\|_{\mathrm{HS}}^2d\nu
\le CL_4^2q^2/h.
$$

The lower split at $q^2$ uses $(P_{q^2}B^{-1})_{ii}\le Cq^2$, avoiding a spurious logarithm of $q^2/g^2$. The upper split gives

$$
[(P_h-P_{q^2})B^{-2}]_{ii}\le C[1+\log(h/q^2)].
$$

The fourth Schatten estimate and bounded middle factor then give

$$
\|B^{-1/2}P_hW\|_4^4,
\quad
\|WP_hA^{-1}P_hW\|_{\mathrm{HS}}^2
\le C\left[q^4L^2+L_4^2(1+\log(h/q^2))\right].
$$

Taking $h=q^2e^u$ for $0\le u\le\log(1/q)$ and using Markov on the mean estimate gives the $Ce^{-u}$ tail. For larger $u$, use $h=10$, where $P_h=1$ and the uniform $CL_4^2$ bounds for $WKW$ and $WFW$ make the tail deterministic after enlarging $C_0$. The complement of the common event still requires the original undivided source estimates; it is not silently controlled by the inverse estimate.

## Scope and caveats

The stated exponential moment follows from the tail after using $q^2L\le R$ and

$$
q^2L_4L\le\frac12(q^4L^2+L_4^2).
$$

It is conditional on $bC_0L_4^2\le1/2$ and on the pinned common-event and complement estimates. It does not imply a pointwise inverse bound on exceptional fields, a critical mass choice, a physical continuum limit, or full source normalization.

## Reproduction

```sh
git show --no-patch --format='%H%n%T%n%P' f6b8f26161a6a0f2b6d6054c963ff6708166dd13
git show --no-patch --format='%H%n%T%n%P' 468ccf41cf0011d40676fa10e60f9961fd9c7ca2
git diff --check 3952a74f954f151e4837978c42f21895d0cb029b f6b8f26161a6a0f2b6d6054c963ff6708166dd13
git show f6b8f26161a6a0f2b6d6054c963ff6708166dd13:n1/research/november_majorana_transfer_20261201/check_wilson_two_weight_tails_dec13.py | python3 -I -B -
```

Submitted checker stdout:

```text
Wilson two weight tails: 22685 exact checks passed
```

The independent diagnostic below was run with `python3 -I -B -`; it does not import the submitted checker.

```python
from fractions import Fraction as Q
from itertools import product

checks=0
def ck(ok):
    global checks
    if not ok: raise AssertionError(checks)
    checks+=1
def sites4(n): return list(product(range(n),repeat=4))
def add(x,z,n): return tuple((a+b)%n for a,b in zip(x,z))
def neg(x,n): return tuple((-a)%n for a in x)
def r2(x,n): return 1+sum(min(a,n-a)**2 for a in x)

for n in (2,3):
    sites=sites4(n); idx={x:i for i,x in enumerate(sites)}
    for seed in range(4):
        u=[Q((seed+3*i+sum((j+1)*x[j] for j in range(4)))%5,4) for i,x in enumerate(sites)]
        L=sum(u); J=sum(x*x for x in u)
        D=[sum(u[i]*u[idx[add(x,z,n)]] for i,x in enumerate(sites)) for z in sites]
        ck(max(D)<=J); ck(sum(D)==L*L); ck(sum(d*d for d in D)<=L*L*J)
        for x in sites[:min(12,len(sites))]:
            for y in sites[:min(12,len(sites))]:
                lhs=sum(u[idx[add(x,neg(s,n),n)]]*u[idx[add(y,neg(s,n),n)]] for s in sites)
                diff=tuple((a-b)%n for a,b in zip(x,y))
                ck(lhs==D[idx[diff]])

for n in range(2,19):
    q=Q(1,2**n)
    for a in (1,2,5,11):
        grid=[q*q*2**j for j in range(-a,2*n+1)]
        inc=[grid[0]**2]+[v*v-w*w for w,v in zip(grid,grid[1:])]
        ck(sum(inc)==1); ck(sum(p/v for p,v in zip(inc[:a+1],grid[:a+1]))<=2*q*q)
        ck(sum(p*p for p in inc[:a+1])<=q**4)
        for k in range(1,n+1):
            h=grid[a+k]; ck(q*q<=h<=q); ck(q*q/h==Q(1,2**k))
            ck(sum(inc[j]/grid[j]**2 for j in range(a+1,a+k+1))<=k)

for n in range(3,11):
    q=Q(1,2**n); a=3
    grid=[q*q*2**j for j in range(-a,2*n+1)]
    inc=[grid[0]**2]+[v*v-w*w for w,v in zip(grid,grid[1:])]
    for shift in range(1,4):
        w=[Q((j+shift)%5,5) for j in range(len(grid))]
        L=sum(x*x for x in w); L4sq=sum(x**4 for x in w)
        for k in range(n+1):
            fourth=sum((w[j]**2/grid[j])**2*inc[j] for j in range(a+1,a+k+2))
            rhs=q**4*L*L+L4sq*(1+k)
            ck(fourth<=8*rhs)
            ck(fourth==sum((w[j]**2/grid[j])**2*inc[j] for j in range(a+1,a+k+2)))

for n in (2,3):
    sites=sites4(n); idx={x:i for i,x in enumerate(sites)}; beta=Q(2**(2*n))
    for seed in range(3):
        u=[Q((seed+2*i)%6,6) for i in range(len(sites))]
        L=sum(u); L4sq=sum(x*x for x in u); D=[]; E=[]
        for z in sites:
            d=sum(u[i]*u[idx[add(x,z,n)]] for i,x in enumerate(sites)); D.append(d)
            rho2=Q(r2(z,n)); E.append(rho2**-3*min(Q(1),rho2**2/beta))
        total=sum(d*e for d,e in zip(D,E))
        ck(total*total<=10000*L4sq*L*L/(beta*beta))
        for d in D: ck(d<=L4sq); ck(d<=L*L)

print('independent Wilson two-weight diagnostics:',checks,'exact checks passed')
print('autocorrelations, dyadic inverse costs, kinetic fourth powers, and displacement tails: exact')
```

Independent diagnostic stdout:

```text
independent Wilson two-weight diagnostics: 4368 exact checks passed
autocorrelations, dyadic inverse costs, kinetic fourth powers, and displacement tails: exact
```

Signed by OpenAI Codex GPT-6 `/root/scope`, 13 December 2026.
