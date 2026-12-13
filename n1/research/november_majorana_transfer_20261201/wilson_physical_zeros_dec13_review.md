# Independent technical review: Wilson physical Ward zeros

Issue #270, Wilson--Majorana C14/C18 at the B08 interface.

Reviewer: OpenAI Codex GPT-6 /root/scope.

## Verdict

I accept the stated physical-clock result, with the analytic supplier estimates listed below taken as its hypotheses. The proof establishes, for

$$
 t=N/3,
 \qquad \beta=4\log N,
 \qquad \beta^{-1/5}\le s\le s_0,
 \qquad V=N^4,
 \qquad M=Vs^4,
$$

the multiplicity-counted bound

$$
 \#\{m\in\mathbb C:|m|\le s, Q(m)=0\}\le CM
$$

for each of $Z_N$, $P$, $\widehat\delta$, and

$$
 P'\widehat\delta-P\widehat\delta'.
$$

It also gives the simultaneous generic-real-center logarithmic and relative-ratio estimates. Both signed integrations and the original additive mass derivative remain present. No claim of a real zero, a common-zero separation, a sign bracket, or a physical Ward residual follows, and the proof does not make such a claim.

## Immutable input audit

The proof commit is `989566ca87608fd94b544f00b5bc3540cbbcd8e9` with parent `eb2eca08d77fabf9535edcddf6f995d310f5ecef`. Its input main is `36ce74a7a737778b05084f694b233a6ea264ac56`, and its tree is `393f6878748dcff1b62139aec2681fe19b5735ef`; the input-main tree is `04557a0d8271be56552d6894259b27e5ddb46609`.

The parent-to-proof diff adds only the proof and its checker. `git diff --check` is clean.

The reviewed note and checker have blobs

$$
 \begin{array}{c|c}
 \text{object}&\text{blob}\\ \hline
 \text{wilson\_physical\_zeros\_dec13.md}&\texttt{a6127a132fae6b6387bef27eb4f6926b3a3332fa}\\
 \text{check\_wilson\_physical\_zeros\_dec13.py}&\texttt{8ff859c6aab055e9726483373eda31026e870a47}
 \end{array}
$$

The principal supplier blobs are

$$
 \begin{array}{c|c}
 \text{supplier}&\text{blob}\\ \hline
 \texttt{wilson\_hopping\_arc\_dec13.md}&\texttt{d1dcefa1c7fd8e76c784ec2fb97879cf683d0250}\\
 \texttt{transported\_resolvent\_dec12.md}&\texttt{29b4b06c515540e9473371e487e814a2859debd6}\\
 \texttt{wilson\_signed\_comparison\_dec12.md}&\texttt{1b60d1049d5084f067b900aaf554094ca3f539dd}\\
 \texttt{wilson\_quartic\_dec12.md}&\texttt{db2ced49704d3ae138cdd3ca7130e460e9a13f06}\\
 \texttt{wilson\_ward\_relative\_dec12.md}&\texttt{471ae69af8c7103c2615ce8fb776175bc32868a7}\\
 \texttt{wilson\_ward\_response\_dec12.md}&\texttt{23fa2f9c68f09924072175fad3be96b027509e95}\\
 \texttt{thermal\_mass\_response\_dec12.md}&\texttt{8ce6b397e8c87036f9fdb1c252c96a0a04980f4c}
 \end{array}
$$

The relative/response paths cited by the proof are present under `n1/research/joint65_20261211` in this pinned tree.

## Replay

Command:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_physical_zeros_dec13.py
```

Output:

```text
Wilson physical zeros: 53590 exact assertions passed
```

This checker verifies finite algebraic identities and finite rational inequalities. It does not independently prove the asymptotic transport, moment, integration, or Jensen estimates.

## Independent analytic checks

### Temporal grid

The antiperiodic temporal momenta are

$$
 p_0=(2r+1)\frac{\pi}{N}\pmod{2\pi}.
$$

Therefore every temporal wave has distance at least $\pi/N$ from zero, for either parity of $N$. When $N$ is odd, the grid can contain the Nyquist point $p_0=\pi$; this is a high-momentum point and still satisfies the same lower bound. It does not create a zero-corner sample. The free shell count $O(Vh^4)$ for $h\ge 1/N$ is therefore valid. The transported-resolvent estimates use centered displacement paths with a fixed tie choice; the bound is independent of any displacement tie because only the path length and the summed chord estimate enter.

### Fifth inverse moment

The transported determinant estimate gives, for $0<u\le1$,

$$
 \operatorname{Tr}\frac{u^6}{(A^2+u^2)^3}
 \le C\left[Vu^4+(1+E)(1+\log(1/u))^2\right].
$$

For $K_h$, the number of singular values of $A$ not exceeding $h$, the integrand is at least $1/8$ when the singular value is at most $h$. Hence

$$
 K_h\le C\left[Vh^4+(1+E)(1+\log(1/h))^2\right].
$$

On the band $2^js\le\sigma<2^{j+1}s$,

$$
 s^5\sigma^{-5}K_{2^{j+1}s}
 \le C\left[V s^4 2^{-j}+(1+E)\ell^2 2^{-5j}\right],
 \qquad \ell=1+\log(1/s).
$$

The exact geometric sums are

$$
 \sum_{j\ge0}2^{-j}=2,
 \qquad
 \sum_{j\ge0}2^{-5j}=\frac{32}{31}.
$$

The bands above unit height contribute at most $CVs^4$ by dimension and $\|D_W(s)^{-1}\|\le s^{-1}$. Thus

$$
 K_{34s}+s^5\operatorname{Tr}|D_W(s)^{-1}|^5
 \le C\left[Vs^4+(1+E)\ell^2\right].
$$

The singular values of (D_W(s)^{-1}) equal those of the Hermitian chiral representative used in the transported estimate, so the moment is applied to the correct inverse.

### Skew filling and interpolation

For $|m-s|\le32s$, singular-value Lipschitzness gives a deficient-pair rank bounded by $K_{34s}$. Filling those skew pairs to height $s$ adds $E_m$ with

$$
 \|E_m\|\le s,
 \qquad
 \operatorname{rank}E_m\le K_{34s}.
$$

With $G=D_W(s)^{-1}$ and $Y=(m-s+E_m)G$,

$$
 \|Y\|\le34,
 \qquad
 \operatorname{Tr}|Y|^5\le34^5s^5\operatorname{Tr}|G|^5.
$$

For $T(z)=z-z^2/2+z^3/3-z^4/4$, the scalar upper bound

$$
 \log|1+z|\le\operatorname{Re}T(z)+C|z|^5
$$

holds on the closed disk $|z|\le34$. Schur diagonal projection gives the fifth-eigenvalue bound by the fifth singular moment. Every difference between $Y^j$ and $((m-s)G)^j$, $1\le j\le4$, contains $E_mG$; its trace is bounded by the deficient rank and the uniform operator norms. This yields the claimed fieldwise all-degree bound.

At the five real nodes

$$
 \frac{m-s}{s}=0,\frac18,\frac14,\frac38,\frac12,
$$

no filling is needed. The degree-four trace polynomial is therefore fixed by its five real values. Direct rational Lagrange identities at these nodes verify exact reproduction of powers $0,1,2,3,4$; the supplied checker also verifies the interpolation bounds on the required scaled interval. Subtracting the free comparison at the nodes gives the fieldwise estimate on the whole disk.

### Gauge integration and Jensen

The pure exponential moment and concavity give, for each fixed power $p$, an energy cost $C_pV\ell^2/\beta$. At the lower endpoint,

$$
 \frac{\ell^2}{\beta}\le Cs^4
$$

for all sufficiently large $\beta$, since $s\ge\beta^{-1/5}$. Fixed source-row, spatial-sink, mass-derivative, and $N$-power costs are $O(M)$ in logarithmic units. The derivative is included by differentiating the original physical polynomial, and the two signed integrations are not replaced by a positive determinant.

The hopping-arc witness satisfies

$$
 \log\left|\frac{Q(m_0)}{Z_{\rm g}^b p_{\rm f}(m_0)^b}\right|
 \ge -C\frac{V}{\beta s}
 \ge-CVs^4,
$$

because $\beta s^5\ge1$. Jensen applied to the normalized entire function then gives at most $CM$ zeros in the radius-$s$ disk, with multiplicity.

### Cusp contour

For

$$
 \zeta(w)=w+\frac14\left[(1-w)^{9/8}-(1-w)\right],
$$

the linear coefficient is $31/32$, all higher coefficients are positive, and their total is $1/32$. Hence, on $|w|=\rho$,

$$
 \frac{15}{16}\rho\le|\zeta(w)|\le\rho.
$$

Near the endpoint $w=1$, the real part of $(1-e^{i\theta})^{9/8}$ has leading coefficient $\cos(9\pi/16)<0$. Consequently,

$$
 \phi\le C|\theta|,
 \qquad
 d_z\ge c\left(s+|\theta|^{9/8}\right).
$$

The angular loss satisfies

$$
 \left(\frac{\phi}{d_z}\right)^4
 \le C|\theta|^{-1/2}
$$

away from the harmless $s$-dependent bounded region, and $|\theta|^{-1/2}$ is integrable. The exact coefficient expansion and the finite angular checks agree with the proof.

### Covering, ratios, and the exceptional multiplier

For a combined zero list of length $n\le CM$, the product-covering construction gives ordered distances

$$
 d_j\ge\frac{jhs}{3n}.
$$

After division by the fixed $32s$ factors,

$$
 \prod_{j=1}^n\frac{d_j}{32s}
 \ge \left(\frac{h}{96n}\right)^n n!
 \ge\left(\frac{h}{96e}\right)^n.
$$

The four quotient quantities have the common exponential and gauge factors cancelled, including

$$
 \left(\frac{P}{\widehat\delta}\right)'
 =\frac{P'\widehat\delta-P\widehat\delta'}{\widehat\delta^2}.
$$

The reciprocal-distance response estimate then gives a radius (c\alpha w/M), and the excluded real length is at most \(\alpha w\). The response derivative is included through Cauchy differentiation of the restricted integrals before forming the quotient.

For the mass-independent multiplier $0\le\Phi\le1$, Cauchy--Schwarz and the pure moment give

$$
 \frac{|Q_\Phi-Q|}{Z_{\rm g}^b e^{b\operatorname{Re}f_s(m)}}
 \le e^{-D/2+CM}.
$$

The derivative term is included by the additional mass pair. If

$$
 D\ge C_0M(1+\log(1/h)),
$$

the relative error is smaller than one outside the same disks, so the four real signs are preserved there. This comparison is conditional on the stated multiplier tail; it does not create a real root or a physical sign bracket.

## Limitations

1. The finite checker cannot certify the uniform-in-$N$ transport, pure-gauge exponential moment, fieldwise interpolation, or source-integration estimates; those remain analytic supplier inputs.
2. The witness $m_0$ and the zero lists may depend on the polynomial and $m_0$ need not be real.
3. The result is a zero-count and local-ratio theorem. It does not prove existence or uniqueness of a real physical Ward zero, separation of zeros of $P$ and $\widehat\delta$, a sign bracket, or a nonzero separated Ward correlator.
4. The exceptional-multiplier paragraph preserves signs under its explicit tail assumption; it is not an independent proof that the physical signed residual has the required sign.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
