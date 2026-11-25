# What the conditional-density lemma also proves at negative mass

**24 November 2026. Exact extension with an explicit unresolved normalization.**

The polynomial evaluation argument in
[`conditional_density_and_full_sources.md`](conditional_density_and_full_sources.md)
does not require a polynomial to have one sign if its absolute value is used
in both the numerator and denominator. Indeed its exact degree-48 Legendre
reproduction gives, for every real or complex polynomial in that argument,

\[
 |q(0)|\le\frac{49^6}{8r^3}\int_{[-r,r]^3}|q(z)|\,d^3z.
 \tag{1}
\]

The stereographic Haar factor and the Wilson action comparison are unchanged.
Consequently the same explicit conditional density bound

\[
 M(g)=\frac{e\pi^2 4^{27}49^6}{32}
             \left(1+\frac{48\sqrt3}{g^2}\right)^3
 \tag{2}
\]

holds for the **absolute-Pfaffian ensemble** at any real bare mass for which
its normalization is nonzero. In the common signed interval the physical
thermal normalization is positive, so the absolute normalization is also
positive. The latter ensemble is defined here only for this comparison:

\[
 \begin{split}
 Z_{\rm abs}(m)&=\int e^{-S_W/g^2}
            \left|\frac{\operatorname{Pf}(CD_W(m))}{\operatorname{Pf}(C)}
            \right|\,dU,\\
 d\mu_{\rm abs}(U)&=Z_{\rm abs}(m)^{-1}e^{-S_W/g^2}
            \left|\frac{\operatorname{Pf}(CD_W(m))}{\operatorname{Pf}(C)}
            \right|\,dU.
 \end{split}
 \tag{3}
\]

The fixed-cube scalar form is independent of the bare mass. Its complete Haar
tail proof therefore gives, under (3), exactly

\[
 \mathbb E_{\mu_{\rm abs}}\lambda_L^{-k}
 \le M(g)^{4(L-1)L^3}\frac{p_L}{p_L-k}(1024L^6)^k,
 \qquad p_L=L^3(3L-4),\quad 0<k<p_L.
 \tag{4}
\]

This is a genuine local statement independent of exterior volume. It is not
a replacement of the physical signed functional by (3).

Two separate estimates are still missing before (4) could control critical
Wilson sources. First, the physical absolute source integral has normalization
`Z_m`, so use of (3) leaves the exact multiplier `Z_abs(m)/Z_m`. The positive
thermal trace alone does not bound that multiplier uniformly. Second,

\[
 \operatorname{Re}D_W(m)=K+m
 \tag{5}
\]

need not dominate `K` or a positive multiple of it when `m<0`. The sectorial
contraction used to prove the actual Dirac source bound at nonnegative mass
therefore does not follow from (4). Controlling a covariant scalar inverse
under a different positive ensemble is not control of the physical Dirac
source inverse or its saturated Pfaffian coefficients.

This lemma sharpens the location of the negative-mass obstruction. It gives
no critical-trajectory or C14 completion credit.
