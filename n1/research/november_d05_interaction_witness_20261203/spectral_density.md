# Exact Maxwell coefficient of the signed two-star scaling window

Use the centered original 24-face adjoint stars and both ensembles of the mesoscopic proof. If q_N tends to infinity with q_N≤β^(1/1000) and p_N/q_N→t>0 fixed, then, uniformly on the same signed sea window,

    p_N⁸ β² C_{N,m}(p_N) → A = 9216/π⁴.

The scale may be multiplied by any fixed t, including t>1. Indeed the proved comparison to the *finite periodic* Maxwell curl projection holds throughout p≤b/4 with b=ceil(β^(1/48)); at p=O_t(β^(1/1000)) its error times p⁸ tends uniformly to zero by the two strict power inequalities in the mesoscopic argument. Adding a bounded integer to p makes no change.

## Anchored curl and cyclic scalar kernel

Choose the increasing orientation μ<ν from each of the six coordinate planes, and label a positively oriented face by its minimal anchor. If Δ_α=T_{+eα}−I and G_N is the mean-zero periodic nearest-neighbor scalar inverse Laplacian, then the projected Maxwell field has the representation F_{μν}=Δ_μ A_ν−Δ_ν A_μ from independent real vector components with covariance G_N. This uses one color; different colors are independent. It follows directly from Fourier exterior multiplication, since d(k)d(k)^*/Σ|e^{ik_α}−1|² is the orthogonal projection onto exact two-cochains at nonzero k and both sides kill the zero mode. The star consists of the four anchors z,z−eμ,z−eν,z−eμ−eν from each plane. Reversing a face changes the sign of the linearized field and leaves its squared covariance unchanged.

For z=pe₀+d, with d in a fixed finite offset set, define H_ab(z)=(T_{+ea}−I)(T_{−eb}−I)G_N(z). The minus shift appears because the second derivative acts on the second spacetime argument of G_N(x−y). The face kernel is

    Π_{μν,ρσ}(z) = δ_{νσ} H_{μρ} − δ_{νρ} H_{μσ}
                      − δ_{μσ} H_{νρ} + δ_{μρ} H_{νσ}.

In the spatial Fourier sum, write κ∈(2π/N)Z³ modulo 2π, s=Σ_j 4sin²(κ_j/2), and γ=2asinh(√s/2). For κ≠0 the scalar temporal Green factor at τ=p+d₀ ∈(0,N) is

    [e^(−τγ)+e^(−(N−τ)γ)]/[2sinhγ (1−e^(−Nγ))].

This is the periodic inverse of (2+s)−T_time−T_time^*. The spatial Fourier phase is e^(iκ·d_sp). On the first exponential the two difference symbols are U_a and V_b, where

    U_i=e^(iκ_i)−1,  V_i=e^(−iκ_i)−1  (i spatial),
    U₀=e^(−γ)−1,   V₀=e^γ−1.

The return exponential reverses the signs of γ in U₀,V₀. All large p in this argument stay away from the source and temporal wrap, so temporal shifts act by these factors even for two time indices. At spatial κ=0 only H₀₀ can contribute: each nonzero temporal Fourier mode has projection one for H₀₀, giving the separated contribution −N^(−4) after removal of the global zero mode. This disappears at p/N→0.

## Scaled limit, signs and multiplicity

Set u=pκ, mesh h=2πp/N→0. In p⁴H, each nonzero-momentum term can be written h³/(2π)³ times

    p e^(iκ·d_sp) U_a V_b e^(−(p+d₀)γ) / [2sinhγ (1−e^(−Nγ))]

plus its return expression. At each fixed nonzero u the first term tends to e^(−|u|) times

    u_i u_j/(2|u|)    (a=i,b=j),
    −|u|/2             (a=b=0),
    i u_j/2            (a=0,b=j, or a=j,b=0).

The return vanishes pointwise. These limits hold uniformly on compact annuli in u: pγ→|u| and Nγ→∞ there, bounded anchor offsets have phases and exponential ratios tending to one, and the entire radial difference stencil is fixed. For all nonzero mesh momenta γ≍|κ| on the Brillouin zone, Nγ≥c, both differences are O(|κ|), and 2sinhγ≥c|κ|. Since τ≥p−O(1) and N−τ≥p−O(1), the sum of the two scaled integrands is bounded by C|u|exp(−c'|u|). Uniform integrability of these Riemann sums follows by counting sup-norm shells: the portion with |u|≤ε is O((ε+h)^4) and the tail |u|≥R is bounded by Ce^(−c''R) times a fixed polynomial in R, uniformly for h≤1. Hence the scaled sums converge to the displayed integrals on R³. These estimates are uniform in the finite choices of d.

With measure d³u/(2π)³, the integral of |u|e^(−|u|)/2 is 4π·3!/[2(2π)³]=3/(2π²). Rotational symmetry gives a third of this for each diagonal spatial component, and oddness gives zero for every mixed component. Thus

    p⁴H → diag(−3,1,1,1)/(2π²).

In the six increasing-orientation plane basis, p⁴Π tends to a diagonal matrix whose three electric entries are −1/π² and whose three magnetic entries are +1/π². There are 4×4 ordered anchor pairs in each matching plane. All other cross-plane entries have zero scaling limit. Therefore the scaled sum of squared face entries tends to 6·4²/π⁴. The exact character χ₁=3−4|v|² gives factor 16 in the covariance. Complete Wick contraction of three independent Maxwell colors gives factor 2·3. Their product is 96, so A=96·6·4²/π⁴=9216/π⁴. This leading coefficient agrees with the full Gaussian prediction in this window.

If the positive canonical transfer difference measure of the mesoscopic calculation is used, the corresponding Laplace inverse has density A x⁷/7!. In particular the annulus a≤q_NE≤b carries asymptotic β²-normalized weight q_N^(−8) · [8/(35π⁴)](b⁸−a⁸) for 0<a<b, by continuity of the limit measure. The elementary harmonic coefficient is an input to that separate spectral-measure convergence argument. This is a mesoscopic gauge-sector statement.

## Limit of the actual transition-energy distribution

Let $\rho_N$ be the positive measure with the equal-eigenvalue half weights in [the two-cut formula](mesoscopic.md). Set $q=q_N$ as above and $\nu_N(A)=q^8\rho_N(\{E:qE\in A\})$. For every fixed $t>0$ the two-cut formula at the integer $h=\lfloor tq\rfloor$ gives a total scaled Laplace sum tending to $A t^{-8}$, including the return arc. For any fixed $K>0$, eventually $N-4-h\ge\lfloor Kq\rfloor$; hence the return integral is bounded by the *full* scaled covariance at $2+\lfloor Kq\rfloor$. Its limiting upper bound is $A K^{-8}$. Taking $K$ to infinity removes the return. The same two estimates hold with the ceiling of $tq$; since the forward term is decreasing in its argument, this proves
$$
 \int_0^\infty e^{-tx}\,d\nu_N(x)\longrightarrow A t^{-8}
 \qquad(t>0).
$$
Push $e^{-x}\nu_N(dx)$ to $[0,1]$ by $y=e^{-x}$. The limiting $k$th moment for each integer $k\ge0$ is $A(k+1)^{-8}$, including total mass at $k=0$. The pushforward of $e^{-x}A x^7 dx/7!$ has exactly these moments by seven integrations by parts. Uniform approximation of continuous functions on $[0,1]$ by polynomials gives weak convergence there. On any fixed finite energy interval the inverse weight $e^x$ is bounded; both endpoints have zero limiting atom. Thus, on the original signed or pure transfer,
$$
 \lim_{N\to\infty} q^8\rho_N([a/q,b/q])
 =\frac{8}{35\pi^4}(b^8-a^8)\qquad(0\le a<b<\infty).
$$
This controls energy *differences* resolved by the marked two-step star. Uniformity in the mass means the conclusion holds for every sequence in the specified angular window, including an independently preassigned such sequence. For fixed $\Lambda$ it also gives $q^8\rho_N([0,\Lambda/N])\to0$, by first comparing with $[0,\epsilon/q]$ and then sending $\epsilon$ to zero.

## Upper bound at fixed physical gaps

The positive kernel $e^{-tE}+e^{-(N-4-t)E}$ decreases on the first half of the circle. For $r=\lceil\beta^{1/768}\rceil$ the finite-box comparison of [mesoscopic.md](mesoscopic.md) is valid since $r\le b_{\rm box}/4$ eventually. Its absolute error and its Maxwell term $O(r^{-8})$ give, for $r\le p\le N-r$,
$$
 0\le\beta^2 C_{N,m}(p)\le C(\log\beta)^2\beta^{-1/96}.
$$
The same bound holds for both stars smeared with any common nonnegative normalized spatial profile and disjoint normalized nonnegative physical time profiles, by the spatial Gram inequality of [geometric_slabs.md](geometric_slabs.md). In particular multiplying the bare covariance by $\beta^{2+\epsilon}$ still gives zero in the limit for $\epsilon<1/96$. The physical curvature field may require powers of the inverse lattice spacing; this upper bound leaves those normalizations unresolved.
