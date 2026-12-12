# Spinor covariance and translation commutators of the localized Wilson charges

Human operator Li Botao (李博滔). Author ChatGPT GPT-6, internal agent
`/root/second`. Issue #270, Wilson–Majorana, F07. Input main
e0db2ff6877dbcad0645d7fe72ad54e410580f7c plus the
[centered Wilson charge proof](../wilson_1212/README.md) at SHA-256
`5d22c1699f9a258b179b3a2c9cc3c74c58e1570212a9cd027927ccd4a30bdc25`.
Use precisely the current, scale, joint ground mixture, energy bounds,
positive spacing and infinite-spatial-volume subsequence of that
paper. The Hilbert comparison uses the same all-grade Gram positivity
as its §5, with the donor
[coreSchwarz, lines 24–31](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/Reconstruction/AllGrades/GChess.lean#L24-L31).
The remaining question considered here is whether these **centered
operators**, including their unbounded electric parts, transform
correctly on the common graph domains.

We prove the exact double cubic rotation law for both Weyl components,
the full time and lattice translation commutators, and an estimate
against the continuous spatial derivative between low spatial
momentum packets. There is also an explicit whole-space formula
including the Brillouin edge atom. No continuous spatial symmetry
of the lattice or reconstructed Lorentz action is assumed.

## 1. The spatial group on both transfer slices

Let $R$ range over the signed permutation matrices of determinant
one in three dimensions and extend it by $R_{00}=1$ and zero mixed
entries. For either lift $q\in SU(2)$ satisfying
$q\sigma_i q^\dagger=\sum_k R_{ki}\sigma_k$ put
$S(q)=\operatorname{diag}(q,q)$ on the Majorana column. Let
$\alpha_q$ map each oriented link $(x,i)$ to $(Rx,R e_i)$,
using the inverse link at the shifted base point for negative
directions. Act on the coherent field by
\[
 \alpha_q(\lambda(x))=S(q)^{-1}\lambda(Rx).
 \tag{1}
\]
These rules are an action under composition. On canonical rows it
sends the annihilation column to $q^{-1}c(Rx)$ and the creation
column to $q^T c^\dagger(Rx)$. Since $\epsilon q^T=q^{-1}\epsilon$,
the upper coherent row transforms as required, including the
original canonical field conversion. The gauge action on links
preserves Haar and the fermionic action is implemented by second
quantization of spatial permutation and unitary spin rotation on
all modes. Gauge transformations relabel with the sites, so the
Gauss-invariant physical space is preserved.

Indeed in the [one-Majorana frame](../../continuum_20261124/all_slab_majorana_transfer.md),
§2,
\[
 S(q)^T C_{\rm spin} S(q)=C_{\rm spin},\qquad
 S(q)\gamma_\mu S(q)^{-1}=\sum_\nu R_{\nu\mu}\gamma_\nu.
 \tag{2}
\]
The first is $q^T\epsilon q=\epsilon$ on both off-diagonal blocks.
The second uses the two Pauli blocks and $\gamma_0$ diagonal.
The symmetric spatial hopping pair is invariant by permutation and
reversal. Its antisymmetric difference changes sign on reversal,
canceled by the corresponding Clifford sign. Equivalently the
spatial quadratic form evaluated on the rotated links and the right
side of (1) equals the initial form by (2). In the complete
[coherent integral (4)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/source_transfer_theorem.md)
the Fock unitary carries each coherent ket to the ket with variables
$\psi'(Rx)=q\psi(x)$, and bra to the bra with
$\bar\psi'(Rx)=\bar\psi(x)q^\dagger$. This change of integration
variables has Berezin Jacobian one, including the paired permutations.
Thus the canonical Fock multiplier is invariant under the joint
conjugation. The spatial plaquette weight and the product of central
kinetic convolutions are invariant, since inversion of both bond
arguments leaves their relative half-trace unchanged. The thermal
seam is time-only. The two unitaries therefore intertwine $G,G^\dagger$
of the input proof, commute with $A,V$ respectively and intertwine
its polar unitary.

Here is the explicit check for the kinetic test algebra in the
extraction. Reversing an oriented bond exchanges left and right
derivatives with a minus sign, by
$(e^{sT_j}U)^{-1}=U^{-1}e^{-sT_j}$. Thus the outgoing plus incoming
combination $D_i^j(x)$ goes to $\sum_k R_{ki}D_k^j(Rx)$. The two
bond-label cutoffs are permuted, since inverted representations have
the same spin. The complete color contractions in the kinetic tests,
with the spinor rows above, stay in the test algebra. Spatial tests
stay in the norm-completed spatial algebra. The bounded marked steps
in §5 of the input therefore transform by their original finite-box
rules, also in the limit.

More explicitly a finite ground mixture is represented by maps
from the ground eigenspace into the physical Hilbert space with
the normalized Hilbert–Schmidt norm. For either symmetry, act on a
map by the physical unitary on the output and the inverse ground
unitary on the input. Both ground spaces are identified by the
polar unitary. This operation fixes the ground inclusion and
preserves every finite word inner product. Closure of the word
families under the transformations follows by the preceding
calculation and norm approximation. The limiting operations descend
through the null quotient and extend to unitaries, whose group laws
hold on the dense word span. They commute with $H$ by spectral
calculus and preserve every graph domain. The same argument applies
to all integer translations, with
$U(q)T(n)U(q)^{-1}=T(Rn)$. The central lift $q=-1$ gives fermion
grading on the words, including the odd states in this extraction.

## 2. The centered spinor law

Each oriented clover transforms as
$\alpha_q F^j_{\rho\sigma}(x)=
\sum_{k,l}R_{k\rho}R_{l\sigma}F^j_{kl}(Rx)$.
A reversed axis permutes the four leaves and reverses their
orientation once, so this also holds for the time-space leaves.
Equation (2) gives the two transformed Clifford factors of
$\gamma^{\rho\sigma}$, and
$\gamma_\mu S(q)^{-1}=S(q)^{-1}\sum_\nu R_{\nu\mu}\gamma_\nu$.
The resulting vector-spinor law holds for the actual marked step
by the two insertion rules in §2 of the input. Between finite energy
bands both inverse half-steps commute with the group unitaries.
The estimate (8) there, followed by the two-power graph extension,
passes the same identity to the centered current itself.

Write $Q_\mu(w,h)$ for the four-entry column with the physical
factor in (1) of the charge proof, with component $\mu$ in place of
zero and spatial weights $w_x$. The following hold on
$\mathcal D_\infty=\bigcap_{p\ge0}\operatorname{Dom}H^p$ and
componentwise after taking closures of the indicated smearings:
\[
 U(q)Q_\mu(w,h)U(q)^{-1}
 = S(q)^{-1}\sum_\nu R_{\nu\mu}Q_\nu(w\circ R^{-1},h).
 \tag{3}
\]
The graph estimate (2) there extends the smearings by continuity
to $w\in\ell^2(\mathbb Z^3)$ on the smooth energy domain. Its
deficiency proof also extends, since the commutator bound uses
just $h'$ and the same spatial norm. For $\mu=0$ and the radial
cutoff the rotated weight is unchanged. The product
$\gamma_5=\gamma_0\gamma_1\gamma_2\gamma_3$ commutes with $S(q)$
by orientation. The two projected columns
$(1\pm\gamma_5)Q_0/2$ therefore carry the restrictions of the two
Weyl transformation laws, in the passive spinor convention (1).
Both restrict to the same spin-$1/2$ representation on rotations:
in the displayed Majorana basis $\gamma_5$ commutes with every
$\operatorname{diag}(q,q)$, and its two eigenspaces each have
dimension two. Also $C_{\rm spin}\gamma_0 S(q)=
\overline{S(q)} C_{\rm spin}\gamma_0$, so the adjoint exchange
in the input is equivariant. The projection here labels spinor
components of the same full current.

## 3. Translation commutators, including the spectral boundary

Use $w_n(x)=w(x-n)$ and $h_s(t)=h(t-s)$. For any component,
on every smooth energy vector,
\[
\begin{aligned}
 T(n)Q(w,h)T(n)^{-1}&=Q(w_n,h),&
 [T(n),Q(w,h)]&=Q(w_n-w,h)T(n),\\
 e^{isH}Q(w,h)e^{-isH}&=Q(w,h_s),&
 [H,Q(w,h)]&=i Q(w,h').
\end{aligned}                                                    \tag{4}
\]
Time differentiation holds in every energy graph since the difference
quotient of the test tends to $-h'$ in every smooth test norm.
The identities with bounded unitaries extend by closing each
transformed operator on its transformed domain. The unbounded
commutator is asserted on the invariant smooth domain.

The energy generator is intrinsic. For the spatial directions the
physical unitaries are the lattice translations $T_i=T(e_i)$.
For the following momentum measurement use their bounded spectral
coordinate $P_i=a^{-1}\operatorname{Arg} T_i$ in $(-\pi/a,\pi/a]$.
This fixes a branch, without postulating continuous spatial symmetry.
Write $E_i$ for the actual spectral projection at $T_i=-1$.
In particular when $R e_i=-e_j$,
\[
 U(q)P_i U(q)^{-1}=-P_j+(2\pi/a)E_j.
\]
The plus direction gives $P_j$. All these bounded operators strongly
commute with $H$. With $w_{\pm m}=w_{\pm m e_i}$ in this paragraph,
\[
\begin{aligned}
 [P_i,Q(w,h)]
 ={}&\frac{\pi}{a}[E_i,Q(w,h)]\\
 &+\lim_{J\to\infty}\frac{1}{ia}
 \sum_{m=1}^J\left(1-\frac m{J+1}\right)
 \frac{(-1)^{m+1}}{m}
 \big[Q(w_m-w,h)T_i^m-Q(w_{-m}-w,h)T_i^{-m}\big].
\end{aligned}                                                     \tag{5}
\]
Indeed the sine coefficients of $\theta$ on $(-\pi,\pi)$ are
$2(-1)^{m+1}/m$ by integration by parts. Its Fejér sums are bounded
by $\pi$ because the kernel is the normalized squared absolute
geometric sum. That kernel has integral one and tends uniformly to
zero outside each neighborhood of the origin. Thus the sums converge
to $\theta$ in the interior and to zero at the jump by oddness.
Spectral dominated convergence applies in every energy graph, hence
also before or after the smeared operator by (2) of the input. The
edge term is necessary for this branch. If desired, $E_i$ itself is
the strong graph limit of
$(J+1)^{-1}\sum_{m=0}^J(-1)^m T_i^m$, directly by the geometric
sum on each spectral point.

## 4. Quantitative comparison with the translation derivative

The next estimate is only for matrix elements between specified
momentum packets. The whole-space commutator is (5). Let $P$ be
the spectral projection of $T_i$ to $|\theta|\le\pi/4$. Choose a
smooth real odd periodic $f(\theta)$ equal to $\theta$ on
$|\theta|\le\pi/2$, zero for $|\theta|\ge3\pi/4$ on the principal
period. One such choice multiplies $\theta$ by the smooth cutoff of
the input with the two squared radii replaced by $(\pi/2)^2$ and
$(3\pi/4)^2$. Write $f_m$ for the coefficients of
$f(\theta)=\sum_m f_m e^{im\theta}$. Integration by parts twice
gives absolute summability. Then
\[
 P[P_i,Q(w,h)]P
 =P Q\left(a^{-1}\sum_m f_m w_{m e_i},h\right)P.
 \tag{6}
\]
On a bounded spectral-energy band the smeared operator between
such bands is bounded. Approximate the restricted $T_i$ by a
finite-valued spectral function with angles in $[-\pi/4,\pi/4]$.
Between its two spectral pieces each term
$T_i^m Q T_i^{-m}$ multiplies the block by
$e^{im(\theta_{\rm out}-\theta_{\rm in})}$. Their weighted sum
therefore gives $\theta_{\rm out}-\theta_{\rm in}$.
Pass to the operator norm limit using the summable coefficients
and the uniform approximation of the restricted angle. Then remove
the energy bands on the common smooth domain using (2) and (4).

For a fixed smooth profile $\varphi$ supported in a physical ball
of radius $R$, put $w(x)=\varphi(ax)$, $0<a\le1$. Use the lattice
Fourier convention with $e^{i x\cdot\theta}$, so $w_{m e_i}$ has
multiplier $e^{im\theta_i}$. The difference between $f(\theta)$ and
$(8\sin\theta-\sin2\theta)/6$ is bounded by
$C_f |e^{i\theta}-1|^5$ on the circle. The two Taylor coefficients
of orders one and three are respectively $(8-2)/6=1$ and
$(-8+8)/36=0$, and both functions are odd. Parseval bounds the
resulting $\ell^2$ error by $C_f$ times the norm of the fifth
forward difference. Its value at each site is a fivefold integral
of $\partial_i^5\varphi$ over $[0,a]^5$, with a translated argument.
The finite stencil
\[
 \frac{8(w_{e_i}-w_{-e_i})-(w_{2e_i}-w_{-2e_i})}{12ia}
\]
differs from $i(\partial_i\varphi)(a\,\cdot)$ by at most
$[(16+64)/(12\cdot120)]a^4\|\partial_i^5\varphi\|_\infty$
at each site by Taylor with integral remainder. The stencil error
and the fifth difference occupy at most
$(1+2R/a+10)^3$ sites. Hence
\[
 \left\|a^{-1}\sum_m f_m w_{m e_i}
        -i(\partial_i\varphi)(a\,\cdot)\right\|_2
 \le(C_f+1/18)(11+2R)^{3/2}a^{5/2}\|\partial_i^5\varphi\|_\infty .
\]
Combining (6) with the full current estimate gives, for each graph order,
\[
\begin{aligned}
 &\|(1+aH)^r P\big([P_i,Q(w,h)]-
                 iQ((\partial_i\varphi)(a\,\cdot),h)\big)P\psi\|\\
 &\quad\le
 \frac{C_r a^2}{g}
 (C_f+1/18)(11+2R)^{3/2}\|\partial_i^5\varphi\|_\infty
 \big(\|h\|_1+a^{r+3}\|h^{(r+3)}\|_1\big)
 \|(1+aH)^r(1+aH/\beta)\psi\| .
\end{aligned}                                                     \tag{7}
\]
This estimate allows the localized charge cutoff itself for fixed
physical radius. It controls a translation defect for the actual
unrenormalized lattice operators at each spacing. It supplies no
common continuum Hilbert limit, momentum tightness outside the
specified packets, low-energy nontriviality, boosts, or full
Lorentz covariance. In particular (7) cannot be used to discard
the complementary sectors in (5).

[The finite checker](check_spin_translation.py) verifies the two
lifts of each of the 24 proper signed permutations, all spin and
clover indices, and finite spectral and stencil identities. Its
command is

```sh
python3 -I -B n1/research/joint65_20261211/iterate_1212/check_spin_translation.py
```
