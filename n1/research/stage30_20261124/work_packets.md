# Work packets for the requested 30-point target

Assessment starts from map version 1.0.0 at published commit
`cff26453f45907d23767506992f8e8e0bca3899c`: original native 24,
four-corner native 25, Wilson–Majorana 15. The target is 30 on one route.
The 75 acceptance statements, their dependencies, and their weights remain
unchanged during this assessment. A partial result earns no fraction of a point.

The additional main-branch evidence inspected here is
`8996ab7a3c8f15fce8c03bd686449d415038c09c`, four commits after the previous
assessment at `0680103e15cc6f5703fedf3ab9899c3a4b94a151`, followed by
`58662c2ce8138f5fac997b37a116c6de782aa406`. The latter adds local axial-charge
and neutral paired-mode probability results. The two scope reviews in
`infrared/` record why these do not close a physical source or continuum gate.

| Packet | Milestone and available credit | Concrete completion test |
|---|---|---|
| Actual coupling matching | C09, 1 | Compute the logarithmic coefficient for the actual compact integral with its full fine factors; identify the physical coupling and its relation to the earlier stationary-background calculation. A finite scale-three matching constant must not be equated with the universal logarithm without proof. |
| Small-field integration | C11, 2 | Give actual local gauge charts and a critical joint source domain; integrate all fine gauge fluctuations in the small-field region, retaining the non-small free Majorana quadratic exactly, with volume- and step-independent constants and nonlinear reconstruction control. |
| Complement | C12, 2 | Bound the excluded configurations in the same joint source norm, including spatial combinatorics, topological configurations, and accumulated scale losses. A mean bosonic action estimate is insufficient. |
| Complete quartic alternative | C07, 1 | Upgrade the known full leading coefficient to a finite-coupling rooted local bound under the complete actual conditional gauge law, with complementary backgrounds accounted for. |
| Massless-source alternative | C14, 2 | Bound complete physical source coefficients, including saturation on Dirac kernels, under the normalized physical gauge law at physical resolution. A lower bound for one mass correlation does not supply this upper bound. |

The first three packets would give the requested arithmetic
`25 + 1 + 2 + 2 = 30` if their entire acceptance statements were proved.
This is a work target, not a completion claim.

Each authored theorem must state its domain and quantifiers. In particular:

* A convex good-field subset is not the full admissible fiber.
* Fixed-volume Laplace asymptotics do not establish a uniform multiscale
  induction on the logarithmic coupling trajectory.
* A thin-edge gauge observable and a cell average are distinct, even in the
  free theory. Their exact comparison must precede a claimed transfer.
* A positive partition ratio containing all source minors is a useful
  reduction only if the required bound on that ratio is also proved.
* The original and four-corner gauge actions require separate application
  of hypotheses. Their normalized expectations are not equal by symmetry.

Separate internal review precedes every proposed completion. Finite
certificates verify only the identities they execute.

## Outcome of the native exploration and the coherent alternative

The native four-corner C09 matching proof passed independent review,
raising that route from 25 to 26. The actual admissible gauge fiber is
nonconvex even at arbitrarily small thresholds. A complete-domain
Poincare estimate, simultaneous bad-link tail, critical Gaussian
extraction, and an exact positive-mass representation of the full
physical source norm were developed. Their missing connected norm,
general coarse-field complement, or physical partition-ratio bounds
are stated in their individual packets. They receive no additional
completion credit.

The exact thin-edge pushforward also has growing free transverse
covariance at repeated scale changes. This prevents an unproved
identification with a stationary cell-average comparison. It does not
invalidate the single-step one-loop matching statement.

To continue toward 30, the already registered Wilson--Majorana route
was developed separately. Its starting score is 15, and the fifteen
fixed completion tests are listed in
[the common Wilson model](wilson/scope_and_packets.md). All use the
same full compact measure, antiperiodic temporal trace, spatially
cubic boxes, physical source normalization and common bare-mass
interval. No native completion is pooled into its score.

The final score is determined only by the pinned ledger after the
independent reviews. The original native five-point plan above is
retained as an account of the research target, not relabeled as an
achieved theorem.
