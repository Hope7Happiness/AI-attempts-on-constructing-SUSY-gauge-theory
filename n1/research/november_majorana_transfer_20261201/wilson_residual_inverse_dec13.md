# The shifted Wilson inverse with local trace bounds at the residual edge

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**e5ee1838c405d909faaca2b7bbe1d19eccd61a8a**.

## 1. Operators and statement

Use the periodic links and [residual boxes (1)–(2)](wilson_residual_boxes_dec13.md)
**ad298f044deb59396fd87f373906ca20657f378a**,
with $0<c<c'<\alpha_*=2G_0+4I_W$. Fix the resulting
$\rho,a_0$ and boxes. Take $\beta=4/g^2$ with
$\beta/\log N$ in a fixed compact positive interval and
$V=N^4$. Write $D_0=D_W(0)$ at arbitrary unitary scalar
seam phases, $K=\operatorname{Re}D_0$. On a field with
all bad boxes contained in $S$, let $P_S$ project onto
their covering union (all boxes in $S$). Define

$$
 h_0=c'g^2,\qquad D_S=D_0+h_0P_S,\qquad
 b=m+cg^2>0,\qquad d=(c'-c)g^2,\qquad a=\log(1+b)
$$

with real $m\le m_1=\min(1/2592,1/(24\rho))$.
The shift $h_0P_S$ will be removed from all integrals.
For any complex matrix $E$ of norm at most $b+d/4$,
for all sufficiently large $N$ the following bounds
hold uniformly, with $G=(D_S+m+E)^{-1}$, $H=K+g^2 1$,

$$
 \boxed{\displaystyle
   \|G\|\le 2/d,\qquad \|H^{1/2}G H^{1/2}\|\le C .}                 \tag{1}
$$

For the orthogonal projection $P$ onto any $n$ sites
with all spin and color components, and $\|\cdot\|_1$
the sum of singular values,

$$
 \boxed{\begin{aligned}
  \|P G P\|_1&\le C n,\qquad
  \|G P\|_1+\|P G\|_1\le C n/g ,\\
  \|G\|_{\rm HS}^2&\le C V (1+\log(1/g^2)).
 \end{aligned}}                                                      \tag{2}
$$

In particular all point-to-point blocks have bounded
norm. This does not follow just from the first bound
in (1).

## 2. Coercivity and the norm

Write $K_S=K+h_0P_S$. Since
$\|D_0u\|^2\le2\|D_Su\|^2+2h_0^2\|u\|^2$, the residual
inequality gives

$$
    K_S+2\rho D_S^\dagger D_S\ge(h_0-2\rho h_0^2)1 .                 \tag{3}
$$

Let $t$ be the positive solution of
$t+2\rho t^2=h_0-2\rho h_0^2$ for sufficiently small $g$.
Then $h_0-4\rho h_0^2\le t\le h_0$. For unit $u$ put
$l=\|D_Su\|$, $k=\langle u,K_Su\rangle$.
Since $k\le l$, (3) implies $l\ge t$ and
$k\ge t-2\rho(l^2-t^2)$. For $0\le m\le m_1$,

$$
   \|(D_S+m)u\|^2
     =m^2+2mk+l^2\ge(m+t)^2+(1-4m\rho)(l^2-t^2).
$$

For $m<0$ the reverse triangle inequality gives
$\|(D_S+m)u\|\ge l+m\ge t+m$. In both cases
$t+m\ge b+3d/4$ eventually. Subtracting $\|E\|$
proves the first assertion in (1).

For the weighted assertion let $f=(D_S+m+E)u$ now with
arbitrary $u$. Put $\delta=cg^2+d/4$, $J=(m+\delta)1+E$
and $j=\operatorname{Re}\langle u,Ju\rangle$.
Then $m+\delta>0$ and

$$
 j\ge0,\qquad \|Ju\|^2\le2(m+\delta)j .
$$

This is the expansion of $\|Eu\|^2\le(m+\delta)^2\|u\|^2$.
Substitute $D_Su=f+\delta u-Ju$ in (3) to get

$$
 \begin{aligned}
 (h_0-2\rho h_0^2-6\rho\delta^2)\|u\|^2
 &\le\langle u,K_Su\rangle+12\rho(m+\delta)j+6\rho\|f\|^2\\
 &\le\operatorname{Re}\langle u,f\rangle
                   +\delta\|u\|^2+6\rho\|f\|^2 .
 \end{aligned}
$$

Use $12\rho(m+\delta)\le1$ eventually. The remaining
coefficient on the left after moving $\delta$ is at
least $d/2$. Also
$\langle u,Ku\rangle\le\operatorname{Re}\langle u,f\rangle+
\delta\|u\|^2$. Thus

$$
 \|H^{1/2}u\|^2\le C(|\langle u,f\rangle|+\|f\|^2)
 \le C(\|H^{1/2}u\|\|H^{-1/2}f\|+\|H^{-1/2}f\|^2).
$$

For the first inequality use
$\langle u,Ku\rangle+g^2\|u\|^2\le
\operatorname{Re}\langle u,f\rangle+(\delta+g^2)\|u\|^2$
and the preceding bound for $d\|u\|^2/2$. More explicitly
the right side before enlarging constants is
$(1+2(\delta+g^2)/d)\operatorname{Re}\langle u,f\rangle+
12\rho(\delta+g^2)\|f\|^2/d$.
The second estimate uses $0\le K\le8\,1$.
Solving the quadratic inequality proves (1).

## 3. Heat and trace bounds

The [returning-walk estimate (3)](wilson_typical_disks_dec13.md)
**a12a594219b1012da0853143f69559edc1854712**
holds on each diagonal block in the form

$$
        \operatorname{Tr}(P e^{-sK}P)
              \le C n(V^{-1}+(1+s)^{-2}),\qquad s\ge0 .
$$

Indeed the trace contribution at each site is bounded
by twelve times the scalar returning probability there
by unitarity, also at complex unit seam phases. Scalar
translation invariance gives the scalar trace divided
by $V$. Integrating with $e^{-s g^2}$ and then with
$s e^{-s g^2}$ gives

$$
 \operatorname{Tr}(P H^{-1}P)\le Cn,\qquad
 \operatorname{Tr}(P H^{-2}P)\le C n(1+\log(1/g^2)),
$$

using $Vg^4\to\infty$. Factor $G=H^{-1/2}L H^{-1/2}$
with $\|L\|\le C$ by (1). The trace norm of $P G P$
is at most $C\|H^{-1/2}P\|_{\rm HS}^2$. The one-sided
bound uses rank at most $12n$ and
$\|G P\|_{\rm HS}\le Cg^{-1}\|H^{-1/2}P\|_{\rm HS}$,
and likewise for $P G$. Finally in an eigenbasis of
$H$ with eigenvalues $\lambda_i$, use
$2/(\lambda_i\lambda_j)\le\lambda_i^{-2}+\lambda_j^{-2}$
and the bound $C^2$ on each squared row and column
norm of $L$. This yields
$\|G\|_{\rm HS}^2\le C^2\operatorname{Tr}(H^{-2})$.

For later use, a diagonal similarity $e^\phi$ for a
real site function varying along one axis by at most
$a$ per bond changes the Dirac matrix by at most
$e^a-1=b$ in norm. The two hop differences act on
complementary orthogonal spin projections commuting
with the shifts. Thus (1)–(2) apply to this weighted
inverse even with a complex mass displacement of modulus
at most $d/4$. The same argument covers multiplying the
two oriented hops uniformly by $e^{\pm s/N}$ with
$|s|\le aN$. All local trace estimates are independent
of the condition number of the similarity.

[Exact checks](check_wilson_residual_inverse_dec13.py)
test the norm and energy comparisons including opposite
mass signs. These estimates still use the shift on $S$.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
