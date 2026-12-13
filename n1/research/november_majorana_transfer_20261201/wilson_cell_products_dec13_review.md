# Independent technical review of Wilson cell products

Issue 270, `november-majorana-source-pressure-20261201`, Wilson--Majorana C14/C18 at the B08 interface. Independent review by OpenAI Codex GPT-6 `/root/scope`, under human operator Li Botao, of proof commit `8e29c2bd87f3c3a31d23a1c29c2da31a59c7307f`, parent `c45a9c6b9da178d55b4981ac65f9820f07bc7c10`, tree `a755648b48110332de35853408df5c9476d32f7d`, against input main `2e304602a1040db9a389b5f5fcf8d2ed04d8318c`.

**Conditional acceptance.** The submitted checker replay passes 156050 exact checks. The growing-radius scales, pre-draw splitting filtration, witness-overlap charge, and volume-removal arithmetic are consistent. The result remains conditional on the cited Wilson cell-vacuum, unequal-slab, nested-cut, signed-surface, and related positivity/moment suppliers. No independent full signed-denominator theorem is supplied here.

## Immutable records

| Object | Git blob | SHA-256 |
|---|---|---|
| `wilson_cell_products_dec13.md` | `8dfaf79ef9b0e65b99dea3205520067e48aa2237` | `32962078be4d234045ac5fc6671fde889f0df201237fc1aecb77b81da8fa8c5f` |
| `check_wilson_cell_products_dec13.py` | `15668f63334ab68e6c068eefd45d8611af13a60b` | `3f0d1e97864c8448ca2841ab27f8eb4e10a203d8157fa299fdd134c74f8b191c` |
| `wilson_cell_vacuum_dec13.md` | `a744c5c9b4eb719cdc67633f97f9ef28df33071e` | `4058f9ee484178d20440825e482881a67bdac51f31b72dfd1f1acc174b15635e` |
| `wilson_unequal_slabs_dec13.md` | `bd79176535aa56c7b89941b46c721e318c590a28` | `ac6037e90d55ad4e23e7ed530a58e22e23b96b645f5d57d373af2e27ab9fa3ea` |
| `wilson_nested_cuts_dec13.md` | `05f36235fcc169c28191e916c1b0561a36ad7ef3` | `1f211d88048fdc4fbfc438774514055e9bc5e518163dc95660f85c6e042894f9` |
| `../joint65_20261211/signed_surface_dec12.md` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` | `17029db45de18d77045b186d473bb7edcc4501baf5297777e39c3bb290c4418c` |

The submitted checker replay is:

```text
Wilson cell products: 156050 exact checks
```

## 1. Growing-radius stopping

Let

$$
d=\lfloor c_0\beta^{1/4}\rfloor,
\qquad
L=d\left\lfloor\frac{\beta^{1/2+1/1760}}{d}\right\rfloor .
$$

Writing $q=\lfloor\beta^{1/2+1/1760}/d\rfloor$ gives $L=dq$ and, for large $\beta$,

$$
\frac12\beta^{1/2+1/1760}\le L\le\beta^{1/2+1/1760}.
$$

Therefore, for $r_0\le C(1+\log\beta)^2$ and $R\le C\sqrt\beta\log\beta$,

$$
\frac{r_0}{L}
 \le C\frac{(1+\log\beta)^2}{\beta^{1/2+1/1760}}\longrightarrow0,
$$

and

$$
\frac{R}{L}
 \le 2C\beta^{-1/1760}\log\beta\longrightarrow0.
$$

The imposed mass window includes $u=|m|\ge d^{-2}$. Indeed, for large $\beta$, $d\ge(c_0/2)\beta^{1/4}$, so

$$
d^{-2}\le4c_0^{-2}\beta^{-1/2}.
$$

The stated lower bound $u\ge C_*/\sqrt\beta$ implies $d^{-2}\le u$ once $C_*\ge4c_0^{-2}$. This is a parameter hypothesis, not a consequence of $\beta$ alone, and the proof uses it in that stated form.

## 2. Splitting filtration

The order is valid. Each factor is split before cell indicators are introduced. At every deferred split, the current coefficient is maximized and its absolute coefficient sum is charged while the integral is still uncut. Only after this maximization is the next independent translated subband drawn. Thus the selected coefficient is measurable with respect to the pre-draw sigma-algebra, and the conditional subband remains uniform.

The final cell tests are inserted only after the terminal grids have been formed. Later witness choices depend on terminal data but do not change an earlier translation: earlier translations were already drawn from their conditional uniform laws, and every subsequent test is evaluated inside the already selected parent band. The proof therefore does not use a future witness to bias an earlier translation.

## 3. Witness overlap and the exponential charge

For selected deferred factors let $A$ be the union of their witness faces, let $B$ be the maximum face multiplicity in this union, and let $j$ be the number of selected factors. The proof uses the overlap inequality

$$
\beta\sum_{f\in A}E_f>
 \frac{D}{B}\left(j\log\beta+\sum |F|\right).
$$

This is the correct direction: multiplicity can reduce the union energy by at most $B$, while the right-hand side charges both witness entropy and the number of factor labels. Hence the bad-event indicator is bounded by its exponential tilt with a negative deterministic charge proportional to $j\log\beta+\sum|F|$.

The remaining tilted expectation is the $H_A$ face moment. Its vacuum cost is bounded by the cited cell-vacuum estimate, with the $\exp(C|A|)$ term. The witness enumeration contributes the displayed entropy, and the proof chooses the fixed $D$ after the fixed overlap and moment constants so that the negative $D/B$ charge dominates both. No independence of overlapping witnesses is used; only the bounded multiplicity $B$ and the union $A$ enter.

The finite checker verifies the corresponding overlap, floor, exponent, and subset arithmetic. It does not prove the analytic $H_A$ moment; that part remains conditional on the pinned vacuum supplier.

## 4. Volume removal

The three volume terms have the stated scales.

For a regular terminal branch, replacing the shortened torus by the original one costs

$$
C\frac{VL\log\beta}{N},
$$

and the all-bad regular branch retains the gain

$$
-c\beta n^4
$$

before the witness and terminal charges. A long slab has probability

$$
O(1/n)=O(L/N),
$$

so its contribution is at the same volume-removal scale. The term $n^4e^{-c\beta}$ is retained explicitly; it is not silently assumed bounded under only $\beta/\log N\asymp1$.

After the final ordinary reflections, the nonempty-terminal probability is bounded above by

$$
C\left(k+h+p+\frac{\Lambda}{L}\right)\frac{L^4}{V}.
$$

Thus the terminal loss $V\beta^{-10}$ is paid only on this event and becomes

$$
C\left(k+h+p+\frac{\Lambda}{L}\right)L^4\beta^{-10}.
$$

Since

$$
L^4\le C\beta^{2+1/440},
$$

the loss per occurrence is bounded by

$$
C\beta^{-8+1/440}\longrightarrow0.
$$

Multiplication by the per-occurrence budget $k+h+p+\Lambda/L$ gives the
corresponding total charge, and this is the per-occurrence limit used by
the reflection bookkeeping.

Hence the reflection argument absorbs the terminal loss without requiring $k,h,p,\Lambda$ to be fixed; the proof's own row/path budgets determine the resulting total charge.

## 5. Denominator and positivity

No new denominator cancellation or pointwise positivity is proved by the cell-products note itself. The safe order is the one used in the proof: charge absolute coefficients before the next random draw, use the all-antiperiodic vacuum in the empty terminal branch, bound nonempty terminal branches in the same $Z_4$ units, use cell-vacuum (2) as the corresponding upper bound in $Z_4$ units, and invoke the pinned signed-surface partition lower bound for the long-slab choice before final normalization.

Consequently, the estimate is valid conditionally on the cited vacuum upper bound in $Z_4$ units, signed-surface partition lower bound, unequal-slab restoration, and nested-cut suppliers. It should not be read as an independent proof that every finite signed Wilson denominator is positive, nor as a new positivity statement for an arbitrary $Z_\eta$ before the supplied absolute-ratio estimate is applied.

## Verdict

The five audited points contain no blocking algebraic or filtration error. I accept the cell-products estimate conditionally on the cited analytic suppliers and retain the stated scope limits. The checker certifies finite arithmetic and geometry only; it does not independently establish the full signed Wilson integral, continuum limit, reflection positivity of the unrestricted interacting measure, or completion of C14/C18.
