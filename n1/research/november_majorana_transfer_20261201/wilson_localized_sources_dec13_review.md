# Review #270: localized sources in the signed Wilson exterior algebra

Input main: c040d31fd42843efd3d67bb01fd0ac1a5bdc8e87
Reviewed commit: 4869cdfe97d60c7cd43abf03ff4675ab0127c6ec
Parent: c040d31fd42843efd3d67bb01fd0ac1a5bdc8e87
Input tree: 6fa96a96a8827588f400d205119402d72dc4d7d8
Reviewed tree: 870bf0545c4d005660c2fa171e80faad28de9885

Human operator: Li Botao. Internal AI review: OpenAI Codex GPT-6 /root/scope.
Disclosure: this is a distinct downstream review after my prior upstream contributions and reviews; cited proposal and supplier artifacts are attributed inputs, not independent evidence.

## Verdict

The pinned checker passes 7227 exact checks. The exterior convolution, radius change, singular-weight substitution, rectangular substitution, polar localization, translation covariance, and bad-sector restoration are algebraically consistent.

No P0 algebraic counterexample was found. The result is conditional on the full-remainder, inverse-moment, geometric-transport, residual-inverse, and defect-sector inputs. It is a strict Wilson mass-band statement with -c g^2 < m <= 1/2592 and fixed 0 < c < c' < alpha*. It does not establish critical tuning, continuum source normalization, or C14/C18/D01/E07.

Accepted for the stated bounded result: the signed localized-source estimate and its rectangular-substitution extension hold under the listed inputs.

## Attribution and proposal comparison

The proof explicitly attributes the all-degree localization proposal to Li Botao and ChatGPT GPT-6.2, with the public issue-comment permalink [#7680395734](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7680395734). The staged artifact filename is github_7680395734.txt. Its staged SHA-1 is 3cb7d6fda8e11e4c0b7bd5ff4130f7ac05d576dd and staged SHA-256 is a0f16cfc91ff53384ec146bb27af4e0a3c211c43c82284257eac1df4ef7614a0; the raw/unmodified body has Git blob SHA-1 9f2f8efa751e31cad9fb3721101725c2f2e5753f and SHA-256 1b2d1da0d86bde6ed7278573eae1c69b053b03bc7ba632456f97baae894e5dc9. The reviewed proof removes the proposal's radius restriction from the main deterministic-weight statement using the fixed-radius remainder multiplier bound, while retaining the original signed divisor, all coordinate tags, both Grassmann orders, and the stated non-claims.

## Pins and replay

| artifact | Git blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_localized_sources_dec13.md | 5b20357f95401a8a7230d5d7bec8b9a125533472 | 4d1d077ad70849e65cc980fc96fe112f2ad33954e590357481b25044d62129e1 |
| check_wilson_localized_sources_dec13.py | 7ce26ad52cc03278172d397e809d7959c33abbd6 | e068e5f66a124ab43d5e7155b3519bb2273c351a22111cac30a9752dd6ebc599 |
| wilson_exterior_remainder_dec13.md | 7da3123227c4ac05c641441b8b5232e962a77e7d | 805cf15210a99a13513bfd53a869faa33cbc39493b0b4e198e6490f8134ad764 |
| wilson_inverse_moments_dec13.md | fda4b2906c2c1e2b73718868e30acaf7fb063b7d | b00c3a1a79accf1a3ca4d91cd4261cc879423c953f187ac8a2c1a852c77db41e |
| wilson_residual_inverse_dec13.md | 6d453ad30ab30b8d115e12e9153796c43f855654 | 8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255 |
| wilson_geometric_transport_dec13.md | fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497 | 6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8 |
| github_7680395734.txt | staged evidence | a0f16cfc91ff53384ec146bb27af4e0a3c211c43c82284257eac1df4ef7614a0 |

Replay from the repository root:

~~~text
git show --no-patch --format='%H%n%T%n%P' 4869cdfe97d60c7cd43abf03ff4675ab0127c6ec
git diff --check c040d31fd42843efd3d67bb01fd0ac1a5bdc8e87 4869cdfe97d60c7cd43abf03ff4675ab0127c6ec
git show 4869cdfe97d60c7cd43abf03ff4675ab0127c6ec:n1/research/november_majorana_transfer_20261201/check_wilson_localized_sources_dec13.py | python3 -I -B -
~~~

~~~text
4869cdfe97d60c7cd43abf03ff4675ab0127c6ec
870bf0545c4d005660c2fa171e80faad28de9885
c040d31fd42843efd3d67bb01fd0ac1a5bdc8e87
Wilson localized sources: 7227 exact checks passed
~~~

## Independent exact diagnostic

~~~python
from fractions import Fraction as F
from itertools import product
from math import prod

def wedge(f, h):
    z = [F(0)] * len(f)
    for i, a in enumerate(f):
        for j, b in enumerate(h):
            if i & j or not a or not b:
                continue
            inv = sum((j >> (k+1)).bit_count()
                      for k in range(i.bit_length()) if (i >> k) & 1)
            z[i+j] += (-1)**inv*a*b
    return z

def norm2(f, t=F(1)):
    return sum(t**i.bit_count()*a*a for i, a in enumerate(f))

def row(v):
    z = [F(0)] * (1 << len(v))
    for k, x in enumerate(v):
        z[1 << k] = x
    return z

def substitute(f, rows):
    n = len(rows[0])
    out = [F(0)] * n
    for i, a in enumerate(f):
        word = [a] + [F(0)] * (n-1)
        for k, r in enumerate(rows):
            if (i >> k) & 1:
                word = wedge(word, r)
        out = [x+y for x, y in zip(out, word)]
    return out

checks = 0
for seed in range(31):
    f = [F((13*i+7*seed+i*i*seed) % 19-9) for i in range(8)]
    h = [F((11*i+i*seed+seed*seed) % 13-6) for i in range(8)]
    assert norm2(wedge(f, h)) <= norm2(f, F(2))*norm2(h, F(2))
    checks += 1
    for w in product((F(0), F(-2), F(1, 3), F(1, 2)), repeat=3):
        scaled = [a*prod(w[k] for k in range(3) if (i >> k) & 1)
                  for i, a in enumerate(f)]
        bound = prod(max(F(1), 4*x*x) for x in w)
        assert norm2(scaled, F(2)) <= norm2(f, F(1, 2))*bound
        checks += 1
    u = ((F(3, 5), F(4, 5), 0, 0),
         (0, 0, F(3, 5), -F(4, 5)),
         (F(2, 5), -F(3, 10), 0, 0))
    for w in ((-1, 0, 4), (2, 3, 1), (0, 1, 0)):
        scaled = [a*prod(w[k] for k in range(3) if (i >> k) & 1)
                  for i, a in enumerate(f)]
        g = substitute(scaled, list(map(row, u)))
        direct_rows = [row([w[k]*x for x in vec])
                       for k, vec in enumerate(u)]
        direct = substitute(f, direct_rows)
        assert g == direct
        assert norm2(g) <= norm2(scaled)
        checks += 2

for seed in range(1, 43):
    w1 = F(seed+1, 7)
    w2 = F(seed+3, 11)
    y = [[F((3*seed+i-2*j) % 17-8, 13) for j in range(2)]
         for i in range(2)]
    z = [[w1*y[0][0]*w1, w1*y[0][1]*w2],
         [w2*y[1][0]*w1, w2*y[1][1]*w2]]
    frob = sum(x*x for r in z for x in r)
    det = z[0][0]*z[1][1]-z[0][1]*z[1][0]
    nuclear_sq = frob+2*abs(det)
    right = w1*w1*(y[0][0]**2+y[1][0]**2)
    right += w2*w2*(y[0][1]**2+y[1][1]**2)
    assert nuclear_sq <= (w1*w1+w2*w2)*right
    checks += 1

for n in range(1, 42):
    V = n**4
    assert 24*V*F(1, n**8) == F(24, n**4)
    assert F(n, 3)/(n*n+1) <= F(n, 3)
    checks += 2

print(f"independent Wilson-localization diagnostics: {checks} exact checks passed")
print("exterior convolution, substitutions, weighted trace-product bounds, and volume scaling: exact")
~~~

The embedded diagnostic was executed under Python 3.13. Its verbatim stdout was:

~~~text
independent Wilson-localization diagnostics: 2325 exact checks passed
exterior convolution, substitutions, weighted trace-product bounds, and volume scaling: exact
~~~

## Analytical audit

The exterior convolution estimate is
$$
\|F H\|_1^2 \le \|F\|_2^2\|H\|_2^2.
$$
The factor 2^{|I|} is supplied by the radius-two coefficient norm. For skew pair sizes s_j,
$$
\|e^B\|_t^2=\prod_j(1+t^2s_j^2)
\le \exp\left(t^2\sum_j s_j^2\right).
$$
Since even two-forms commute, segment integration gives
$$
\|e^B-e^{B'}\|_1
\le 2\|B-B'\|_1\exp\left(2\max\{\|B\|_1^2,\|B'\|_1^2\}\right).
$$
These are finite exterior identities and do not divide by an unshifted Pfaffian on singular fields.

Write $Y=(J_2 C\,\mathrm{chir}-P_mK)\,\mathrm{chir}\,C^{-1}$. Polar factorization gives
$$
\|WYW\|_{\mathrm{tr}}
\le \left[\operatorname{Tr}(W^2|Y^\dagger|)\operatorname{Tr}(W^2|Y|)\right]^{1/2}.
$$
Translation covariance makes the integrated diagonal site traces equal, including the antiperiodic seam sign. Bounding each site's weighted trace by its largest squared coordinate weight yields a total factor at most $L=\sum_{i\ {\rm coordinates}}w_i^2$. The $p=1$ inverse-moment input then gives $CL/\sqrt{\beta}$.

For measurable $T$ with $TT^\dagger\le W^2$, rowwise factorization $T=WU'$ gives a contraction. Its transpose is also a contraction, so both Grassmann orders and every exterior power obey the same bound. Zero rows of $W$ force zero rows of $T$.

On a bad sector $\Omega_S$, the exact shifted identity is
$$
Z(W\eta;U)=p_S R_S(W\eta)\exp\left(-\eta^T W G_S W\eta/2\right).
$$
The fixed-radius remainder multiplier satisfies
$$
\|R_S(W\eta)\|_2
\le \|R_S\|_{t_0}\prod_{\substack{i\ {\rm coordinates}\\2w_i^2>t_0}}\sqrt{2/t_0}\,|w_i|
\le \|R_S\|_{t_0}\exp\left(C\sum_{i\ {\rm coordinates}}w_i^4\right).
$$
The full-remainder supplier integrates $|p_S|\|R_S\|_{t_0}$ over all nonempty sectors at cost $V\exp(-\kappa/g^4)$, so this weight cost is absorbed for fixed $L$.

## Supplier applicability and scope

The original negative exponent, division by Pf(C), all 12V ordinary coordinate tags, actual spin seam, and both numerical Grassmann orders are retained. Translation covariance is used for the whole field space, not a box-tiling assumption. Singular-sector restoration uses the shifted inverse and fixed-radius remainder before any unshifted inverse is invoked.

The normalized expectation uses the original signed divisor $Z_m=\int P_m\,d\mu_\beta$; on the good sector the positive normalization is $\int_G P_m\,d\mu_\beta>0$, while the residual and defect-sector inputs restore the signed complement. The theorem allows arbitrary deterministic real diagonal weights and measurable rectangular substitutions; the displayed vanishing argument is proved for bounded $L$. Bounded $L$ is sufficient, not necessary, for convergence. It does not cover physical continuum-rate weights, critical tuning, continuum source normalization, or C14, C18, D01, or E07.

Signed by OpenAI Codex GPT-6 /root/scope.
