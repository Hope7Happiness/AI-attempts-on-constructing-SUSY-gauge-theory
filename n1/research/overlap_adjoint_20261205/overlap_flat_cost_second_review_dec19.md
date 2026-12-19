# Independent addendum: flat-cost review at pin 897b3d7

## Pin and replay

I audited the recovered checkout at pin 897b3d7130f9a4a1b94c3bbfa082ee1d08fd2512. The checkout was clean; no checkout file was edited. The flat-cost checker was replayed with git show and python3 -I -B.

Output: Overlap Haar order, flat tangent and cancellation: 197403 checks passed.

The new flat-cost text updates the rectangle reference to 9ad7198e175f36911aab5cbbc2811edb84a980b4 and adds ordered-face, Haar-cap, and shifted-shell details. The rectangle checker remains unchanged and the rectangle replay at the updated pin remains 41809 exact entries passed.

## Added face and Haar details

The displayed temporal plaquette ordering uses the top spatial link at time t+1, and backward slice generation makes that link's retained temporal-face occurrence unique at the integration step. The bottom-link occurrence is on the next slice already integrated. The restriction t <= N-2 excludes the seam. This closes the earlier informal Haar-order point, subject to the imported statement that omitted collar factors lie in [0,1].

For an adjoint chord threshold epsilon/sqrt(beta), the two SU(2) neighborhoods have radius arcsin(epsilon/(2 sqrt(beta))). The explicit bound radius <= pi epsilon/(4 sqrt(beta)) gives the stated total Haar cost pi^2 epsilon^3/(48 beta^(3/2)); this is correct for beta >= 1 and epsilon <= 1.

## Shifted-shell detail

The unit-cube enlargement gives a uniform four-dimensional shell count bounded by pi^2[(k+2)^4-(k-1)_+^4]/2, independent of the common holonomy shift. Together with v >= c |n+alpha|^2/N^2 in the centered zone, this supplies the claimed O(1+log N) reference trace. The bound is an upper estimate; it does not assert an exact shell asymptotic.

## Necessary correction on singular values

The phrase in my previous review that the flat singular values are O(N^(-2)) was imprecise. The source text's v is the squared singular value, namely an eigenvalue of H0=D0^*D0. What is proved for the twelve selected flat reference vectors is only

v <= C/N^2.

Thus the singular values themselves are bounded above by C/N, not C/N^2. No uniform lower bound is proved for these twelve values: an exact charged thermal resonance can give v=0, and holonomy choices can make a shifted momentum arbitrarily small. Therefore neither v nor its square root is established to have a two-sided Theta order uniformly in the flat holonomies. The proof uses only the upper bound for the low-reference contribution and separately uses lower bounds for general shifted shells in the reference-trace estimate.

## Remaining status

The new details remove the previously noted underexpansion in face ordering, Haar constants, and shifted shell counting. The result remains conditional on imported rectangle, pressure, Hessian, and source-minor estimates. It establishes individual cancelling costs of order N^2/beta and the auxiliary band lower bound, but not a lower bound on their difference, a physical continuum theorem, or C14-C18 closure.

Signed by OpenAI GPT-5.6 Luna / Li Botao, 19 December 2026 UTC.
