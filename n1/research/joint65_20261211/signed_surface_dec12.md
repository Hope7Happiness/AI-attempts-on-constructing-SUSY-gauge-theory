# A surface bound at signed mass from the four transfer spectra

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C18.
Input main **bd90f3b276f005664e51824c187ce37bf34cb9d9**. Li Botao, operator.
OpenAI Codex GPT-6, author. 12 December 2026.

## 1. All four period errors at the same bare parameters

Use [the signed pressure, §§1–5](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md),
including its canonical orientation, normalized Haar, plaquette
weight $e^{-\beta(1-\operatorname{Tr}_{\mathbf2}U_p/2)}$,
and onsite term $m+4$. The spatial periods $L_i$ and temporal
period $N_t$ are integers at least three, $V=N_t L_1 L_2 L_3$.
Write $Z_1$ for the original antiperiodic-time integral, $Z_4$
for the all-antiperiodic comparison, and $p_\infty(\beta,m)$ for
their common infinite-volume log density at fixed bare parameters.
Neither definition takes an absolute value of the Pfaffian.

For all $\beta\ge0$ and $m>-1$ put
$C_m=66+3\log 32+3\log16+6\log[(m+8)/\min(1,1+m)]$.
Then

$$
 \boxed{\begin{aligned}
 \left|\frac{\log Z_1}V-p_\infty(\beta,m)\right|
 &\le 3 C_m\left(\frac1{N_t}
       +\sum_{\substack{1\le i\le3\\\mathrm{spatial\ axes}}}\frac1{L_i}\right)
 +\frac{24}{m+1}
       \sum_{\substack{1\le i\le3\\\mathrm{spatial\ axes}}}\frac1{L_i}
 +\frac{9\log(1+\beta)}{2V}.
 \end{aligned}}                                                     \tag{1}
$$

For the fixed-$N_t$ spatial limit $p_{N_t}(\beta,m)$ omit $3C_m/N_t$.
After taking that spatial limit one has
$0\le p_{N_t}-p_\infty\le3C_m/N_t$.
In particular, on the cubic thermal family with
$\beta/\log N$ in a fixed positive compact interval,
the error per site in (1) is at most $C/N$ uniformly on
**every** compact mass interval in $(-1,\infty)$.
The [earlier moving comparison (12)–(13)](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md)
had a negative mass error $-6\log(1+m)$ and compared only with the
fixed-$N_t$ spatial limit.

## 2. Two volume bounds with the same coupling exponent

For the pure gauge integral $Z_{\rm g}$ use the tree lower and
independent-face upper bounds of
[the gauge pressure calculation](../overlap_adjoint_20261205/running_massless_pressure.md)
with constant collar. Here are the details for unequal periods.
In a spanning-tree frame put each of the $3V+1$ other links
inside angle $(1+\beta)^{-1/2}$. Its Haar probability is at least
$(1+\beta)^{-3/2}/32$ by integrating $(2/\pi)\sin^2\theta$
with $\sin\theta\ge2\theta/\pi$. Each face chord is at most
$4(1+\beta)^{-1/2}$, so $\beta E\le48V$ on this set.

In dimension $d$ take the last axis of length $n$ and let $A$
be the number of sites per slice. Fix its nonwrapping links to
one. Take every mixed face before the wrap, the recursively chosen
faces of the first slice, and the mixed wrapping faces corresponding
to a spanning tree of that slice. The first set uses successive
group differences of the transverse links, preserving product Haar.
For the wrapping faces, condition on these transverse links and
integrate the wrapping holonomies from tree leaves to root. Each
face uses its leaf holonomy by translation or inversion. The count is

$$
 (d-1)A(n-1)+(d-2)(A-1)+(A-1)=(d-1)(nA-1)
$$

starting with zero in dimension one. Thus $3(V-1)$ face factors
give a product of independent class integrals for the upper bound.
For $\beta\ge1$ each integral is at most

$$
 \frac2\pi\int_0^\infty \theta^2 e^{-2\beta\theta^2/\pi^2}\,d\theta
 =\frac{\pi^{5/2}}{2^{5/2}\beta^{3/2}}
 \le16(1+\beta)^{-3/2}.
$$

For $0\le\beta<1$ the bound follows from the probability mass one.

Use the [canonical Fock lower bound (3)–(4)](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md)
and the full directional hopping norm bound there, which together give

$$
 e^{-18V}\min(1,1+m)^{6V} Z_{\rm g}
       \le Z_4\le(m+8)^{6V} Z_{\rm g}.
$$

This lower bound is in the positive physical transfer trace. It
does not require a nonnegative fine-field marginal. Combining,
write $p(n)=\log Z_4/(n A)$ in four dimensions with three fixed
periods. Then

$$
 \begin{aligned}
 p(n)+\tfrac92\log(1+\beta)
 &\ge -66+6\log\min(1,1+m)-3\log32
           -\frac{\log32+\tfrac32\log(1+\beta)}{n A},\\
 p(n)+\tfrac92\log(1+\beta)
 &\le 6\log(m+8)+3\log16+\frac{9\log(1+\beta)}{2n A}.
 \end{aligned}                                                       \tag{2}
$$

## 3. The spectral endpoint removes the volume term

Along the chosen axis let $\mathcal T_\lambda$ be the canonical
positive trace-class transfer of [the four-axis proof (6)](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md).
It is independent of $n$. Its largest eigenvalue $\lambda_{\max}$
is positive. For $n\ge3$ its spectrum gives

$$
 \lambda_{\max}^{\,n}\le Z_4(n)
 \le\lambda_{\max}^{\,n-3} Z_4(3),\qquad
 p(\infty)=\frac{\log\lambda_{\max}}A .
$$

Apply (2) at $n=3$ on top and in the limit on the bottom. The
common $-(9/2)\log(1+\beta)$ cancels, giving

$$
 0\le p(n)-p(\infty)
 \le\frac3n[p(3)-p(\infty)]
 \le\frac{3C_m}n+\frac{9\log(1+\beta)}{2n A}.                         \tag{3}
$$

At every finite value of the other periods this is uniform in
those periods. Take their limits one at a time in the successive
differences. Monotonicity in each period and the common lower bound
identify the iterated limit with the joint infimum. The last term
of (3) remains only at the first difference because afterwards a
transverse period is infinite. For comparison with $p_{N_t}$ take
only the three spatial differences. For the temporal bound take
the spatial limit in the temporal difference. Finally include the
original sign of each spatial seam using [the signed seam estimate
(1)](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md).
This proves (1) including for negative masses independent of the cutoff.

## 4. Pressure on the logarithmic family

On $N=32\cdot3^j$ with $|m|\le M/\beta$, $\beta/\log N$ in a
fixed positive compact interval, define $D_0$ as the free massless
thermal Wilson matrix. With $K_4$ the normalized log integral of
the open curl determinant in
[the axial determinant (1)–(2)](../overlap_adjoint_20261205/chatterjee_box_determinant.md),
the result is

$$
 \left|p_\infty(\beta,m)+\frac92\log\beta
 -\frac1V\log p(D_0)-3\log\frac1{2\pi^2}
 -\frac92\log(2\pi)-3K_4\right|
 \le C_M\frac{1+\log\beta}{\beta^{1/12}} .                            \tag{4}
$$

Indeed [the open chart estimate (4)](creutz_response_dec12.md)
has $L=\lfloor\beta^{1/12}\rfloor$,
$\sum_{\rm boxes}h=3V+O(V/L)$, and each real three-color integral is
$(2\pi^2)^{-h}(2\pi/\beta)^{3h/2}\det(B^TB)^{-3/2}$.
The cited determinant formula gives the log determinant per site
within $C(1+\log L)/L$ of $-2K_4$. The Wilson vacuum comparison
[(5)](retained_pressure_dec12.md) and (1) now give (4).
The free term converges to

$$
 3\int_{[-\pi,\pi]^4}
 \log\left[
 \left(\sum_{\nu\ \mathrm{axes}}(1-\cos k_\nu)\right)^2
       +\sum_{\nu\ \mathrm{axes}}\sin^2 k_\nu\right]
 \frac{d^4k}{(2\pi)^4}.
$$

This is the log of six singular factors per momentum. The thermal
ball count controls the integrable logarithm at zero as in the
vacuum comparison. The corresponding *finite* massless overlap
formula in [the axial determinant (3)](../overlap_adjoint_20261205/chatterjee_box_determinant.md)
also holds with this improved error by the same open chart
estimate, keeping its own free Pfaffian and common collar scalar.

The [November pressure budget](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Runs.lean#L87-L135)
requires a common lower anchor for the extracted density. At
physical side fixed, (1) still allows an absolute log remainder of
order $N^3$ before source insertions. This real vacuum comparison
alone cannot bound the physical source ratios in C18.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
