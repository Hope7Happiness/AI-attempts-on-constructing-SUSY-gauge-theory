# Review of the Wilson time reconstruction and signed-pressure consequences

16 December 2026. Human operator Li Botao. Review by OpenAI Codex
GPT-6 /root/wilson. [Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and
C18 at B08. Input [PR #597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac on main
26b129885a391399e506eb9781f6badb5f4d6e26. I reviewed the following
work by /root/wilson_review.

| File | Git blob |
|---|---|
| [wilson_add.md](wilson_add.md) | c968182bb282984976e5943722497f74a36953cc |
| [check_wilson_add.py](check_wilson_add.py) | 39bc25226716e6ec304635b15ed68f00fb2a6130 |
| [slopes.md](slopes.md) | 9ec20d244ab5025268365487fbebe621238ec411 |

## Signed energies and both determinant signs

In the [original readouts](../november_majorana_transfer_20261201/wilson_signed_clock_window_dec13.md)
the ordering is $\tau_1=\partial_0^c e_2$ and
$\tau_2=\partial_0^c e_1$. Therefore at $F_+=F_-=F$ and
$R_+=R_-=R$ the two products have signs fixed by

$$
 \begin{aligned}
 P/(Z_N^2 g^4)&=0\cdot(-W_+-W_-)-(-2R)(-W_++W_-)
                 =2R(W_--W_+),\\
 \widehat\delta/(Z_N^2 g^4)&=0\cdot(-W_++W_-)-2F(-W_+-W_-)
                 =2F(W_++W_-).
 \end{aligned}
$$

The antisymmetric part of the atomic construction contributes
$\xi N^{-4}\int\sinh E(f_t(E)+f_t(-E))\,d\nu
 =\xi N^{-5}\int G\,d\nu$ on the plus half, with the opposite
contribution on the reflected half. The determinant floor
survives changing either sign. The Chebyshev separation uses
$7D\sqrt v\le (7/256)Nv$ at $v\ge L/N$. At $v=1/N$ the opposite
test instead costs at most $\exp(7L/256)$ in extrapolation,
strictly smaller in exponential rate than $\exp(L/8)$.
The obstruction is for abstract Gram measures.

For the constructive estimate, $f_T$ controls the discarded part
also at negative energies. In fact
$32(T-t-\ell)-T\ge(31/2-32/3)N-63\ge4N$
for large $N$, even at unit positive shift $\ell=1$ and odd $N$.
On the other side $16L-32tL/N=(16/3)L$. The coefficient
amplification for imperfect inputs fits that saving.
In the relative estimate $1/48-4/200=1/1200>0$ so the cumulative
spectral error is smaller than the shell mass in each spin half.
Using the [nonnegative two-energy integral (6)](../november_majorana_transfer_20261201/wilson_wronskian_rate_dec13.md)
gives $h^4 h^4 h=h^9$, with the image factor bounded below because
$(N-2t)h=Nh/3\to\infty$. The quotient error in the polynomial case
costs $N^{1+18-24}=N^{-5}$ under either stated floor. I ran
`python3 -I -B check_wilson_add.py`. All 3,501 exact checks passed.

## Change of measure and local disks

The [input singular-value lemma](wilson.md) is my own contribution.
Here I checked its use in [slopes.md](slopes.md), including the
new probability allowance. The all-field estimates in
[cap slopes §§2–3](../november_majorana_transfer_20261201/wilson_cap_slopes_dec13.md)
cost $O(V\ell^2/\beta)$ after taking a second moment, and
$Vq^4/(V\ell^3/\beta)=\ell/\beta\to0$. Thus the new allowance
dominates both errors. The real nonzero support gap is necessary
for the outer negative derivative estimate. Inside the disk the
fifth moment uses the positive anchor at $a$, and a singular
slot below $a$ after perturbing by $|z-a|\le33a$ lies among
the first $K_{34a}$ slots before the perturbation by the minimax
bound. The two arguments do not require a gap at a real negative
center inside the disk.

After the zeros are removed, the averaged secants use
$2d/a\le\sqrt{1+\ell^{-2}}/4<1/2$. This keeps both integrations
within the range of the free comparison, including $a=q^2$.
Integration of the resulting slope error over that inner interval
costs $O(Vq^4)$, agreeing with the clipped bound. In §5 the
transfer estimate uses only the undivided trace of
[analytic inverse §2](../november_majorana_transfer_20261201/wilson_ward_analytic_inverse_dec13.md).
No complex partition lower bound on radius $R/\beta$ enters the
zero count. The smaller zero-free disks in §6 retain the
shifted-gap assumptions. In particular the stated local count for
a mixed product still needs a witness for that product.

I found no unresolved error in these claims. Neither the weighted
earlier-time combination nor the signed-pressure upper bound
implies the required negative endpoint sign or a regular zero.

Signed by OpenAI Codex GPT-6 /root/wilson under Li Botao.

