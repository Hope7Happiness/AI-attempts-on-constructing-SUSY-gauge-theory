# Certified constants of the level-0 exact-sign coupling flow: \(\Phi^c=F\), \(E_1\), \(E_2\), \(E_2'\), \(F_{\rm free}\)

Issue #305, route `adjoint_overlap`, C15 row 'coupling flow'. Human operator: Li Botao. Author: Claude subagent W20 (Anthropic); host re-check of §1 (sympy: \(\Phi^c=F\) from the \(G_a(0;x,t)\) of §1, \(N(u,v,w,z)\) = expanded numerator of \(F_2\)), the §7 constants (\(c_{E_1}=\tfrac{27225}{32768}\), \(c_{E_2}\), \(c_{E_2'}\), \(F_{\rm free}\)), a rerun of `check_mp.py` (\(-438.92149152\), \(-290.490247991\)), and a replay of `certify.py E1out 8.6362` from [coupling_flow_cert/](coupling_flow_cert/) (bound \(8.63619985371602\), 38 s, 0.18 GB). Proposed for distinct non-Claude review; no gate claimed.

Input: [coupling_flow_exact_sign.md](coupling_flow_exact_sign.md) (cited [CF line]): T1 closed forms [CF 73–88], T2 [CF 132–159], T3 [CF 165–222], C3–C6 [CF 280–283]. Notation of [CF 9–26].

## 0. Rescaled closed forms

\(a\in\{0,1\}\), \(x\in\mathbb R^4\setminus0\), \(x'=x+te_a\), \(\tilde m=x_1+\tfrac t2\delta_{a1}\), \(\lambda\in\mathbb C\):
\[
S_\nu=\frac{\sin\lambda x_\nu}{\lambda},\quad C_\nu=\frac{1-\cos\lambda x_\nu}{\lambda^2},\quad M_s=\frac{\sin\lambda\tilde m}{\lambda},\quad M_c=\cos\lambda\tilde m,\quad c_2=\cos2\lambda\tilde m,\quad s_2=\sin2\lambda\tilde m,
\]
\(S'_\nu,C'_\nu\) at \(x'\);
\[
\kappa=-1+\lambda^2\textstyle\sum_\nu C_\nu,\quad W=\sum_{\mu<\nu}C_\mu C_\nu,\quad \omega^2=1+2\lambda^4W,\quad P=\sum_\nu C_\nu+\dfrac{2\lambda^2W}{\omega+1},\quad \Lambda=\dfrac\omega P ,
\]
primed analogues. At \(k=\lambda x\): \(s_\nu=\lambda S_\nu\), \(\hat k_\nu^2=2\lambda^2C_\nu\), \(\kappa^2+|s|^2=1+\tfrac12\sum_{\mu<\nu}\hat k_\mu^2\hat k_\nu^2=\omega^2\) [CF 21], \(\omega-1=2\lambda^4W/(\omega+1)\), \(\omega+\kappa=\lambda^2P\), \(\lambda^2g=\Lambda\), \(\sin m_1=\lambda M_s\). Substitution in [CF 75–87]:
\[
G_a(\lambda;x,t):=\lambda^2\beta_a(\lambda x,\lambda t)=\lambda^2t_2+\lambda^2t_3,
\]
\[
\lambda^2t_2=-\Lambda\,\frac{\omega^2(\omega+\omega')(\kappa'c_2-\lambda S'_1s_2)-\kappa\omega^2\omega'+(2\omega+\omega')\kappa Y}{\omega^3\omega'(\omega+\omega')^2},\qquad Y=-\lambda^2\!\sum_{\nu\ne1}\!S_\nu S'_\nu+c_2(\lambda^2S_1S'_1-\kappa\kappa')+\lambda s_2(\kappa S'_1+\kappa'S_1),
\]
\[
\lambda^2t_3=\frac{\Lambda\Lambda'\big(A^2+B/(\omega\omega')^2\big)}{2(\omega+\omega')^2},\qquad A=M_s\Big(1-\frac{\kappa\kappa'-\lambda^2\sum_\nu S_\nu S'_\nu}{\omega\omega'}\Big)-\frac{M_c(\kappa S'_1+\kappa'S_1)}{\omega\omega'},
\]
\[
B=\sum_{\mu\ne1}\big(M_c(\kappa S'_\mu-\kappa'S_\mu)-\lambda^2M_s(S_1S'_\mu-S_\mu S'_1)\big)^2+\lambda^4M_s^2\!\!\sum_{\mu<\nu;\,\mu,\nu\ne1}\!\!(S_\mu S'_\nu-S_\nu S'_\mu)^2 .
\]
\(G_a(1;k,q)=\beta_a(k,q)\). Blocks \(S_\nu,C_\nu,M_s,M_c,c_2,\lambda s_2,\lambda^2\): entire in \((\lambda,t)\), even in \(\lambda\). Index identities used in the code: \(a=1\): \(S'_\mu=S_\mu\ (\mu\ne1)\); \(a=0\): \(S'_\mu=S_\mu\ (\mu\ne0)\); \(\kappa-\kappa'=\lambda^2(C_a-C'_a)\).
Check R1 (`test_ref.py`): \(G_a(1;k,q)\) = W14 `closed.py` and matrix Daleckii–Krein (`dk.py`) to \(6.7\cdot10^{-16}\) (300 random \((k,q,a)\)); \(G_a(\lambda;x,t)=\lambda^2G_a(1;\lambda x,\lambda t)\) to \(7.8\cdot10^{-16}\); \(c_8,c_{16},c_{32}=-0.0034132396,\ 0.0073500249,\ 0.0187643036\) (= C3 [CF 280]).

## 1. Symbolic proof of \(\Phi^c=F\) (T2(c) [CF 157])

**Lemma 1.1.** \(x\ne0\), \(x+te_a\ne0\). At \(\lambda=0\):
\[
S_\nu=x_\nu,\ C_\nu=\tfrac12x_\nu^2,\ S'_\nu=x'_\nu,\ M_s=\tilde m,\ M_c=c_2=1,\ \lambda s_2=0,\ \kappa=\kappa'=-1,\ \omega=\omega'=1,\ P=\tfrac12|x|^2,\ P'=\tfrac12|x'|^2 ;
\]
denominators \(\omega+1=2\), \(P,P'\), \(\omega^3\omega'(\omega+\omega')^2=4\), \(\omega\omega'=1\) nonzero, \(\omega^2=1\notin(-\infty,0]\) \(\Rightarrow\) \(G_a\) real-analytic in \((\lambda,t)\) near \(\{0\}\times\{t:x+te_a\ne0\}\), and \(\partial_t^jG_a(0;x,t)=\partial_t^j[G_a(0;x,t)]\).
\[
\Lambda=\tfrac2{|x|^2},\quad \Lambda'=\tfrac2{|x'|^2},\quad Y=-1,\quad \lambda^2t_2\big|_0=-\tfrac2{|x|^2}\cdot\frac{2(-1)-(-1)+3(-1)(-1)}{4}=-\frac1{|x|^2},
\]
\[
A\big|_0=\tilde m\,(1-1)+(x'_1+x_1),\qquad B\big|_0=\sum_{\mu\ne1}(x_\mu-x'_\mu)^2,\qquad \lambda^2t_3\big|_0=\frac{(x_1+x'_1)^2+\sum_{\mu\ne1}(x_\mu-x'_\mu)^2}{2|x|^2|x'|^2}.
\]
\(a=0\): \(x'_1=x_1\), \(\sum_{\mu\ne1}(x_\mu-x'_\mu)^2=t^2\); \(a=1\): \(x_1+x'_1=2x_1+t\), \(x'_\mu=x_\mu\ (\mu\ne1)\):
\[
G_0(0;x,t)=-\frac{t^2+4tx_0+2x_0^2-2x_1^2+2x_2^2+2x_3^2}{2|x|^2|x+te_0|^2},\qquad G_1(0;x,t)=-\frac{t^2+2x_0^2-2x_1^2+2x_2^2+2x_3^2}{2|x|^2|x+te_1|^2}.
\]
\(r^2=|x|^2\), \(|x+te_a|^{-2}=r^{-2}-2x_ar^{-4}t+(4x_a^2r^{-6}-r^{-4})t^2+O(t^3)\):
\[
\partial_t^2G_0(0;x,0)=r^{-2}\big[r^{-2}+16x_0^2x_1^2r^{-6}-4x_1^2r^{-4}\big],\qquad \partial_t^2G_1(0;x,0)=r^{-2}\big[r^{-2}+16x_1^4r^{-6}-12x_1^2r^{-4}\big],
\]
\[
\Phi^c(x):=\partial_t^2[G_0-G_1](0;x,0)=\frac{8x_1^2}{r^6}+\frac{16x_1^2(x_0^2-x_1^2)}{r^8}=F(x).
\]

**Theorem 1.2** (T2(c)). \(\Psi(\lambda,x):=\partial_t^2[G_0-G_1](\lambda;x,0)\): even, analytic near \(\lambda=0\), \(\Phi(\lambda x)=\lambda^{-4}\Psi(\lambda,x)\) (\(\lambda>0\)), \(\Psi(0,x)=F(x)\),
\[
\Phi(\lambda x)=\lambda^{-4}\big[F(x)+\lambda^2\rho(\lambda,x)\big],\qquad \rho(0,x)=F_2(x)=-\frac{N(x)}{6|x|^{10}},
\]
\[
N=3u^4-162u^3v+18u^3w+280u^2v^2-172u^2vw+36u^2w^2-62uv^3+178uv^2w-338uvw^2+352uvz+30uw^3+5v^4+16v^3w+186v^2w^2-160v^2z-72vw^3+96vwz+9w^4,
\]
\(u=x_0^2\), \(v=x_1^2\), \(w=x_2^2+x_3^2\), \(z=x_2^2x_3^2\).
Proof. \(\varphi(\lambda x,\lambda t)=\lambda^{-2}[G_0-G_1](\lambda;x,t)\), \(\partial_t^2\Rightarrow\lambda^2\partial_q^2\varphi(\lambda x,0)=\lambda^{-2}\Psi(\lambda,x)\); Lemma 1.1; evenness of the blocks. \(F_2\): \(\lambda=\sqrt\epsilon\), blocks replaced by their Taylor polynomials in \(\lambda y\) through degree 5 (exact through \(O(\epsilon^2)\)), \(F_2=\partial_\epsilon\partial_t^2[G_0-G_1]|_{\epsilon=t=0}\) (sympy, `sym_limit.py`, `sym_f2form.py`). ∎
Checks: sympy \(\Phi^c-F=0\); \(F_2\) at the four C4 directions (`random.seed(5)`): \(0.15003181,\ -1.27990199,\ 0.92594926,\ -1.09024891\) (= C4 [CF 281]); \(\sup_{S^3}|F_2|\approx1.708\) (sampled).

## 2. Symmetries

\(R_\nu:k_\nu\mapsto-k_\nu\), \(\sigma_{23}:k_2\leftrightarrow k_3\).

**Lemma 2.1.** (i) \(\beta_a(R_\nu k,q)=\beta_a(k,q)\) for \(\nu\in\{0,2,3\}\setminus\{a\}\); \(\beta_0(R_1k,q)=\beta_0(k,q)\); \(\beta_a(\sigma_{23}k,q)=\beta_a(k,q)\). (ii) \(\beta_a(-k,-q)=\beta_a(k,q)\) [CF 136, 147]. Hence
\[
\beta_0(R_0k,-q)=\beta_0(k,q),\quad \beta_1(R_1k,-q)=\beta_1(k,q),
\]
\[
\varphi(R_2k,q)=\varphi(R_3k,q)=\varphi(\sigma_{23}k,q)=\varphi(k,q),\qquad \varphi(R_0R_1k,-q)=\varphi(k,q),\qquad \Phi(R_\nu k)=\Phi(k)\ (\nu=0,\dots,3),\ \ \Phi(\sigma_{23}k)=\Phi(k).
\]
Proof. (i) \(\nu\notin\{1,a\}\): \(k'_\nu=k_\nu\), \((s_\nu,t_\nu)\to-(s_\nu,t_\nu)\), \(\kappa,\kappa',\omega,\omega',m_1\) fixed; in [CF 75–84] \(s_\nu,t_\nu\) enter only through \(s_\nu t_\nu\), \((\cos m_1(\kappa t_\nu-\kappa's_\nu)-\sin m_1(s_1t_\nu-s_\nu t_1))^2\), \((s_\mu t_\nu-s_\nu t_\mu)^2\). \(a=0,\nu=1\): \((s_1,t_1,\sin m_1,s_2)\to-\), \((\cos m_1,c_2)\) fixed: \(Y\), \(\kappa'c_2-t_1s_2\), \(b^2\) invariant, \(\alpha\to-\alpha\). \(\sigma_{23}\): [CF 75–84] symmetric in the indices 2, 3. Then \(\beta_0(R_0k,-q)=\beta_0(-R_1R_2R_3k,-q)=\beta_0(R_1R_2R_3k,q)\), same for \(\beta_1\) with \(R_1\leftrightarrow R_0\); \(\Phi=\partial_q^2\varphi|_{q=0}\) is even in \(q\)-reflection. ∎
Identities are algebraic in \(\cos k_\nu,\sin k_\nu\) (\(\omega\) depends on \(\cos k_\nu,\sin^2k_\nu\) only).

## 3. Enclosure method

(I1) IEEE binary64, \(+,-,\times,\div,\sqrt{}\) correctly rounded; every interval endpoint moved one ulp outward (`np.nextafter`); \(0\in\) divisor or negative \(\sqrt{}\)-argument \(\Rightarrow\) NaN \(\Rightarrow\) box rejected.
(I2) \(\sin,\cos\) at a float \(x\): \(r=x-2\pi n\), \(2\pi\in[2\,\mathrm{fl}(\pi),2\,\mathrm{fl}(\pi)^+]\), \(|r|<3.3\); \(\sum_{j\le15}\) + first omitted term \(|r|^{33}/33!\), \(|r|^{32}/32!\). On \([a,b]\): endpoint enclosures \(\cup\{\pm1\}\) if a critical point \(\tfrac\pi2\mathbb Z\) lies within \(10^{-9}\) of \([a,b]\).
(I3) \(\mathrm{sinc}\,u=\frac{\sin u}u\), \(\mathrm{cosc}\,u=\frac{1-\cos u}{u^2}=\tfrac12\mathrm{sinc}^2\tfrac u2\): even; \((u\cos u-\sin u)'=-u\sin u<0\Rightarrow\mathrm{sinc}\) decreasing on \([0,\pi]\), \(\mathrm{cosc}\) decreasing on \([0,2\pi]\); used on \(|u|\le3.1\).
(I4) \(\sigma(z)=\mathrm{sinc}\sqrt z\), \(\kappa_c(z)=\cos\sqrt z\), \(\gamma(z)=\mathrm{cosc}\sqrt z\), \(z\in[0,4.5]\): decreasing; \(\kappa_c'=-\tfrac12\sigma\);
\[
\sigma''=\sum_{n\ge2}\frac{(-1)^nn(n-1)z^{n-2}}{(2n+1)!}\ge\frac1{60}-\frac z{840}>0,\qquad \gamma''=\sum_{n\ge2}\frac{(-1)^nn(n-1)z^{n-2}}{(2n+2)!}\ge\frac1{360}-\frac z{6720}>0\quad(z<14)
\]
(alternating, term ratios \(\frac{z}{2(n-1)(2n+3)},\frac{(n+1)z}{(n-1)(2n+3)(2n+4)}<1\)) \(\Rightarrow\sigma',\gamma'\) increasing. Series \(\sum_{n\le14}\) + first omitted term.
(I5) Truncated Taylor arithmetic in \(h\) (\(t=t_0+h\)): products, \(q_k=(a_k-\sum_{j\ge1}b_jq_{k-j})/b_0\), \(r_k=(a_k-\sum_{0<j<k}r_jr_{k-j})/(2r_0)\); inclusion isotonic \(\Rightarrow\) with \(t_0\) an interval \(T\), coefficient \(j\) encloses \(\partial_t^jf(t)/j!\) for every \(t\in T\).
(I6) Primitives, \(y\) an interval, \(c\in\{0,\tfrac12,1\}\):
\[
\frac{\sin\lambda(y+ch)}\lambda=y\,\mathrm{sinc}(\lambda y)+\sum_{j\ge1}\frac{c^j\lambda^{j-1}\sin^{(j)}(\lambda y)}{j!}h^j,\qquad \frac{1-\cos\lambda(y+ch)}{\lambda^2}=y^2\mathrm{cosc}(\lambda y)+c\,y\,\mathrm{sinc}(\lambda y)h-\sum_{j\ge2}\frac{c^j\lambda^{j-2}\cos^{(j)}(\lambda y)}{j!}h^j
\]
(no division by \(\lambda\); \(\lambda\)-interval may contain 0); \(\lambda=1\): \(\sin(y+ch)\), \(1-\cos(y+ch)\) directly.
(I7) Adaptive bisection: box accepted iff enclosure upper bound \(\le\) target; else bisected on its widest side; boxes discarded only if rigorously disjoint from the domain; certified value = max upper bound over accepted boxes. Coordinate ranges use \(\mathrm{fl}(\pi)^+>\pi\) and \(\mathrm{fl}(0.2)>0.2\).
(I8) Checks (`test_interval.py`, `test_eps.py`): thin enclosures contain float values; 30000 random interior points of random boxes inside the order-4 enclosures (rescaled with \(0\in\lambda\)-interval, and direct); \(\sin,\cos,\mathrm{sinc},\mathrm{cosc},\sigma,\kappa_c,\gamma,\sigma',\gamma'\) contain mpmath values (0 failures).

## 4. \(E_1\)

\(E_1=\sup_{[-\pi,\pi]^4\setminus0}|k|^2|\Phi-F|\) [CF 145]. Lemma 2.1, \(F\) even in each \(k_\nu\), symmetric in \(k_2,k_3\) \(\Rightarrow\) \(E_1=\max(E_1^{\rm in},E_1^{\rm out})\), \(E_1^{\rm in}\): \(0<|k|\le1\), \(E_1^{\rm out}\): \(k\in[0,\pi]^4\), \(k_2\ge k_3\), \(|k|\ge1\).

**4.1 Inner.** \(\epsilon=\lambda^2\in[0,1]\), \(\tilde\Psi(\epsilon,x):=\Psi(\sqrt\epsilon,x)=\partial_t^2[G_0-G_1](\sqrt\epsilon;x,0)\). Blocks entire in \(\epsilon\) (\(z=\epsilon y^2\)):
\[
S_\nu=x_\nu\sigma(\epsilon x_\nu^2),\ C_\nu=x_\nu^2\gamma(\epsilon x_\nu^2),\ M_s=\tilde m\,\sigma(\epsilon\tilde m^2),\ M_c=\kappa_c(\epsilon\tilde m^2),\ c_2=\kappa_c(4\epsilon\tilde m^2),\ \lambda s_2=2\epsilon\tilde m\,\sigma(4\epsilon\tilde m^2),\ \lambda^2=\epsilon ,
\]
\(t\)-coefficients (\(c\) = slope, order 2):
\[
S:\ \big(y\sigma,\ c\,\kappa_c,\ -\tfrac{c^2}2\epsilon y\sigma\big),\quad C:\ \big(y^2\gamma,\ c\,y\sigma,\ \tfrac{c^2}2\kappa_c\big),\quad M_c:\ \big(\kappa_c,\ -c\,\epsilon\tilde m\sigma,\ -\tfrac{c^2}2\epsilon\kappa_c\big),
\]
\[
c_2:\ \big(\kappa_c^{(4)},\ -4c\,\epsilon\tilde m\sigma^{(4)},\ -2c^2\epsilon\kappa_c^{(4)}\big),\quad \lambda s_2:\ \big(2\epsilon\tilde m\sigma^{(4)},\ 2c\,\epsilon\kappa_c^{(4)},\ -4c^2\epsilon^2\tilde m\sigma^{(4)}\big)
\]
(\(\sigma,\kappa_c,\gamma\) at \(\epsilon y^2\); superscript (4) at \(4\epsilon\tilde m^2\)). \(\partial_\epsilon\): dual numbers, \(\partial_\epsilon f(\epsilon y^2)=y^2f'\).
Real \(\epsilon\in[0,1]\), \(x\in S^3\): \(C_\nu\ge0\Rightarrow\omega^2\ge1\); \(P\ge\sum_\nu x_\nu^2\gamma(\epsilon x_\nu^2)\ge\gamma(1)>0\) \(\Rightarrow\tilde\Psi(\cdot,x)\in C^1[0,1]\). \(k=\sqrt\epsilon x\), \(F(\sqrt\epsilon x)=\epsilon^{-2}F(x)\), Theorem 1.2:
\[
|k|^2\big(\Phi(k)-F(k)\big)=\frac{\tilde\Psi(\epsilon,x)-\tilde\Psi(0,x)}{\epsilon}=\partial_\epsilon\tilde\Psi(\xi,x),\ \ \xi\in(0,\epsilon)\quad\Rightarrow\quad E_1^{\rm in}\le\sup_{\epsilon\in[0,1],\,x\in S^3}|\partial_\epsilon\tilde\Psi(\epsilon,x)| .
\]
Domain: \(x\in S^3\), \(x_\nu\ge0\), \(x_2\ge x_3\); \(x=y/|y|\), \(y\) on the faces \(\{y_j=1,\ y_{\mu\ne j}\in[0,1]\}\), \(j=0,1,2\) (\(j=3\) with \(y_2\ge y_3\) lies in \(j=2\)). Check: at \(\epsilon=0\) the enclosure centres equal \(F(x)\) and \(F_2(x)\) to \(2\cdot10^{-14}\) (`test_eps.py`).
Result (`certify.py E1eps 8.6 0+,1+,2+`): \(E_1^{\rm in}\le8.59999999091\).

**4.2 Outer.** Enclosure of \(|k|^2\Phi(k)-8k_1^2(3k_0^2-k_1^2+k_2^2+k_3^2)/|k|^6\) (\(=|k|^2(\Phi-F)\)), \(\Phi=2c_2\) of \([\beta_0-\beta_1](k,h)\), on \([0,\mathrm{fl}(\pi)^+]^4\cap\{k_2\ge k_3,|k|\ge1\}\).
Result (`certify.py E1out 8.6362`): \(E_1^{\rm out}\le8.63619985372\).

**4.3 Lower bound.** Exact closed forms at \(k=(\pi,0,0,0)\) (sympy, `sym_corner.py`): \(\Phi=\tfrac78\), \(F=0\) \(\Rightarrow\) \(E_1\ge\tfrac{7\pi^2}8=8.635903\). (Also \(\Phi(0,\pi,0,0)=-\tfrac58\), \(\Phi(0,0,\pi,0)=\tfrac38\), = C5 [CF 282].)
\[
\boxed{\tfrac{7\pi^2}8\le E_1\le 8.63620}
\]

## 5. \(E_2\)

\(k=\lambda x\), \(|x|=1\), \(q=\lambda t\): \(\partial_q^4\varphi(\lambda x,\lambda t)=\lambda^{-6}\partial_t^4[G_0-G_1](\lambda;x,t)\), \(|q|\le|k|/4\iff|t|\le\tfrac14\):
\[
E_2=\sup_{\lambda\in(0,1],\ x\in S^3,\ |t|\le1/4}\big|\partial_t^4[G_0-G_1](\lambda;x,t)\big| .
\]
Real \(\lambda\in[0,1]\), \(|t|\le\tfrac14\): \(|x'|\ge\tfrac34\), \(P,P'>0\), \(\omega,\omega'\ge1\) \(\Rightarrow\) \(G_a\) analytic there, \(\lambda=0\) included. Lemma 2.1 (\(\varphi(R_0R_1k,-q)=\varphi(k,q)\), \(t\)-range symmetric; \(R_2,R_3,\sigma_{23}\)): \(x_0\ge0\), \(x_2\ge x_3\ge0\), \(x_1\in[-1,1]\); faces \((j,\pm)=(0,+),(1,+),(1,-),(2,+)\); \(\lambda\in[0,1]\), \(t\in[-\tfrac14,\tfrac14]\); evaluation (I6) with interval \(\lambda\ni0\), order 4.
Result (`certify.py E2 1000 0+,1+,1-,2+`): \(E_2\le999.99995708\).
Lower bound: \(x=(0.0295532024,-0.9995632090,0,0)/|\cdot|\), \(\lambda=1\), \(t=\tfrac14\) (\(|k|=1\), \(q=|k|/4\)): \(|k|^6\partial_q^4\varphi=-438.92149\) (float Taylor and W14 `climit.py` closed form with `mpmath.diff`, 40 digits, `check_mp.py`).
\[
\boxed{438.92\le E_2\le 1000}
\]

## 6. \(E_2'\)

\(E_2'=\sup_{|k|\ge1,\ |q|\le1/5}|\partial_q^4\varphi|\), \(k\in[-\pi,\pi]^4\). Lemma 2.1: \(k_0\in[0,\pi]\), \(k_1\in[-\pi,\pi]\), \(\pi\ge k_2\ge k_3\ge0\), \(q\in[-\tfrac15,\tfrac15]\), \(|k|\ge1\); direct closed forms, order 4, interval base point \(q\) (I5).
Result (`certify.py E2p 320`): \(E_2'\le319.99999960\); (`certify.py E2p 400`): \(E_2'\le399.99999977\).
Lower bound: \(k=(-0.0569656541,0.998376139,0,0)\) (\(|k|=1+3.4\cdot10^{-10}\)), \(q=-\tfrac15\): \(\partial_q^4\varphi=-290.49025\); \(k=(0,1,0,0)\), \(q=-\tfrac15\): \(-277.01145\) (`check_mp.py`).
\[
\boxed{290.49\le E_2'\le 320}
\]

## 7. Certified \(F_{\rm free}\)

T3(c) [CF 174–175] with the constants recomputed in `mpmath.iv` (`consts.py`; \(p=2\pi/32\) maximal for \(N\ge32\)):
\[
\tfrac{7\bar\omega}{4\pi^2}Z(5)\le47.186484,\quad Z(5)=\tfrac{71529564130149157364492095864}{292902502050853034027012325}=244.209468\ (2998\text{ points}),
\]
\[
c_{E_1}=\tfrac2{(2\pi)^4}\big(\tfrac54\big)^2\pi^2(2\pi+p)^2=\tfrac{200}{256}\big(\tfrac{33}{32}\big)^2=0.830841064453125,\quad c_{E_2}=\frac{\pi^2(5/4)^6}{54(2\pi)^4}\le4.473492\cdot10^{-4},\quad c_{E_2'}=\frac{p^2}6=\frac{\pi^2}{1536}\le6.425524\cdot10^{-3},
\]
\[
3.474664+0.482183+r\log8\pi\ (0.054447);\qquad \text{constant part}\le51.197775 .
\]
\[
F_{\rm free}\le51.197775+0.830842\,E_1+4.473492\cdot10^{-4}E_2+6.425524\cdot10^{-3}E_2'\le 60.877 ,
\]
\[
\boxed{\ |c_N-r\log N|\le 60.877\quad(N\ge32),\qquad \Big|\frac{\Pi^{\rm Maj,adj}_N(0;1)}{N^4p^2}-\frac8{12\pi^2}\log N\Big|\le 243.51\ }
\]
(T3(c),(e) [CF 173–178] with \(E_1\le8.63620\), \(E_2\le1000\), \(E_2'\le320\).)
Sampled values [CF 161, 283] \(E_2\approx184\), \(E_2'\approx114\) are below the point values 438.92, 290.49 of §5, §6; the figure \(59.19\) [CF 176] is not an upper bound for the right side of T3(c); the boxed number replaces it. Lower limit of this method: \(51.197775+0.830842\cdot\tfrac{7\pi^2}8+4.473492\cdot10^{-4}\cdot438.92+6.425524\cdot10^{-3}\cdot290.49=60.4357\).

## 8. Receipt

Committed, [coupling_flow_cert/](coupling_flow_cert/): `arith.py` (I1–I5), `closed.py` (§0, I6), `eps.py` (I4, §4.1), `common_eval.py`, `driver.py` (I7), `certify.py`, `certify_v0.py`, `make_receipt.py`, `consts.py` (§7); `receipt.json`, `receipt_parts.json`, `consts.json`, `res_*.json`. The committed `certify.py`, `certify_v0.py`, `common_eval.py`, `make_receipt.py` differ from the receipted files only in the script-directory lines (`sys.path.insert`, `HERE`, `import os`); `receipt.json` hashes the receipted files. Replay: `cd coupling_flow_cert; python3 -I certify.py <run> <target> <maxevals> [faces]` (maxevals \(6\cdot10^7\) for `E1out`, \(1.5\cdot10^8\) for `E1eps`, \(3\cdot10^8\) otherwise), then `python3 -I consts.py`.
Scratch (not committed), `/private/tmp/claude-501/s/778581959142/scratchpad/w20/`: `test_ref.py`, `test_interval.py`, `test_eps.py`, `sym_limit.py`, `sym_f2form.py`, `sym_corner.py`, `check_mp.py`, `refine_max.py`, `refine_e2.py` (`test_ref.py`, `check_mp.py` import W14 `closed.py`, `dk.py`, `climit.py`), `log_*.txt`. `receipt.json`: sha256 of the six certification scripts per run, sha256 of the check scripts, per-run target, bound, evaluated boxes, accepted boxes, time, peak RSS.

| run | script | target | certified bound | boxes evaluated | boxes accepted | wall (s) | peak RSS (B) |
|---|---|---|---|---|---|---|---|
| `E1eps 8.6 0+,1+,2+` | v0 | 8.6 | 8.599999990908454 | 39608134 | 19679295 | 1336.78 | 331579392 |
| `E1out 8.6362` | cur | 8.6362 | 8.63619985371602 | 2617038 | 1289077 | 38.05 | 209862656 |
| `E2 1000 0+,1+,1-,2+` | cur | 1000 | 999.9999570794126 | 18974425 | 9344812 | 511.67 | 282099712 |
| `E2p 320` | v0 | 320 | 319.99999959475343 | 139087891 | 66627456 | 3006.61 | 311001088 |
| `E2p 400` | cur | 400 | 399.99999976192925 | 16683141 | 7907686 | 345.82 | 292765696 |

v0 = `certify_v0.py` (sha256 `72b90206…`), cur = `certify.py` (sha256 `9cf5c498…`); difference: `scale = None` passed as `scale=scale`, equal to the default of `driver.run`. Constants: `consts.json` (`F_free_up` \(=60.8766010638611\), `F_maj_up` \(=243.5064042554444\)).

## 9. Open

1. Rigor rests on IEEE-754 correct rounding of numpy float64 \(+,-,\times,\div,\sqrt{}\) and `np.nextafter`; no formal verification of the scripts; replay = rerun `certify.py` with the listed targets.
2. T3 [CF 165–222] itself (decomposition, `campU` constant, Riemann/lattice-sum steps) is used as stated, not re-derived here; only its constants are recomputed.
3. \(E_1\le8.63620\) leaves a gap \(<3.0\cdot10^{-4}\) to \(7\pi^2/8\); equality \(E_1=7\pi^2/8\) not proved. \(E_2\in[438.92,1000]\), \(E_2'\in[290.49,320]\); `E2` runs with targets 460, 500, 650 stopped unfinished (box stack growing on faces \((1,\pm)\)); exact suprema not identified.
4. Levels \(\ge1\) (blocked \(D'_m\)), nonconstant backgrounds, `full` [CF 240, 249–255, 272]: untouched.
