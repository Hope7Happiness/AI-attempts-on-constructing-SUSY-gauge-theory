# An exponentially local solution of the three-gluino Ward equation

**Proposition.** Use the cell-blocked gluino action and the linear variation of the gauge links constructed in §§2–6 of the [blocked kernel calculation](blocked_gluino.md). At cubic order there exists a translation-invariant, exponentially local variation of the gluino, quadratic in gluinos and linear in the constant supersymmetry parameter, satisfying

$$
\left.(\delta_0 S_3+\delta_1 S_2)\right|_{A=0}=0
$$

for arbitrary fermion fields. Here $A=0$ sets the gauge-link fluctuation to zero after variation. This equation is the pure three-gluino component of the classical supersymmetry Ward identity. The proof gives analytic division near zero momentum and uses Cartan's theorem B to obtain a periodic solution. It does not require a choice of quadratic gauge action.

## Exact variation of the blocked action

For a coarse column $v$ and independent row $\bar v$, use the stationary continuum lifts $\psi=2L^{-1}\Pi_A^\dagger v$ and $\bar\psi=2\bar v\Pi_A L^{-1}$. The defining equations give

$$
v-\Pi_A\psi=Dv/2,\qquad \bar v-\bar\psi\Pi_A^\dagger=\bar vD/2,\qquad
\not D\psi=\Pi_A^\dagger Dv .
$$

Differentiate the stationary quadratic form with respect to the link background at fixed $v,\bar v$. All derivatives of the stationary lifts cancel by their equations. The remaining identity, also valid off shell, is

$$
\bar v\,\delta D\,v
=\bar\psi\,\delta\not D\,\psi
-\bar\psi\,\delta\Pi_A^\dagger Dv
-\bar v D\,(\delta\Pi_A)\psi .
$$

The last two terms already contain a coarse external field equation. For Majorana rows the transpose relation turns a left field equation into one on the corresponding external column. [Exact matrix check, including the variations of the cell average](blocked_dirac.py)

## Division near zero momentum

In this calculation a trilinear expression is taken modulo the free equations if its difference is a sum of trilinear expressions with **holomorphic coefficients**, each containing $D(k)\chi(k)$ on one external leg. Keeping this analyticity is necessary for an exponentially local correction.

At the flat background let $\psi_l(k)$ be the continuum amplitude of the lifted gluino at momentum $k+2\pi l$ for $l\in\mathbb Z^4$. For small complex $k$ all nonzero reciprocal images are regular. Fourier transformation of $\not D\psi=\Pi_0^\dagger D\chi$ gives

$$
\psi_l(k)=[\mathrm i\gamma\cdot(k+2\pi l)]^{-1}\Pi(k+2\pi l)D(k)\chi(k)
\qquad(l\ne0).
$$

The coefficients are holomorphic as a sequence in the cell $H^1$ norm. For large $l$ the first Sobolev weight cancels the inverse Dirac decay, while $|\Pi(k+2\pi l)|$ is bounded by a constant times $\prod_{\mu=1}^4(1+|l_\mu|)^{-1}$, a square-summable bound. Using the first stationary equation and the regular part $R(k)$ of the free propagator yields

$$
\Pi(k)\psi_0(k)=\chi(k)-R(k)D(k)\chi(k),\qquad
\mathrm i(\gamma\cdot k)\chi(k)=
\big[\Pi(k)^2\mathbf1+\mathrm i(\gamma\cdot k)R(k)\big]D(k)\chi(k).
$$

In particular $(k\cdot k)\chi(k)$ is an analytic multiple of $D(k)\chi(k)$ by a second Clifford multiplication. Thus, modulo the free equations, every lifted external leg equals its single continuum image of amplitude $\chi(k)/\Pi(k)$. The same holds after the smooth link reconstruction and the decaying convolution defining the gauge-field variation. All these operations are bounded on the cell functions appearing above. In particular, the product of two $L^2$ spinors against the smooth reconstructed potential is integrable by Cauchy–Schwarz.

Take independent small momenta $r,s$ and set $h=-r-s$. After reducing all three legs, the common denominator of the cyclic Ward contributions is $\Pi(r)\Pi(s)\Pi(h)$. The direction matrix between the two spinor currents in the term with varied leg $h$ is

$$
\mathrm d\nabla^0(h)F(h)=\mathbf1-(h\cdot h)
\big[\mathrm d\nabla^0(h)\mathrm d\nabla^0(-h)^T+(h\cdot h)\mathbf1\big]^{-1}.
$$

Here $F$ is the explicit continuum-to-link multiplier of §6. The bracket is invertible at the origin. The second term multiplying the spinor current of the $h$ leg contains $(h\cdot h)\chi(h)$ and therefore lies in the analytic field-equation module. The first term cancels with its cyclic partners by the four-dimensional Fierz identity for arbitrary spinors. The cyclic Ward expression belongs to that module throughout a complex neighborhood of $(r,s)=(0,0)$. This argument divides by an invertible matrix and by the nonzero cell form factors, including at intersections of the three mass shells.

## Periodic exponentially local correction

Away from the origin on the **real** torus of $(r,s)$, at least one of $D(r),D(s),D(-r-s)$ is invertible. Using that one inverse gives another holomorphic field-equation factorization in a neighborhood of the point. The cubic vertex is holomorphic near the whole real torus. In the stationary-variation formula, the single-link reconstruction and blocking derivatives have bounded support, and the continuum resolvents and the gauge-field variation have exponential cell bounds.

Use multiplicative coordinates $e^{\mathrm i r_\mu},e^{\mathrm i s_\mu}$. Compactness gives a product of eight open complex annuli around the real torus covered by the preceding neighborhoods. Make its widths small enough that the three momentum symbols are holomorphic there. Consider the linear map on coefficient tensors that takes three trilinear tensors to their sum after inserting $D$ on their respective external legs. It is a matrix of holomorphic functions between finite free sheaves, since spin, color, the parameter and the three legs have finite dimension. Its kernel and image are coherent analytic sheaves. The Ward tensor is a global section of the image by the local factorizations just proved.

A product of open annuli is Stein. Cartan's theorem B makes the first sheaf cohomology of the kernel vanish. The exact sequence from the kernel to the free source to the image therefore gives a global holomorphic preimage of the Ward tensor. On any smaller closed product of annuli its coefficients are bounded. Shifting the eight Fourier contours gives exponential decay in the two relative lattice positions. Relabeling the three identical fermions under the Fourier pairing puts the three terms into a single pairing of the Majorana equation with a quadratic variation. The constant invertible $C$ and the Grassmann permutation signs implement this relabeling. Taking the negative of this variation gives the proposition. Finite permutations of legs preserve a smaller common strip. Averaging the coefficient tensors over global $SU(2)$ rotations preserves the factorization and gives color equivariance. [Grauert and Remmert, *Theory of Stein Spaces*](https://doi.org/10.1007/978-3-642-18921-0)

This proves existence of the correction in this channel. Its analytic germs near zero are given above. The global lifting step allows multiple representatives. The matched gauge action gives the complementary mixed Ward equation and free physical closure. [Mixed Ward proof](mixed_ward.md)
