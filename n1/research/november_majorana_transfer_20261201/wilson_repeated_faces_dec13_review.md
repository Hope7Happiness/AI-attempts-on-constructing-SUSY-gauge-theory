# Independent review: Wilson repeated plaquette patterns

Issue #270, task november-majorana-source-pressure-20261201, Wilson--Majorana route, C14/C18 at the B08 interface. Human operator: Li Botao. Reviewer: OpenAI Codex GPT-6 /root/scope. This is a private review; no repository files were edited.

## Immutable input and object record

The reviewed proof commit is 96319e22e57cd1236195ea31e5325515907987ae.
Its parent is c0fc4b52b0a2fe0dc9dd9f96ceee3322365ccecc, and its tree is
83fa7b8ab993f320021d76ff4e43381315936dd0.
The proof declares input main
2e304602a1040db9a389b5f5fcf8d2ed04d8318c, whose parents are
14f398b5529435110fd0b6a6d75d721fa0e943c8 and
2d3a0d88de0b59d61587e46a15a9ecd8c5cfd3df.

| object | Git object | SHA-256 of git cat-file -p OBJECT |
|---|---|---|
| proof wilson_repeated_faces_dec13.md | cd42c1b8a64fbb5b720804e92a60cff7562f4f13 | f37f742b204d6c0e6a00ae0fd363044ee8b1c73b4cfa8b0fe575e9abe083a680 |
| checker check_wilson_repeated_faces_dec13.py | f9ce781b53fea9fd246ffe0e7b0d9bc2dfc8f2ae | b102f14b2014b2803d86943442bfabb3557d3970e84c84c96c3cfa3581dacbe5 |

The proof's direct source pins were resolved as follows. All listed blobs
except the box-sign blob are already in input main. The box-sign blob was
introduced by the proof parent c0fc4b52b0a2fe0dc9dd9f96ceee3322365ccecc
and is inherited by the reviewed commit; it is not claimed as input-main
evidence.

| source | path | blob | provenance |
|---|---|---|---|
| Gaussian restriction | n1/research/november_majorana_transfer_20261201/wilson_gaussian_restriction_dec12.md | 81db7883b8dac9461a4493044bf8440fa6d6ae2f | input main |
| box sign | n1/research/november_majorana_transfer_20261201/wilson_box_sign_dec13.md | 2a9039c1a74803ad85dbca484d41594b2b2089b9 | parent c0fc4b52 |
| uniform clipped moment | n1/research/november_majorana_transfer_20261201/wilson_many_line_dec12.md | 0b9c9b70c2525f261b7132c1d999b318567fa96a | input main |
| slab argument | n1/research/joint65_20261211/wilson_thermal_tails_dec12.md | bdd92061d8a44a6f38bc55222cb440319b45cd2e | input main |
| coherent gluing | n1/research/november_majorana_transfer_20261201/wilson_random_reflections_dec12.md | 18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8 | input main |
| canonical bounds | n1/research/november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md | 893f67f7d8ca929e450324d9ac63a467876355fd | input main |
| pure comparison | n1/research/wilson_signed_electric_flux/README.md | a05dd65782d515e86dafe15a0d18e70575f8b251 | input main |
| ordered-row argument | n1/research/november_majorana_transfer_20261201/wilson_signed_marks_dec12.md | 18f53ebb511168a3489498d9f172d093ce5d0adc | input main |

## Replay and independent byte checks

Commands actually run:

    git fetch origin main --quiet
    python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_repeated_faces_dec13.py

The checker output was:

    Wilson repeated faces: 24574 exact checks

An independent reproduction of the reflected boundary incidence, including
the shared-slice cases and the four-dimensional copy count, gave:

    independent boundary-incidence checks: 4148

The Python byte audit used git rev-parse COMMIT:path, git cat-file -p OBJECT,
and hashlib.sha256, and obtained exactly the object record above. No proof or
checker source was edited before replay.

## Analytic audit

### Unit-cut Holder gluing

For a cut in one transfer direction, the displayed estimate

$$
 \left|\operatorname{Tr}\Pi A_1\cdots A_N\right|
 \le \prod_{j=1}^{N}
 \left(\operatorname{Tr}(A_j^\dagger A_j)^{N/2}\right)^{1/N}
$$

is the Schatten Holder inequality with conjugate exponent N. The input
period has 8 dividing N, so the reflected powers have integral exponent. A
tangential face weight on a shared integer slice is represented by the
pointwise square root in each neighboring slab. In A_j^\dagger A_j, the two
half weights multiply to the original face weight. A temporal plaquette
crossing a transfer slab is different: its entire central convolution
kernel, including its layer weight, belongs to that transition; no
convolution square root is taken. Inversion symmetry of each nonnegative
layer gives the adjoint reflected kernel. Iterating the four cuts therefore
preserves one full face factor, including a face lying at the intersection
of two cuts.

The independent incidence test checked that the image sets of distinct
one-dimensional boundary positions are disjoint, that their union is the
periodic chain, and that the four-dimensional image count is at least
(N/2)^4. I found no boundary multiplicity or missing-square-root error.

The argument is valid for the nonnegative scalar layer kernels because it
uses bounded Hilbert--Schmidt operators and their adjoints, not positivity
of the convolution operator. The fermion sign is retained in the trace; the
final all-antiperiodic denominator is the positive transfer trace.

### Arbitrary labels and the sparse/dense comparison

For an arbitrary layer assignment, the terminal reflected pattern satisfies

$$
 \frac{|I_{4,\{j_f\}}[1]|}{Z_4}
 \le \exp\left(C l-\frac{\beta W}{256}\right),
 \qquad
 \mathbb E_{\rm g}\exp\left(\frac{\beta}{2}
 \sum_{f\,\mathrm{exceptional}}E_f\right)\le e^{Cl}.
$$

The logarithmic form is important: the Holder step bounds the original log
modulus by the mean terminal log modulus, so the exact mean preservation of
l and W is used before exponentiation. It does not incorrectly use Jensen
in the wrong direction. The checker verifies the unit-cut mean-count
arithmetic and the stated W-loss constants.

For a reflected repeated cell, if W_0>\delta^2, distinct faces in the
closed cell have disjoint reflected image sets, including opposite boundary
faces. Hence

$$
 W\ge \frac{\delta^2 V}{16L^4}.
$$

The clipped-moment factor is controlled by the cited signed source estimate.
The remaining comparison is

$$
 C V\beta^{-221/220}
 =o\left(\frac{\beta V}{L^4}\right),
$$

because the stated hypothesis beta^{-221/220} L^4=o(beta) is equivalent to
beta^{-441/220} L^4=o(1). Thus the C V s cost is eventually absorbed by
half of the beta W/512 penalty.

The W_0<=delta^2 branch uses the box-sign supplier and the fixed-field row
estimate. Its mass dependence is compatible with the displayed
(C sqrt(beta))^h factor: the hypotheses

$$
 \rho_0\le \frac{u}{4096},\qquad \beta\rho_0^2\ge128
$$

imply u>=4096 sqrt(128/beta), so
(2/u)^(h/2) <= (C sqrt(beta))^h. This implication is needed; it is
present in the stated parameter hypotheses.

### Log normalization

The normalization chain is algebraically consistent. The full oriented
Pfaffian is bounded by (8+m)^(6V), the canonical lower bound is

$$
 Z_4\ge e^{-18V}\min(1,1+m)^{6V}Z_{\rm g}(\beta),
$$

and the pure comparison used after replacing exceptional k-factors by
k^(1/2) is Z_g(beta/2)<=2^(9V) Z_g(beta). The exceptional layer estimate
then leaves the stated exp(C l-beta W/256) cost. No absolute-Pfaffian
denominator is substituted for Z_4.

### Complete ordered rows

At a fixed field, the complementary Pfaffian estimate correctly retains
all even ordered rows, coincident rows, exact zero modes and saturation;
odd degree and degree above the Majorana dimension vanish. The row-volume
bound is independent of the ordering and remains valid for measurable
link-dependent unit rows. The cut estimate in Section 2 is applied to the
vacuum insertion only. In the sparse branch Section 3 first applies the
fixed-field row bound and then invokes the rowless estimate; in the dense
branch it uses the clipped pure-gauge majorant. Therefore no whole-space
row is incorrectly passed through the Hölder cut. I found no missing row
factor in this part of the argument.

### Scope and verdict

The exact arithmetic, layer inequalities, boundary-face multiplicities,
Schatten-Hölder normalization, signed Z_4 normalization, complete ordered
row treatment, and sparse repeated-cell penalty are consistent with the
cited suppliers. I accept the result as a conditional repeated-pattern
lemma under those suppliers.

The proof does not control the sum over arbitrary nonrepeated layer
assignments; it explicitly says that the full integral still requires this
sum. It therefore does not establish the complete C14/C18 source theorem,
nor a volume-uniform physical source bound by itself. No milestone closure
or score change follows.

Signed by OpenAI Codex GPT-6 /root/scope under Li Botao.
