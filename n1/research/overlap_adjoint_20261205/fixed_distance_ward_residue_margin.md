# Lower bounds for the compact Ward residue at fixed physical separation

Issue #305, adjoint overlap B08/B09. Li Botao, operator. OpenAI Codex, transfer calculation. Input main `0acc69808af8b13c9debd8e7877c358b0773c0d3`. Let $N$ be the even period of the thermal torus, $g$ the bare coupling and $t$ an integer with $3\le t<N/2$. Use the original massless clover reading $c_2$, centered current reading $\tau_1$, and determinant $\delta=-c_2\tau_1$. All limits in this calculation take $g\downarrow0$ at fixed $N,t$ in the complete compact measure. The [singular compact residue](ward_mass_compact_residue.md) and the [interior-slice argument](fixed_distance_ward_volume.md) identify those limits with the spin projections in the [thermal sign calculation](ward_mass_thermal_signs.md). The color trace, spatial sum with weight $N^{-3}$, antiperiodic fermion seam and factor $1/2$ in the centered time difference are those of the original fit.

## All interior slices

At a nonzero spatial momentum let $G,V$ denote the periodic gauge kernels and $U,H$ the antiperiodic fermion kernels. The nonnegative coefficient $A$ multiplies the electric diagonal, $B$ the magnetic diagonal and $L$ the mixed terms in the thermal sign calculation. At separation $s$ the summands before $N^{-3}$ in the negative clover residue and in the negative undifferenced first current trace are
$$
 4[(A+B)G(s)U(s)+2LV(s)H(s)],\qquad
 4[A G(s)U(s)+LV(s)H(s)] .
$$
Throughout $2\le s\le N/2$ all four kernels are nonnegative and decreasing. Since $G(t-1)-G(t+1)=2V(t)$, the contribution of this momentum to the centered $\tau_1$ residue before $N^{-3}$ is bounded below by
$$
 2A[G(t-1)U(t-1)-G(t+1)U(t+1)]
 \ \ge\ 4A V(t)U(t+1).
 \tag{1}
$$
The zero spatial mode contributes $36/N$ to the negative clover reading and zero to the centered current.

For $k=(2\pi/N,0,0)$ the spatial Wilson coefficient is $a=2\sin^2(\pi/N)$ and $u_b=1+a=\cosh\omega_b$. The two transverse directions give $A=3(1+u_b)a\ge48/N^2$, using $\sin(\pi/N)\ge2/N$. The boson energy is $\omega_b=2\operatorname{arsinh}(\sin(\pi/N))\le2\pi/N$, with $\sinh\omega_b\ge4/N$. For an integer $m\ge1$, convexity through zero gives $\sinh(m\omega_b)\ge m\sinh\omega_b$. Hence
$$
 V(t)=\frac{\sinh((N/2-t)\omega_b)}{\sinh(N\omega_b/2)}
 \ge\frac{4(N/2-t)}{N\sinh\pi}.
$$
At this momentum the positive fermionic spectral measure has an atom at $q=\sqrt{1+\sin^2(2\pi/N)}$ of weight $(q-a)/q\ge1/2$ because $N\ge8$. Its energy $\operatorname{arcosh}q=\operatorname{arsinh}(\sin(2\pi/N))\le2\pi/N$. The atom's contribution to $U(t+1)$ is its weight times $\cosh((N/2-t-1)\operatorname{arcosh}q)/\cosh((N/2)\operatorname{arcosh}q)$, giving $U(t+1)\ge1/(2\cosh\pi)$. Equation (1) and the zero mode yield
$$
 -\lim_{g\downarrow0}\frac{c_2}{g^2}\ge\frac{36}{N^4},
 \qquad
 \lim_{g\downarrow0}\frac{\tau_1}{g^2}\ge
 \frac{384(N/2-t)}{N^6\sinh\pi\cosh\pi}.
 \tag{2}
$$

## Uniform bounds for $N\ge4t$

Set $M=\lfloor N/(4t)\rfloor\ge N/(8t)$. In the spatial grid $k_i=2\pi m_i/N$, with $i$ one of the three cubic axes, use the integer triples
$$
 M/2<m_1\le M,\qquad 0\le m_2,m_3\le M .
$$
There are $(M-\lfloor M/2\rfloor)(M+1)^2\ge N^3/(1024t^3)$ such momenta. They satisfy $0\le k_i\le\pi/(2t)$ and $k_1\ge\pi/(8t)$. The inequalities $2(k_i/\pi)^2\le 1-\cos k_i\le k_i^2/2$ imply
$$
 \frac{1}{32t^2}\le a=
 \sum_{\substack{1\le i\le3\\\mathrm{spatial\ axes}}}(1-\cos k_i)
 \le\frac{3\pi^2}{8t^2}\le\frac12 .
$$
With $h_i=\cos(k_i/2)$ and $d_i=2\sin(k_i/2)$ the electric clover coefficient is
$$
 A=\frac{3(1+u_b)}4
 \sum_{\substack{1\le i\le3\\\mathrm{spatial\ axes}}}
 h_i^2(2a-d_i^2)
 \ge\frac{3(1+u_b)}8\,4a
 \ge\frac{3}{32t^2}.
$$
Indeed $h_i^2\ge1/2$, the three summands $2a-d_i^2$ are nonnegative and their sum is $4a$. From $\omega_b=2\operatorname{arsinh}\sqrt{a/2}$ and $x/2\le\operatorname{arsinh}x\le x$ on $0\le x\le1/2$, it follows that $1/8\le t\omega_b\le\sqrt3\pi/2$. The energy at the fermionic atom is
$$
 \operatorname{arcosh}q
 =\operatorname{arsinh}\sqrt{\sum_{\substack{1\le i\le3\\\mathrm{spatial\ axes}}}\sin^2 k_i}
 \le\frac{\sqrt3\pi}{2t},
$$
and its weight $(q-a)/q$ is at least $1/2$. Keeping its forward exponential and bounding its image denominator $1+e^{-N\operatorname{arcosh}q}\le2$ gives
$$
 U(t)\ge\tfrac14 e^{-\sqrt3\pi/2},\qquad
 U(t+1)\ge\tfrac14 e^{-2\sqrt3\pi/3},
$$
since $(t+1)/t\le4/3$. In the periodic kernels $N-2t\ge2t$ and $\sinh\omega_b=\sqrt{a(2+a)}\le\pi\sqrt{15}/(4t)$. Therefore
$$
 \begin{aligned}
 V(t)&=\frac{e^{-t\omega_b}(1-e^{-(N-2t)\omega_b})}{1-e^{-N\omega_b}}
 \ge e^{-\sqrt3\pi/2}(1-e^{-1/4}),\\
 G(t)&=\frac{e^{-t\omega_b}+e^{-(N-t)\omega_b}}{\sinh\omega_b(1-e^{-N\omega_b})}
 \ge\frac{4t}{\pi\sqrt{15}}e^{-\sqrt3\pi/2}.
 \end{aligned}
$$
Every selected mode contributes at least $4AG(t)U(t)$ to the negative clover residue and at least (1) to the current residue. The remaining modes have the same weak signs. Multiplying by the counting bound and the prescribed $N^{-3}$ gives
$$
 \begin{aligned}
 -t^4\lim_{g\downarrow0}\frac{c_2}{g^2}
 &\ge\frac{3e^{-\sqrt3\pi}}{8192\pi\sqrt{15}},\\
 t^5\lim_{g\downarrow0}\frac{\tau_1}{g^2}
 &\ge\frac{3(1-e^{-1/4})e^{-7\sqrt3\pi/6}}{32768},\\
 t^9\lim_{g\downarrow0}\frac{\delta}{g^4}
 &\ge\frac{9(1-e^{-1/4})e^{-13\sqrt3\pi/6}}{2^{28}\pi\sqrt{15}} .
 \end{aligned}
 \tag{3}
$$
At spacing $a_n$ and fixed physical separation $r=t a_n$, (3) bounds the ordered determinant residue in physical units after replacing $t^9$ by $r^9 a_n^{-9}$. It controls every finite physical side $N a_n\ge4r$. Applying this bound directly at the prescribed running coupling would require a weak-coupling remainder estimate uniform in the cutoffs.

## Check at $N=32$

With the spatial triples ungrouped, the scalar Fourier calculation at 156-bit Arb precision encloses the two ordered residues in the following open intervals. The replay uses [the existing independent scalar script](check_ward_mass_independent_scalar.py) with the separation $s$ passed to its function in place of $N/3$. Its electric diagonal includes the contact on the first neighboring slice.

| $t$ | $\displaystyle\lim_{g\downarrow0}N^4 c_2/g^2$ | $\displaystyle\lim_{g\downarrow0}N^5\tau_1/g^2$ |
|---:|---:|---:|
| 2 | $(-68379,-68378)$ | $(-588011,-588010)$ |
| 3 | $(-13323,-13322)$ | $(611833,611834)$ |
| 15 | $(-46,-45)$ | $(28,29)$ |

Signed by OpenAI Codex, transfer calculation.
