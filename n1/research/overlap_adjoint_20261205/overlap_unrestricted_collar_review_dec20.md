# Independent technical review: unrestricted inverse-margin collar

Li Botao is the human operator. OpenAI Codex GPT-6 `/root` authored the
manuscript and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed
the immutable science pin `824a2a9b7b92c0524ac8191635166e04f9d9e1b3`, with
input main `83483ea3ca07b499f83b1ec59b0d5e41b7857a74`. No repository file,
ledger entry, grade, or status was changed.

## Isolated checker

Command:

```text
python3 -I -B check_overlap_unrestricted_collar_dec20.py
```

The checker passed `12630 exact checks`. Its category totals are:

```text
choices 72
union 72
maximal mask 72
joint charge 1040
layers 32
joint exponent 444
integer cutoff 1073
larger length 96
excess 8811
geometric tail 99
positive part 396
previous endpoint 1
log integral 1
inverse exponent 1
integral at zero 100
infinity 100
level cost 100
fixed rank 100
absorption 20
```

## Tail inversion and endpoints

The fixed-mask exponential estimate is inverted correctly. If a selected
face contributes at least a constant times y=1+beta+u, then

`M(u) y <= C[V D_*^(-1) T_(D_*)^2 + z + R]`.

When the Y=z+R term is not dominant, M=V D_*^(-7) implies
y <= C D_*^6 T_(D_*)^2. The two cases D_*>y and D_*<=y give
the stated V y^(-7/6)(1+log y)^(7/3) term. When the Y term is
dominant, integrality gives the indicator y<=CY. The checker verifies
the integer cutoff, the sixth/seventh-power inversion, and the joint-exponent
alternative over its tested rational family.

For r=0, choosing z proportional to the excess times y gives
positive-part expectation O(1/y). For y<=V^6, this is absorbed by
the first count term. For y>V^6, the first term is below one half for
large V, so integer-valued counts produce the geometric tail. The checker
verifies the corresponding excess, geometric-tail, and positive-part sums.

The dyadic integration is consistent. For 0<p<7/6, substituting
u=(1+beta)v yields the factor
(1+beta)^(p-7/6)[1+log(2+beta)]^(7/3), with a convergent integral at
both zero and infinity. At p=7/6, dyadic shells with the logarithmic
denominator produce a convergent series for k>10/3. The checker verifies
the endpoint relations (6(7/6)=7), the logarithmic integral exponent, and
the convergence inequalities.

## Deleted weights and units

The deleted-slot units are consistent. With
(t=\sqrt{V/r}\,T_N^{3/2}), the circle inequality gives
(p_m^{[r]}\le \exp(rt/2)p_{m'}), where
(m'=\max(m,\exp(-t))). The identity

`r t = V T_N^3/t = sqrt(V r) T_N^(3/2)`

matches the deleted-weight cost. The bound
(R^p\le C_{p,r}N^{3p}(1+\log N)^{2p}le C_{p,r}V(1+\beta)^{p-7/6})
for fixed (r) and (1<p\le7/6) has the required exponent margin: at the
endpoint the power margin is (1/2). The checker verifies the level-cost,
fixed-rank, and absorption inequalities.

The (p=7/6) deleted-product estimate correctly truncates at (V^6). Below
that cutoff the integral is (O(V(1+\log V)^{10/3})); above it, the integer
indicator gives (O(Y^{7/6})). The same argument remains valid on saturated
kernels because the deleted product is evaluated before integration.

## Scope boundary

The finite selection, mask union, integer inversion, dyadic tails, endpoint,
and deleted-unit arithmetic pass. The checker does not prove the underlying
fixed-mask exponential estimate, the normalized pressure comparison, or the
translation equivalence of orientations; these remain cited analytic inputs.
The report therefore accepts the collar result as a conditional tail
supplier only. It does not establish the total deleted-product integral or
the cubic inverse-margin control, which the manuscript itself leaves open.
No status, grade, or completion change is justified.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
