# Independent technical review: Wilson static distance comparison

Li Botao is the human operator. OpenAI Codex GPT-6 /root authored the theorem
and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed commit
`74aef13fac0e5561bfcacad70484a7b9f594fea2`, whose exact parent is
`466e8887f495a26a188a6fed9f0680ac6ea0f2e0`.

Programmatically recovered blob hashes:

```text
wilson_static_distance_dec20.md        710524763ec1922832b9779ad068e505afddc343
check_wilson_static_distance_dec20.py  2954a217e0fe427b85337956e5aa0d49358e39b9
```

## Reproducible replay

Command:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_distance_dec20.py
```

Result:

```text
{'reduction': 41580, 'drop': 41580, 'half list': 220,
 'log concavity': 220, 'log lower': 169, 'square': 338,
 'linear': 330, 'strict factor': 4, 'highest spin': 15,
 'dimensions': 15, 'noncommuting': 1, 'unitary': 4,
 'path order': 8, 'inverse square': 2, 'dual': 2,
 'reorder': 2, 'commuting false': 2, 'column CS': 22,
 'matched paths': 128, 'four summands': 648, 'center projection': 72}
85362 exact distance and holonomy checks
```

## Technical findings

The first reduction preserves parity and never increases the total doubled
spin. The $p=2$ local-spin reduction supplies the factor $q_k^{-1/2}$ for
large $k$, and the potential estimate gives the stated negative cost in
$d(k)=k\log(1+k/\beta)$. The bounded-cap parity reconstruction is consistent:
path fundamental matrices are inserted as unitary equivariant isometries, and
the fixed-cap adjoint additions introduce only the declared $\epsilon'_N$
loss. The checker verifies the reduction, potential drop, log-concavity,
highest-spin, dimension, and direct-sum factors.

The arbitrary-spectator extension preserves the correct order of the
noncommuting path holonomies. For $A=U(P)/\sqrt2$, the identity

$$
V(A)^\dagger W(A)=1,
\qquad W(A)=K^{1/2}AK^{-1/2},\quad
V(A)=K^{-1/2}AK^{1/2},
$$

is algebraically correct when $A^\dagger A=1$. The path and inverse-square
checks confirm this order, the dual relation, and the failure of the false
commuting replacement. The column Cauchy--Schwarz estimates and four-summand
loop expansion retain the endpoint incidence factors. The resulting lower
bound $\exp(-CL/\beta)$ is therefore consistent with the displayed
commutator argument, provided the cited all-harmonic kinetic commutator bound
is available for the spectator sector.

The two-end fusion step is correctly normalized. Two fundamentals give
$1\oplus3$ at each endpoint, and applying the path estimate twice yields the
two-sided comparison with the stated $(1+e^{N\epsilon'_N})^{2/N}$ factor.
Overlapping paths do not require disjointness because the argument is an
isometric insertion with bounded endpoint incidence.

The Fourier-tail estimate keeps the original static denominator $Z_\pi^{\rm
stat}$ and uses the $d_l$ multiplicity bound. The split of the weight into
$\epsilon_N|l|$ and $-c\sum_xd(l_x)$ is consistent with
$d(k)\ge k^2/(2\beta)$ for $k\le\beta$ and $d(k)\ge k\log2$ above that
range. Center parity is handled by $\chi_k(-g)=(-1)^k\chi_k(g)$, and the
note correctly retains the possible low-spin growth and the
$\exp(CL/\beta)$ cost for separated odd endpoints.

## Assumptions and limitations

No concrete algebraic, fusion, path-order, norm-factor, or normalization
error was found. The proof depends on the cited Wilson static-sector
transfer, the positive temporal convolution, the all-harmonic kinetic
commutator estimate, fixed-cap adjoint-limit bound, and smooth-vector/trace
class extensions. The finite checker tests the declared finite identities and
representative exact inequalities; it does not prove those analytic inputs.
The result does not identify the restricted or unrestricted transfer trace
with the original neutral thermal partition, and it does not by itself prove
uniform physical source integrability, C14/C18 closure, or a continuum limit.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
