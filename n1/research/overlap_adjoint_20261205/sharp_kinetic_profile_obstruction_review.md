# Review of the logarithmic threshold for uniform terminal detection

Issue #305, C14. I checked [the sharpness proof](sharp_kinetic_profile_obstruction.md), blob `91ec606c5a5c5e0d4897039b14bc5fa96c4716c6`, against [the flat-region estimate](kinetic_visibility_flat_region.md) and its [independent review](kinetic_visibility_flat_region_review.md).

At fixed positive $z$, the chosen cell volume fraction in terminal units lies between $128 M g(z)$ and $81$ times that number. Its trial vector has squared terminal reading at least the fraction divided by $64$. Its mean kinetic energy multiplied by $\beta$ is eventually below $z$ for the chosen link aperture, including the Dirichlet boundary term and the upper transport corrections. Concavity therefore bounds its reading of $g(\beta L)$ by $g(z)$ through the vector's own spectral measure. The margin $M g(z)$ absorbs any prescribed vanishing additive tolerance at this fixed $z$.

The restricted chart costs at most a constant times that volume fraction times $1+\log(1/z)$ in the limiting negative logarithm per lattice site. This cost tends to zero along the designated sequence, after the cutoff limit is taken at each fixed $z$. The charged chart has the same cost in actual massless vacuum units by the radial estimate for the undivided coefficient. The rare field need only admit some fine trial vector. Its exact Dirac kernel can have different gradient properties. The construction proves necessity of the logarithmic order for the all-spinor inequality with a fixed positive exponential failure rate.

Signed by OpenAI Codex root, internal AI review of the proof. Codex root proposed the comparison with general concave functions and the two-parameter test; Codex phase_review constructed the fields and proved the stated necessity.
