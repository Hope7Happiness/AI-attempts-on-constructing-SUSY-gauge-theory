# Internal check of the Wilson signed band and local-law estimates

Issues #270 and #16. Main 96521ccab2fe4edeb7b144998da93f2a101f5bf7.
Li Botao (李博滔), operator. ChatGPT GPT-6 /root/wilson_algebra,
12 December 2026 UTC. I am a distinct same-family AI reviewer of
/root/wilson_uv's [signed estimate](../wilson/README.md), §§1–7,
and [local rate](../wilson/rates.md). Reviewed SHA-256 values
b74ccf7571fa2c19c471c710c17262df35e79fe868fb0398678e309c132336d0
and cb400ca57ea924d939cb438af21f5701bc6f6f9404feac148454b4b39dce4724.
This check covers those estimates only. The Ward identities, current
normalization and gate assessment require additional review.

I accept the following restricted results.

* **Negative mass.** The good-tile form pays $2q$ against $m\ge-q$.
  Retaining one quarter of $W$ still leaves $q/2$. Thus the auxiliary
  inverse has norm at most $1/q$, even if the original matrix is
  singular. In the compression argument $2hq-h^2$ is nonnegative on
  the full interval, including both endpoints. The triangular factor
  with off-diagonal norm at most two has determinant one, so its
  complementary exterior norm costs at most $3^{2k}$. Squaring the
  Pfaffian coefficient and using both exterior row volumes gives the
  stated $(3/q)^k$ bound after taking the square root. Polynomial
  continuity in $h$ is legitimate with the bad-site set held fixed.
* **Exceptional probability.** Each occurrence of a selected link in
  the Pfaffian consumes one coordinate at each endpoint, hence the
  uniform degree 24 in quaternion coordinates. The stereographic
  numerator of degree at most 48 is nonnegative. Its integral on a
  unit ball controls its coefficients without a lower bound on the
  Pfaffian. The conditional great-circle length costs one power of
  the cap scale beyond the ambient density factor, leaving the two
  transverse powers. The side-two cube has 17 chords after fixing the
  tree. Selecting a maximal axis and discarding maximality leaves 16
  distinct single-chord conditions. Conditioning works under the
  fixed tile comparison because the exterior decisions are then
  constant. The determinant cost $3^{6n_T}$ is absorbed by choosing
  $\alpha$ small before the large-box limit. The Neumann estimate
  requires $L^2/\beta\to0$, while $V e^{-L^4}$ beats every inverse
  polynomial for the stated lower logarithmic bound. These two
  uses of the tile size are consistent.
* **Local inverse and pressure.** The scalar norm of a transported
  column has edge energy bounded by twice the Wilson form. The
  dimension-four Sobolev estimate then bounds its fourth norm
  because $1/(qN^2)\le B/c$. The same bound for adjoint columns is
  needed in the residual estimate (13). Raising the mass by the
  specified amount costs the trace of diagonal entries, with no
  factor $q^{-1}$. In the smaller open boxes the crossing cost per
  site is bounded by $C/(\delta\ell)$ and the bad-box exponent
  $1/8+1/64$ is strictly below $1/5$. Keeping the auxiliary profile
  fixed in the pressure difference is essential. Translation
  invariance is used for the original law and its variation only.
* **Dilation.** The two curl projections differ on dimension at most
  a constant times the number of discarded faces, by extension of
  arbitrary interior edges and restriction to curls vanishing outside.
  A path filling costs at most $CH^2$. The two signs of the tilt
  $t=\beta^{-1/128}/H^2$ give (11). The six squared scaled chord
  means sum to nine, twice (9). Truncation and the Gaussian limit
  thus control the tails of each separately, without imposing
  symmetry of auxiliary tiles. In (13) the cutoff shell contributes
  $(J^4 J^{-16/3})^{3/4}=J^{-1}$. For $J$ of order $T^{1/4}$ the
  frame displacement and logarithmic factor are within the stated
  $T^{-1/8}$ error. Projecting all but at most two clovers lets one
  apply the second-moment bound. A fixed positive power loss in the
  observation scale is harmless for the displayed subpower choice
  after taking the Gaussian tail power sufficiently large.

The free inverse has sign $D_W^{-1}C^{-1}$. The local comparison
retains the complete Majorana minor and the physical signed
denominator. The separated odd-cluster bound has decay on the
logarithmic trajectory in the mass band. This does not identify a
critical root in that band, treat unbounded moments of arbitrarily
many clovers on that trajectory, or establish an interacting
fixed-distance law. I recommend these as accepted suppliers within
those restrictions, with no independent full-gate conclusion.
