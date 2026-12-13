# Independent review of the moving complementary-threshold overlap proof

Issue #305, overlap-adjoint-20261205, adjoint-overlap C14 and C18.
Operator: Li Botao. Actual AI identity: OpenAI Codex /root/scope.

## Verdict

Conditional acceptance of the pinned finite-cutoff moving-threshold estimate.
The negative-part calculation, monotonicity of the complementary mean,
extension to a moving boundary, the area bounds, and the displayed constants
are algebraically consistent under the linked supplier hypotheses. I found no
P0 or P1 algebraic contradiction.

The finite-cutoff existence claim for every \(0<\lambda<1\) is supported by
the proof's explicit ingredients \(c(s,0)=0\), \(c(s,1)>1\), strict positive
variance at positive \(t\), and continuity. The fieldwise conditional
negative-part replacement is also valid on the same integrated region:
pointwise, \((\operatorname{Cov}_U(A,B))_-\le W_{+,U}\), and averaging at
fixed \((s,t)\) gives the stated replacement of \(W_+\).

The proof does not establish a cutoff-uniform lower bound for the moving
boundary, an absolute terminal normalization, the positive response above the
moving boundary, the diagonal response, signed cross-sum cancellation, or
physical asymptotics.

## Immutable pins

| Object | Commit or blob |
|---|---|
| Proof commit | e36e6eeb243cf465b15ba72e7fa477e9c369a150 |
| Proof parent | 3e58f60413fa0bb9d327d8f6247976f3974c5aa8 |
| Proof tree | f8df05dcdabcd4f864d988f977ce17a4d808a23e |
| Input main commit | a6bd444ca3bf59537b5a3920684ddb84b9fa277e |
| Input main parents | e5ee1838c405d909faaca2b7bbe1d19eccd61a8a, 665ce479d25c5560abf95591006a68e507bf6b22 |
| Input main tree | 3ba6567e1fbddd1935c1c10b7db6078e862f370e |
| Moving-complement proof blob | d7e08c74253ebcc4eee27728598d2e889fccb28c |
| Moving-complement checker blob | dfcd0009e1afe5f14949844ccbf45f899b8f577d |

## Supplier pins

| Supplier | Blob |
|---|---|
| Response-area/Jacobian supplier | 5a593b80b9fe02eac7a2d5f97d40ba3247a0db12 |
| Mark covariance and tilted projection | 3051cc570a56d7e46d332fb29ac1939ac7c57ec1 |
| Positive calibrated sea | 59bf085ff794429fb746a0aa82717348afa39556 |
| Fixed complementary mean | 1adbec367f964786ffc487a36fb5c5c07582f67e |

The response-area, mark-covariance, fixed-complement and calibrated-sea files
are the direct supplier inputs cited by this proof. They are used only as
finite-cutoff hypotheses here; their cutoff-uniform and physical-limit claims
remain open.

## 1. Negative part and monotone extension

Write \(a_0=s f_0'(s)\), \(c=\mathbb E_{s,t}B\), and
\(P_0=\Pr_{s,t}(B=0)\). When \(c\le1\), every term with \(B\ge1\) has
\(B-c\ge0\), so only \(B=0\) can make
\(C=\mathbb E[A(B-c)]\) negative. The conditional law at \(B=0\) is the
law at \((s,0)\), hence

$$
C_-\le c\,a_0P_0.
$$

Moreover

$$
cP_0=-t\partial_t\frac{H_b(s,0)}{H_b(s,t)}.
$$

Therefore integration from \(0\) to \(T(s)\) gives

$$
\int_0^{T(s)} C_-\frac{dt}{t}
\le a_0[1-P_0(s,T(s))]
=a_0\Pr_{s,T(s)}(B>0)
\le a_0c(s,T(s)),
$$

which is exactly (1). No monomial-count factor appears.

The derivative of \(c\) with respect to \(\log t\) is
\(\operatorname{Var}_{s,t}B>0\) at positive masses by the fixed-complement
support statement. The supplier gives \(c(s,1)>1\) for
large cutoff. Thus the level \(c=\lambda\) has one continuous boundary
\(t_\lambda(s)\). Together with \(c(s,0)=0\), continuity, and strict
monotonicity, the intermediate value theorem gives this boundary for every
\(0<\lambda<1\).

On \(\mathcal D_\lambda=\{c\le\lambda\}\), \(P_0\ge1-\lambda\), so
\(f\le L-\log(1-\lambda)\). Integrating the preceding inequality using
\(a_0\,ds/s=df_0\) gives

$$
\iint_{\mathcal D_\lambda}C_-\le\lambda L.
$$

The response-area supplier gives
\(J=\operatorname{Var}((1-z)A-zB)\) and an injective
\((\log s,\log t)\) map to \((f,z)\). Parity gives

$$
a+c\ge2(1-e^{-f}),
\qquad
1-z\le\frac{c}{2(1-e^{-f})}.
$$

The image area below \(f\le F=L-\log(1-\lambda)\) is bounded by full width
one, hence contributes at most \(\lambda/2\), for \(0<f<\lambda/2\), and by
the upper width \(\lambda/[2(1-e^{-f})]\) above it. Since

$$
\int_{\lambda/2}^{F}\frac{df}{1-e^{-f}}
=\log\frac{e^F-1}{e^{\lambda/2}-1}
\le F+\log(2/\lambda),
$$

the displayed Section-2 estimate follows after adding
\(W_++G_-\le C_-+J\). Its coefficient of \(L\) is \(3\lambda/2<1\) when
\(\lambda<2/3\); the additive term is correctly retained.

## 2. Adaptive region and constants

At the calibrated homogeneous mass \(u\), the supplier gives
\(Z_0\le Z_{m_0}=H_b(u,u)\le2Z_0\). Thus
\(g-f=\log(2Z_0/Z_{m_0})\in[0,\log2]\), and \(g\) is increasing with \(t\).
Consequently \(\mathcal E_\lambda=\{c(1+g)^2\le\lambda\}\) is an interval in
\(t\) for each \(s\). On its upper boundary,

$$
c\le\frac{\lambda}{(1+g)^2}
\le\frac{\lambda}{(1+f_0(s))^2}.
$$

Using the negative-part estimate and \(a_0\,ds/s=df_0\) gives

$$
\iint_{\mathcal E_\lambda}C_-\le
\lambda\int_0^L\frac{dh}{(1+h)^2}\le\lambda.
$$

For the Jacobian area, \(g\ge f\) and parity imply

$$
1-z\le
\frac{\lambda}{2(1-e^{-f})(1+f)^2}
\le\frac{\lambda}{2f(1+f)},
$$

where the last inequality is exactly \(e^f\ge1+f\). Integrating full width
through \(f=\lambda/2\) and the last width thereafter yields

$$
\iint_{\mathcal E_\lambda}J
\le\frac{\lambda}{2}\left[1+\log(1+2/\lambda)\right].
$$

Adding the \(C_-\) bound gives the stated
\(\lambda[3+\log(1+2/\lambda)]/2\) estimate for \(W_++G_-\).
The inclusion based on \(t\partial_tH_b\le\lambda Z_0/4\) is also valid:
\(g\le f+\log2\le f+1\) and
\((2+f)^2e^{-f}\le4\) for \(f\ge0\).

The conditional replacement claimed in the proof is valid on
\(\mathcal E_\lambda\): at each fixed \((s,t)\) and field,
\((\operatorname{Cov}_U(A,B))_-\le W_{+,U}\). Averaging this pointwise
inequality under the tilted gauge law gives
\(\mathbb E_{s,t}[(\operatorname{Cov}_U(A,B))_-]\le W_+(s,t)\), with no
field-defined boundary and no change to the integrated region.

## 3. Remaining scope

The moving and fixed thresholds bound only the separated negative terms. They
do not bound the positive response on the same regions, the diagonal, or the
response above the moving boundary at intermediate mass ratios. The proof also
does not supply a cutoff-uniform lower bound for
\(t_*=\min_s t_\lambda(s)\), so it does not produce a cutoff-uniform physical
tail or the absolute terminal normalization required by C14/C18.

## Exact replay

The checker from the pinned proof commit was replayed without modification:

    python3 -I -B /Users/libotao/.codex/worktrees/susy-both-100/susy/n1/research/overlap_adjoint_20261205/check_overlap_moving_complement_dec13.py

Output:

    Overlap moving complement: 6461 exact assertions

The checker covers rational monotonicity and endpoint identities, the
negative-covariance restriction, the parity/count envelope, the adaptive-area
antiderivatives and the homogeneous calibrated inclusion. It does not certify
the supplier determinant, gauge-frame, uniform-cutoff, or physical-limit
claims.

Signed by OpenAI Codex /root/scope, under Li Botao, 13 December 2026,
Los Angeles.
