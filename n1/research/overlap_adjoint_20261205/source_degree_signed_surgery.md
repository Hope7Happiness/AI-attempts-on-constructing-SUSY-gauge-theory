# Source degree and signed charge under buffered link changes

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Input `95e7903f2900b9fd404f2c638c55fe5337f049c9`. Li Botao, operator. OpenAI Codex, derivation. Use the [positive partial source integrals](successive_source_quartets.md) $I_j=\int B_j\,d\mu_\beta$, with $I_0=Z_0$ the original massless vacuum. Write $\Phi_j(U)=x_b^{2j}[s^{2j}]F_U(s,s)$ for the physical degree at $x_b=2/(b+1)$, so $B_j=\Phi_0+\cdots+\Phi_j$. Here $F_U$ is the [two-strength centered Pfaffian](terminal_chiral_strength_and_index.md), $N=32b$, and there are $n=r/4$ terminal quaternionic lines of each chirality. All estimates below use the same original Haar and plaquette weight.

Use the [retained-data insertions](fixed_block_data_charge_insertion.md) on invertible incoming fields satisfying [the local inverse-column bound (1)](nullity_resolved_surgery.md) on the changed buffers. The outgoing index is $4q$ after $k$ insertions of net charge $q$. Denote the union of the corresponding nonempty images by $\mathcal U_q$. The two original row maps agree on each matched pair. In the nullity estimate take $R=1$ on general eligible inputs and $R=N^2$ on the thermal Green patches. The price per insertion in the gauge weight is $u=e^{-a\beta}$, $4\pi^2/3<a<2\pi^2$, $V=N^4$, $\beta=3\log N/\pi^2$. Constants below may depend on the fixed terminal rank and the stated local bounds. Fix $1\le j\le n$ and use sufficiently large $N$ so that $x_b\le1/4$.

### Restricting the actual source to a fixed number of chiral lines

Choose $j+q$ plus and $j-q$ minus lines independently and uniformly without replacement from fixed orthonormal chiral frames. If either number lies outside $[0,n]$, the degree $2j$ on index $4q$ vanishes by [the chiral selection rule (2)](terminal_chiral_strength_and_index.md). For an allowed choice, let $F_{U,S}(s)$ be the centered physical Pfaffian on the selected rows, with the original orientation. Each line is a complex two-plane preserved by the antiunitary symmetry. A line strength $z$ inserts $z/(1-z)$ times its fine rank-two projection; multiplying by $1-z$ makes the Pfaffian affine in that variable, by alternating multilinearity. Doing this on every line gives one multiaffine polynomial. Choosing $S$ sets the omitted variables to zero. On restoring common strengths $z_+,z_-$ within each chirality the result on all rows is exactly $F_U(z_+,z_-)$.

The inclusion probability of fixed $h$ positive and $l$ negative lines is
$$
 \frac{\binom{j+q}{h}\binom{j-q}{l}}{\binom{n}{h}\binom{n}{l}} .
$$
Thus the averaged restricted Pfaffian at common strength $s$ is the sum of $s^{h+l}[z_+^hz_-^l]F_U$ times these weights. By the chiral kernel and skew-compression formula each restricted equal-strength polynomial is nonnegative at positive strengths, as are all the full two-strength coefficients. For an outgoing index $4q$ every nonzero bidegree has $h-l=2q$. At total degree $2j$ only $(j+q,j-q)$ occurs. Its inclusion weight is exactly $1/[\binom n{j+q}\binom n{j-q}]$. At the invertible incoming field all bidegrees have $h=l$, so the average there has total degree at most $2(j-|q|)$. This last restriction is what permits integration in lower source units.

### Charged images cost lower physical degrees

Write $d$ for the outgoing complex nullity. For any selected rows the nullity-resolved bound (2) from the linked surgery proof gives
$$
 F_{U',S}(s)\le e^{Ck}
   \left(\frac{s}{(1-s)R}\right)^{d/2} F_{U,S}(s),\qquad 0<s\le1/4 .
$$
The scalar contacts for these identical ranks cancel. If $d>4j$ the outgoing restricted probes cannot saturate the kernel and $\Phi_j(U')=0$. Otherwise $4|q|\le d\le4j$. Average at $s=x_b$ and retain the outgoing top bidegree. Integration with the Haar-preserving changes then gives, for $q\ne0$,
$$
 \int_{\mathcal U_q}\Phi_j\,d\mu_\beta
 \le C_{r,j}\,e^{CVu}\frac{(CVu)^{|q|}}{|q|!}
       (x_b/R)^{2|q|} I_{j-|q|}.                                      \tag{1}
$$
Indeed a fixed map costs $(Cu)^k$ and there are at most $(CV)^k/k!$ signed placements; $k\ge|q|$. Restricting the union to $d=4l$ for $|q|\le l\le j$ improves the power $2|q|$ to $2l$ with the same incoming integral. Each input can enter several images; summing their nonnegative integrals bounds the union. In particular the charged images cannot generate the first unbounded source degree from bounded lower degrees. This statement concerns these specified images.

For maximal nullity $d=4j$ the averaged outgoing polynomial contains only its degree $2j$. Divide the bound by $s^{2j}$ and send $s\downarrow0$ before integrating. The incoming constant is $p_0(U)$, even if its first positive singular value is arbitrarily small. Therefore
$$
 \frac1{Z_0}\int_{\mathcal U_q\cap\{d=4j\}}\Phi_j\,d\mu_\beta
 \le C_{r,j} e^{CVu}\frac{(CVu)^{k_{\min}}}{k_{\min}!}
                 (x_b/R)^{2j},\qquad
 k_{\min}=\begin{cases}|q|,&q\ne0,\\2,&q=0.\end{cases}                \tag{2}
$$
The same conclusion holds for ordinary templates with arbitrary output transports, using these output rows on both sides of each comparison. On Green patches the right side in their own incoming vacuum units is at most $C_{\delta,r,j} N^{-6j-(2-\delta)k_{\min}}$ for $a=(2-\delta/3)\pi^2$, $0<\delta<2$. Here $Vu=N^{-2+\delta}$ and $x_b N<64$. For $q=0,j=1$ this recovers [the accidental neutral quartet estimate](neutral_quadratic_surgery.md).

### Neutral coefficient after subtracting the transported vacuum

For $q=0$ write $p=p_0(U)>0$, $p'=p_0(U')\ge0$. Let the bar denote the average over the $j$ selected lines of each chirality. The polynomial
$$
 \overline{F_{U',S}(s)}-(p'/p)\,\overline{F_{U,S}(s)}
$$
is of degree at most $j$ in $s^2$. Its leading coefficient is $\binom nj^{-2}x_b^{-2j}[\Phi_j(U')-(p'/p)\Phi_j(U)]$. For each $S$, equation (6) of the [vacuum-subtracted determinant bound](nullity_resolved_surgery.md) bounds the absolute difference by $C e^{Ck}s F_{U,S}(s)/R$. This holds uniformly for $0<s\le1/4$, including $p'=0$.

Take $0<y\le1$, fix $j+1$ distinct numbers $c_l=(l+1)/(j+1)$, $0\le l\le j$, and evaluate at $s=c_l x_b y$. Interpolation of a polynomial in $s^2$ expresses its leading coefficient as the sum of these values divided by $(x_b y)^{2j}\prod_{h\ne l}(c_l^2-c_h^2)$. On the incoming field the inclusion weights are at most one. Bounding the resulting finite sum by its absolute terms gives
$$
 |\Phi_j(U')-(p'/p)\Phi_j(U)|
 \le \frac{C_{r,j}e^{Ck} x_b}{R}
       \sum_{i=0}^{j} \Phi_i(U)y^{1-2(j-i)} .
$$
For $i<j$ the weight is at most $y^{1-2j}$; the last weight is $y$. Set $y=(B_{j-1}(U)/B_j(U))^{1/(2j)}$, which exists since $p>0$. Each of the two parts is bounded by $B_{j-1}^{1/(2j)} B_j^{1-1/(2j)}$. Integrate the absolute differences with the outgoing gauge weight over matched neutral maps, counting multiplicities. Hölder's inequality on the original gauge space bounds the result by
$$
 C_{r,j}e^{CVu}(CVu)^2\frac{x_b}{R}
               I_{j-1}^{1/(2j)} I_j^{1-1/(2j)} .                        \tag{3}
$$
The transported term separately integrates to at most $C e^{CVu}(CVu)^2 I_j$ by the bare Pfaffian bound $p'/p\le e^{Ck}$. Thus at any first divergent degree in vacuum units the connected contribution of the neutral images divided by $I_j$ tends to zero. In fact the whole union contributes a vanishing fraction of $I_j$ since $Vu\to0$ and $I_{j-1}\le I_j$. The unrestricted contribution off the images requires a separate estimate.

Signed by OpenAI Codex.
