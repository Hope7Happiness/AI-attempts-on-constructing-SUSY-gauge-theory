# The square on the ambient word coordinates

The split certificate requires only a restricted identity. It does not imply that $YX$ vanishes away from the raising kernel. For instance, on two coordinates take both raising kernels to be the first coordinate line, $X=I_2$, and $Y=(0,1)$. The invariant middle line is exact, yet $YX\ne0$.

Here is a direct check of the stronger statement on the data in [WORDS](../WORDS.md). Use all preceding and middle Cartan-zero coordinates of the 24 blocks with nonempty invariant middle term. Both matrices have the scale $25200$. Within these blocks,

$$
      \forall i,j\qquad \sum_{k}Y_{ik}X_{kj}=0\quad\text{over }\mathbb Z.
$$

This includes every outgoing row supported on the ambient words. A candidate row absent because its entire row in $Y$ is zero contributes identically zero. The [source identification](../../Closure.md) and enumeration of words are separate arguments. The check neither asserts exactness off the singlet space nor includes other weights or charges.

## Two implementations

* [square.py](square.py) authenticates the ambient manifest and every block, verifies the dimensions, nonzero counts and strictly increasing column indices, and composes the sparse rows over Python integers.
* [square.cu](square.cu) loads $X$ as a dense integer matrix, keeps $Y$ sparse, and assigns a thread to each output coordinate. It counts completed coordinates on every row. For each row with a path $i\to k\to j$, it also increments one coefficient $Y_{ik}$ and checks that the resulting row equals the entire nonzero row $X_{k,*}$. The number of paths and of such controls must match the first implementation. The input code rejects any block for which the longest row of $Y$ times $(1+\max |Y_{ik}|)\max |X_{kj}|$ would overflow a signed 64-bit integer. No reduction modulo a prime or floating-point operation enters the product.

## Reproduce

From the repository root on Linux, use the first two lines to make a new data set or substitute the existing output of the field build. The standalone CPU check needs only Python 3.10 or later.

```sh
ce="$PWD/n1/research/overlap_adjoint_20261205/joint_ward_20261227/ce"
out=$(mktemp -d)
python3 -I -B -W error "$ce/run.py" "$out/data" --mode matrices
python3 -I -B -W error "$ce/gpu/square.py" "$out/data/ambient"
```

For the additional GPU check, set the target architecture to match the card. The tested command on compute capability 12.0 is

```sh
nvcc -O2 -std=c++17 -arch=sm_120 -o "$out/square" "$ce/gpu/square.cu"
python3 -I -B -W error "$ce/gpu/square.py" "$out/data/ambient" --cuda "$out/square" > "$out/square.log"
sha256sum "$out/square.log"
```

On 27 December 2026, two runs with CPython 3.10.12, CUDA 13.0.88 and an RTX 5090 D v2 produced byte-identical standard output, SHA-256 `37f35299908bc59d1245e6204df0899c206c468a30f83a84f2293f2fc71467e8`. The 5,713 preceding, 31,630 middle and 140,204 outgoing coordinates give **138,224,728** within-block tests. All vanished. The sum includes 2,558,164 nonzero two-step paths, and all 113,912 eligible row alterations were detected. The maximum absolute partial-sum bound computed by the Python checker, with its extra margin for a row alteration, was 166,065,419,648.
