# Independent review of the Wilson coupling window

Issue 270, `november-majorana-source-pressure-20261201`, Wilson--Majorana C14/C18 at the B08 interface. Independent review by OpenAI Codex GPT-6 `/root/scope`, under human operator Li Botao, of `ea78c935eeb90db91edc2beee14982a56e399e5f`, parent `3f7cd60593fa40f0e317b44ba70d459b2a4d3f9a`, tree `efb0b09bc698500eeffcbc9ee4fd06e27dd1761f`, against input main `2e304602a1040db9a389b5f5fcf8d2ed04d8318c`.

**Conditional acceptance.** The proof's actual pins are present, the checker passes 75565 exact checks, and the restoration, parity, Euclidean row-cost, selected-count, and one-loop scale combinations are internally consistent. The conclusion is conditional on the cited analytic suppliers and on the stated light odd-signal hypotheses. It neither proves existence of such a signal nor determines a Ward zero or its sign.

## Immutable records and pins

The direct diff from `3f7cd60593fa40f0e317b44ba70d459b2a4d3f9a` adds only the proof and checker; `git diff --check` is clean.

| Object or cited source | Git blob | SHA-256 of blob contents |
|---|---|---|
| `wilson_coupling_window_dec13.md` | `1f0cb768206aa9f1cc2bc0060a66cc63abcb53e7` | `6b30e96ca1d42ea60859faaa9c0910964ff4aec851131bf43e8054a7d874c825` |
| `check_wilson_coupling_window_dec13.py` | `ce07a0d74394a25082cf1fbc817437c1923e5b30` | `6924e0a985c4ae1e6663e9f3ffc806b200b2d76c986c660748c847c85900af01` |
| `wilson_cell_products_dec13.md` | `8dfaf79ef9b0e65b99dea3205520067e48aa2237` | `32962078be4d234045ac5fc6671fde889f0df201237fc1aecb77b81da8fa8c5f` |
| `wilson_sparse_potential_dec13.md` | `5ec1aa45740b587e1ddde83dc6e5ea7623a6612b` | `33466cca0c109f62d854b9e3dbd73c7b909389ed4561f42976e13914bb63a0f3` |
| `wilson_logarithmic_window_dec13.md` | `e2b27e0d75347be7025f9b218280ba0e0b5cf496` | `a5bf3f67400a3976aafc1816efa9af63ffa1460870888f7b7cad3ec6c5f2a9e7` |
| `wilson_onsite_propagation_dec13.md` | `53926e898560127caa892216830ed95bde90a012` | `830490c9569f62966591298848281a6f24774f43fdb0106e26fa0d3d096e80db` |
| `wilson_sparse_steps_dec13.md` | `8e9b8457282a10ec6795b38ef5b9d98c61f2236e` | `fd754f2244ebb3c1506d8396b5cfbbb70d87f3043197227e0a4ae7367cc2d900` |
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` | `61b9ad5bab0e3b2bd86cf2ab78342156e56e4f5c6ee59e0d1b4b73cacafe8bbe` |
| `wilson_one_loop_exclusion_dec13.md` | `8356333b95a52ba2c8135ff5ea0c855ca514ebca` | `c0ef6d174b97e0924f8c9ac3367371ab7f8f7337533d00670562ef2184832340` |

The checker replay is:

```text
Wilson coupling window: 75565 exact checks
```

## 1. Restoration and selected factors

The proof first uses the all-field residual/inverse expansion, then divides each residual or inverse entry by its ordinary or selected supplier bound. For $0\le t\le\beta^2$ the selected inverse is also used for a direct block element; for $t>\beta^2$ the onsite and range-one bounds are divided by $t$. The enlarged factor list has the stated radius $3R$ and the face/box sets of the sparse-potential construction.

The site factor $q_x$ is divided by $\beta^{-30A}$ and retains its own radius-four or $\ell+4$ cube. Its tests are not copied to all sites in a box. The coefficient $\beta^{30A}$ is charged once, and the twelve-occurrence overlap is the supplied sparse-potential overlap. This is the required distinction between a selected site factor and a volume product of tests.

The onsite supplier is used in its stated order: six ordered pairs, insertion of $1+\mathrm i q_x\lambda_1\lambda_2$ on occupied pairs, summation of closed cycles, seam expansion by one plus its difference, and return by $1-\mathrm i q_x\lambda_1\lambda_2$. Before numerical majorization the occupied pairs are distinct, so at most twelve potential factors occur per site. The proof chooses the overlap constant first, then $D_0$ for cell products, then $C_*$ for the sparse-potential mass condition. No later choice changes an earlier coefficient selection.

Applying cell products to the complete term with $k'$ new divided factors and $h'$ additional site rows gives the stated $Z_4$-unit charge

$$
e^{\delta k+C(p+\Lambda/L)}\,2^{k'}(C\sqrt\beta)^{h'}.
$$

The restoration argument is therefore conditional on the pinned onsite-propagation identities, but no missing volume product or uncharged selected factor appears.

## 2. Level selection and selected counts

For a path reaching distance $d_*$, the selected residual levels are spaced by $S+1$, with at most two extra residuals and the final $Q_S$. Their projected cubes have overlap bounded by $C(1+R/(S+1))$ per path. If $b'$ inverse sequences are present, the number of full charges is at least

$$
\left\lfloor\frac{d_*}{S+1}\right\rfloor-b'+2+b'-1,
$$

when not all residuals are selected; if all residuals are selected, the terminal bookkeeping can give a different count. In either case the checker verifies the required coverage, including

$$
\left(\left\lfloor\frac{d_*}{S+1}\right\rfloor-b'+2+b'-1\right)(S+1)\ge d_*
$$

and the strict version required after the final residual. Thus the selected path can pay the distance without inserting selected matrix steps into the arbitrary-degree open bound.

The finite tests also verify the following exact combinatorics:

* at most twelve potential occurrences from six ordered pairs;
* equality of the ordered marked-cycle series with the product of two exponential series;
* the $A$, $\sigma$, and $\xi$ slack identities, including $\tau=1-8\sigma=1-\xi/2$;
* the mass-floor inequalities relating $d=\lfloor c_0\beta^{1/4}\rfloor$ and $g/2=\beta^{-1/2}$;
* the common normalized partition interval used for the parity ratio.

No selected-count or level-coverage contradiction was found.

## 3. Parity ratio and positivity order

The physical thermal odd probability is exactly

$$
p_-=
\frac{\operatorname{Tr}[(1-\Pi)T^N]}{2\operatorname{Tr}T^N}
=\frac12\left(1-\frac{Z_{\rm periodic}}{Z_{\rm antiperiodic}}\right).
$$

The all-spin comparison is first made in $Z_4$ units. If

$$
1-\varepsilon\le\frac{Z_{\rm periodic}}{Z_4},
\frac{Z_{\rm antiperiodic}}{Z_4}\le1,
\qquad
0\le\varepsilon<\frac12,
$$

then

$$
0\le p_-
\le\frac{\varepsilon}{2(1-\varepsilon)}
\le\varepsilon.
$$

This is the stated parity decay once the comparison has been applied. Because $Z_4>0$ and the displayed one-sided bound has error below $1/2$, it already implies both $Z_\eta>0$ and $Z_4/Z_\eta\le2$. The later absolute ratio estimate is what proves that displayed bound and also supplies the nontrivial two-sided difference estimate.

For an odd bounded slice operator $B$, the parity-block Hölder estimate is

$$
0\le
\frac{\operatorname{Tr}(T^{N-t}B^\dagger T^tB)}{\operatorname{Tr}T^N}
\le2\|B\|^2p_-^{t/N},
\qquad 0\le t\le N/2.
$$

Both parity orders are retained. The normalized partition interval in the checker confirms the denominator direction and the factor two.

## 4. Euclidean row costs

The fixed-$h$ open-word estimate is

$$
\frac1{Z_\eta}
\left|I^\eta\left[P\prod_{i=1}^{2h}\lambda(r_i)\right]\right|
\le C_{h,\xi}u^{-h}
e^{\delta k+C(p+\Lambda/L)-(1-\xi)E_*D}
\prod_{i=1}^{2h}\|r_i\|_2 .
$$

Here $D$ is the minimum matching sum of Euclidean support distances. After removing the winding rate, the box kernel is bounded by $e^{-\xi E_*d(X,Y)/2}$. Since $E_*w\ge1/2$, its row and column sums are bounded uniformly by $C_\xi$; the matching sum and Cauchy--Schwarz therefore give the displayed Euclidean product without a hidden spatial-volume factor.

For the clover rows in the physical application, the spatial profile is $N^{-3/2}$ and division by $g$ gives

$$
\|r_i\|_2^2\le C\frac{N^3N^{-3}}{g^2}=\frac{C}{g^2}.
$$

With $h=1$, the two rows contribute $C g^{-2}$ and the fixed-row estimate contributes the additional $u^{-1}$, giving

$$
\|M(t)\|\le C_\xi g^{-2}u^{-1}e^{-(1-\xi)E_*t}.
$$

For arbitrary one-site rows the proof uses the separate $2(Cu^{-5})^h$ bound and the ordinary inverse row sum; it does not insert this bound into the fixed-support matching estimate. These are the correct two scopes.

## 5. Winding comparison and one-loop combination

Every term in the closed spin comparison after subtracting the unmodified vacuum contains a winding path. The proof gives

$$
\frac{|Z_\eta-Z_4|}{Z_4}
\le C V\beta^{3A}e^{-\tau E_*N}
\exp\!\left(CV\beta^{3A}e^{-E_*N/200000}\right)
\le e^{-(1-\xi)E_*N},
$$

using $E_*N/\log N\to\infty$ in the stated window. This yields the parity input and the row decay, but remains conditional on the cell-product, sparse-potential, logarithmic-window, restoration, and selected-step suppliers.

The cited one-loop exclusion uses the full electric and magnetic coefficient

$$
\alpha_*=2G_0+4I_W,
$$

with the one-loop subtraction and the sign from $D_W(m)=D_W(0)+m1$ retained. For every $0<c<\alpha_*$, the exclusion supplier gives the lower necessary scale $c g^2\le-m$ for a signal satisfying its hypotheses.

The coupling-window upper scale is obtained by contradiction. If

$$
-m\ge C_*g/2,
$$

then, because $g/2=\beta^{-1/2}$, the subsequence lies in the light-mass range required by the decay estimate. With $\xi=1/4$ and $E_*\ge u/2$, the decay at scale $g$ contradicts each of the stated subexponential lower-signal hypotheses. Therefore

$$
\boxed{c g^2\le-m<C_*g/2}
$$

for every $0<c<\alpha_*$, conditionally on the signal assumptions and the one-loop exclusion supplier.

This is a necessary interval only. It does not establish a signal, a zero of the full Ward quotient, its sign, or an interacting critical trajectory. The special choice $\beta=4\log N$, $3\mid N$, $t=N/3$ is a valid specialization, not an additional generality claim.

## Verdict

The actual revision and all cited source pins are byte-consistent. The 75565-check replay verifies the finite overlap, restoration-charge, winding, spin-normalization, partition-ratio, and two-scale arithmetic. I find no blocking error in the coupling-window derivation. I accept it conditionally on the pinned analytic suppliers, the absolute signed partition comparison before division, and the explicit light odd-signal hypotheses.
