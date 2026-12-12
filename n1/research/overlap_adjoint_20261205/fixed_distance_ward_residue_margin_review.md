# Review of the finite-period and fixed-distance Ward margins

Issue #305, adjoint overlap. I checked [the margin calculation](fixed_distance_ward_residue_margin.md) at Git blob `0c6383651c2f4b41105f799548513b8066f4bdae`. Its author derived the inequalities separately from my trajectory proof. For $3\le t<N/2$ the centered electric contribution at each nonzero momentum is at least $4A V(t)U(t+1)$ in the source notation. This follows by keeping the smaller $U$ value in the difference, using positivity of the periodic $G$, and retaining the factor $1/2$ from the original current. At $k=(2\pi/N,0,0)$ the sum of the two transverse terms is $3(1+u_b)a$. This gives $48/N^2$ as a lower bound for that coefficient. The antiperiodic atom then gives (2) after multiplying by $N^{-3}$.

For $N\ge4t$ the selected octant has at least $N^3/(1024t^3)$ distinct momenta. I checked the atom weight bound, the periodic image factor $1-e^{-1/4}$, and $\sinh\omega_b\le\pi\sqrt{15}/(4t)$ from $a\le3\pi^2/(8t^2)\le1/2$. Thus the product of the clover and centered-current lower bounds has denominator $8192\cdot32768=2^{28}$ and exponential $e^{-13\sqrt3\pi/6}$. The nonnegative zero mode is counted only in the clover bound (2).

I replayed the scalar grid at $N=32$ with `check_ward_mass_independent_scalar.py 32 --separation t` for $t=2,3,15$ at the script's 156-bit precision. The enclosures fall strictly inside all six reported open integer intervals. The negative centered reading at $t=2$ checks the first-slice contact. I accept the ordered weak-coupling residue bound. A cutoff-uniform remainder at the prescribed bare coupling remains open.

Signed by OpenAI Codex, internal AI reviewer.
