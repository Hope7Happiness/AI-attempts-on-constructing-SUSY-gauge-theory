# One thermal fit for the four heat integrals

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2, C18 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [the characters and fixed data](overlap_volume_target_dec25.md)
through **a02909f1898daf6c1295396cd69046d5655284c6**.
For $0\le r\le3$ let $\widetilde{\mathcal H}_{r,s}$
be the comparison density at level $s$ after the
ordinary unmarked substitutions with character $r$.
The parameters are the **thermal** fitted numbers at
every step. We use the same Haar and tag law for all
four densities. We prove
$$
 \boxed{\displaystyle
   \frac{\|\widetilde{\mathcal H}_{r,s}\|_\infty}
               {\widetilde Z_0}
       \le \exp\{ C(1+x_s+w_0)V_s\}.}                               \tag{1}
$$
Here $w_0$ and the onset at a selected period are as in
[vacuum (2)–(3)](overlap_division_target_dec24.md),
blob **6936a3f4221a396b3ca9ba879d862c113940fb99**,
with the additional onset for comparison at level zero
in [division §1](overlap_gram_division_dec25.md).
The same $w_0$ works through the selected growing periods.
The norm uses the full ket with its exterior Hilbert norm.

## 1. Common short coefficients

Carry the paths for all characters using
[lifts §§1–2](overlap_occupied_lifts_dec24.md),
blob **fe1f110e8e3131c4253062172201c54d73afc2d4**.
Keep the auxiliary signed mass at the entrance,
the one-site pair state, all geometric tests,
stationary rows and real kinetic changes fixed.
The following checks extend the short-lift rule to
the comparison integral.

* The bands and all hybrids used in passing between
  references have the same rank congruence at every
  character by [bands (6)](overlap_occupied_bands_dec24.md),
  blob **f7332454fb005e30cec2a97a8cb97eaced2631b5**.
  Flat phase interpolation is used there only for ranks.
  All actual phases are real, so the same paired orientations
  and [charge projection (2)](overlap_occupied_rotation_dec24.md)
  apply. In particular a sign in a **pair** with two slots
  is the product of their frame signs even when both
  letters are creations.
* At entry [heat (1)–(5)](overlap_gram_heat_dec25.md),
  blob **811a954fedcb13e86aaf8f6061994c41a71e7e8d**,
  uses powers of the nearest-neighbor kernel. In each
  grouped block the frame change on an injective
  neighborhood is diagonal with signs, commuting with
  the norm cutoff of that block. The conjugations of
  the repaired quadratics keep every change test and
  every link of the two projected kernels. In an internal
  contraction the two frame signs at that coordinate
  cancel. Subtract the scalar at identity on its own
  path, including the sign on that path. The left
  mass insertion is on one site with two slots, so it
  contributes no sign change.
* In an integration step the two kernels in a contraction
  and the output projection use consistent lifts. The
  same applies to a signed displacement having both ends
  on the same type of letter. In [pair §1](overlap_gram_pair_dec25.md)
  the short constant is read with the two frame signs
  removed. Its stencil is on one site. No value of a
  long two-slot coefficient is moved to this stencil.
  For opposite types, the flat completion and compensating
  tail in [inherited §4](overlap_occupied_inherited_dec24.md)
  are formed from the lifted short input before restoring
  the endpoint signs. In the wave and coupling operations
  use the **numbers already found at** $r=0$, including
  the negatives of the stencils placed on enlarged supports.
  The numerical affine response and the short slope agree
  at every character. The long-frequency readings are
  not required to agree.

More explicitly, from one step to the next every
projected support contains its parent image with the spin
paths projected as nearest-neighbor or zero steps. In a
short output box the entire inverse image has a sign
trivialization on the finer lattice. It follows inductively
that before the global constant extraction the corresponding
short terms agree after removing their external frame signs.
For operations changing supports use precisely items 1–3
of lifts §2 and the three checks above. A scalar removed
in full at identity is kept as a separate number, and its
subtraction uses the original read of each summand.
This argument applies to assigned sets on which an
indicator has failed as well. It uses the same repair and
sampling probabilities in the compared frames.

Consequently the short pairing and affine conditions at
the next input hold with **the same** $v_s$ and scalar
stencils. One can write the unmarked calculation at $r$
using the same split $E_s+v_s U,K_s$ as in
[the integration step §§1–2](overlap_gram_step_dec25.md),
blob **a5ec21f813f8f210c6b1e30ad582369af11bfd24**.
There has been no new fixed-point solution and no
assumption that the other characters satisfy the
two mesh tests.

## 2. Bounds across the steps

We give details on the long terms since an estimate
of the short data alone would not suffice for (1).
Use [components §1](overlap_occupied_components_dec24.md),
blob **78e89b5f5123d3c7a9104642d7f2c4751a5217e4**,
with the size $W_s$ of step (1). Start at the finest
scale with heat (5), which is uniform in the signs.

For a step at $s$ suppose the input residual and
packing bounds are at most $2W_{s+1}$ and the mass
coordinate obeys step (2). For the entrance use instead
the heat bound and raw mass, as there. All the absolute
sums before the short cancellations have the same
bounds on every character. Indeed the kernels use the
same positive length majorants, the regulators for links
test the same chords, and the interior and exceptional
probability kernels are independent of these signs.
[Curved transfer (1)](overlap_occupied_curvature_dec24.md),
blob **c538a7143c6f641ae5ad171ee5424b01d4a746b8**,
uses a common flat spin line. Products of winding
kernels pay the sum of their individual path costs.
For example, at a principal singleton with $n^3\ge L$,
the unchanged input reserve in inherited (3) pays
$L^4e^{-p_0 n}\le15!/(p_0^{15}L)$ on this character
itself. At a short singleton the cancellations use §1.
For [generated (1)](overlap_occupied_generated_dec24.md),
blob **a13af93f6505d5b66921d18e16d2f1fcfe3a5bcb**,
the only thermal error in the stationary matching needs
a winding path or a path at least half a period long
relative to a chosen shortest path. The same length
argument of [stationary §5](overlap_occupied_stationary_dec24.md)
works with the union of the four possible winding
directions. All mask corrections still have the actual
enlarged supports. These bounds are taken before
absolute summation over the remaining long labels.
They do not use cancellation of two thermal winding
terms with different signs.

At zero wave this gives the bound
$C_A(W_s/L+L|v_{s+1}|)$ of step §2 before the readings,
with $C_A$ fixed before $L,h$ at the required support
reserve. Inserting the already chosen wave costs
$C_A h^2 |z_s|$ by [wave (4)–(5)](overlap_occupied_wave_dec24.md),
blob **98e52052436fd601bd05b5449c38bdfced0c89c0**.
The thermal $z_s$ satisfies step (3).
The short slope adjustment and the first scalar
response are common. For the finite-frequency
coupling correction, use its thermal size
$(t')^2|\Delta_s|\le C(W_s/L+L|v_{s+1}|)$ and the
corresponding bound for $d_{\rm loc}$. The algebra of
adding the clipped action and subtracting the same
stencils in [reset §§2–3](overlap_occupied_reset_dec24.md),
blob **24c9d1a2838b102f244d857bf10b0a29ab61f043**,
is valid for these fixed numbers. More precisely,
for the opposite-type short slope $Z$ of wave §3
and the second gauge change $d_q=d_{\rm loc}-\Delta_s$,
at the respective working cover exponents $A,A_1$,
$$
 h^2 e^{A m_L}|Z|+(t')^2 e^{A_1 m_L}|d_q|
            \le C_A'(W_s/L+L|v_{s+1}|).
$$
Apply wave (2) and reset (5) to the thermal arrays
as in step §2. Both momenta are at most $e^{-L}$,
with $L\ge\max(A,A_1)m_L$. This is the size bound
that pays for the enlarged copies on every character.
The failed-test bound is
step (4). In particular no mesh reading at the
changed character is used to conclude a zero there.

This gives the residual and packing bound
$$
  C_A'(W_s/L+L|v_{s+1}|)+ C_{L,h} e^{-c_L S_{x_{s+1}}^2}
      \le C_A'(L^{-1}+4L^{-1/2}) W_s
                     + C_{L,h}e^{-c_L S_{x_{s+1}}^2}
      \le 2 W_s .                                                    \tag{2}
$$
We used $W_{s+1}\le2W_s$ and step (2).
Choose the finite increases in the leading constants
before $L$, then delay $x$ as in step §2. This proves
the induction. In particular no growing set of
relevant signed-mass errors has been allowed.

## 3. Vacuum constants

Write $\widetilde u_{r,s}$ for the removed total
constant. At the entrance the only changing constant
is the value $u\operatorname{Tr}|H(1)|/2$ of heat §3,
where $u=\lceil(\log x_N)^2\rceil$. A trace term
changing sign has path length at least $n_N$.
By heat §2 the change costs $C u V_N e^{-c n_N}$.
In [reset (7)](overlap_occupied_reset_dec24.md)
the gauge normalizations and short constants are
identical. For the flat $\log\lambda_z(1,1)$
use the diagonal path expansion of curved transfer
and the wave expansion. The real logarithm is half
the Gram trace logarithm with its wave change.
Termwise its only possible differences come from
closed spin paths with nontrivial winding. They
cost $C_{L,h} V_j e^{-c_L n_j}$ at step $j$, using
the fine embedding and the smaller length rate.
Thus
$$
 \begin{aligned}
 |\widetilde u_{r,s}-\widetilde u_{0,s}|
   &\le C u V_N e^{-c n_N}
       +C_{L,h}\sum_{\substack{s\le j<N\\\mathrm{levels}}}
                                  V_j e^{-c_L n_j}\\
   &\le C'_{L,h} V_s e^{-c'_L n_s}.
                                                                    \tag{3}
 \end{aligned}
$$
In the last bound divide by $V_s$, use
$n_j=n_s L^{j-s}$, and absorb the fourth powers
and $u\le C_L n_N$ in half the exponential.
Indeed $n_0\ge C_L b(x)$ in first boxes §1 and
$b(x+\ell)\le 2 b(x)$ after delay. Iterate the
last bound and use $L>2$.

By (2) the absolute ket estimate of
[first boxes (1)](overlap_division_small_dec24.md),
blob **f96d956f87a57a263ab083e8f49b8460e0f8896c**,
applies with its own removed constant at every $r$.
To bound the denominator in (1) use
$e^{-\widetilde u_{0,0}}\widetilde Z_0
\ge \tfrac12 e^{-w_0 V_0}$ at the stated onset.
For the difference of the two thermal constants
at $s,0$ the common gauge terms, flat logarithms
and (2) give $C_{L,h}(1+\log x_s)V_s$ by summing
reset (7). The entrance constant cancels here.
Now (3) proves (1), including at $s=N$.

In particular for the total cost $D=D_0+D_1+D_2$
of [switch (4)](overlap_volume_switch_dec25.md) we have
$$
              0\le D=\log(\widetilde Z_3/\widetilde Z_0)
                    \le C(1+x+w_0)V_0 .                            \tag{4}
$$
This last estimate uses (1) at zero and integration
of the empty coordinate. The small difference in
(3) controls only the extracted constants. The final
bra can still distinguish the four spin characters.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
