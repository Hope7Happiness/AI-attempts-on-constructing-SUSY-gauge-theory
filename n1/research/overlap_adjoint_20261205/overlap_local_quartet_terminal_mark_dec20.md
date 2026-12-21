# Rank-three chiral opening bounds the terminal inverse-square mark

Issue #305, adjoint overlap C14/C18. Li Botao, operator. OpenAI Codex
GPT-5, 20 December 2026. Input main
**cafb63c257cbaeed40dd4ef8a0c57cba8c44b615**.

The unrestricted terminal-top law retains the original massless vacuum,
positive Majorana exponent, complete physical sources and contacts, charged
sectors and all kernels. The event \(E_j\) itself is the neutral isolated
quartet stratum; charged sectors, detected or topological kernels and
accidental kernels remain in its complement. This combines the proved local
chiral-quartet estimate with PR #702. It uses no soft mass or replacement law.

## 1. Proved inputs

At terminal width \(b=c,\ N=32c\), put
\[
 x_c={2\over c+1},\quad \xi_c=2Nx_c={128N\over N+32}<128,\quad
 n=12\cdot32^4.                                                \tag{1}
\]
The top probability has density \(p_c\), partition \(Z_c\), and undivided
top \(T_c=s_c^{n/2}p_c\), where \(s_c=(1+c^{-1})/2\ge1/2\).
Terminal prediction gives
\[
 {Z_0\over Z_c}=E_c\prod_{i=1}^{n/4}u_i^2\le1.                \tag{2}
\]

Use the constants \(s_0<g/4,\eta>0\) and events \(E_j,\ 1\le j\le4\),
of [local quartet source integrability](local_quartet_source_integrability.md).
They are neutral isolated four-complex-dimensional low clusters with
\[
 z=2N\sigma_1(D)\le s_0,\qquad 2N\sigma_5(D)\ge g,             \tag{3}
\]
and \(j\) real local gauge directions opening the quaternionic chiral
coordinate with derivative at least \(\eta\). Main proves
\[
 {1\over Z_0}\int_{E_j\cap\{z<s\}}T_c\,d\mu_\beta\le C_js^j
 \quad(0<s\le s_0+1)                                         \tag{4}
\]
Equations (2)--(4) imply directly in the actual top law
\[
 \boxed{P_c(E_j\cap\{z<s\})\le A_js^j,\qquad A_j=C_j2^{n/2}.} \tag{5}
\]
Indeed \(p_c=s_c^{-n/2}T_c,\ Z_0/Z_c\le1\), and
\(s_c^{-n/2}\le2^{n/2}\). Hence \(P_c(E_j\cap\{z=0\})=0\).

## 2. Exact terminal-image invoice

PR #702 reduces the body certificate to
\[
 \mathcal J_K=x_c^2\sum_{0<|\lambda_i|<Kx_c}
 (|\lambda_i|^{-2}-1)w_i,\qquad w_i=\|Q_c\psi_i\|^2.          \tag{6}
\]
Chirality, charge and Kramers symmetry give four low complex modes with
singular value \(\sigma_1\). Their total image weight is at most four.
All other modes have singular value at least \(g/(2N)\), while
\(\sum_iw_i=\operatorname{Tr}(Q_cQ_c^*)=n\). Therefore
\[
 \boxed{\mathbf1_{E_j}\mathcal J_K\le
 \mathbf1_{E_j}\xi_c^2\left({4\over z^2}+{n\over g^2}\right).} \tag{7}
\]
This retains terminal image multiplicities. With chiral Kramers image-Gram
scalars \(a_+,a_-\in[0,1]\), the soft term is more precisely
\[
 {2\xi_c^2(a_++a_-)\over z^2}\le {4\xi_c^2\over z^2}.         \tag{8}
\]

## 3. Uniform first moment on rank-three and rank-four charts

For the endpoint below take \(s\downarrow s_0\) from above in (5), since
\(E_j\) permits \(z=s_0\). Stieltjes integration by parts then gives, for
\(j>2\),
\[
 E_c[\mathbf1_{E_j}z^{-2}]
 =s_0^{-2}P_c(E_j)+2\int_0^{s_0}s^{-3}
 P_c(E_j\cap\{z<s\})\,ds
 \le A_j{j\over j-2}s_0^{j-2}.                               \tag{9}
\]
Using (1) and (7),
\[
 \boxed{
 E_c[\mathbf1_{E_j}\mathcal J_K]\le J_j,\quad
 J_j=128^2\left[
 4A_j{j\over j-2}s_0^{j-2}+{n\over g^2}\right]<\infty,
 \quad j=3,4.}                                                \tag{10}
\]
This is uniform in \(K\) and in every sufficiently large \(N\) covered by
the source theorem. Rank three already pays the inverse square. Rank two is
the logarithmic endpoint and rank one has a power divergence.

## 4. Fixed-threshold consequence and remaining event mass

If \(P_c(E_j)\ge p>0\) uniformly for \(j=3\) or \(4\), then
\(H=E_j\cap\{z>0\}\) is fine-invertible up to a null set. Equation (10)
and PR #702 imply
\[
 \boxed{
 P_c\left\{s_{\min}(D_c)\ge
 {s_c^{-1}\over\sqrt{1+(K^{-1}+\sqrt{2J_j/p})^2}}\right\}
 \ge {p\over2}.}                                             \tag{11}
\]
Thus inverse-square control is complete on every locally rank-three or
rank-four isolated neutral quartet. The remaining supplier is
\[
 \boxed{\inf_NP_c(E_3\cup E_4)>0,}                            \tag{12}
\]
or a positive-mass event covering its complement. The known tuned
transverse tube is exponentially rare and does not prove (12). Extended
modes, loss of the fifth gap, rank-one/rank-two openings, thermal resonance,
charged sectors and topological kernels remain outside this event.

A single \(SU(2)\) link has three real axes, so rank-three one-link opening
is sufficient; a full quaternionic Jacobian is unnecessary here. Open PR
#600 studies a distinct vacuum-law Bernstein/Wegner route. The
\(\beta^{-3/50}\) gain is unnecessary in (10); it can pay only localized
prediction variance on the complement and cannot create (12). Persistent
noncontact terms still require \(\beta^{3/50}\) cyclic growth.

This terminal-body event theorem is proved under the contact-normalized
physical top law. It uses the existing full-top source estimate to obtain
(5), but it does not compare or newly bound arbitrary independent physical
insertions. Equations (10)--(11) remain conditional on a fixed positive
lower bound for the \(E_3\cup E_4\) event mass. It proves neither (12),
C14/C18, a coupled trajectory nor an interacting limit, and requests no
score change.

Run \`python3 -I -B check_overlap_local_quartet_terminal_mark_dec20.py\`.

Signed by OpenAI Codex GPT-5 under Li Botao.
