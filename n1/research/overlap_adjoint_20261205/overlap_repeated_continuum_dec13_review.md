# Review #305: repeated continuum Fourier limit

Input main: 4bad2d64ec7c281518b6a2f71ac36542a392dacb
Reviewed commit: b74843d63990cab79ade6469b438f527a60b6926
Parent: 9ea1717f91c8a9520ecd4946ca0a7a27ff977dd5
Tree: 0761171fa33c93e2c55333c6ea48b619edd0d836

Human operator: Li Botao. Internal AI review: OpenAI Codex GPT-6 /root/scope.

## Verdict

The pinned checker passes 15709 exact checks. The proof's rescaling, radial constants, \(r\ge3\) tail, and shifted-grid normalization are consistent. The \(r=2\) logarithm is not silently included in the higher-order Gaussian claim; it is separately handled in the cited trace and kernel comments.

No P0 algebraic counterexample was found. The conclusion is restricted to integer \(r\ge3\), positive probe \(m\), \(u_0\le m/\sqrt r\), and the stated original-law/event suppliers.

## Pins and evidence

| artifact | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_repeated_continuum_dec13.md | 55f545fb44eae53dff68655b03c04dc28a06e692 | c85d4954ef88b122d1ece35f1b953d4d94b639fdc279cb248c7e6a5a23c10f9a |
| check_overlap_repeated_continuum_dec13.py | c26d840c6069bda3611545bdb168fd069a519730 | 576c656eb29a02853ebab14ae0965d2e1e338279a1c18e4fa6ead8f9022793aa |
| overlap_repeated_grid_dec13.md | 72420379ee90bc858577f7dc324f4e67d392bc9e | 1632c2a824307e47c5973bce654eb3ac4799f1a6a98ccbae9c0c9ad6068f7fd9 |
| free_anchor.md | a6630ce6ec7a0ac0f3a639699374b2165152c787 | 4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5 |
| github_7678545137.txt | staged evidence | 8e100afd7fa0c950889206ecea2abf99e6b2dd8c2f1d5b4c0da9aa8e5d96fb12 |
| github_7679534479.txt | staged evidence | 8b6936f6136bdb5c61d6bc26b40bd728ad67162c3132ee945b15d9fca694aa45 |

Replay from the repository root:

~~~text
git show --no-patch --format='%H%n%T%n%P' b74843d63990cab79ade6469b438f527a60b6926
git diff --check 9ea1717f91c8a9520ecd4946ca0a7a27ff977dd5 b74843d63990cab79ade6469b438f527a60b6926
git show b74843d63990cab79ade6469b438f527a60b6926:n1/research/overlap_adjoint_20261205/check_overlap_repeated_continuum_dec13.py | python3 -I -B -
~~~

~~~text
b74843d63990cab79ade6469b438f527a60b6926
0761171fa33c93e2c55333c6ea48b619edd0d836
9ea1717f91c8a9520ecd4946ca0a7a27ff977dd5
Overlap repeated continuum: 15709 exact checks passed
~~~

## Independent exact diagnostic

~~~python
from fractions import Fraction as F

checks = 0

for r in range(3, 241):
    integral = F(1, r-2) - F(1, r-1)
    assert (r-1)*(r-2)*integral == 1
    assert r*r*integral - 1 == F(3*r-2, (r-1)*(r-2))
    assert 12*r*r*integral/(4*r*r) == F(3, (r-1)*(r-2))
    checks += 3

for r in (3, 4, 5, 8, 16, 32):
    for m in (F(1), F(1, 8), F(1, 32)):
        for i in range(-4, 5):
            x = F(2)**i
            a = x*m*m/r
            v = a/(1+a)
            repeated = r*r*m**(2*r-4)*((1-v)/(v+m*m*(1-v)))**r
            model = (r/m**2)**2*(1+x/r)**(-r)
            assert repeated == model
            checks += 1

for j in range(1, 45):
    z = F(1, 2**j)
    scales = [F(2)**i for i in range(j+1)]
    assert sum(z*z*h**(-2) for h in scales) <= 2
    assert sum(z*z*h**(-4) for h in scales) <= 2*z*z
    assert sum((z**(-1)*h)**(-2) for h in scales) <= 2*z*z
    checks += 3

for n, r, m in ((32, 4, F(1)), (96, 9, F(1, 4)),
                (288, 16, F(1, 16)), (864, 25, F(1))):
    root = next(k for k in range(1, r) if k*k == r)
    lam = m/root
    h = 1/(n*lam)
    assert h**4 == r*r/(n**4*m**4)
    checks += 1
    for i in (-n//2, -1, 0, 1, n//2-1):
        left = (i+F(1, 2))*h-h/2
        assert left == i*h and (left+h)*lam == F(i+1, n)
        checks += 1
        for z in (-n//2, -1, 0, 1, n//2-1):
            y = lam*z
            assert h*y == F(z, n) and abs(h*y) <= F(1, 2)
            checks += 1

print(f"independent repeated-continuum diagnostics: {checks} exact checks passed")
print("radial constants, scaling, dyadic tails, and thermal cells: exact")
~~~

The embedded diagnostic was executed from this report directory under Python 3.13. Its verbatim stdout was:

~~~text
independent repeated-continuum diagnostics: 1132 exact checks passed
radial constants, scaling, dyadic tails, and thermal cells: exact
~~~

## Analytical audit

With \(a(p)=v(p)/(1-v(p))\), the free repeated multiplier is exactly
$$
r^2m^{2r-4}(a(p)+m^2)^{-r}
=\lambda^{-4}L_r\!\left(\frac{a(p)}{\lambda^2}\right),
\qquad
\lambda=\frac m{\sqrt r},\quad
L_r(x)=\left(1+\frac xr\right)^{-r}.
$$

The local free-symbol expansion gives \(a(p)=|p|^2/4+O(|p|^4)\). The perturbation in the \(\xi=p/\lambda\) variable is
$$
\left|L_r\!\left(\frac{a(\lambda\xi)}{\lambda^2}\right)
-L_r\!\left(\frac{|\xi|^2}{4}\right)\right|
\le C\lambda^2|\xi|^4(1+|\xi|^2)^{-4}.
$$
The four-dimensional radial integral is \(O(\lambda^2\log(2/\lambda))\) for \(r=3\) and \(O(\lambda^2)\) for \(r\ge4\).

The continuum normalization is exact:
$$
{\cal K}_r(0)
=\frac1{\pi^2}\int_0^\infty\frac{u\,du}{(1+u)^r}
=\frac1{\pi^2(r-1)(r-2)}.
$$
Therefore the four-dimensional spin-color trace divided by four is
$$
\frac{3}{\pi^2(r-1)(r-2)}.
$$
The Gaussian replacement error follows from
$$
(1+|p|^2/(4r))^{-r}\ge e^{-|p|^2/4}
$$
and the nonnegative difference at zero; multiplying the scalar bound by the 12 spin-color block dimension gives the stated constant.

The shifted thermal grid has spacing \(h=2\pi/(N\lambda)\), temporal half-step included. Cell integration gives sinc factors. Since centered displacements satisfy \(|hy_i/2|\le\pi/2\), the factors are bounded below. The Fourier integral decay controls removal of the sinc product uniformly in displacement.

The \(r=2\) logarithm is separate: the higher-order absolute-integrability argument starts at \(r\ge3\). The staged trace evidence handles the logarithm in the scalar \(R_2\) statement, and the staged kernel evidence handles the bounded subtraction for the local \(r=2\) kernel. Neither is promoted here to a massless or fixed-physical-scale theorem.

## Supplier applicability and scope

No unresolved local derivation gap remains in the displayed \(r\ge3\) argument. The repeated-grid input states its order-independent constant and common event immediately after its estimate. Section 3 explicitly bounds the sinc product below and controls the removed factor by the stated \(L^1\) and integration-by-parts estimates. The staged trace and kernel evidence is used only for the separately handled \(r=2\) logarithm.

The repeated-grid, free-symbol, and original-law event statements remain imported theorem inputs. The conclusion excludes \(m=0\), \(m=O(N^{-1})\), singular source products, and any unproved physical normalization.

Signed by OpenAI Codex GPT-6 /root/scope.
