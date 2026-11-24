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

## 5. Comparing the massless laws inside a box at fixed exterior

Take two admissible fields $U,U'$ agreeing outside a single cube of side $L$ in **fine cells**, including its incident changed edges in a fixed-width collar. Let $s_i(U)$ be the singular values of the original finite site matrix $D_{\rm in}[U]$ in decreasing order, now with **complex multiplicity**. For $0<\delta\le1$ replace the normalized site Pfaffian $p_N$ by the positive number

$$
 p_{N,\delta}(U)=
 \prod_{\substack{1\le i\le12V\\\mathrm{complex\ site\ singular\ values}}}
       \left(\frac{\max(s_i(U),\delta)}{2}\right)^{1/2}.
$$

Let $w_\delta(U)=e^{-S_g[U]/g^2}\mathcal W(\not D_f+2B^\dagger B)p_{N,\delta}(U)$, using the original gapped heat factor. For the fixed fundamental plaquette threshold $\varepsilon/2$ the following relative bound holds independently of the volume, exterior, and both topological charges:

$$
 \left|\log\frac{w_\delta(U')}{w_\delta(U)}\right|
 \le C\left[\frac{\varepsilon^2(1+L)^4}{g^2}
       +(1+L+|\log\delta|)^4(1+|\log\delta|)\right].
$$

**Proof.** Put $\Delta=D_{\rm in}[U']-D_{\rm in}[U]$. In the common site frames, its compression to sites on both sides farther than $R$ from the changed cube has norm at most $C e^{-cR}$. The resolvent identity inserts the localized commutator of the two gapped continuum blocks between two exponentially decaying inverses. This is the [local sector comparison at zero block mass, §1](local_sector_comparison.md#1-the-massive-site-determinant-under-a-local-change-of-links). Discarding that exterior compression leaves rank at most twice the spin-color dimension of the $(R+C)$-enlarged cube. Consequently the count $n(x)$ of singular values of $\Delta$ above $x$ obeys

$$
 n(x)\le C(1+L+\log(C/x))^4,\qquad 0<x<4,
$$

with $C>4$. The enclosing cube can be counted on the covering lattice even if it wraps around the torus. This bound counts the union of the affected sites once.

Add the singular rank-one terms of $\Delta$ of size greater than $\delta$ one at a time. All intermediate matrices have norm at most six since the norm of every partial singular sum is at most $\|\Delta\|\le4$. A rank-one change alters each singular-value count above any fixed level by at most one. Indeed on the kernel of the change both maps agree, and intersection with that kernel costs at most one dimension in the min–max subspace. Integrating the count difference against $\mathrm dx/x$ from $\delta$ to six bounds the change in the sum of $\log\max(s_i,\delta)$ by $\log(6/\delta)$ per added term.

The remaining terms have total trace norm at most

$$
 \int_0^\delta n(x)\,\mathrm dx
 \le C\delta(1+L+|\log\delta|)^4.
$$

For any matrix increment $E$ the change in the same log sum is at most $\|E\|_1/\delta$. To verify it use the Hermitian matrix with off-diagonal blocks $D_{\rm in},D_{\rm in}^\dagger$ and the even scalar function $x\mapsto\log\max(|x|,\delta)$. Its trace is twice the required sum. Smooth the scalar function by convolution, retaining its Lipschitz constant $1/\delta$. Differentiating the finite matrix trace along the affine segment gives the trace of the scalar derivative at the matrix times the Hermitian off-diagonal increment. This derivative formula follows by diagonalization at each point or by polynomial approximation with one derivative on the spectral interval. The trace norm of the increment is $2\|E\|_1$. Passing to the uniform scalar limit proves the bound, including at crossings and at zero. Combining the large and small terms proves the site part. The changes in the gapped log heat weight and in the action are at most $C(1+L)^4$ and $C\varepsilon^2(1+L)^4$, respectively, by the localized heat and action estimates. [Heat and action, §§2–3](local_sector_comparison.md#2-a-relative-bound-for-the-gapped-heat-factor)

For the **actual** massless measure at this exterior the only additional factor is

$$
 \frac{p_N(U)}{p_{N,\delta}(U)}
 =\prod_{\substack{i:\ s_i(U)<\delta\\\mathrm{complex\ site\ singular\ values}}}
                  (s_i(U)/\delta)^{1/2}.
$$

It is zero at a kernel. On invertible configurations every quartet below $\delta$ contributes $(s/\delta)^2$. Restrict product Haar on the inner links to the admissible completions of the specified exterior. Multiply it by this last product and normalize whenever its integral is positive. The true conditional massless gauge probability has density relative to that comparison probability between $e^{-A}$ and $e^A$, with $A$ the right side of the box estimate. Indeed this density is $w_\delta$ divided by its comparison mean, and its maximum-to-minimum ratio is at most $e^A$. Both conditional measures retain precisely the same zero-weight sectors.

At torus energy $0<t\le1$ choose $\delta=t/(2N)$. Any field with $r_1\ge t$ has $p_N/p_{N,\delta}=1$, because $D_{\rm in}^{-1}=\mathbf1/2+B\not D_f^{-1}B^\dagger$ has norm at most $1/2+N/t$. On a cube with $L\le C_0\log(N/t)$ and $g^2=K/\log N$, the comparison cost is at most $C_{K,C_0}[1+\log(N/t)]^5$, independently of the exterior volume. The remaining conditional factor is explicitly the low-site spectrum on each completion. Controlling that factor across boxes would be needed for a uniform estimate of the physical inverse.

## 6. A cutoff-uniform inverse bound after resampling links

Fix a torus energy $0<t_0\le1$. Let $\pi_\delta$ be the normalized link measure with weight $w_\delta$ of §5 at the site singular-value floor $\delta=t_0/(2N)$, and let $q_\delta=p_N/p_{N,\delta}$. The original massless law is exactly $q_\delta\,\mathrm d\pi_\delta/\mathbb E_{\pi_\delta}q_\delta$. For a prescribed box, at fixed exterior, draw its inner links from the conditional **clipped** measure. Write $K_\delta(U,\mathrm dU')$ for this transition probability. More generally take any transition satisfying detailed balance, meaning that $\pi_\delta(\mathrm dU)K_\delta(U,\mathrm dU')$ is unchanged by exchanging the fields. Conditional resampling has this property by disintegrating over the exterior. A mixture of such box updates with fixed probabilities and any positive integer power of a reversible transition have it as well.

Write $\mathcal G=\{r_1\ge t_0\}$, counting an exact physical kernel as $r_1=0$. For $j$ positive-energy quartets on the source-free support, $0<t\le t_0/(16M^2)$ and $0\le p\le2$,

$$
 \mathbb E_{\mu_N}\!\left[\mathbf1_{r_j<t}\, r_1^{-p}\,K_\delta(U,\mathcal G)\right]
 \le \left(\frac{16M^2}{t_0}\right)^{2j} t^{2j-p}\,\mu_N(\mathcal G).
$$

Here $M\ge1$ is the common gapped inverse bound. The constants hold for every volume, every bare coupling with positive normalization and every such transition. With $r_j^{-p}$ the same bound holds for $0\le p\le2j$. [Physical and site singular-value comparison, §3](physical_dirac_resolvent.md#3-a-deterministic-bound-on-the-lowest-periodic-quartet)

**Proof.** On $r_j<t$ each of the first $j$ site quartets exists below $\delta$. In fact its site value is at most $8M^2r_i/N$ for $1\le i\le j$ by min–max. Therefore

$$
 q_\delta(U)\,r_1^{-p}\le
 (16M^2/t_0)^{2j} r_1^{2-p}
 \prod_{\substack{2\le i\le j\\\mathrm{lowest\ quartets}}}r_i^2
 \le (16M^2/t_0)^{2j}t^{2j-p} .
$$

On $U'\in\mathcal G$ the inverse bound at the end of §5 gives $q_\delta(U')=1$. After writing the left-hand expectation in the reversible pair measure, replace $q_\delta(U)r_1^{-p}$ by the displayed bound times $q_\delta(U')$. Integrating first over $U$ now costs at most one, and dividing by $\mathbb E_{\pi_\delta}q_\delta$ gives precisely $\mu_N(\mathcal G)$. When the initial field is singular its joint mass with the factor $q_\delta(U)$ is taken to be zero. For the variant with $r_j^{-p}$ use $\prod_{i=1}^j r_i^2\le r_j^{2j}$, the product being over the lowest quartets.

For a fixed final resolution let $\nu_N$ now be in **torus units** with the same rows $QB$ as in §3. For an event $E$ let $\nu_{N,E}$ include its indicator in the expectation. If $d$ is the fixed number of rows and $0<\eta\le1$, the theorem implies

$$
 \int_{(0,t)}\!\frac{\mathrm d\nu_{N,\{K_\delta(U,\mathcal G)\ge\eta\}}(r)}{r}
 \le \frac{d}{\eta}\left(\frac{16M^2}{t_0}\right)^2 t\,\mu_N(\mathcal G).
$$

Indeed the fixed-field integral is at most $d\,\mathbf1_{r_1<t}/r_1$ by row contraction. Thus choosing $\eta=\sqrt{t}$ proves uniform decay on the indicated fields. The full positive inverse criterion is equivalent to its restriction to $K_\delta(U,\mathcal G)<\sqrt{t}$, for any chosen sequence of reversible transitions. The fixed ratio $b/N$ at a fixed final resolution only rescales the energy and inverse by constants.

For an implementable comparison using ordinary Haar draws, replace the box by fresh independent Haar links and count only admissible outputs in $\mathcal G$. The same bound holds with the additional factor $e^A$, where $A$ is the bound in §5 on the log ratio of the clipped weights. Indeed plain Haar resampling is reversible for product Haar. On the restricted pair $w_\delta(U)\le e^A w_\delta(U')$, which suffices for the same exchange. For boxes of side $L\le C_0\log N$, fixed $t_0$ and $g^2=K/\log N$, this version has $A\le C_{K,C_0,t_0}(1+\log N)^5$. In particular at $t=\exp[-(\log N)^6]$ its inverse-weighted contribution with the output indicator tends to zero for $j=p=1$.

For a single prescribed local box, the ability to open the gap cannot be imposed on every exterior. Place one of the magnetic packets of the localized-mode trial in a disjoint cube, with its reconstruction collar disjoint as well. At sufficiently large $N$ the trial has positive original massless probability and admits a chiral unit vector supported in this packet with Dirac norm less than $t_0/N$. Every admissible change in the prescribed box preserves this trial vector under the common exterior identification, so $K_\delta(U,\mathcal G)=0$ there. If needed the trial threshold can be taken strictly below $t$ at each fixed $t>0$ and sufficiently large $N$. The unresolved estimate concerns the total inverse weight where the chosen changes rarely open the gap. [Magnetic trial, §§1–3](localized_gluino_spectrum.md)

The same exchange can retain unrelated small modes. On an invertible $U$, let $q_\delta^{(j)}(U)$ be the clipped-weight ratio $q_\delta(U)$ with the factors from its $j$ smallest quartets removed (a factor above the floor is one). It is positive. In the theorem replace $K_\delta(U,\mathcal G)$ by

$$
 \int \min\!\left(1,\frac{q_\delta(U')}{q_\delta^{(j)}(U)}\right)
                   K_\delta(U,\mathrm dU').
$$

The same right side holds with $\mu_N(\mathcal G)$ replaced by one. Indeed the bound for $q_\delta(U)r_1^{-p}$ before discarding the remaining factors has the extra multiplier $q_\delta^{(j)}(U)$. Its product with the minimum is at most $q_\delta(U')$. Exchange the fields and integrate over all $U'$. The displayed weight equals one on a gapped output and can also equal one when the output keeps arbitrarily small quartets. For instance it equals one if the selected quartets are lifted through the floor while all the other clipped factors retain their product. The resulting uniform bound on the physical test holds on every field where this expected minimum is at least $\sqrt t$. Bounding the complementary contribution remains necessary.

## 7. Removal of a polynomial infrared window in the separated Ward insertion

Take the separated physical two-gluino force and spectator of the supercurrent identity. Integrate the Dirac derivative by parts using Bianchi first. Let $\mathcal I_{<t}(f,h)$ be the part of this resulting matrix pairing with $0<\ell|\not D_{\rm phys}|<t$, where $\ell$ is the side of the physical torus and $f,h$ are fixed smooth separated profiles. Here $\not D_{\rm phys}=N\not D_f/\ell$. Use a single clipped-measure box update of side $L\le C_0\log N$. Let $A(U)$ be the expected minimum in the last paragraph of §6 with $j=1$. For the original massless gauge law at $g^2=K/\log N$,

$$
 \mathbb E_{\mu_N}\!\left[\mathbf1_{A(U)\ge(\log N)^{-1/2}}
         \|\mathcal I_{<N^{-4}}(f,h)\|\right]
 \le \frac{C_{K,C_0,t_0,f,h,\ell}}{\sqrt{\log N}}
$$

for sufficiently large $N$. The norm includes all four spin components. Multiplication by a gauge probe of modulus at most one preserves the bound.

**Proof.** The two rows after integration by parts contain $\gamma(\mathrm df)F$ and $hF$, with fixed spin and color contractions, and the contact vanishes at separated supports. Their physical $L^2$ norm product is at most $C_{f,h,\ell}\|F\|_2^2\le C_{f,h,\ell}S_g(U)$ by the reconstruction estimate. The restricted physical inverse costs at most $\ell\,\mathbf1_{r_1<t}/r_1$. Thus the integrand norm is at most $C_{f,h,\ell}S_g(U)\,\mathbf1_{r_1<t}/r_1$. [Physical Ward insertion after Bianchi, §4](separated_gluino_spectrum.md#4-moving-the-curvature-derivative-onto-the-physical-test) · [Reconstructed curvature bound](chiral_spectral_count.md#1-heat-kernel-estimate-on-the-torus)

In the pair exchange of §6 the input and output gauge actions differ by at most $C\varepsilon^2(1+L)^4$ since only the box changes. Keep the action factor and bound it by the output action plus this error before exchanging the pair. The result is

$$
 \mathbb E_{\mu_N}[A(U)\|\mathcal I_{<t}(f,h)\|]
 \le C_{t_0,f,h,\ell}\,t\,[\mathbb E_{\mu_N} S_g+C\varepsilon^2(1+L)^4].
$$

The original massless action estimate gives $\mathbb E_{\mu_N}S_g\le C_K N^4/\log N$. Set $t=N^{-4}$ and divide by the stated lower threshold for $A(U)$ on the indicated event. This proves the estimate. Control of the complementary fields and of the remaining physical energy range is needed for the full Ward identity. [Massless gauge action at logarithmic coupling](sector_normalization.md#5-the-remaining-relative-normalization)
