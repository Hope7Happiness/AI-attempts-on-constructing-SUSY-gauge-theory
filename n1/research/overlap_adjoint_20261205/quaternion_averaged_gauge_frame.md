# A global fundamental gauge frame and an upper bound for the overlap pressure

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Input main `5c2e42f271f37b54ff561ee345f6cf74fc72be6c`. Consider any periodic fundamental $SU(2)$ link field on a lattice of side $N$ and volume $V=N^4$. For a forward bond $e=(x,y)$, $U_e$ transports from $y$ to $x$. Let $E$ be the sum of $1-\operatorname{Re}\operatorname{Tr}(U_f)/2$ over the $6V$ elementary faces. For every integer $1\le L\le N/8$ there is one periodic site gauge $g_x\in SU(2)$ such that
$$
 \sum_{e=(x,y)\ {\rm positive\ links}}
 \|\operatorname{Ad}(g_x^{-1}U_e g_y)-1\|_{\rm HS}^2
 \le C(V/L^2+L^2 E).
                                                                    \tag{1}
$$
Here $\|\cdot\|_{\rm HS}$ is the Hilbert–Schmidt norm over three real adjoint coordinates. In particular the minimum over site gauges is at most $C[V/N^2+\sqrt{VE}]$. The $V/N^2$ term accommodates periodic flat links with nontrivial holonomy. The site gauge leaves the original fermionic thermal seam in place.

### Local frames and their overlaps

Identify $SU(2)$ with unit quaternions. The Euclidean distance between two unit quaternions is their fundamental operator-norm distance, invariant under left or right unit multiplication. In particular $|1-U_f|^2=2(1-\operatorname{Re}\operatorname{Tr}(U_f)/2)$. At each fine site $a$ use the translates of the scalar bump on integer offsets $j$,
$$
 \phi(j)=
 \frac{\prod_{\mu=1}^4(1-|j_\mu|/L)_+}
 {\big[\sum_{i\ {\rm lattice\ offsets}}\prod_{\mu=1}^4(1-|i_\mu|/L)_+^2\big]^{1/2}},
 \qquad \phi_a(x)=\phi(x-a).
$$
Use periodic translates of its supported array. Its squared denominator is between $cL^4$ and $CL^4$, including $L=1$. At adjacent sites $x,y$ we have
$$
 \sum_{a\ {\rm sites}}\phi_a(x)^2=1,\qquad
 \sum_{a\ {\rm sites}}|\phi_a(x)-\phi_a(y)|^2\le C/L^2.
$$
Indeed an unnormalized bump changes by at most $1/L$ per step, on at most $CL^4$ translates. The open box $a+[-L,L]^4$ contains each point with nonzero bump and every neighbor of that point. Choose its lower corner as root and take $g_a(x)$ to be fundamental parallel transport from the root to $x$ along the path in increasing coordinate order. Extend $g_a$ arbitrarily by unit quaternions outside that box.

For any fixed orientation, let $y=x+e_\mu$. For an offset $i=y-a$ with $\phi(i)>0$, the loop comparing $g_a(x)$ with $U_e g_a(y)$ is a product of conjugated oriented plaquettes. Commute the added edge past the later coordinate runs of the root path. At most $6L$ swaps are needed, one elementary face per swap. For this fixed offset and orientation the face list on a translated bond is exactly translated with it. If its length is $M$, the triangle inequality and Cauchy–Schwarz bound its squared chord by $M$ times the sum of its face chords squared. Summing over all $y$ counts, for each listed step, exactly one full translate family of faces of a single orientation. Consequently
$$
 \sum_{y\ {\rm sites}} |g_{y-i}(x)-U_e g_{y-i}(y)|^2
 \le 2M^2 E\le CL^2 E .
$$
This bound also holds for an empty face list. Multiply by $\phi(i)^2$, sum the offsets, and sum the four link orientations. This gives the patch estimate
$$
 \sum_{e=(x,y)\ {\rm positive\ links}}\sum_{a\ {\rm sites}}
 \phi_a(y)^2 |g_a(x)-U_e g_a(y)|^2\le CL^2 E.                       \tag{2}
$$

### Normalizing an isotropic quaternion at each site

Let $\xi_a$ be independent Gaussian quaternions whose four real coordinates are independent standard normals. Set $v_x=\sum_{a\ {\rm sites}}\phi_a(x)g_a(x)\xi_a$. Each $v_x$ is a standard four-dimensional real Gaussian by left orthogonality and the squared bump normalization. Almost surely none of the finitely many $v_x$ vanish. Define the periodic site gauge $g_x=v_x/|v_x|$ on this full-probability set. At a single bond put $v=v_x$, $w=U_e v_y$. Both are isotropic standard Gaussians and the pair is jointly Gaussian. Write $v-w=Av+z$, where $A=\mathbb E[(v-w)v^T]$ and $z$ is independent of $v$ by its zero cross covariance and joint Gaussianity. Then
$$
 \mathbb E|v-w|^2=\|A\|_{\rm HS}^2+\mathbb E|z|^2,\qquad
 \mathbb E\frac{|v-w|^2}{|v|^2}
 =\tfrac14\|A\|_{\rm HS}^2+\tfrac12\mathbb E|z|^2 .
$$
The first term in the quotient uses the uniform direction in four real dimensions; the second uses $\mathbb E |v|^{-2}=1/2$ from the $\chi^2_4$ radial density. The cross term vanishes conditionally on $v$. The inequality $|v/|v|-w/|w||\le2|v-w|/|v|$ now gives
$$
 \mathbb E|g_x-U_e g_y|^2\le2\,\mathbb E|v_x-U_e v_y|^2.
$$
Independence of the input quaternions gives the latter expectation, before the factor two, as $4\sum_a|\phi_a(x)g_a(x)-\phi_a(y)U_e g_a(y)|^2$. Split each difference into the bump difference times $g_a(x)$ and the transported-frame difference times $\phi_a(y)$. The bump bound and (2) yield an expected total squared fundamental chord at most $C(V/L^2+L^2E)$. Some periodic site gauge attains this bound. Conjugation on the imaginary quaternions gives $\|\operatorname{Ad}U-1\|_{\rm HS}^2\le12|1-U|^2$, proving (1). All averaging was over auxiliary finite-dimensional random vectors at a *fixed* gauge field.

For $0<E/V\le1$ choose $L$ within a fixed factor of $\min((V/E)^{1/4},N/8)$, with $L\ge1$. If the cap $N/8$ is active then $L^2E\le C V/N^2$. For $E=0$ simply use the largest permitted $L$. For $E/V>1$ the total adjoint chord is at most $CV$ in any gauge. Increasing the absolute constant covers bounded small $N$. These choices prove the optimized bound stated after (1).

### Original gauge integrals

On the thermal family $N=32\cdot3^j$ and $\beta/\log N$ in a fixed compact subinterval of $(0,\infty)$, let $p(1)$ be the massless free thermal Pfaffian, $Z_1$ the original pure gauge integral, $Z_m$ the original Pfaffian integral at bare mass $0\le m\le1$, and $Z_T$ the full massless terminal top integral of fixed complex rank $r$. In any gauge, the [mass comparison (1)](charged_fiber_soft_mode_cap.md) bounds $p_m$ by $p(1)\exp[C(Vd^2+Vm^2)]$, where $Vd^2$ is the total squared adjoint-link chord of (1). The [full top comparison (1)](quadratic_pfaffian_comparison.md) gives $T_b\le p(1)\exp[C_r+CVd^2]$ in any such frame. On $E\le A_0V/\beta$ insert the optimized (1). Off the shell $p_m,T_b\le1$, and the bare-gauge probability is at most $e^{-aV}$ for arbitrary fixed $a$ on taking $A_0$ sufficiently large, by the [gauge tail estimate](quadratic_pfaffian_comparison.md). As $p(1)\ge2^{-12V}$, choose $a>12\log2+1$. Integration gives for all sufficiently large $N$
$$
 \frac{Z_m}{p(1)Z_1}\le
 \exp[C+CV(\beta^{-1/2}+N^{-2}+m^2)],\qquad
 \frac{Z_T}{p(1)Z_1}\le
 \exp[C_r+CV(\beta^{-1/2}+N^{-2})].                                 \tag{3}
$$
The first bound includes the original massless vacuum at $m=0$. The second includes every saturated sector of the physical terminal insertion. Division of the second bound by the true vacuum still requires a lower estimate on $Z_0/(p(1)Z_1)$.

Independent derivations by OpenAI Codex `root` and `source_review`. Written by `source_review`.
