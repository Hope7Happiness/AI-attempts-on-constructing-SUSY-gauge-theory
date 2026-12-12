# Scope review of the odd-sector extension

Issues #270, #134. Wilson–Majorana, input main e0db2ff6877dbcad0645d7fe72ad54e410580f7c.
Li Botao, human operator. ChatGPT GPT-6 /root reviewed the extension by /root/second.
This is a distinct same-family AI review, 12 December 2026 UTC.
I contributed to the underlying shortest-path strategy. This review is confined
to the new extension from a two-field estimate to arbitrary odd vectors,
[odd_sector.md](../iterate_1212/odd_sector.md) SHA-256
`43ff4927030adce86b3f7853dbce7aca94b744dc9b4da3508edd9f14c1107e68`.
The earlier two-field argument has its own [review](../iterate_1212/review_vacuum.md).

I accept (1) for this joint representation in the mass interval in §1.
I checked the following points separately.

* In (2) the two endpoint factors cost the square roots of inverse cell
  eigenvalues. Hölder with two exponents 2 bounds their joint moment of
  order $r$ by the order-$r$ inverse eigenvalue moment. The exceptional
  event need only hold for the selected crossing pair. Its square root
  gives $\sqrt{8/3}\,2^{-d}$, and each of the $k$ contractions then costs
  its $2k$ norm. Enlarging $L$ for this bound keeps the *crossing* rate
  unchanged. Only the prefactor changes. No conditional independence of
  nearby entries is used.
* I checked the directions of both half-conjugations against (8)–(13) of
  [the transfer proof](../../../../archive/dormant_routes/native_25_26/stage25_20261124/source_transfer_theorem.md).
  Left annihilation has the upper rows of $S^{-1/2}$, right creation the
  lower rows of $S^{1/2}$. Their row inner product vanishes, whereas their
  CAR anticommutator need not vanish. Thus the inverse in (4) is valid,
  and reordering really does require the scalar terms. The two positive
  compressions have the common lower bound from the spectral interval
  for $S$ and its inverse. Finite-range norm approximation therefore works
  also for the inverse row map.
* In §3 each kinetic test is a finite sum of products of label-preserving
  factors from §5 of [the charge proof](../wilson_1212/README.md).
  On a touched bond either a finite representation cutoff remains or
  the original kernel remains. The continuous finite kernel divided by
  the strictly positive one-bond weight costs a finite constant at fixed
  coupling. Normal ordered creations and annihilations attach to the two
  adjacent densities in exactly the order of the coherent formula. The
  complete contraction commutes with Gauss projection. Only fixed tests
  are used before taking the strip separation large.
* For a projected energy at most $u<\rho$, the lower bound on the
  transfer power is $e^{-du}$ on that projection. At each fixed $d$ the
  trace ratio tends to one before the spatial subsequence limit. The
  projected norm squared is then bounded by a fixed-word constant times
  $e^{-d(\rho-u)}$. Taking that limit before norm closure avoids requiring
  any control on the growth of the word constants. The endpoint $\rho$
  is excluded from the interval in (1).

I reran [the finite test](../iterate_1212/check_odd_sector.py) with Python
isolated and bytecode disabled. Its 1,475 checks passed. The spectral
argument is analytic. The result restricts the mass section supporting an
interacting odd spectrum. It gives no even-sector gap, critical negative
mass estimate or physically normalized supersymmetry charges. I recommend
no further status change for this extension.
