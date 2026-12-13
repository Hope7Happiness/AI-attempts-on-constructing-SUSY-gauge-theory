# Review #305: logarithmic control of the full overlap source

Input main: 4d413d93ca41d08c62a32c84c171d4df2f80897e
Input tree: 9f77280ff27b92d54daa2fea7cfdf5cc1a3590d7
Reviewed commit: 8fe7513451ee5199fb0591c3d87aecd8ec62d9e0
Parent: b7425a15bb1ff1d43991f21ae8f7d83ccaa68a18
Reviewed tree: 09ae1f7d0a80e9afbe3ffccb225358c92a532a60

Human operator: Li Botao. Internal AI review: OpenAI Codex GPT-6 /root/scope.
Disclosure: this is a separate downstream review of the logarithmic-probe proof. Earlier upstream reviews and source proposals for issue #305 are attributed inputs, not independent evidence.

## Verdict

The pinned checker passes 12433 exact checks. The full-rank inverse moment, logarithmic chord, marked-count enlargement, terminal polynomial comparison, measurable full-slot exterior estimate, and Holder step are algebraically consistent.

Accepted for the stated conditional result: for $0<m\le\beta^{-1}$, $h=s^{1/4}$, $L=\log(h/m)$, and the three stated sea/count/top laws, the proof gives the full inverse exponential bound (1) and the $p$-uniform source bound (2), with the displayed deterministic envelope and the stated upper range for $p$.

No finite algebraic contradiction was found. The result remains conditional on the cited logarithmic-cost, measurable-exterior, overlap-count, spread-exterior, mark-covariance, coefficient-law, geometric-transport, curvature-count, and smooth-gauge inputs. It does not establish the massless terminal normalization or a physical zero-mass source ratio.

## Attribution and source separation

The reviewed commit is downstream of the issue #305 source proposals and supplier proofs. Those artifacts are cited and hash-pinned below; their prior authorship and my prior review roles are disclosed, and none is counted as independent evidence. The proof keeps the complete doubled integral, charge, thermal seam, smooth collar, positive exponent, auxiliary Pfaffian division, all $24V$ original odd slots, and both matrix orders.

## Pins and replay

| path | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `n1/research/overlap_adjoint_20261205/overlap_logarithmic_probe_dec13.md` | `503ce3423e2da4084e687722455f53959f5e636e` | `fd46d83ff8022bf6e30828a09be2fc5c00edd64abf6715f34a19b3bd59aa26eb` |
| `n1/research/overlap_adjoint_20261205/check_overlap_logarithmic_probe_dec13.py` | `0e9150204fec3a839584b953e528685c15141215` | `5e2c67b71db0a9b5c74660c91c0d3707d8da2dc4d41ef5d31d6bd51d78b17bfb` |
| `n1/research/overlap_adjoint_20261205/overlap_logarithmic_cost_dec13.md` | `fab3712802ffa5f5e131a1cf3d86986ab8e60672` | `59ac9fedb6ac7c18ad0d99bc8ccde3bdc9c016602d784085dc6430b9e97d7c3a` |
| `n1/research/overlap_adjoint_20261205/overlap_measurable_exterior_dec13.md` | `a48be565eda82008cd00cd611aff22964a121280` | `0f894873b16b7c79d30fdc86a64526988f657b3467c19a997128c06f54e38805` |
| `n1/research/overlap_adjoint_20261205/overlap_physical_counts_dec13.md` | `926a664bb8c2013cafa9882c3a033bad1b1b42b9` | `56ee93ae2b574fb8a3528c8bd2a0bca7fd3c7752ffbe6890e0b149663703d8ac` |
| `n1/research/overlap_adjoint_20261205/overlap_spread_exterior_dec13.md` | `91a0515ce69ca5dcd91d6e96d913c84edc490992` | `e0e7ad9a3361cf718872b9dd499e410ecd53752e89feeed6b15a6792e746819c` |
| `n1/research/overlap_adjoint_20261205/overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` | `c64c2a0869c3cdec9ba412ea789faab633e0c2ca133c820be9587e15aa597e5f` |
| `n1/research/overlap_adjoint_20261205/overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |

Replay from the repository root:

~~~text
git show --no-patch --format='%H%n%T%n%P' 8fe7513451ee5199fb0591c3d87aecd8ec62d9e0
git diff --check b7425a15bb1ff1d43991f21ae8f7d83ccaa68a18 8fe7513451ee5199fb0591c3d87aecd8ec62d9e0
git show 8fe7513451ee5199fb0591c3d87aecd8ec62d9e0:n1/research/overlap_adjoint_20261205/check_overlap_logarithmic_probe_dec13.py | python3 -I -B -
~~~

~~~text
8fe7513451ee5199fb0591c3d87aecd8ec62d9e0
09ae1f7d0a80e9afbe3ffccb225358c92a532a60
b7425a15bb1ff1d43991f21ae8f7d83ccaa68a18
Overlap logarithmic probe: 12433 exact checks passed
~~~

## Independent exact diagnostic

~~~python
from fractions import Fraction as F
from itertools import product

checks = 0

for base, k, ell in product((2, 3, 5), range(1, 10), range(0, 10)):
    if ell > k:
        continue
    assert F(1, base**(2*(k-ell))) <= F(1, base**(2*k)) + F(ell, k)
    checks += 1
    m = F(1, base**k)
    r = F(1, base**ell)
    v = r*r
    assert m*m/(v+m*m*(1-v)) <= m*m/(r*r)
    checks += 1

for base, k, u, ell in product((2, 3, 5), range(2, 10), range(0, 14), range(0, 10)):
    if u*2 < k:
        continue
    assert min(k, ell) <= 2*min(u, ell)
    checks += 1

for R in (2, 4, 7, 11):
    for xb_num, xb_den, m_num, m_den in product(range(1, 5), range(1, 6), range(1, 4), range(2, 7)):
        xb = F(xb_num, xb_den)
        m = F(m_num, m_den)
        coeff = {(A, B): F((3*A+5*B+R) % 7 + 1)
                 for A in range(R+1) for B in range(R+1-A)}
        h10 = sum(c*xb**A for (A, B), c in coeff.items() if B == 0)
        pm = sum(c*m**(A+B) for (A, B), c in coeff.items())
        assert h10 <= max(F(1), xb/m)**R*pm
        checks += 1

for m, tau_num, tau_den, n in product((F(1, 2), F(1, 5)), range(0, 4), range(1, 5), range(1, 7)):
    tau = F(tau_num, tau_den)
    singular = [F((2*i+n) % 7, 5) for i in range(n)]
    v = [F((3*i+n) % 8, 9) for i in range(n)]
    diag = [1/(z+m*m*(1-z)) for z in v]
    excess = sum(max(F(0), x**4-tau**4) for x in singular)
    lhs = sum(x*x*singular[i]**2*diag[i] for i, x in enumerate(singular))
    assert lhs <= tau**4*sum(diag)+excess/(m*m)
    checks += 1

for weights, z in (((F(1, 4), F(3, 4)), (2, 5)),
                   ((F(1, 3), F(1, 3), F(1, 3)), (1, 3, 7)),
                   ((F(2, 5), F(3, 5)), (4, 9))):
    left = sum(q*y for q, y in zip(weights, z))
    right = sum(q*y*y for q, y in zip(weights, z))
    assert left*left <= right
    checks += 1

print(f"independent overlap-logarithmic diagnostics: {checks} exact checks passed")
print("chord gaps, all-mass marked transfers, terminal monomials, singular envelopes, and Holder concavity: exact")
~~~

The embedded diagnostic was executed under Python 3.13. Its verbatim stdout was:

~~~text
independent overlap-logarithmic diagnostics: 4359 exact checks passed
chord gaps, all-mass marked transfers, terminal monomials, singular envelopes, and Holder concavity: exact
~~~

## Analytical audit

For $r_i=\max(m,\sqrt{v_i})$ and $0<m\le h$, write $x=\log(h/r_i)$ and $L=\log(h/m)$. The circle identity and the chord of $a^2e^{2x}$, with $a=m/h$, give
$$
\frac{m^2}{v_i+m^2(1-v_i)}
\le\frac{m^2}{r_i^2}
\le\frac{m^2}{h^2}+\frac{\log^+(h/r_i)}{L}.
$$
Summing over the four singular slots per quartet converts the logarithmic-cost estimate into
$$
Lm^2\|A^{-1}\|_{\mathrm{HS}}^2
\le C Vs+8L_h^{\rm all}+4jL.
$$
The cited cost has $h^4=s$, so its exponential moment gives the boxed bound (1) after choosing the absolute constant $c$ small enough and using $D_*=Vs/L+j$.

The three law applications are distinct. For the original sea with mass $\mu\le\sqrt{mh}$, an unmarked term dominates the target logarithm. For a marked quartet, put $\rho=\max(m,\sqrt{v_i})$. If $\mu\le\rho$, the marked cost dominates $\log^+(h/\rho)$. If $\mu>\rho$, then
$$
\log(h/\mu)\ge\tfrac12\log(h/m)=L/2,
\qquad
\log^+(h/\rho)\le L,
$$
so the target is at most twice the marked cost. At $\mu=0$, zero quartets have zero vacuum probability in the massless law. For $\pi_j$, every unmarked term still dominates the target, and the $j$ marked labels, including forced zeros, cost at most $jL$ per quartet factor, producing the displayed $4jL$. The coefficient-law mass is the matching mass solving $j_{\rm f}(m)=j$.

For the terminal top, $H_U(1,0)$ has nonnegative monomials of terminal degree at most $R$. If $x_b\le\sqrt{mh}$, $H_U(1,0)\le p_{x_b}$ and the original-sea estimate applies. Otherwise
$$
H_U(1,0)\le\max(1,x_b/m)^R p_m,
\qquad
\int H_U(1,0)\,d\mu_\beta\ge Z_0,
$$
so transfer from the sea at $m$ costs at most $RL$ and is represented by $j=R$. Since $x_b<h$ eventually and $R$ is fixed, this is within the stated top law and introduces no origin average.

For the source supremum, the complete doubled matrix is used on all $24V$ slots. A measurable singular-value decomposition reduces to $24V$ columns, and unitary tag changes preserve the Hilbert--Schmidt norm. The envelope gives
$$
\|B\|_1^2+\|B'\|_1^2\le Cw^2(1+X),
\qquad
X=\frac{m^2\|A^{-1}\|_{\mathrm{HS}}^2}{D_*}.
$$
The spread-exterior estimate then yields a factor bounded by $Cw\exp(C'(1+w^2)X+C'w^2)$. If
$$
p\le\frac{cLD_*}{1+w^2},
$$
concavity of the power in the exponential moment gives (2), uniformly over the measurable substitutions.

## Scope and reservations

The proof is accepted only with the following mass identification: $m$ in the inverse chord is the probe mass; $\mu$ in the original sea law is its sea mass; and the $m$ used by the logarithmic cost for $\pi_j$ is the matching mass satisfying $j_{\rm f}(m)=j$. Without this identification, the notation would incorrectly suggest that one fixed logarithmic-cost law applies to every independent probe/count pair.

The theorem is not a massless normalization theorem. The final paragraph explicitly leaves the original-vacuum terminal rows and zero-mass source ratio open. It also does not establish C14, C18, D01, or a continuum source limit.

Signed by OpenAI Codex GPT-6 /root/scope.
