# Near-zero gluinos in the massless gauge integral

Use the compact fundamental-admissible $SU(2)$ regulator on the periodic four-torus, with zero gluino mass and zero theta angles. For the project periods $N\in3\mathbb N$ in fine cells per axis, write $\mu_N$ for the source-free gauge probability and $Z_N(0)>0$ for its normalization. After the rooted blocking steps let $b=3^j$ be the ratio of final to fine spacing and $Q$ the composed site coisometry. The continuum Dirac operator $\not D_f$ is in fine cell units. Its smooth one-cell average $B$, the gapped operator $L=\not D_f+2B^\dagger B$, and the fine site operator $D_{\rm in}=2-4BL^{-1}B^\dagger$ all use the same reconstructed connection. At an invertible field,

$$
D_{\rm in}^{-1}-\tfrac12=B\not D_f^{-1}B^\dagger .
$$

The massless heat weight $\mathcal W(\not D_f)$ uses the positive adjoint Majorana orientation. Craig's Appendix A supplies the interpolation in the links. Witten's §2.3 specifies saturation of the kernel for fermion insertions. Both inputs are at a given gauge regulator. [Craig](https://arxiv.org/html/2610.09093v1#A1) · [Witten](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Gapped factor and kernel map](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino) · [Physical blocking](physical_gluino_block.md#5-iterating-the-sector-ward-identity-at-arbitrary-physical-resolutions)

## 1. A positive source for the physical low-mode covariance

For $0<\delta\le2b$, let $P$ select the singular values $0<s<\delta/b$ of $D_{\rm in}$, excluding zero and the upper endpoint. Let $\Pi$ restrict the final spinors orthogonally to one quaternionic line of each chirality. Such a line has two complex dimensions paired by the charge antiunitary $\mathcal J$, with $\mathcal J^2=-1$. Restrictions can be made in site frames, with the tests transformed with those frames. Set

$$
F=b^{-1/2}\Pi QPB .
$$

For real $z$, let $Z_N(z;\delta)$ be the integral with weight $\mathcal W(\not D_f+zF^\dagger F)$ and the original gauge action, Haar measure and fine heat subtractions. The physical contact-subtracted covariance restricted by $P$ at one invertible fine field is

$$
F\not D_f^{-1}F^\dagger
=b^{-1}\Pi Q(D_{\rm in}^{-1}-\tfrac12)P Q^\dagger\Pi^\dagger
=
\begin{pmatrix}0&h\\-h^\dagger&0\end{pmatrix}.
$$

Here $h$ maps the chosen negative-chirality line to the positive one, and $h^\dagger h=|h|^2\mathbf1_2$. Then

$$
\boxed{\displaystyle
\frac{Z_N(z;\delta)}{Z_N(0)}=1+z^2\,\mathbb E_{\mu_N}|h|^2 .}
$$

**Proof.** Write $C$ for the charge matrix and $\gamma_5$ for chirality. The normal site matrix satisfies $D_{\rm in}^\dagger=\gamma_5 D_{\rm in}\gamma_5$, $D_{\rm in}^T C=CD_{\rm in}$ and $D_{\rm in}^\dagger D_{\rm in}=D_{\rm in}+D_{\rm in}^\dagger$. The last matrix commutes with $\gamma_5$ and $\mathcal J$. It obeys the same transpose relation since $\gamma_5^T C=C\gamma_5$. At each field its spectral projector is a real polynomial in that matrix by interpolation on its distinct eigenvalues. Consequently $P^T C=CP$, $[P,\gamma_5]=0$, and $P$ commutes with $D_{\rm in}$ and $\mathcal J$. Across fields $P$ is Borel measurable by finite-dimensional spectral calculus. The rows of $F$ are smooth in the continuum position since $B^\dagger$ has smooth site columns.

The positive operator $F^\dagger F$ commutes with $\gamma_5$ and the antiunitary $\mathcal J v=(C\gamma_5)^{-1}\bar v$ in real adjoint frames. For such a self-adjoint operator $M$, $(C\gamma_5)M=\bar M(C\gamma_5)$ and $\bar M=M^T$ give $M^T C=CM$. The source therefore preserves the skew Majorana form. The inverse of $\not D_f$ is anti-Hermitian, exchanges chiralities, and intertwines $\mathcal J$. These properties pass to the compression and give the displayed quaternionic block form.

At an invertible field the finite matrix $\mathbf1+zF\not D_f^{-1}F^\dagger$ is invertible along the entire real source path by anti-Hermiticity. The continuum operator stays invertible by the finite-rank inverse identity. Its squared operator changes by a smooth finite-rank perturbation. Differentiating the common subtracted heat logarithm along this path gives $\tfrac12\operatorname{Re}\operatorname{Tr}[(\not D_f+zF^\dagger F)^{-1}F^\dagger F]$. Integration from zero gives

$$
\frac{\mathcal W(\not D_f+zF^\dagger F)}{\mathcal W(\not D_f)}
=\left|\det_{\mathbb C}(\mathbf1+zF\not D_f^{-1}F^\dagger)\right|^{1/2}
=\det_{\mathbb C}(\mathbf1_2+z^2h^\dagger h)^{1/2}
=1+z^2|h|^2 .
$$

On every singular field $B\ker\not D_f=\ker D_{\rm in}$, so $F$ annihilates the entire kernel. The perturbed operator has a kernel for every $z$ and its weight is zero. This handles obligatory zero modes and accidental pairs without an assumption about the Haar measure of either stratum. Finite integrability follows from §2. The calculation inserts no link derivative of the hard projector. [Finite-rank heat variation](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino) · [Charge antiunitary](gauge_measure.md) · [Noncommuting matrix replay](infrared_gluino_sources.py)

For a gauge-invariant source take the **entire** positive spin-color fiber at a specified final vertex and the entire negative fiber at another, allowing the same vertex. Each has three quaternionic lines. Now $F^\dagger F$ transforms by conjugation without any choice of a color axis. More generally retain $d$ quaternionic lines of each chirality. With $\sigma_i(h)$ the singular values counted once per quaternionic line, the same determinant calculation gives

$$
\frac{Z_N(z;\delta)}{Z_N(0)}
=\mathbb E_{\mu_N}
\prod_{\substack{1\le i\le d\\ \mathrm{quaternionic\ singular\ values}}}
       (1+z^2\sigma_i(h)^2),\qquad
[z^2]\frac{Z_N(z;\delta)}{Z_N(0)}
=\tfrac12\mathbb E_{\mu_N}\operatorname{Tr}_{\mathbb C}(h^\dagger h).
$$

Here $[z^2]$ extracts the coefficient of $z^2$. The trace is over the retained negative-chirality fiber. Quaternionic pairing doubles each complex multiplicity in the determinant relative to its quaternionic multiplicity. This gives a positive probe of a two-point matrix between specified vertices in the same massless gauge integral.

## 2. Suppression at a fixed cutoff and a quantitative shrinking window

Write $p_N=\operatorname{Pf}(CD_{\rm in})/\operatorname{Pf}(2C)$ for the normalized positive site Pfaffian, so $\mathcal W(\not D_f)=\mathcal W(L)p_N$. On invertible fields one has $0<p_N\le1$. Each site singular value $0<s<2$ occurs in quartets. Indeed the two distinct site eigenvalues with this modulus are conjugate points on $|1-z|=1$. Chirality exchanges their eigenspaces. The antiunitary $\gamma_5\mathcal J$ preserves each eigenspace and squares to $-1$. Each quartet contributes $(s/2)^2$ to $p_N$, by taking the square root of the absolute site determinant. All other factors are at most one.

Order the selected quartet singular values $s_1\le s_2\le\cdots$, once per quartet. On their spaces the contact-subtracted inverse in final units has singular values $b^{-1}\sqrt{s_i^{-2}-1/4}$. Its positive-to-negative and negative-to-positive blocks have the same singular values, counted once per quaternionic line in the respective block. This follows from anti-Hermiticity and the square of the absolute inverse. The min–max principle for singular values under contractions applies on each side of $h$. For at least $k$ nonzero singular values of $h$ it follows that

$$
p_N\le \prod_{\substack{1\le i\le k\\ \mathrm{lowest\ quartets}}}(s_i/2)^2,
\qquad
p_N\prod_{\substack{1\le i\le k\\ \mathrm{largest\ singular\ values}}}
        \sigma_i(h)^2
\le (4b^2)^{-k}.
$$

Consequently the full source weight is bounded by $\mathcal W(L)(1+z^2/(4b^2))^d$, including on singular fields. For one power of the full projected matrix on the final sites the bound has an extra factor of $\delta$. On fields with a nonempty projection,

$$
p_N\,\big\|b^{-1}Q(D_{\rm in}^{-1}-\tfrac12)P Q^\dagger\big\|
\le (s_1/2)^2\,\frac{\sqrt{s_1^{-2}-1/4}}{b}
\le\frac{\delta}{4b^2}.
$$

At $g^2=K/\log N$ with fixed $K>0$, the integral of the gauge exponential times $\mathcal W(L)$ divided by $Z_N(0)$ is at most $e^{C_K N^4}$. In fact $\mathcal W(L)\le e^{C N^4}$, the pure-gauge integral is at most $(C g)^{9N^4-9}$, and the massless normalization is at least $(c g)^{9N^4+3}(g/N)^{60}$. Thus, with $O$ any measurable gauge test bounded in modulus by one,

$$
\sup_{|O|\le1}
\left\|\mathbb E_{\mu_N}\!\left[
 O\,b^{-1}Q(D_{\rm in}^{-1}-\tfrac12)P Q^\dagger\right]\right\|
\le \frac{\delta}{4b^2}e^{C_KN^4}.
$$

The same bound holds for the expectation of the norm with $O$ omitted and hence for the norm after conditioning on final links and then integrating over them. For instance the contribution from $0<s<N^{-N^4}/b$ vanishes under refinement, including after pairing with bounded gauge probes. The factor $e^{C_KN^4}$ prevents the conclusion for a fixed physical window followed by $\delta\downarrow0$. [Gauge normalization and Haar estimate](sector_normalization.md#2-matching-powers-of-the-coupling-in-the-two-upper-bounds) · [Gapped heat weight](fermion_refinement.md)

There is also a power law at **each fixed $N$**. For some $\alpha_N>0$, every fixed bare $g>0$ and $1\le k\le d$,

$$
0\le [z^{2k}]\frac{Z_N(z;\delta)}{Z_N(0)}
\le C_{N,g}\binom dk(4b^2)^{-k}
              \left(\frac{\delta}{2b}\right)^{k\alpha_N}.
$$

To prove it, $p_N$ is real analytic in link charts on a neighborhood of the compact admissible closure. The closure lies strictly inside the reconstruction and gapped-block domains. The polar factors and contour projection are analytic in real link coordinates, the spacetime partition weights are fixed, parallel transports have convergent ordered integral series, and the identified $L^{-1}$ has a local Neumann series. Taking the finite site Pfaffian preserves analyticity. These arguments also work in a chart about a field with a nontrivial bundle by identifying nearby contour images with the center image. [Analytic continuation in the link coordinates](sector_normalization.md#4-a-lower-trial-integral-for-the-saturated-charge-one-numerator)

In a chart where $p_N$ is identically zero, $\{0<p_N\le u\}$ is empty. At a zero in any other connected analytic chart a real directional derivative of some finite order $l\ge1$ is nonzero. Shrink the coordinate box so its absolute value is bounded below by $c>0$. On each interval parallel to that direction, if the set $|p_N|\le u$ has length $v>0$, one can choose $l+1$ points in it spaced by at least $v/(2l+2)$, using quantiles of length on that set. The divided difference at these points has absolute value at least $c/l!$ by the mean value theorem and at most $(l+1)u[(2l+2)/v]^l$. Integrating the resulting length bound over the transverse coordinates, using bounded Haar Jacobians, costs at most $C_N u^{1/l}$. Away from the zeros there is a positive local lower bound. A finite cover therefore gives Haar measure at most $C_N u^{\alpha_N/2}$ for $0<p_N\le u\le1$ with a single $\alpha_N>0$ at that cutoff.

The source coefficient of degree $2k$ vanishes unless at least $k$ quartets are selected, in which case $p_N\le(\delta/(2b))^{2k}$. Its product with $p_N$ is bounded by $\binom dk(4b^2)^{-k}$ by the preceding singular-value estimate. Apply the Haar sublevel bound, $\mathcal W(L)\le e^{CN^4}$ and $Z_N(0)>0$. This proves the power law. In particular the one-line second moment tends to zero as $\delta\downarrow0$ at fixed cutoff, even on a lattice with whole components of zero source-free weight. The proof supplies no refinement-uniform exponent and prefactor.

For the actual bare two-gluino supercurrent pairing $\mathcal I(f,h)$ with fixed smooth physical profiles, this proves integrability of orders strictly above two at fixed cutoff. If $s$ is the least site singular value, the same sublevel estimate and $p_N\le(s/2)^2$ on $0<s<1$ give $\mu_N\{0<s<t\}\le C_{N,g}t^{2+\alpha_N}$ for $t<1$. The exact continuum inverse in fine units is $L^{-1}+4L^{-1}B^\dagger D_{\rm in}^{-1}BL^{-1}$. The force and spectator rows are bounded at this cutoff, so $\|\mathcal I(f,h)\|\le C_{N,f,h}(1+s^{-1})$ for the fixed-field two-source value. For $0<p<2+\alpha_N$, integration over $2^{-j-1}t\le s<2^{-j}t$, $j\ge0$, gives

$$
\mathbb E_{\mu_N}\!\left[\mathbf1_{0<s<t}\|\mathcal I(f,h)\|^p\right]
\le C_{N,g,f,h,p}\,t^{2+\alpha_N-p}.
$$

All four spin components obey the bound. [Original physical force and source prescription](supercurrent_source_integrals.md#2-the-absolute-insertion-on-fluctuating-links)

## 3. A positive resolvent test in final physical units

Let $H=\mathrm i b\not D_f$, self-adjoint in fine $L^2$ coordinates. Give the **measured inverse** a scalar mass $m>0$ in final cell units, keeping the mass in the gauge probability $\mu_N$ equal to zero. Its part exchanging chiralities, with the site contact removed, is the following matrix on the final spinors:

$$
\frac12 QB\big[(m+b\not D_f)^{-1}-(m+b\not D_f)^{-\dagger}\big]B^\dagger Q^\dagger
=\mathrm i QB\,\frac{H}{H^2+m^2}\,B^\dagger Q^\dagger .
$$

For any two unit final spinors $u,v$, allowed to depend measurably on the links and fixed while integrating $m$, the absolute matrix element satisfies on every field

$$
\int_0^\infty
\left|u^\dagger QB\,\frac{H}{H^2+m^2}\,B^\dagger Q^\dagger v\right|
\,\mathrm dm\le\frac{\pi}{2}.
$$

Indeed the cross spectral measure of $H$ between $B^\dagger Q^\dagger u$ and $B^\dagger Q^\dagger v$ has total variation at most one, by orthogonality of the spectral projections and Cauchy–Schwarz. At each nonzero spectral value $\lambda$, integration of $|\lambda|/(\lambda^2+m^2)$ gives $\pi/2$. At zero the integrand vanishes. For the corresponding positive matrix there is an equality on $\mu_N$-almost every field:

$$
\int_0^\infty QB\,\frac{|H|}{H^2+m^2}\,B^\dagger Q^\dagger\,\mathrm dm
=\frac\pi2 QBB^\dagger Q^\dagger .
$$

At fixed final lattice and $g^2=K/\log N$, the right side converges to $(\pi/2)\mathbf1$ in expected operator norm. The proof below the linked equation uses the rooted paths and the original massless plaquette estimate. [Convergence of the physical row norm](rooted_gluino_spectral_weight.md)

In particular the mass-integrated opposite-chirality matrix elements, with the final links retained, have subsequential weak limits as finite complex measures on the compact final link space times any compact mass interval, including its zero endpoint. The total variation bound just proved applies to each matrix entry. At positive $m$ the inverse norm is at most $1/m$ and its mass derivative has norm at most $1/m^2$. On every closed interval bounded away from zero, integration against any continuous final gauge test therefore has locally uniformly convergent subsequences. One subsequence suffices for all such tests and intervals by separability and the norm bound.

The unsmeared massless inverse has a separate positive criterion. For a Borel set $I$ of energies $r\ge0$ put

$$
\nu_N(I)=\mathbb E_{\mu_N}
\operatorname{Tr}\!\big[QB\,\mathbf1_I(|H|)\,B^\dagger Q^\dagger\big].
$$

It has total mass at most the final spinor dimension, with $\nu_N(\{0\})=0$. The integrated norm of the difference between the two matrices at masses zero and $m$, retaining their opposite-chirality parts, is bounded by

$$
\begin{aligned}
\mathbb E_{\mu_N}
\left\|QB\left(H^{-1}-\frac{H}{H^2+m^2}\right)B^\dagger Q^\dagger\right\|
&\le\int_{(0,\infty)}\frac{m^2}{r(r^2+m^2)}\,\mathrm d\nu_N(r)\\
&\le\int_0^m \mathbb E_{\mu_N}
\operatorname{Tr}\!\left[QB(H^2+t^2)^{-1}B^\dagger Q^\dagger\right]\,\mathrm dt .
\end{aligned}
$$

The first inequality bounds the norm by the trace of the compressed absolute operator. For the second, the last integral has energy multiplier $\arctan(m/r)/r$. At $x=m/r\ge0$, the difference $\arctan x-x^2/(1+x^2)$ vanishes at zero and has derivative $(x-1)^2/(1+x^2)^2$. This gives the bound also against bounded gauge insertions. Uniform decay of this last positive integral as $m\downarrow0$ is equivalent, at fixed final lattice, to

$$
\lim_{\delta\downarrow0}\sup_N\int_{(0,\delta)}r^{-1}\,\mathrm d\nu_N(r)=0 .
$$

For $r<m$, $\arctan(m/r)\ge\pi/4$. Conversely split at $\delta$, bound the low multiplier by $\pi/(2r)$ and the high one by $m/\delta^2$, and use the common total mass bound. This equivalence concerns absolute spectral control. If established under refinement, it would carry subsequential convergence of the positive-$m$ tests to the massless two-point matrix for the same gauge probability.

There is an explicit comparison with a moving mass. For the least singular value $s>0$ of $\not D_f$ in fine units, $\mathcal W(\not D_f)\le e^{CN^4}s^2$. For $s\le1$ keep the four modes at $s$ in the long-time heat integral. They contribute at least $\int_1^{s^{-2}}(1-ts^2)\,\mathrm dt/t=\log(s^{-2})-1+s^2$ to the negative log weight after the Majorana factor $1/4$. The short-time part is bounded by $CN^4$. For $s\ge1$ use the upper bound on the whole weight. With $r=bs$ the pointwise inverse difference has norm at most $m^2/[r(r^2+m^2)]$. Since $m^2r/(r^2+m^2)\le m/2$, the gauge integral of its compressed norm obeys

$$
\mathbb E_{\mu_N}
\left\|QB\left(H^{-1}-\frac{H}{H^2+m^2}\right)B^\dagger Q^\dagger\right\|
\le\frac{m}{2b^2}\,e^{C_KN^4}.
$$

This controls, for example, $m=N^{-N^4}$. The estimate with fixed $m$ uniformly down to zero, and uniqueness of the resulting physical correlation functions, remain open. [Heat bound](fermion_refinement.md#2-an-extensive-short-time-bound) · [Original gauge normalization](sector_normalization.md)

## 4. A joint bound on the action and the low spectrum in the full gauge law

Let $V=N^4$ and $r_i$ now denote singular energies in **torus units**, namely $N$ times the fine-cell singular values of $\not D_f$, ordered increasingly once per quartet. Final-cell energies in §3 are $(b/N)r_i$. For the original unit-coupling action $S_g$ and $g^2=K/\log N$ the following exponential moment holds over the entire massless gauge probability:

$$
 \mathbb E_{\mu_N}\!\left[
  \exp\!\left(\frac{S_g}{2g^2}\right)
  \prod_{\substack{i:\ r_i<N\\\mathrm{Dirac\ quartets}}}
          \left(\frac{N}{r_i}\right)^2\right]\le e^{C_KV}.
$$

Indeed the subtracted cell heat integral up to time one costs at most $CV$ in the log of the Majorana weight. In the long-time integral a quartet at $s=r_i/N<1$ contributes at least

$$
 \int_1^{1/s^2}(1-ts^2)\frac{\mathrm dt}{t}
 = 2\log(1/s)-1+s^2
$$

to the negative log weight. The factor of four in the heat trace cancels the Majorana factor $1/4$. There are at most $e\,\operatorname{Tr}\exp(-\not D_f^\dagger\not D_f)/4\le CV$ such quartets by the unit-time heat bound. Thus multiplying the weight by the entire displayed product costs at most $e^{CV}$ pointwise. Only invertible fields enter $\mu_N$. Multiplying next by the displayed gauge exponential leaves the pure-gauge integral at coupling $\sqrt2g$ in the numerator. The independent-plaquette upper bound and the original massless partition lower bound give the claim. [Cell heat and Majorana normalization](fermion_refinement.md) · [Haar integral bounds](sector_normalization.md)

This gives estimates for the inverse even on fields with arbitrarily small $r_1$. For $j\ge1$, $0<\delta\le N$ and $0\le p\le2$,

$$
 \mathbb E_{\mu_N}\!\left[\mathbf1_{r_j<\delta}\,r_1^{-p}\right]
 \le e^{C_KV}N^{-2j}\delta^{2j-p}.
$$

On the event the first factor $(N/r_1)^2$ pays for $r_1^{-p}$ at cost $\delta^{2-p}/N^2$. The other $j-1$ factors are at least $(N/\delta)^2$ each. Replacing $r_1^{-p}$ by $r_j^{-p}$ gives the same bound through $0\le p\le 2j$.

More generally fix a physical upper energy $\Lambda>0$ in torus units and $D>0$. Let $\mathcal B_N$ be the event

$$
 \frac{S_g}{2g^2}
 +2\sum_{\substack{i\ge2:\ r_i<\Lambda\\\mathrm{Dirac\ quartets}}}
              \log(N/r_i)\ge (C_K+D)V .
$$

For $0<\delta\le\Lambda\le N$ the same moment gives

$$
 \mathbb E_{\mu_N}\!\left[\mathbf1_{\mathcal B_N,\ r_1<\delta}\, r_1^{-p}\right]
 \le e^{-DV}\,\frac{\delta^{2-p}}{N^2},
 \qquad 0\le p\le2 .
$$

The sum omits the lowest quartet so its factor is available for the inverse. In particular the entire contribution of $\mathcal B_N$ to the projected inverse moment tends to zero uniformly with $\delta$, after multiplying the $p=1$ bound by the fixed final dimension and the energy conversion $N/b$. This includes all fields with at least $1+\lceil(C_K+D)V/(2\log(N/\Lambda))\rceil$ quartets below $\Lambda$ when $N>\Lambda$. The result covers arbitrary gauge curvature.

The [flat-orbit calculation](flat_gluino_spectrum.md) controls a second part of the same integral, with order $\delta^5$ for one inverse. On the complement of both sets, a single arbitrarily small quartet can still carry physical test weight. The full uniform inverse-moment criterion in §3 is undecided.

At a specified physical vertex with at least two final cells per axis, localized modes on rough fields give a positive numerator in this same spectral test. At fixed low threshold the flat-tube fraction of the full inverse moment has logarithm divided by $N^4\log N$ tending to $-9$. [Localized-mode construction and the fixed physical test](localized_gluino_spectrum.md#5-coupling-the-localized-modes-to-a-fixed-physical-gluino-test)
