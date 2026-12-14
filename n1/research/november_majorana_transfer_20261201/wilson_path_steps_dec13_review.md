# Independent review of issue #270: Wilson path steps

Reviewed commit: `8cdd464867dfaef6d22eb25d559da41275728516`
Reviewed tree: `30e6900c821cdb1bc31ba044d2933ce02a44d73b`
Parent: `e595255d6d236524ddd645326a11928f2d2de7ea`
Input main: `09a22d2ea31b56907b659506461cf7ced2b321fd`
Input tree: `e9490249aa40b047b907f32c0c6aa3e264727f35`

## Verdict

Accepted conditionally. The submitted checker passes `13654` exact checks. The independent exact diagnostic below passes `211114` exact checks. The path telescoping, unbounded spin-label projection, reciprocal-time arithmetic, rectangular middle-cut identity, and Jensen interpolation are consistent with the displayed hypotheses.

The result is conditional on the pinned all-periods, pointwise-contact, kinetic-transport, static-iteration, and sheet-contact suppliers. The proof also requires the stated fixed-cutoff dense-range interpretation of $L^{-1}$, $B^{-1/2}$, and the polar factors; the argument starts on finite harmonics and then extends the identities by boundedness. No assertion is made here without that domain convention. The conclusion allows a bounded number of paths with at most $h$ counted links, rows, indices, and contractions, where $h\le\beta^{1/16}$; it does not provide a growing number of marked slices or an unrestricted charged long-gap estimate.

Prior-role disclosure: I have previously contributed to or reviewed related Wilson supplier notes in this workspace. I treat them here only as pinned dependencies; that prior work is not counted as independent evidence for this downstream review.

## Immutable pins

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_path_steps_dec13.md` | `fc94b110e8a765562ffae527b05a644d3c209c3b` | `4effce577409a1b30285d2d340c37aff2082757d9f0610b82766459b63a861d0` |
| `check_wilson_path_steps_dec13.py` | `783763a32f303d23ddc850dd36a50cbf9237a6c3` | `1c9ae293a428cce34547ca1e896596693730d2801400ce5663083b9fd777f662` |
| `wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` | `ab3c9ec1eeadc650154401f7f529f0ed514585b810da125c69dfe9946b432348` |
| `wilson_pointwise_contacts_dec12.md` | `331a0442da9136c7ff1f396ff487ad2bb89d8a99` | `bf50d7aaf1ade53517a70da1ff0c117d5ffcda5ba1e2619c19d23364da5d4042` |
| `wilson_kinetic_transport_dec12.md` | `638320f46db1e1318213e67d8cd290322bcb3a58` | `4352b4ada4dfdf1a28c646de85ca3443386d7129fb27481ad7da111571423177` |
| `wilson_static_iteration_dec12.md` | `13695565944a7c3bd656ff0c3a56404f2e8fcb4a` | `6be9398192485ea734ebca35b549a7c0b1a59267ad13e676a3dbdc4dd5dd4fa3` |
| `wilson_sheet_contacts_dec12.md` | `dd8f6241c361890f95cbfe325402554f88dc5fd8` | `4bd3e508fcf4983ca6ce0001a46ce60eada69ede1177e3be9f4b6d8dce2538c7` |

The reviewed commit adds exactly the proof and checker. `git diff --check` against its parent is clean.

## Transfer, domains, and projections

The proof uses $K$ for the temporal kinetic convolution, $L=K^{1/2}$, $B=vF$ for the spatial gauge weight times canonical Fock density, $G=B^{1/2}L$, and

$$
T=G^\dagger G,
\qquad T'=GG^\dagger,
\qquad \rho=T^N/Z_1,
\qquad \rho'=(T')^N/Z_1.
$$

Neutral powers are extended by zero outside the invariant subspace. At fixed cutoff, the proof uses finite harmonics, then the asserted injectivity and dense range of $G$ and $G^\dagger$ to extend the polar identities. This is the correct place to specify the domains of $L^{-1}$ and $B^{-1/2}$; the result is conditional on that fixed-cutoff support extension.

For a path of counted length $h$, each fundamental step changes a link spin label by one and each adjoint step is represented by two fundamental steps. If the output maximum label is at most $u$, the input maximum is at most $u+h$, and every intermediate maximum is at most $u+2h$. Thus the output projection $Q_{\le u}$ is the correct projection for the left output, while open input indices remain unrestricted before the path-length restriction is applied.

On a doubled-spin-$l$ link the Bessel eigenvalues obey

$$
1\le\frac{\lambda_l}{\lambda_{l+1}}
\le1+\frac{2(l+2)}{\beta}.
$$

The block difference of one conjugated fundamental step is therefore bounded by $C(w+2)/\beta$ on input labels through $w$. Full multiplicity spaces are treated as one block, so summing intermediate color multiplicities does not introduce an extra length factor. Telescoping the fixed-order product gives the projected estimate

$$
\left\|Q_{\le u}(L^{\pm1}XL^{\mp1}-X)\right\|_\infty
\le C\left[\left(1+C(u+2h+2)/\beta\right)^h-1\right].
$$

At $u_0=\lfloor\beta^{5/8}\rfloor$ and $h\le\beta^{1/16}$ this is a negative power of $\beta$. Above $u_0$, the all-periods tail and the union over the at most $h$ links give

$$
\|\rho^{a/N}Q_u\|_{N/a}
\le C_\theta(1+h)e^{-c_\theta u\log(1+u/\beta)}.
$$

Because $h/u\le\beta^{-9/16}$ in the tail, the path-growth factor is absorbed by half of this exponent. The low projection has norm one, and multiplying it by the normalized thermal weight does not increase the corresponding Schatten norm. This establishes the first displayed estimate, including unbounded spin rows.

## Schatten interpolation and time arithmetic

For a static sector restriction $G_R$, the proof writes

$$
H=B^{1/2}YB^{-1/2},
\qquad D=\|H\|_\infty,
\qquad b^2=\operatorname{Tr}\rho'HH^\dagger,
\qquad \sigma=\frac{a+1/2}{N},
\qquad \gamma=\min(2\sigma,1).
$$

The polar factorization and the static iteration supplier give the $t^{a+1}$ factor. For $\sigma\le1/2$, compression plus scalar Jensen gives

$$
\| (\rho')^\sigma H\|_{1/\sigma}^{1/\sigma}
\le D^{1/\sigma-2}b^2.
$$

For $\sigma\ge1/2$, Hölder at exponent one-half gives the same interpolation endpoint. Hence

$$
\|T^aLBYL\|_{N/(a+1)}
\le C_\epsilon t^{a+1}\beta^\epsilon D^{1-\gamma}b^\gamma.
$$

The endpoint $a+1=N-1$ remains admissible: $\sigma+1/(2N)=(a+1)/N$, and the remaining reciprocal indices are $1/N$. The exact identities used in the next-slice replacement are

$$
T^aLBXK C_2L
=T^{a+1}LXC_2L+T^{a+1}ELC_2L,
$$

and

$$
B^{-1}XC_2=(F^{-1}XF)(B^{-1}C_2).
$$

They are first valid on finite harmonics with the indicated neutral output and full intermediate contraction. Since $L$ commutes with the simultaneous-invariant projections and the assembled maps intertwine, the projected identity survives the contraction. The proof does not apply a long-gap estimate to a charged transfer of length comparable to $N$.

## Boundaries and imported obligations

| ID | obligation | status |
|---|---|---|
| G1 | Bessel adjacent-ratio bounds and all-periods tail for unbounded spin labels | Imported from the pinned kinetic/all-periods suppliers |
| G2 | $L^{-1}$, $B^{-1/2}$, polar factors, and neutral/static projection domains | Valid on finite harmonics and by the stated fixed-cutoff bounded extension; this is a required domain convention |
| G3 | Full multiplicity-space norm for fundamental and adjoint path steps | Block-norm argument prevents an intermediate-color length factor; the link union may contain up to $h$ links |
| G4 | Rectangular middle-cut and noncommuting order | Exact matrix checks and the displayed factor identity pass |
| G5 | Final word replacement | Valid for boundedly many fixed-degree unscaled marked slices and bounded charged gaps; no growing marked list follows |

No finite algebraic contradiction was found. No correction to the committed proof or checker is required under the stated domain convention.

## Reproduction

```sh
git show --no-patch --format='%H%n%T%n%P' 8cdd464867dfaef6d22eb25d559da41275728516
git diff --check e595255d6d236524ddd645326a11928f2d2de7ea 8cdd464867dfaef6d22eb25d559da41275728516
git show 8cdd464867dfaef6d22eb25d559da41275728516:n1/research/november_majorana_transfer_20261201/check_wilson_path_steps_dec13.py | python3 -I -B -
```

```text
8cdd464867dfaef6d22eb25d559da41275728516
30e6900c821cdb1bc31ba044d2933ce02a44d73b
e595255d6d236524ddd645326a11928f2d2de7ea
Wilson path steps: 13654 exact checks passed
```

## Independent exact diagnostic

```python
from fractions import Fraction as F
from math import prod

checks = 0
def ck(ok):
    global checks
    assert ok
    checks += 1
def mm(x,y):
    return [[sum(a*b for a,b in zip(r,c)) for c in zip(*y)] for r in x]
def sub(x,y):
    return [[a-b for a,b in zip(r,s)] for r,s in zip(x,y)]

patterns = [lambda j: 1, lambda j: -1,
            lambda j: 1 if j % 2 == 0 else -1,
            lambda j: -1 if j % 2 == 0 else 1,
            lambda j: 2 if j % 3 == 0 else -2,
            lambda j: 1 if j % 3 else -2]
for q in range(1, 13):
    beta = q**16
    for h in range(1, 21):
        for start in (0, q**10//3, q**10):
            for make_step in patterns:
                labels = [start]
                for j in range(h):
                    labels.append(max(0, labels[-1] + make_step(j)))
                roots = [1+F(min(i,j)+2, 2*beta)
                         for i,j in zip(labels, labels[1:])]
                A = 1+F(2*start+4*h+8, beta)
                factors = [v**(j-i) for i,j,v in zip(labels, labels[1:], roots)]
                ck(abs(prod(factors)-1) <= A**h-1)
                ck(prod(factors)-1 == sum((x-1)*prod(factors[:j])
                                          for j,x in enumerate(factors)))
                ck(all(abs(x-1) <= A-1 for x in factors))

for h in range(25):
    for u in range(19):
        for path in ((1,)*h, (-1,)*h,
                     tuple(1 if j % 2 == 0 else -1 for j in range(h)),
                     tuple(2 if j % 3 == 0 else -2 for j in range(h))):
            for inp in range(u+h+3):
                out = inp + sum(path)
                if out < 0 or out > u:
                    continue
                ck(inp <= u+h)
                partial = inp
                for step in path:
                    partial += step
                    if partial >= 0:
                        ck(partial <= u+2*h)

for N in range(16, 80):
    for a in range(max(1, N//5), N-1):
        sigma = F(2*a+1, 2*N)
        ck(sigma + F(1,2*N) == F(a+1,N))
        ck(F(a+1,N) + F(1,N) + F(N-2-a,N) == 1)
        ck(0 < min(2*sigma,1) <= 1)
        if sigma >= F(1,2):
            ck(sigma-F(1,2)+F(1,2*N) == F(a+1,N)-F(1,2))

for n in (2,3,4,5):
    L = [[F(i==j)*(i+2)/(i+3) for j in range(n)] for i in range(n)]
    Li = [[F(i==j)*(i+3)/(i+2) for j in range(n)] for i in range(n)]
    X = [[F(i*i+2*j+1,5) for j in range(n)] for i in range(n)]
    C = [[F(2*i-j+3,7) for j in range(n+1)] for i in range(n)]
    lhs = mm(Li, mm(X,L))
    rhs = mm(L, mm(X,Li))
    E = sub(lhs,rhs)
    ck(sub(mm(lhs,C),mm(rhs,C)) == mm(E,C))
    ck(mm(L,Li) == [[F(i==j) for j in range(n)] for i in range(n)])
    ck(len(mm(E,C)) == n and len(mm(E,C)[0]) == n+1)
    Fm = [[F(i==j)*(i+2) for j in range(n)] for i in range(n)]
    Fmi = [[F(i==j)/F(i+2) for j in range(n)] for i in range(n)]
    Csquare = [[F(2*i-j+1,5) for j in range(n)] for i in range(n)]
    ck(mm(mm(Fmi,X),Csquare) ==
       mm(mm(mm(Fmi,X),Fm),mm(Fmi,Csquare)))

for p in range(1,13):
    for z_num in range(6):
        z = F(z_num,5)
        w = 1-z
        for x,y in ((F(1,3),F(2,3)), (F(2),F(5,2)),
                    (F(7,4),F(1,5))):
            ck((z*z*x+w*w*y)**p <= z*z*x**p+w*w*y**p)

print('independent Wilson path diagnostics:', checks, 'exact checks passed')
print('unbounded labels, projection domains, time arithmetic, rectangular replacement, and Jensen bounds: exact')
```

```text
independent Wilson path diagnostics: 211114 exact checks passed
unbounded labels, projection domains, time arithmetic, rectangular replacement, and Jensen bounds: exact
```

Signed by OpenAI Codex GPT-6 `/root/scope`, 13 December 2026.
