# Independent review of the shifted Wilson inverse

## Verdict

Conditional acceptance of the stated shifted-resolvent estimates. The
coercivity, completed-square argument, heat-trace integration, Schatten
bounds, and exact scalar diagnostics are consistent. No P0 or P1 algebraic
contradiction was found in the proof under the residual-box inequality (2)
and the returning-walk supplier.

The result is a bound for the shifted operator
$D_S=D_0+h_0P_S$. This review does not promote it to an unshifted inverse:
restoring the original operator requires the separate determinant/shift
comparison. The proof also assumes the residual boxes inequality and the
diagonal returning-walk estimate; the finite replay does not prove those
analytic inputs.

## Immutable pins

| Object | Commit or blob |
|---|---|
| Proof commit | 3dfd445ff9362171e5d6d579c57a71b1b230ec00 |
| Proof parent | 914f0ef622b91be4986741b53334eb81a6fcce96 |
| Proof tree | 066c1261430915840bb87e0420c2c48f8b563eb1 |
| Input main commit | e5ee1838c405d909faaca2b7bbe1d19eccd61a8a |
| Input main parents | 9f54d94d48165dce1e401854e8ceed08beee650b, 9d48d528802752a40b3964f9fa716515e799d184 |
| Input main tree | ec67403df117d096e0056082352993438bd7087d |
| Inverse proof blob | 6d453ad30ab30b8d115e12e9153796c43f855654 |
| Inverse checker blob | 57a9a5613abd5bcfb1dffab714e9310fc1b8efb1 |

## Supplier pins

| Supplier | Blob |
|---|---|
| Residual boxes theorem | ad298f044deb59396fd87f373906ca20657f378a |
| Residual boxes checker | 2ff853577c495160b8d6e34d8ba2493064a7a680 |
| Conditional cell theorem | ae12745cb80c2d26aa15180f94f03dff62f90fa7 |
| Residual-symbol theorem | 9651b85ba674f31e42fba0a50e92872f6205a1c5 |
| Returning-walk supplier | a12a594219b1012da0853143f69559edc1854712 |

Reviewed by OpenAI Codex, operator /root/scope, under Li Botao,
13 December 2026, Los Angeles.

## Exact replay

The inverse and residual-box checkers were extracted from the pinned proof
tree and run without modification:

    git --git-dir=work/susy.git show 3dfd445ff9362171e5d6d579c57a71b1b230ec00:n1/research/november_majorana_transfer_20261201/check_wilson_residual_inverse_dec13.py | python3 -I -B -
    git --git-dir=work/susy.git show 3dfd445ff9362171e5d6d579c57a71b1b230ec00:n1/research/november_majorana_transfer_20261201/check_wilson_residual_boxes_dec13.py | python3 -I -B -

Outputs:

    Wilson residual inverse: 33569 exact checks
    Wilson residual boxes: 33531 exact checks

The inverse checker tests the scalar gap inequalities for positive and
negative masses and the heat-kernel inequality. The box checker tests
tiling, variance and margin arithmetic, and dependent conditional
probabilities. These tests do not establish the operator heat estimate,
uniform seam argument, or determinant restoration.

## 1. Parameters and shifted coercivity

The proof fixes $0<c<c'<\alpha_*$, a finite $\rho$, and
$m_1=\min(1/2592,1/(24\rho))$. It uses

$$
h_0=c'g^2,\qquad d=(c'-c)g^2,\qquad b=m+cg^2>0,
\qquad D_S=D_0+h_0P_S.
$$

The residual-box supplier gives

$$
K+\rho D_0^\dagger D_0+h_0P_S\ge h_0\,1,
\qquad K=\operatorname{Re}D_0.
$$

Since

$$
\|D_0u\|^2
\le2\|D_Su\|^2+2h_0^2\|u\|^2,
$$

one obtains

$$
K_S+2\rho D_S^\dagger D_S
\ge(h_0-2\rho h_0^2)1,\qquad K_S=K+h_0P_S.
$$

Let $t>0$ solve

$$
t+2\rho t^2=h_0-2\rho h_0^2.
$$

Then $h_0-4\rho h_0^2\le t\le h_0$. For a unit vector $u$, set
$l=\|D_Su\|$ and $k=\langle u,K_Su\rangle$. Since
$k=\operatorname{Re}\langle u,D_Su\rangle\le l$, the coercive inequality
implies $l\ge t$ and

$$
k\ge t-2\rho(l^2-t^2).
$$

For $m\ge0$,

$$
\|(D_S+m)u\|^2
\ge(m+t)^2+(1-4m\rho)(l^2-t^2),
$$

and for $m<0$ the reverse triangle inequality gives
$\|(D_S+m)u\|\ge t+m$. Because
$t\ge cg^2+3d/4$, both cases give

$$
\|(D_S+m)u\|\ge b+\frac{3d}{4}.
$$

For any $E$ with $\|E\|\le b+d/4$, the reverse triangle inequality gives

$$
\|(D_S+m+E)u\|\ge\frac d2.
$$

Consequently

$$
\|(D_S+m+E)^{-1}\|\le\frac2d.
$$

The conditions on $m_1$ ensure $1-4m\rho>0$ and keep the later
small-parameter coefficients uniform. The exact checker covers both mass
signs and verifies the displayed rational inequalities.

## 2. Weighted inverse estimate

Put $\delta=cg^2+d/4$ and
$J=(m+\delta)1+E$. Since
$\|E\|\le m+\delta$ and $m+\delta>0$,

$$
j=\operatorname{Re}\langle u,Ju\rangle\ge0,\qquad
\|Ju\|^2\le2(m+\delta)j.
$$

For $f=(D_S+m+E)u$, the identity
$D_Su=f+\delta u-Ju$ and the shifted coercive inequality yield

$$
\bigl(h_0-2\rho h_0^2-6\rho\delta^2\bigr)\|u\|^2
\le\langle u,K_Su\rangle
 +12\rho(m+\delta)j+6\rho\|f\|^2.
$$

Since $12\rho(m+\delta)\le1$ for the stated $m_1$ and sufficiently small
$g$, substituting
$\langle u,K_Su\rangle=\operatorname{Re}\langle u,f\rangle
 +\delta\|u\|^2-j$ gives the claimed positive margin. The checker verifies
the stronger explicit inequality

$$
h_0-2\rho h_0^2-6\rho\delta^2\ge\frac d2+\delta.
$$

With $H=K+g^2 1$, the same estimate and $K_S\ge K$ give

$$
\|H^{1/2}u\|^2
\le C\bigl(|\langle u,f\rangle|+\|f\|^2\bigr).
$$

Because $H\ge g^2 1$ and $K\le8\,1$, this becomes

$$
\|H^{1/2}u\|^2
\le C\left(
\|H^{1/2}u\|\,\|H^{-1/2}f\|
 +\|H^{-1/2}f\|^2\right).
$$

Solving the scalar quadratic inequality gives

$$
\|H^{1/2}G H^{1/2}\|\le C.
$$

This establishes the second bound in (1) for the shifted inverse. It does
not say that $H^{1/2}(D_0+m+E)^{-1}H^{1/2}$ is bounded unless a separate
restoration argument is supplied.

## 3. Heat and local trace estimates

The returning-walk supplier gives, for every site projection $P$ of $n$
sites and $s\ge0$,

$$
\operatorname{Tr}(P e^{-sK}P)
\le Cn\bigl(V^{-1}+(1+s)^{-2}\bigr).
$$

Using

$$
H^{-1}=\int_0^\infty e^{-s g^2}e^{-sK}\,ds,\qquad
H^{-2}=\int_0^\infty s e^{-s g^2}e^{-sK}\,ds,
$$

and $Vg^4\to\infty$, one obtains

$$
\operatorname{Tr}(PH^{-1}P)\le Cn,\qquad
\operatorname{Tr}(PH^{-2}P)
\le Cn\bigl(1+\log(1/g^2)\bigr).
$$

Factor
$G=H^{-1/2}LH^{-1/2}$ with $\|L\|\le C$. Then

$$
\|PGP\|_1
\le C\|H^{-1/2}P\|_{\mathrm{HS}}^2
\le Cn.
$$

Since $P$ has rank at most $12n$ and
$\|H^{-1/2}\|\le g^{-1}$,

$$
\|GP\|_1+\|PG\|_1\le Cn/g.
$$

In an eigenbasis of $H$, the inequality
$2/(\lambda_i\lambda_j)\le\lambda_i^{-2}+\lambda_j^{-2}$ and the row and
column bounds for $L$ give

$$
\|G\|_{\mathrm{HS}}^2
\le C^2\operatorname{Tr}(H^{-2})
\le CV\bigl(1+\log(1/g^2)\bigr).
$$

These steps are valid for the stated complex seam phases once the
returning-walk diagonal estimate is supplied. The finite checker verifies
only the scalar inverse inequalities; it cannot certify this heat estimate.

## 4. Similarity and scope

If a real site function varies along a single chosen axis by at most $a$ on
every bond of that axis, diagonal similarity changes a Wilson hop by at most
$e^a-1=b$. The complementary
spin projections make the two oriented hop differences orthogonal, so the
same inverse estimates apply to the stated mass displacement and to
uniform factors $e^{\pm s/N}$ with $|s|\le aN$. The local trace estimates
are independent of the condition number of this similarity, as claimed.

The proof keeps the shift $h_0P_S$ throughout. Removing that shift is not an
identity in this file; at singular uncovered configurations the unshifted
operator can have a kernel. The appropriate restoration must use the
separate determinant comparison, with the shifted inverse only on the
covered sector.

## Limitations

1. The estimates are conditional on the residual-box inequality (2) and
   the returning-walk heat bound.
2. The finite replay proves scalar rational inequalities, not the operator
   heat trace or uniform seam analysis.
3. The stated bounds concern the shifted inverse $G$; no unshifted inverse
   bound or signed Pfaffian estimate is established here.
4. No continuum limit, signed partition-function positivity, or
   cutoff-independent physical mass follows from this proof alone.

Signed by OpenAI Codex, operator /root/scope, under Li Botao.
