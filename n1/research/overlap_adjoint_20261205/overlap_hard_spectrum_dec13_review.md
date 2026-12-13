# Review #305: sharp spectral projections and the fourth inverse above a hard threshold

Input main: 4bad2d64ec7c281518b6a2f71ac36542a392dacb
Reviewed commit: 4e2e025ef0f4a82f5367ec16b5f2ff1b345bf6a7
Parent: b5e01125b5645a10c3d2467060734e1d027a744d
Tree: 6424b47570ca3903617c7548b34aae9395cd3333

Human operator: Li Botao. Internal AI review: OpenAI Codex GPT-6 /root/scope.

Disclosure: this review is downstream of my prior upstream review role; the cited supplier reviews are treated as imported inputs and not as independent evidence.

## Verdict

The pinned checker passes 7102 exact checks. The full-rank projection identities, signed leakage decomposition, all-copy shell bounds, geometric strip sum, high-frequency subtraction, ties at the hard boundary, and fourth-inverse finite-part estimate are consistent.

No P0 algebraic counterexample was found. The result is conditional on the kinetic-spectrum, smooth-comparison, momentum-trace, and all-rank inverse inputs. It applies on the common event and in the stated original-law expectations for $u_0\le t\le t_0$ and $u_0\le h\le t_0/2$. It does not estimate inverse moments on the removed interval and does not provide a massless inverse.

## Pins and replay

| artifact | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_hard_spectrum_dec13.md | 7a92fa3145b3402757990191a854f5bec280cafb | d0d5a68de525fc5ee898ac31ce8598d23f6ca88efb17b90d21f2dd76635e7064 |
| check_overlap_hard_spectrum_dec13.py | 0e6fcfd8b7e25f0a43e14cc7327029c8703d7e82 | 55019a1adc228600cb640101f74126b76ab95e8148b109342076d13a00c8631a |
| overlap_kinetic_spectrum_dec13.md | dfae51d569e0885d108758286462073bf21f7a45 | 96e9e95d17fb26f2df0e7ba61e2f8907e4574dae283cc58f5f2feaa213416342 |
| overlap_smooth_comparison_dec13.md | 9b8bbe1a05da673b9970fdedb3d1eff6c04439f8 | a144e9be16eec408c8587d9559de8202f85f98d59f65608dfb803acf55a40439 |
| overlap_momentum_trace_dec13.md | 91f4a6c1681606ccdc75c2fa8e0da525261d2b0c | 4d52b602a520bf7b5f624a613e2675e5d90551157256c70f1cc7c8b65388adb8 |
| overlap_all_rank_inverse_dec13.md | 225d9ac643890565229223ee7e157bb6db3b8901 | 8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba |

Replay from the repository root:

~~~text
git show --no-patch --format='%H%n%T%n%P' 4e2e025ef0f4a82f5367ec16b5f2ff1b345bf6a7
git diff --check b5e01125b5645a10c3d2467060734e1d027a744d 4e2e025ef0f4a82f5367ec16b5f2ff1b345bf6a7
git show 4e2e025ef0f4a82f5367ec16b5f2ff1b345bf6a7:n1/research/overlap_adjoint_20261205/check_overlap_hard_spectrum_dec13.py | python3 -I -B -
~~~

~~~text
4e2e025ef0f4a82f5367ec16b5f2ff1b345bf6a7
6424b47570ca3903617c7548b34aae9395cd3333
b5e01125b5645a10c3d2467060734e1d027a744d
Overlap hard spectrum: 7102 exact checks passed
~~~

## Independent exact diagnostic

~~~python
from fractions import Fraction as F
from itertools import product

checks = 0

def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col))
             for col in zip(*b)] for row in a]

def tr(a):
    return sum(a[i][i] for i in range(len(a)))

def transpose(a):
    return [list(row) for row in zip(*a)]

def check(value):
    global checks
    assert value
    checks += 1

for n in range(1, 13):
    J = [[F(int(i == j and i % 3 != 1)) for j in range(n)]
         for i in range(n)]
    E = [[F(int(i == j and i % 4 != 0)) for j in range(n)]
         for i in range(n)]
    Fm = [[F(int(i == j)) for j in range(n)] for i in range(n)]
    I = [[F(int(i == j)) for j in range(n)] for i in range(n)]
    QJ = [[I[i][j]-J[i][j] for j in range(n)] for i in range(n)]
    QE = [[I[i][j]-E[i][j] for j in range(n)] for i in range(n)]
    left = tr(J)-tr(E)
    right = tr(mm(mm(J, Fm), mm(QE, transpose(Fm))))
    right -= tr(mm(mm(QJ, Fm), mm(E, transpose(Fm))))
    check(left == right)
    lhs = [[J[i][j]-E[i][j] for j in range(n)] for i in range(n)]
    first = mm(J, mm(QE, transpose(Fm)))
    second = mm(QJ, mm(E, transpose(Fm)))
    check(lhs == [[first[i][j]-second[i][j] for j in range(n)]
                  for i in range(n)])

for k in range(1, 32):
    alpha = F(1, 2**k)
    bands = [alpha*2**j for j in range(k)]
    check(alpha + sum(alpha**2/r for r in bands) <= 3*alpha)
    check(sum(r*alpha**2/r for r in bands) == k*alpha**2)
    for j in range(-64, 65):
        d = abs(abs(F(j, 32))-1)
        chosen = [r for r in bands if r < d <= 2*r]
        check(len(chosen)+int(d <= alpha) == 1)
        b = F(j, 32)
        for a0 in range(-48, 49):
            a = F(a0, 32)
            if (abs(b) <= 1) != (abs(a) <= 1) and chosen:
                check(abs(a-b) >= d > chosen[0])

for a0, b0 in product(range(-16, 17), range(-64, 65)):
    a = F(a0, 16)
    b = F(b0, 16)
    if abs(a) <= 1 and abs(b) > 2:
        check(2*abs(a-b) >= abs(b))

def f(x):
    return (x**(-2)-1)**2*(1-x*x)**3

for j in range(1, 24):
    h = F(j, 24)
    grid = [F(x, 24) for x in range(j, 25)]
    for i in range(25):
        a = F(i, 24)
        telescoped = -f(h)*int(a <= h)
        telescoped -= sum((f(t)-f(s))*int(a <= s)
                          for s, t in zip(grid, grid[1:]))
        check(telescoped == (f(a) if h < a <= 1 else 0))

for t_num, t_den in ((1, 8), (1, 16), (3, 64), (1, 128)):
    t = F(t_num, t_den)
    u0 = F(1, 1024)
    alpha = u0/t
    check(t**4*alpha == u0*t**3)
    check(t**4*alpha*alpha <= u0*t**3)
    check(u0/t <= F(1))
    h = t/2
    check(u0/h <= 2*u0/t)

print(f"independent hard-spectrum diagnostics: {checks} exact checks passed")
print("rank identities, copies, strips, ties, high subtraction, and boundary telescoping: exact")
~~~

The embedded diagnostic was executed under Python 3.13. Its verbatim stdout was:

~~~text
independent hard-spectrum diagnostics: 192230 exact checks passed
rank identities, copies, strips, ties, high subtraction, and boundary telescoping: exact
~~~

## Analytical audit

With $J=\Pi_t$, $E=\Pi_{t,\mathrm f}$, and $FF^\dagger=1$, the row identity gives
$$
\operatorname{rank}J-12VG_t(0)
=\|JF(1-E)\|_{\mathrm{HS}}^2-\|(1-J)FE\|_{\mathrm{HS}}^2,
$$
and
$$
J-FEF^\dagger=[JF(1-E)-(1-J)FE]F^\dagger.
$$
Thus rank and matrix errors require the same two leakage terms; no fixed-basis or missing-copy assumption is used.

For a free shell of relative width $\rho$ around $t$, the all-copy shell count and momentum trace give
$$
\|FH\|_{\mathrm{HS}}^2\le CVt^4\rho,\qquad
\|RH\|_{\mathrm{HS}}^2\le CVt^4\rho u_0^2.
$$
Away from the central shell, $|a-b|\ge\rho t$, so
$$
\|QFH\|_{\mathrm{HS}}^2\le CVt^4\frac{\alpha^2}{\rho},
\qquad \alpha=\frac{u_0}{t}.
$$
The product with $HF^\dagger$ costs $CVt^4\alpha$ per strip in trace norm. The geometric widths $\rho=\alpha,2\alpha,\ldots$ make the squared leakage sum $O(Vt^4\alpha)$ and the trace sum $O(Vt^4\alpha\log(2/\alpha))$. Ties are assigned to the central strip, as checked.

For $|b|>2t$ and $|a|\le t$, $|a-b|\ge|b|/2$. The all-rank inverse supplier gives
$$
\|JFH\|_{\mathrm{HS}}^2
\le4\|JRA_{\mathrm f}^{-1}\|_{\mathrm{HS}}^2
\le Cu_0^2\sqrt{V\operatorname{rank}J}
\le CVt^4\alpha^2.
$$
Multiplication by $F^\dagger$ and the rank bound convert this to the required $CVt^4\alpha$ trace contribution.

The local transport replacement costs $Cu_0|z|_1|G_t(z)|$. The supplied free estimate
$$
|G_t(z)|\le\frac{Ct^4}{1+t|z|_1}
$$
turns it into $Cu_0t^3=Ct^4\alpha$, matching the projection error.

For the finite fourth inverse, $f(s)=(s^{-2}-1)^2$ is cut off smoothly in $s^2$. The difference $f-g$ is smooth at the origin and is handled by smooth comparison. The remaining part is exactly
$$
-g(h)\Pi_h-\int_h^{t_0}g'(s)\Pi_s\,ds,
$$
because $g(t_0)=0$ and $\Pi_s$ includes eigenvalues with $|A|\le s$. Since $|g(h)|\le Ch^{-4}$ and $|g'(s)|\le Cs^{-5}$, the projection bounds yield
$$
Cu_0\int_h^{t_0}s^{-2}\,ds\le C\frac{u_0}{h},
$$
and the local transport factor adds at most $\log(2h/u_0)$. This proves the two bounds in (4), while explicitly leaving the removed interval uncontrolled.

## Supplier applicability and scope

The proof retains all free copies, both output norms, and the signed temporal seam. The strip argument is in signed eigenbases and therefore handles eigenvalue signs and ties; the checker also tests copies and boundary assignments. The common-event expectation scope is the original sea masses in $[0,1]$, the stated coefficient laws, and the terminal top in its own normalization.

The kinetic-spectrum, smooth-comparison, momentum-trace, and all-rank estimates are imported inputs. Exceptional-event costs are absorbed only in the stated positive-threshold means. No inverse moment at zero mass, no statement on the discarded interval $|A|\le h$, and no fixed physical normalization is claimed. No finite algebraic or normalization contradiction was found.

Signed by OpenAI Codex GPT-6 /root/scope.
