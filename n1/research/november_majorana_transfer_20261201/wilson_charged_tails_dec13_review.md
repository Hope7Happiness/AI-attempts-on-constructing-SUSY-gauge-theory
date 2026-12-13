# Independent review of the Wilson charged-column local tails proof

Issue #270, november-majorana-source-pressure-20261201, Wilson--Majorana
C14 and C18 at the B08 interface. The submitted proof is the pinned blob
a21f8cd5944653f9018231b703d0e6493feaf300 at the requested checker revision
6554b1f9bf7bc32f518f14969bc923be7bdf8526.

## Verdict

Accepted at the stated conditional scope. I found no P0 or P1 algebraic
contradiction. The inverse-power interpolation, high-spin replication,
signed interval mask, translation covariance, and the original kinetic
constant are consistent with the six pinned supplier proofs.

The result is a finite-cutoff estimate for the stated charged, parity, and
interval columns with the displayed exponential norm lower bound. It does
not give an arbitrary-state operator estimate, remove the column-domain
condition, compare the interacting transfer with a physical Ward transfer,
or determine the Ward sign.

## Immutable pins

| Object | Commit | Tree | Parent(s) |
|---|---|---|---|
| Input main | 0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727 | 1657ca141448994c46040807f3aa255dc951718a | a6bd444ca3bf59537b5a3920684ddb84b9fa277e, 607a242bd5ef199f061b32c87722b5e0e9a057b8 |
| Direct proof parent | b8fb13e1e56472c19d58ba6c4f02584ade98f4e9 | 5b1cd62daade84815e9c4efdcba6567e12ad16af | 7e7a4206b46bcdeac130a9b4f2fee4a7dec9451f |
| Proof | 6554b1f9bf7bc32f518f14969bc923be7bdf8526 | 75ef4955cb3e90dc47ed7a088d7e337f3f82e81a | b8fb13e1e56472c19d58ba6c4f02584ade98f4e9 |

| Path | Blob | Blob SHA-256 |
|---|---|---|
| n1/research/november_majorana_transfer_20261201/wilson_charged_tails_dec13.md | a21f8cd5944653f9018231b703d0e6493feaf300 | 3419ad1ba6d19541fcbadc65d6f0b74b26177462e88dc5b2dc91145447087741 |
| n1/research/november_majorana_transfer_20261201/check_wilson_charged_tails_dec13.py | 45553eea330af61bfcaef273601b3e4e0bbf9fe3 | 9b32826ba6eff6ad916fed8d28ea9e7d32b197da026c88c5c54a93bb1c276d57 |

## Six actual pin-linked suppliers

| Supplier path | Commit | Tree | Parent | Proof blob | Checker blob |
|---|---|---|---|---|---|
| n1/research/november_majorana_transfer_20261201/wilson_charged_curvature_dec13.md | 7e7a4206b46bcdeac130a9b4f2fee4a7dec9451f | 2625c93fc0d038cd9577fe46f1a87297d48f5fbe | 2ea9d60755286f71b002a42d666dbd7d1c72908f | d5e40b9498fc15633fd38715fa6cfcecc1bba5a8 | 504d02f7a077e3d0a8db647c8c0d2916aa5912b5 |
| n1/research/november_majorana_transfer_20261201/wilson_kinetic_cut_dec13.md | b8fb13e1e56472c19d58ba6c4f02584ade98f4e9 | 5b1cd62daade84815e9c4efdcba6567e12ad16af | 7e7a4206b46bcdeac130a9b4f2fee4a7dec9451f | 6f98eefc66519ada12048b3d934343d7c0b5b9ad | 82e625c1d52517683dece8fc446f487f3a8b1619 |
| n1/research/joint65_20261211/wilson_sheet_rosters_dec12.md | 6e3952499c9c7de555dab31db2e1e9c9b807f720 | 5295ac05173848740a5c66ac545bec890900ae5c | 5ec54f28f853fb993318368092c85a306177ab19 | d30581f9540a39c22c960c63ff601bb0b2b3c38a | 1407033673e5a7d50054a32c88b2593b7888f91d |
| n1/research/november_majorana_transfer_20261201/wilson_current_threshold_dec12.md | 21bbffdb29fa3004217db178e100ee26554ffeee | 636128a5f931d4f8b6b6d20fbda31b0a4338a2cc | bbfb4fa16c1a9b088ddce8c16d76f5ea154e2b01 | 1ce6e6d6e329665bb05a957bcf472e38bcc830e2 | 9a7db5675071d3adaa82440d6235e01c58a8975f |
| n1/research/joint65_20261211/wilson_static_iteration_dec12.md | 8195a4f55ea6d3fab9a95a95048a2cb3b71e135d | ddcfa94415d01e9d180bf2562ebfb496886d416e | f80aeab38007856a3391e3f4ce45edfd7405c9ec | 13695565944a7c3bd656ff0c3a56404f2e8fcb4a | 392d5c6e512d960fc72fd27c38867745a914383d |
| n1/research/joint65_20261211/wilson_all_periods_dec12.md | 4d01fefe00c6e817c8ac07ce44c0dd16299f33eb | f7677914c79acbcee3562c9e472669e172b8003c | 4e13758411b0e111875feb77b2c05c567aabdb09 | 8440d56b7047d69a404e39a63de49972ff562650 | 68be1838464ff6d03507087c725ae4f53572ec23 |

The supplier blob SHA-256 values are, in table order, 59739d5114e2918360268d92b7f7e733a08d68cb7c8bf0632dbbe806f05ef5da,
8ec8bed35d2c79be5de3ae2dc938e58074f8d5ad982ff623170b42e39175aaa9,
e4252b24c085f04c662824420d73afc1697ea48a7a25dd14b6f8b505aef00b09,
61b9ad5bab0e3b2bd86cf2ab78342156e56e4f5c6ee59e0d1b4b73cacafe8bbe,
6be9398192485ea734ebca35b549a7c0b1a59267ad13e676a3dbdc4dd5dd4fa3,
and ab3c9ec1eeadc650154401f7f529f0ed514585b810da125c69dfe9946b432348.
The checker SHA-256 values, in the same order, are
70edb1d4002edeaa31f4c50df74608f2d8ca9a5e9b8d6cd98013455504c8c1b8,
722d86d9f7902b8200da8b0cf790c1a71b867ace707cf21d14503d4659f6ae52,
71f565c3a3fd59fdb20e4df44c582ccd83871fbdd9e4c73de201fac092182edb,
cbf0c38fe30cd76992379b48b78b6184f609a34e619b64411173796644d6ab72,
e9d3d435c1978092f39e87211619a0a69323da96aad5439835ea44e45dd0574b,
and 0cafd469138652299021950663506ecf7763b14c527b0cd6fa04e1c5731b692c.

## 1. Inverse-power interpolation

For a fixed 0<a<=1/8, the proof first obtains

$$
 \|(\rho')^{-a}\Psi\|_{1/(1/2-a)}\le C e^{CN}.
$$

At the target point the interpolation parameter is

$$
 \theta=\frac{1}{2Na},\qquad
 \frac1q=\frac{1-\theta}{2}+\theta\left(\frac12-a\right)
       =\frac{N-1}{2N},\qquad q=\frac{2N}{N-1}.
$$

Thus three-lines gives

$$
 \|(\rho')^{-1/(2N)}\Psi\|_q
 \le\|\Psi\|_2^{1-\theta}(Ce^{CN})^\theta .
$$

The displayed conclusion C' times ||Psi||_2 is uniform precisely because
the proof has the column lower bound ||Psi||_2^2 >= e^{-C_0N}: the extra
factor after division by ||Psi||_2 is at most
C^theta e^{C theta N}e^{C_0 theta N/2}, bounded independently of N.
The first-class real separations are covered by the cited current-threshold
lower rate and its bounded real tilt; the interval and parity cases state
the required lower bound explicitly. No uniform inverse bound on the whole
transfer space is used.

The interval multiplier is

$$
 (w_iw_j)^{1/4}\sqrt{2\cosh(NE_{ij}/2)}
       =\sqrt{w_i+w_j},\qquad E_{ij}=-\log(\lambda_i/\lambda_j).
$$

Its total variation on a fixed interval is at most Ce^{AN/4}. The
half-line Schur mask has nested row supports, so its 4-norm is bounded by
sqrt(2) times the unmasked 4-norm and its 2-norm is contractive.
Interpolation covers 2<=q<=4; writing a finite interval as the signed
sum of two half-lines costs only its total variation. This also handles
degeneracies and shrinking intervals. The algebra and the cited supplier
are consistent.

## 2. High spins and the signed replication

With

$$
 d(l)=l\log(1+l/\beta),\qquad j=\lceil\sqrt\beta\log\beta\rceil,\qquad
 M_l=(e^{d(l)/16}-1)\mathbf1_{\{l\ge j\}},
$$

the Bessel-ratio supplier gives u_l >= d(l)/4 and hence

$$
 p=\sum_{\substack{l\ge0\\\mathrm{doubled\ spins}}}
      (l+1)^2\lambda_l(\beta)M_l
 \le C e^{-c(\log\beta)^2}.
$$

The extra marked convolution has coefficient

$$
 \sum_{\substack{l\ge0\\\mathrm{doubled\ spins}}}
      (l+1)\lambda_l(\beta)M_l\,\chi_{l/2},\qquad
 |\chi_{l/2}|\le l+1,
$$

so its modulus is bounded by p. It is real, central, and inversion
invariant. Therefore the replicated slab argument may be applied before any
differentiation. With n=2 floor(N/8), each selected bond occurs in
fraction at least n^3/V_s >=1/125 of translated selections, and Jensen gives

$$
 \log\mathbb E_\Xi\exp\left[\frac1{16\cdot125}
       \sum_{\substack{e\ {\rm bonds}\\l_e\ge j}}d(l_e)\right]
 \le C N^2+C V_s e^{-c(\log\beta)^2}.
$$

The CN^2 term is absorbed by V_s eta because N^2/V_s=1/N<=eta.
No independence assumption or tangent-at-zero estimate is used. The proof
does not discard the large-label sector.

## 3. The single-bond floor-free step in charged tails §3

For a bounded positive multiplier W on either cut, the charged-column
factorization gives the Schatten product

$$
 \mathbb E_X W
 \le C\left[
   \frac{\operatorname{Tr}(W^{1/2}D W^{1/2})^N}{Z_N}
          \right]^{1/N}.
$$

For the kinetic cut take W=P_{e,j}, the projection onto doubled spin
l_e>=j on one bond, with j>=A beta. Since D=T=G^\dagger G,

$$
 \left[
 \frac{\operatorname{Tr}(P_{e,j}TP_{e,j})^N}
      {\operatorname{Tr}T^N}\right]^{1/N}
 =\frac{\|G P_{e,j}\|_{2N}^2}{\|G\|_{2N}^2}.
$$

The pinned static-iteration supplier applies its repeated-projection
estimate with empty static and deleted sets and period M=N:

$$
 \|G P_{e,j}\|_{2N}\le C e^{-c j}\|G\|_{2N},
 \qquad j\ge A\beta .
$$

Thus the single-bond probability is bounded by C e^{-c j}, with no
1/N floor. This is the tail used above A beta; it is not obtained from
the replicated sparse count.

For the replicated sparse count, choose the n^3 unequal-slab origins and
multiply the commuting one-plus-projection factors. The charged-factor
Schatten product and scalar Jensen give

$$
 n^3P_X\log2
 \le C+CN^2+n^3\log(1+Cp),
 \qquad
 P_X\le C\left(p+\frac1N\right).
$$

There are two separate absorptions of the sparse error. For the spatial
deficit event, p=e^{-\beta r/2}, 0<=r<=2, and

$$
 \frac1N\le e^{-c\beta r}
$$

after reducing c on the range where the bound is used. For the kinetic
event with j<=A beta, the reference tail obeys

$$
 p\le4e^{-c j^2/\beta},\qquad
 \frac1N\le e^{-c j^2/\beta}.
$$

For j>A beta the preceding static-iteration single-bond estimate replaces
the sparse bound. Therefore the sparse surface term has no residual floor
in either integrated tail, and the loss in the charged factorization
constant is exactly what permits the high-j single-bond absorption.

## 4. Signed mask and translation covariance

The interval operation is a Schur multiplier on Hilbert--Schmidt matrices,
not a positive configuration-space projection. The proof correctly handles
this distinction. For a half-line mask D, ordering columns by nested row
supports gives, for the upper triangle,

$$
 (D^\dagger D)_{ij}=(D^\dagger X)_{ij}\quad(i\le j).
$$

Hermiticity and Schatten Holder imply
||D||_4^4 <= 2||D||_4^2||X||_4^2, hence
||D||_4 <= sqrt(2)||X||_4. At q=2 the mask is contractive, and
interpolation plus the total variation decomposition gives the required
interval bound.

The left marginal is translation invariant for the constant spatial profile:
B, K, parity, and the polar unitary commute with simultaneous spatial
translations. The interval mask is the spectral Schur multiplier determined
by the pair (lambda_i, lambda_j), equivalently by the commuting left and
right transfer actions; it therefore commutes with the translation action,
including within degenerate eigenspaces. Thus the probability of a fixed
orientation event is independent of its spatial origin. Only origin
translation, not an unjustified rotation of a fixed polarization, is used.

## 5. The original kinetic constant

For one spatial orientation the kinetic tilt changes the temporal plaquette
coefficient by beta -> beta e^h. The all-period supplier gives

$$
 \log\mathbb E_\Xi e^W\le CN+
 V_s[(1-e^h)\mu+C(\eta+h^2)],\qquad
 \mu=\frac{3(V-1)}{4V}.
$$

The Bessel derivative expansion is

$$
 W=(1-e^{-h})\sum_{e\ {\rm bonds}}u_{l_e}
       -\frac32hV_s+\mathcal R,\qquad
 |\mathcal R|\le C|h|\left[V_s\beta^{-1/2}(\log\beta)^4+
       \sum_{l_e\ge j}d(l_e)\right].
$$

Put b=(1-e^{-h})/2. Cauchy--Schwarz, the two signs of the tilt, and the
high-spin estimate give

$$
 \log\mathbb E_\Xi\exp\left[b\left(\sum_{e\ {\rm bonds}}u_{l_e}
                 -\frac34V_s\right)\right]\le C V_s(\eta+b^2).
$$

The linear centering cancels exactly up to O(h^2+|h|/V):

$$
 \frac{\mu}{2}(1-e^h)+\frac34h-\frac34b
 =\frac34(h-\sinh h)-\frac{3}{8V}(1-e^h).
$$

The Wilson kinetic-cut supplier derives, for each direction,

$$
 \Pr_\Xi\left(\left|\frac{H_{\mathrm{direction}}}{V_s}
             -\frac34\right|\ge y\right)
 \le 2e^{-cV_s\min(y^2,y)},\qquad y\ge C\sqrt\eta .
$$

The three-direction union bound gives the concentration statement

$$
 \Pr_\Xi\left(\left|\frac{H_K}{V_s}
             -\frac94\right|\ge y\right)
 \le 6e^{-cV_s\min(y^2,y)},\qquad y\ge C\sqrt\eta ,
$$

and hence the expectation statement

$$
 \mathbb E_\Xi\frac{H_K}{V_s}
       =\frac94+O(\sqrt\eta).
$$

Here the kinetic generator contains three spatial directions:

$$
 H_K=\sum_{e\ {\rm spatial\ links}}u_{l_e}.
$$

The charged-curvature supplier gives the corresponding concentration for
the spatial generator H_v. The subsequent exponential estimate is therefore
a comparison of Q^s and v^s on the stated columns, not an
interacting-transfer identity.

## 6. Gap and scope audit

No P0 or P1 gap was found in the five requested pressure points. The only
necessary qualification is the one already used in the interpolation:
the C' ||Psi||_2 form is conditional on the displayed exponential lower
bound. Without that bound the interpolation directly gives only
C e^{CN}||Psi||_2^{1-theta}, not a uniform multiple of ||Psi||_2. The proof
states and supplies the bound for the charged classes used here; an
extension to arbitrary columns would be a new claim.

The finite checkers verify algebraic counts, Bessel inequalities, slab
replication, masks, translations, and polar matching. They do not prove the
analytic supplier theorems, an interacting-transfer comparison, or a Ward
sign.

## Exact replays

Every replay used the pinned blob directly:

    git cat-file blob <checker-blob> | python3 -I -B -

The exact replay sequence was:

    for b in 45553eea330af61bfcaef273601b3e4e0bbf9fe3 504d02f7a077e3d0a8db647c8c0d2916aa5912b5 82e625c1d52517683dece8fc446f487f3a8b1619 1407033673e5a7d50054a32c88b2593b7888f91d 9a7db5675071d3adaa82440d6235e01c58a8975f 392d5c6e512d960fc72fd27c38867745a914383d 68be1838464ff6d03507087c725ae4f53572ec23; do
      git cat-file blob $b | python3 -I -B -
    done

| Checker blob | Output |
|---|---|
| 45553eea330af61bfcaef273601b3e4e0bbf9fe3 | Wilson charged local tails: 6151 exact checks |
| 504d02f7a077e3d0a8db647c8c0d2916aa5912b5 | Wilson charged curvature: 7303 exact checks |
| 82e625c1d52517683dece8fc446f487f3a8b1619 | Wilson kinetic cut: 22568 exact checks |
| 1407033673e5a7d50054a32c88b2593b7888f91d | Total 34740 |
| 9a7db5675071d3adaa82440d6235e01c58a8975f | Total 6551 |
| 392d5c6e512d960fc72fd27c38867745a914383d | Total 14838 |
| 68be1838464ff6d03507087c725ae4f53572ec23 | Total 26503 |

The six supplier replays and the submitted replay all exited with status 0.

Signed by OpenAI Codex /root/scope, under Li Botao, 13 December 2026,
Los Angeles.
