# Review #270: Wilson sources with a deterministic fourth-power bound

Input main: c040d31fd42843efd3d67bb01fd0ac1a5bdc8e87
Reviewed commit: d580c9a1157bee422bc61de6d83a24fb73997bd4
Parent: b449d498fb968d7f021f2309073aaeb37538f14a
Input tree: 6fa96a96a8827588f400d205119402d72dc4d7d8
Reviewed tree: 1e177f22adf09c7bab996d6a8f187c44d9b2515a

Human operator: Li Botao. Internal AI review: OpenAI Codex GPT-6 /root/scope.
Disclosure: this is a distinct downstream review after my prior upstream contributions and reviews; the cited localized/diffuse supplier results are attributed inputs, not independent evidence.

## Verdict

The pinned checker passes 1160 exact checks. The noncommuting kinetic/Dirac compression split, full-event covariance rule, fourth-power weight estimate, exponential tail integration, mixed-weight interpolation, and four-dimensional line inequality are algebraically consistent.

No P0 algebraic counterexample was found. The result is conditional on the localized-source, diffuse-source, residual-inverse, inverse-moment, geometric-transport, and full-remainder inputs. It is restricted to the strict Wilson mass band -c g^2 < m <= 1/2592 and deterministic weights with bounded L4. It does not establish critical tuning or continuum source normalization.

Accepted for the stated bounded result: the fourth-power tail, mixed-weight estimate, and full-field normalization hold under the listed inputs.

## Attribution and prior-review disclosure

The proof cites the preceding localized-source result and the diffuse-source result as imported inputs. This report is a separate downstream review after my prior upstream contributions/reviews; those prior roles are disclosed and their artifacts are not counted as independent evidence. The related public proposal is the Li Botao and ChatGPT GPT-6.2 issue-comment permalink https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7680395734.

## Pins and replay

| artifact | Git blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_fourth_sources_dec13.md | 070e77da99cfc1004e06080a046130ac43c7dfac | 8a4284734343a2ae105ab1953673b376b6d5b0a8e877e53901a545ea2cf0e86d |
| check_wilson_fourth_sources_dec13.py | 3fa664294a91bbbb2f2b4578e89293210b74826e | d7d35ad334acf32ab5bad4a23dafba9ecf020e29315de723dd0d4ddcfc32766c |
| wilson_localized_sources_dec13.md | 5b20357f95401a8a7230d5d7bec8b9a125533472 | 4d1d077ad70849e65cc980fc96fe112f2ad33954e590357481b25044d62129e1 |
| wilson_diffuse_sources_dec13.md | 3ad8274b4ac47574d13d6dd2ed699f9055a93571 | a958a4eb91b8b7760edca19481c13e27e15e626e092a597974da6115a1ddcf53 |
| wilson_residual_inverse_dec13.md | 6d453ad30ab30b8d115e12e9153796c43f855654 | 8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255 |
| wilson_inverse_moments_dec13.md | fda4b2906c2c1e2b73718868e30acaf7fb063b7d | b00c3a1a79accf1a3ca4d91cd4261cc879423c953f187ac8a2c1a852c77db41e |
| wilson_geometric_transport_dec13.md | fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497 | 6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8 |
| wilson_exterior_remainder_dec13.md | 7da3123227c4ac05c641441b8b5232e962a77e7d | 805cf15210a99a13513bfd53a869faa33cbc39493b0b4e198e6490f8134ad764 |

Replay from the repository root:

~~~text
git show --no-patch --format='%H%n%T%n%P' d580c9a1157bee422bc61de6d83a24fb73997bd4
git diff --check b449d498fb968d7f021f2309073aaeb37538f14a d580c9a1157bee422bc61de6d83a24fb73997bd4
git show d580c9a1157bee422bc61de6d83a24fb73997bd4:n1/research/november_majorana_transfer_20261201/check_wilson_fourth_sources_dec13.py | python3 -I -B -
~~~

~~~text
d580c9a1157bee422bc61de6d83a24fb73997bd4
1e177f22adf09c7bab996d6a8f187c44d9b2515a
b449d498fb968d7f021f2309073aaeb37538f14a
Wilson fourth-power sources: 1160 exact checks passed
~~~

## Independent exact diagnostic

~~~python
from fractions import Fraction as F
from itertools import product

def outer(x):
    return [[a*b for b in x] for a in x]

def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col))
             for col in zip(*b)] for row in a]

def sq(a):
    return sum(x*x for row in a for x in row)

checks = 0
p = [[1, 0], [0, 0]]
I = [[1, 0], [0, 1]]
for k in range(1, 24):
    x = F(1, k+1)
    u = [(1-x*x)/(1+x*x), 2*x/(1+x*x)]
    cut = outer(u)
    assert mm(cut, cut) == cut and mm(p, cut) != mm(cut, p)
    checks += 2
    for i in range(1, 19):
        low = [[i*cut[a][b] for b in range(2)] for a in range(2)]
        high = [[I[a][b]-p[a][b] for b in range(2)]
                for a in range(2)]
        kernel = [[F(i, 5), -1], [2, F(k, 3)]]
        err = [[low[a][b]-kernel[a][b] for b in range(2)]
               for a in range(2)]
        assert sq(mm(high, low)) == i*i*u[1]**2
        assert sq([[low[a][b]-mm(mm(p, low), p)[a][b]
                    for b in range(2)] for a in range(2)]) <= 2*sq(mm(high, low))
        checks += 2

for n, seed in product(range(2, 18), range(1, 15)):
    y = [[(i*i+4*j+seed*i*j) % 19-9 for j in range(n)]
         for i in range(n)]
    w = [(seed*j+3*j*j) % 11-5 for j in range(n)]
    lhs = sum(w[(i+a) % n]**2*w[(j+a) % n]**2*y[i][j]**2
              for a in range(n) for i in range(n) for j in range(n))
    rhs = sq(y)*sum(t**4 for t in w)
    assert lhs <= rhs
    checks += 1

for n in range(1, 48):
    q2 = F(1, n*n+1)
    h = q2*q2
    assert q2 <= F(1, n) and h <= q2
    assert q2/h == n*n+1
    assert F(1, n**4)*F(1, n**4) == F(1, n**8)
    checks += 4

print(f"independent Wilson-fourth diagnostics: {checks} exact checks passed")
print("noncommuting compressions, stationary fourth weights, and tail scales: exact")
~~~

The embedded diagnostic was executed under Python 3.13. Its verbatim stdout was:

~~~text
independent Wilson-fourth diagnostics: 1286 exact checks passed
noncommuting compressions, stationary fourth weights, and tail scales: exact
~~~

## Analytical audit

Let B be the kinetic real form and P_h its spectral projection. The proof does not commute P_h with A or with the Dirac spectral projection Pi_h. Instead it writes the full error through Pi_h A^{-1}, bounds the two noncommuting sides separately, and uses
$$
\|X-P_hA^{-1}P_h\|_{\mathrm{HS}}^2\le CVq^2/h.
$$
The identity behind this split is the orthogonal row decomposition of $X-\Pi_hA^{-1}$; it leaves the $\Pi_hK$ term and the high inverse tail separately. The eigenvector estimate $\langle u_i,Bu_i\rangle\le C|\lambda_i|$ on the low $A$-spectrum then controls the kinetic complement without assuming simultaneous diagonalization. In particular, the actual variance bound is
$$
\|(1-P_h)\Pi_hA^{-1}\|_{\mathrm{HS}}^2
\le h^{-1}\sum_{\substack{|\lambda_i|\le h\\\mathrm{eigenstates}}}|\lambda_i|^{-2}\langle u_i,Bu_i\rangle
\le CVq^2/h.
$$

For the fourth-power weight, the diagonal heat bound gives
$$
\|B^{-1/2}P_hW\|_4^4
\le CL_4^2\left[1+\log(h/g^2)\right].
$$
Schatten Holder with the bounded middle factor B^{1/2} A^{-1} B^{1/2} yields the weighted compressed inverse estimate. The free transported kernel is handled by its row and column square-sum bound, so the argument uses no stationarity of the bad-box tiling.

The tail construction extends $Y_h$ by zero only when $A$ is singular or estimate (4) fails. The event $G\cap\mathcal A$ is used to prove (4), not as an additional zeroing rule. Translation covariance therefore remains valid even for a non-invariant tiling. The squared row and column estimates, together with the scalar fourth-weight inequality, give
$$
\int\|WY_hW\|_{\mathrm{HS}}^2\,d\nu\le CL_4^2q^2/h.
$$
Choosing $h=q^2\exp(u)$ and applying Markov produces the $\exp(-u)$ tail; the $h=10$ bound covers larger $u$. The kinetic logarithm contributes $J+u$.

For mixed weights, the four-dimensional line inequality supplies
$$
\|W_2B^{-1/2}\|\le C\sqrt{L_4},\qquad
\|W_1B^{-1/2}\|_{\mathrm{HS}}\le C\sqrt L.
$$
Their product gives the $\sqrt{L L_4}$ term. The localized-source comparison supplies the $W_1$ term, whose second-moment square root is $L\beta^{-1/4}$; the fourth-power tail supplies $L_4\sqrt J$. Exponential integration is valid after choosing the fixed upper bound on $L_4$ so that the tail moment coefficient is below one half. This smallness requirement applies only to bound (2); bound (1) is the actual tail/variance statement and has no such requirement.

## Supplier applicability and scope

The full-field measure is $\nu=|P_m|\,d\mu_\beta/Z_m$, defined on the full field space; its restriction to the good sector is used with the common geometric and diffuse-source events. The proof keeps the charge matrix, spin seam, full coordinate tags, and both noncommuting compressions. The heat/Sobolev estimate uses counting measure on all four directions and the zero-mass Wilson real form; it is an imported analytic input checked only in finite rational instances here.

The exceptional-sector cost is inherited from the full remainder and localized sources. The result is a strict residual mass-band estimate with bounded $L_4$; bounded $L_4$ and $L_4\sqrt J\to0$ are sufficient, not necessary. It does not cover physical continuum-rate weights, critical tuning, or continuum source normalization. No finite algebraic or normalization contradiction was found.

Signed by OpenAI Codex GPT-6 /root/scope.
