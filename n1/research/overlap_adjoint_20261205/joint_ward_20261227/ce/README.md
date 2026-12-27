# Exactness of the invariant middle term

The obstruction calculation for a simultaneous stress and supercurrent Ward identity uses two consecutive differentials, restricted to the joint raising kernels. Here is a certificate for this particular type of exactness. Its verification uses integer arithmetic in the Lean kernel and gives a formula for a primitive over any field of characteristic zero.

For the full application, see [the six invariant calculations on words](WORDS.md).

## What to check

Let $E,F$ be the two lists of raising equations on the preceding and middle weight-zero word spaces. Let $X,Y$ be the matrices of the two differentials multiplied by $25200$. Each multiplication acts on a column vector from the left. The proposition `NormalizedExact` in [RawFields.lean](RawFields.lean) follows by `AmbientExact.normalized` from ambient exactness and the support bound on the preceding coordinates. Its conclusion is

$$
 Fx=0\quad\Longrightarrow\quad
 \left(Yx/25200=0\quad\Longleftrightarrow\quad
 \exists y,\ Ey=0,\ Xy/25200=x\right).
$$

The following are sufficient data.

1. Give columns $U,V$ for the two kernels. A [frame](SingletCore.lean) for $V$ consists of $FV=0$, $VJ+TF=cI$ and $JV=cI$ with $c\ne0$, including support checks. Thus $x=V(Jx/c)$ for $Fx=0$, uniquely. Use the same test independently for $U$.
2. Give $A$ with $XU=VA$. Form $G=YV$ on **all** the supplied target rows. Check $GA=0$ and
   $AH+SG=dI$ with $d\ne0$. The equality in [Split.lean](Split.lean) is checked one sparse row at a time. The test also checks the domains of $A,G,H,S$. Repeated indices are interpreted by addition.
3. For $Fx=Yx=0$ put $z=Jx/c$. Then $Gz=0$. The primitive in the original word coordinates is
   $y=25200\,UHz/d$.
   Conversely $YXU=YVA=GA=0$. This proves both directions without inferring exactness from modular ranks. The formal transport is in [RawCore.lean](RawCore.lean). [Chart.lean](Chart.lean) also covers a version using proportional rows, conditional on supplying the covering map and the nonzero factors.

[Example.lean](Example.lean) instantiates the degree-five, weight $-4$ block with no tensor factors. There is one incoming coefficient and no outgoing constraint. The incoming matrix is $[25200]$ and $H=[1]$, $d=25200$. The file proves that omitting the factor $25200$ fails over the rationals. It also checks rejection of a wrong sign and an out-of-range column. In the descent application the incoming constant four-form is allowed. Fixing the linear vacuum term is a separate condition.

## Replay the lemmas and the example

Use Lean 4.19.0 (`6caaee842e94`) and Python 3.10 or newer. Run the commands from the repository root. The first command requires only Std. The second uses the repository's existing Mathlib environment with its dependencies already built, pinned at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
ce="$PWD/n1/research/overlap_adjoint_20261205/joint_ward_20261227/ce"
(cd lean && python3 -I -B "$ce/check_core.py" --std)
(cd n1/research/mass_gap_formal_20261227 && lake env python3 -I -B "$ce/check_core.py")
```

The two runs print 49 and 67 axiom reports respectively. The second includes the first. The checker builds in a fresh directory with `--trust=0`, rejects warnings and accepts only `propext`, `Classical.choice` and `Quot.sound` in those reports. The arithmetic tests use `decide +kernel`. No compiled certificate is needed.

These lemmas prove implications from finite identities. A complete application still has to specify the matrices, derive their entries and show that the word lists exhaust the relevant weights. Identification with the nonlinear field transformations and the analytic construction are separate arguments.

The [clean build record](Replay.md) gives the exact input and result digests. A [separate scope review](Review.md) examines the field interpretation and the limits of the proof.
