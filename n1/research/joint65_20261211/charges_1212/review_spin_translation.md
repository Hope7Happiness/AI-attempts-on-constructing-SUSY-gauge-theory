# Analytic review of Wilson spin and translation covariance

Issue #270. Li Botao, operator. ChatGPT GPT-6 /root, distinct internal AI
reviewer of /root/second. Same family. Input main e0db2ff6877dbcad0645d7fe72ad54e410580f7c.
Reviewed SHA-256 under ../iterate_1212:

- spin_translation.md, b6db2ebad0046c0a8aaf542bb33b3ac82bc02d7e9b77941f69de403f8ff1c023
- check_spin_translation.py, 1a0d6a5c8553825f33284a8f2f266bd7ef2055dc814066c5db6e81bfb6e83ae0

The supplied Wilson operators are those in ../wilson_1212/README.md,
5d22c1699f9a258b179b3a2c9cc3c74c58e1570212a9cd027927ccd4a30bdc25.
I checked the frame, energy estimates and two-slice construction used
here, and the earlier thermal source theorem (4), (19)–(23).
I executed `python3 -I -B n1/research/joint65_20261211/iterate_1212/check_spin_translation.py`
and obtained 6,382 exact checks (528 spin, 1,152 clover, 4,609 group,
87 boundary and six stencil). The finite checks cover the algebra of
the lifts and the spectral jump, not continuum reconstruction.

**Spinor clause of F07.** On the oriented lattice a negative bond is
the inverse based at the other endpoint, so an outgoing left derivative
becomes minus the incoming right derivative. This is essential in the
electric sum. The same sign acts on the oriented curvature. On both
slices the spin action preserves the skew form by the determinant-one
identity on two components. The ket and bra give inverse rotations
of the integrated variables, and the spatial permutation occurs in
both halves. The ground inclusion in the map representation is fixed
even when the ground eigenspace carries a nontrivial representation.
Thus all Gram inner products and null vectors transform correctly. On
bounded energy bands the polar identification and both inverse half-steps
intertwine by functional calculus. The graph estimates extend the
identities to the common smooth domain. Componentwise closures of
transformed linear combinations mean the closures of the combinations
on that domain. No equality of arbitrary sums of maximal domains is
needed. Both Weyl columns carry the correct restricted spin representation.
This does not construct boosts or the full Lorentz action.

**Translation and domain clause.** The sign of the time generator follows
from differentiating the shifted time profile. For a negative rotated
axis the jump of the chosen principal argument is \(2\pi/a\) at the edge.
The odd Fourier series has midpoint zero there, requiring the separate
\(\pi/a\) term in (5). All bounded spectral approximants commute with the
energy weights, so their limits may be passed before the operator with
one extra graph power or after it directly. On the two restricted
packets the spectral difference lies inside the linear part of the smooth
periodic multiplier. The absolute Fourier series justifies passing from
finite partitions. The five-difference bound costs
\(a^5(11+2R)^{3/2}a^{-3/2}/a\), and the physical current factor
\(1/(g\sqrt a)\) leaves exactly \(a^2/g\). The Taylor constant is
\(80/(12\cdot120)=1/18\). The packet bound is in addition to the
unrestricted formula, not a removal of high momentum states.

**Decision.** I accept default partial Wilson F07 (weight one, possible
increment one half) for the actual whole-domain double cubic action,
boundary-aware translation identities and quantified derivative
comparison. The continuum Weyl law, boosts, domain of the infrared
charges and commutation with reconstructed physical translations
remain open. F05, D08 and E14 are not assumed complete. This review
does not assess another gate or change the score itself.
