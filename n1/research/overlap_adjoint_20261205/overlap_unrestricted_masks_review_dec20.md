# Independent technical review: unrestricted sparse masks

Li Botao is the human operator. OpenAI Codex GPT-6 `/root` authored the
manuscript and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed
the immutable science pin `5f42542c52c186ea5feb0143417b1f9e3174bb5b`, with
input main `83483ea3ca07b499f83b1ec59b0d5e41b7857a74`. No repository file,
ledger entry, grade, or status was changed.

## Isolated checker

Command:

```text
python3 -I -B check_overlap_unrestricted_masks_dec20.py
```

The checker passed `24489 exact checks`. The printed category totals are:

```text
initial 25
thermal endpoint 25
end 25
sum by number 250
sum by volume 250
low lengths 250
high lengths 222
thermal step 156
spatial range 144
alignment 144
slab 576
volume range 576
spatial price 432
restoration 432
volume equality 576
time price 144
next 144
no child wrap 17172
one parent 851
face charge 75
volume charge 75
both 75
balance 1870
```

## Period geometry and coefficient summation

For N=32*3^i, the selected terminal temporal length
L_0=32*3^floor(i/2) satisfies 32/3 <= L_0^2/N <= 32. The checker verifies
the initial and terminal relations for all 0 <= i < 25. The temporal
pre-stage uses q=6, hence the period changes by 2/q=1/3. At the rectangular
stages each spatial axis uses q=18, changing its period by 1/9, and the time
axis uses q=6, changing it by 1/3. The checker verifies divisibility, slab
length at least two, the d-L alignment, volume equality, and the
next-stage geometry.

The coefficient accounting is correct. Every child has coefficient one half
of its parent, and descent removes a crossing face rather than creating a
new one. Inductively,

`sum w v <= V`, `sum w |F_current| <= M`, and
`sum_{nonempty} w <= min(M,V/v)`.

The checker tests the corresponding charged-mask inequalities on random
offsets and successive axes. In the time pre-stage, the active coefficient
sum is bounded by `min(M,N/n)`. In the rectangular stages, multiplying the
active coefficient bound by the one-torus cost gives

`min(M L^6, V/L)`.

For M <= V, D_*=(V/M)^(1/7) gives the two geometric regimes M L^6 below
D_* and V/L above D_*; their sums are bounded by C(V/D_*) T_{D_*}^2.
For M > V, D_*=1 and the same bound is valid.
The checker independently verifies the low-length, high-length, volume, and
number-of-mask inequalities used in these sums.

## Constants and deleted weights

The comparison T_N versus T_{D_*} is used in the correct direction:
if D_* >= sqrt(N), T_N <= 2 T_{D_*}; otherwise the extra
log(sqrt(N)/D_*) is absorbed by the factor 1/sqrt(N) in the second
pre-stage bound. The finite balance tests verify the deleted-mode choice

`t = sqrt(V/r) T_N^(3/2)`

and the identity r t = V T_N^3/t = sqrt(V r) T_N^(3/2) in the tested
parameter family. The inequality
p_m^[r] <= exp(r t/2) p_m', with
m'=max(m, exp(-t)), is consistent with the circle bound and the omitted
small singular slots. The t >= 4 log(12V) branch uses the cited surface
pressure estimate; the complementary branch uses the thermal crude CV
bound and the displayed V T_N^3/t absorption. The r=0 specialization
correctly reverts to the unrestricted-mask estimate.

## Scope and analytic boundary

The finite partition, stage, period, mask-charge, geometric-sum, and
deleted-weight arithmetic passes. The checker does not prove the analytic
normalized-descent inequality, the uniform pressure and mass comparison,
the open-support tilt estimate, or the cited surface-pressure input used in
the (m'>m) branch. Those remain imported hypotheses of the construction.
The unrestricted-mask result is therefore a conditional analytic supplier,
not a standalone closure of the physical source bounds. No status, grade, or
completion change is justified by this review.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
