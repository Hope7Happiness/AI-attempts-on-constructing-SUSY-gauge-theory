# Independent review of Wilson typical disks

## Verdict

Conditional acceptance. The heat-trace estimate, singular-value min–max step, pressure averaging, common exceptional-set construction, disk radius, and growing derivative-order budgets are internally consistent under the pinned suppliers. No P0 or P1 contradiction was found.

The result is conditional on the cited covariant-gap, centered-disk, cap-slope, thermal-grid, and original signed-integral hypotheses. It gives an exceptional-set statement and growing-order suppression; it does not give a uniform improved radius at every center or a physical critical-mass trajectory.

## Immutable pins

| Object | Pin |
|---|---|
| Reviewed commit | b55dc32df44616c179b4811469f8f8e57a9a4d36 |
| Reviewed tree | c248b262f02dd55de8e5c23150b75278154bcf86 |
| Reviewed parent | dbeaf07ba9c11d34c27a4ee90c1296db2e5102ad |
| Input-main identifier in the proof | 35acdbb7e3b8adbaa034f16573adc366e185650c |
| Actual input tree | 9a2423dbf1956b29d46cfd502b2df813042593a7 |
| Proof blob | a12a594219b1012da0853143f69559edc1854712 |
| Checker blob | 98e9d8e7690d390875aa78ffbd44cf275d17a700 |

## Dependency pins

| Supplier | Blob |
|---|---|
| Wilson centered disk | 8e130a0c9e65474c33d31d15c5fa66745ce104d8 |
| Wilson covariant edge | be16e92015dd5c80f91023adca936f9ce0fb6647 |
| Wilson cap slopes | 9f092de01a8e055852fca9d999021e825214418d |
| Wilson thermal mass response | 8ce6b397e8c87036f9fdb1c252c96a0a04980f4c |

## Checker replay

The pinned checker produced:

    Wilson typical disks: 22434 exact assertions

The replay covers returning walks, mass comparison, pressure-window averaging, common exceptions, and growing-order budgets. It does not certify the analytic supplier estimates.

## Heat trace

For

$$
K=4\,1-\frac12\sum_{i\ {\rm axes}}(T_i+T_i^\dagger),
$$

the expansion of \(e^{-uK}\) is a positive sum of covariant walks after extracting \(e^{-4u}\). A nonreturning walk has zero lattice trace. A returning walk has unitary color and seam factors, whose trace is bounded by the fixed spin-color dimension. Taking absolute values therefore bounds the covariant trace by a constant times the scalar periodic return-walk trace.

The one-dimensional scalar bound

$$
\sum_{0\le i<N}e^{-u(1-\cos(2\pi i/N))}
\le 1+C\,N(1+u)^{-1/2}
$$

and the product over four axes give

$$
\operatorname{Tr}e^{-uK}
\le C\left(1+\frac{V}{(1+u)^2}\right).
$$

The zero-mode contribution is covered by the constant term. The estimates are uniform in the unitary links and spin seams.

## Min–max and Hilbert–Schmidt bound

On the good event, for \(|z-m|\le1/(2D)\), the real part satisfies

$$
\operatorname{Re}D_W^\eta(z)
\ge c_1\bigl[K+(g^2+m_*)1\bigr].
$$

For a unit vector \(x\),

$$
\|D_W^\eta(z)x\|
\ge|\langle x,D_W^\eta(z)x\rangle|
\ge\langle x,\operatorname{Re}D_W^\eta(z)x\rangle.
$$

The singular-value max–min characterization, applied on the top eigenspaces of the positive lower bound, gives the singular values of \(D_W^\eta(z)\) at least the corresponding eigenvalues of \(c_1[K+(g^2+m_*)1]\), in decreasing order. Hence

$$
\|D_W^\eta(z)^{-1}\|_{\rm HS}^2
\le C\,\operatorname{Tr}[K+(g^2+m_*)1]^{-2}.
$$

Using

$$
(K+a1)^{-2}
=\int_0^\infty u\,e^{-u(K+a1)}\,du,
\qquad a=g^2+m_*,
$$

with the heat trace gives

$$
\|D_W^\eta(z)^{-1}\|_{\rm HS}^2
\le C V\left(1+\log\frac1{g^2+m_*}\right)
=C V L_I.
$$

The \(a^{-2}\) term is \(O(\beta^2)\), which is absorbed by \(V L_I\) in the stated thermodynamic regime.

## Common exceptional set and disk radius

With \(r=2048d_I\), the quadratic remainder is bounded by

$$
C V L_I r^2.
$$

The two real displacements satisfy

$$
 p(\tau+u_\pm)-p(\tau)\mp\gamma r
\le C V r^2+
2r\int_{\tau-2r}^{\tau+2r}p''(y)\,dy.
$$

Integrating over \(I\) and using the cap-slope estimate gives

$$
C V r^2\bigl(w+\beta^{-2/3}\bigr).
$$

The two branches in the definition of \(d_I\) ensure that this is at most a fixed multiple of \(\alpha w\); choosing the universal \(\kappa\) small makes it at most \(\alpha w\). Marking points where the right side exceeds one therefore produces one exceptional set of length at most \(\alpha w\), common to both real tests and all list/derivative bounds. The centered disk supplies the retained radius at exceptional centers.

The source-value bounds hold throughout each good closed disk, while the stated \(j!d_I^{-j}\) derivative bounds apply at the center, as specified in the proof. Cauchy’s formula supplies those center derivatives from the disk bound.

## Growing orders

For \(g^2=1/\log N\), \(m/g^2\to\mu>-1/320\), and \(s/N\to\xi>0\), the separated-list factor contributes

$$
\log H=-as+O(\log V+\log h).
$$

For finite

$$
U=\limsup\frac{j(\log N)^2}{N},
\qquad
Y=\limsup\frac{h\log N\log\log N}{N},
$$

the inverse-radius and derivative-factor costs give the normalized upper exponent

$$
(p_0+1)U+Y-\xi(\mu+c),
$$

with \(p_0=4\) for the centered radius and \(p_0=2\) for good interval centers satisfying \(w\ge c_2g^2\) and \(\alpha\ge\beta^{-C_2}\). The factorial bound \(\log(j!)\le j\log N\), the factor \((2D)^h\), and the polynomial list factor are all included in this budget. Thus the strict inequality

$$
(p_0+1)U+Y<\xi(\mu+1/320)
$$

gives exponential suppression \(e^{-c_3N/\log N}\) after choosing \(c\) sufficiently close to \(1/320\).

No equality claim is made, and the exceptional center case is not promoted to the improved \(p_0=2\) radius.

## Limitations

The heat and min–max argument controls a fieldwise inverse on the good event and does not by itself prove a low-energy Ward denominator. The common exceptional-set statement does not remove the exceptional set or give the improved radius at every center. The growing-order conclusion is conditional on the stated separation and mass-scaling hypotheses and gives no conclusion on the missing side of the physical mass search.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao. Review date: 13 December 2026, Los Angeles.
