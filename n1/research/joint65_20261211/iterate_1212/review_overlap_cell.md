# Independent analytic review of the thermal overlap cell obstruction

Li Botao (李博滔), operator. Internal AI reviewer ChatGPT GPT-6,
`/root/second`, distinct from author `/root/wilson`.
Issue #305, adjoint overlap C14. Input main
e0db2ff6877dbcad0645d7fe72ad54e410580f7c.

- [Proof](../wilson_1212/overlap_cell_obstruction.md), SHA-256
  `b7d67de5cbce3a0b825d54e039720bca3326452dd6ea8ea5db14928752e7cb3c`.
- [Checker](../wilson_1212/check_overlap_cell.py), SHA-256
  `b7d7270b8186df66d43276ad61bf68c150442b3234e9d0304beddae37be232d5`.

**Decision.** Accept the stated obstruction. Keeping every local
side-two covariant Laplacian uniformly above the displayed
inverse-coupling scale still allows a thermal zero with strictly
positive lifted top. The ratio is essentially unbounded even within
the specified action window. No gate or grade changes. I propose
separate exceptional angles in [another calculation](overlap_blind.md),
whose review is separate from this one.

I read the cited physical measure, collar, non-Abelian seed,
in-range example, fixed-resolution saturation identity, and the
literal November definitions in Operator/Gap.lean lines 20–50 and
Lattice/Overlap.lean lines 52–64 of OpenAI-chiral-20261115 at
986dd35e0c0c930b90b0cd5886fb066ff7126be0.

1. In the Hermitian $T_i=\sigma_i/2$ convention the quaternion product
   has the minus cross product. Conjugation of the second axis by the
   first rotation gives $(1-2s_i^2)v-2c_i s_i u\times v$.
   Multiplication by the inverse second link gives the displayed
   quaternion in the paper. The three deficits are
   $2\sin^4(\alpha/2)$ and twice $2\sin^2(\alpha/2)\sin^2(\tau/2)$.
   Since $\pi/(Nh)\to0$ and $|\alpha/h-1|<h$, their rescaled sum
   tends to $9/2$ uniformly. The chord at most $2h^2$ is eventually
   smaller than the positive inner collar, with no extra cut.
2. At a vertex of maximum norm the three signed normals form an
   orthonormal frame up to signs, so at least one squared transverse
   component is at least $2/3$. The vector-part bound on the chosen
   loop gives root displacement at least $h^2/128$. The four-step
   Cauchy–Schwarz estimate gives
   $\lambda_2\ge h^4/(128^2\cdot8)=2^{-17}h^4$.
   Edge multiplicity eight and vertex multiplicity sixteen double
   the lower bound in the global form. Thermal boundary signs
   telescope on the contractible cubes, including seam translates.
3. The charged color vector has $J_3 v=v$. The forward temporal
   shift acts by $e^{i\tau}e^{-i\tau}=1$ also on the seam. The
   spatial sine term is proportional to
   $(J_1+iJ_2)v$ for spin up in either off-diagonal Clifford block.
   Its vanishing leaves $H_0=-\cos\alpha$ on the vector, and
   multiplication by chirality makes the Hermitian sign equal to
   minus that chirality. The actual half-overlap vanishes. The
   conjugate construction supplies the other color weight.
4. Holding $\tau$ fixed and setting $\alpha=0$ leaves the two charged
   covariantly constant colors, each with all four spin components.
   The neutral thermal line is antiperiodic, and a free corner with
   a momentum $\pi$ has positive Wilson mass term and cannot give
   a half-overlap zero. The transported average is isometric on
   that eight-dimensional kernel. Thus the lift determinant is
   analytic and nonzero at zero angle. Its isolated roots can be
   avoided in the required open interval at every sufficiently
   large cutoff. The kernel intersection and oriented positivity
   are exactly those of the original saturation identity.
5. The path to the free thermal identity lies in the open collar.
   Real analyticity of the vacuum Pfaffian, positive at that identity,
   excludes an open set of zeros on this component. The continuous
   lifted top is positive at the selected field, and the strict
   action and energy windows persist in a neighborhood. Positive
   vacuum points arbitrarily close give every strict finite ratio
   exceedance on an open set of positive physical probability.
   This logic does not give a lower bound on that probability
   uniform in cutoff or in threshold.

I replayed

```sh
python3 -I -B n1/research/joint65_20261211/wilson_1212/check_overlap_cell.py
```

Both spin-color weights and three symbolic plaquette pairs passed.
These are exact finite identities. The essential supremum conclusion
uses the analytic argument above.
