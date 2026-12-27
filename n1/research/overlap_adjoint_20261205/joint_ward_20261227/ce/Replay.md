# Clean build of the finite CE certificates

On 27 December 2026 we generated the finite data and proof sources from the files at revision `7072e77c1d0a3325e2ad62a33937cb4a7618c97a`. We ran the generation stages of [run.py](run.py) in order, then `python3 -I -B -W error verify_lean.py 128 fields` in the newly populated directory. The [one-command instructions](WORDS.md) use the same stages and accept a smaller concurrency limit.

The environment used x86-64 Linux, CPython 3.10.12, Lean 4.19.0 (`6caaee842e94`, executable SHA-256 `92c3d35b5bfaa5e0fea413a775d504cf46cd95e1345df61c2274f76779e7e023`) and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with its locked packages. We reused the built toolchain and Mathlib. No generated CE modules were reused. Lean ran with `--trust=0` and a single thread per subprocess.

All 6,091 modules compiled. The driver matched 21,158 requested axiom reports. This count includes supporting lemmas and repeated checks. The final reports for `ceDirect`, `ceSinglets` and `ceOriginal` list only `propext`. Those for `ceWordExact`, `ceWordQ` and `ceWordC` list only `propext`, `Classical.choice` and `Quot.sound`. The proof stage took 412.763 seconds elapsed, with 27,642.9 summed CPU seconds and a largest single-process peak of 4,403,752 KiB.

An independent fresh output directory for the same source revision also passed the public driver, using `run.py` with `--mode fields --jobs 128` and the pinned parent table. The proof stage took 417.859 seconds. Both runs give the digests and counts below.

The SHA-256 of `proofs/inputs.json` is `a7a552bd97cd3dea41f7037a0985257fbb100ac9aaad400e9d082f6ae5524762`. This pins the generated statements, sources and import graph. The execution record includes timings and completion order. The following comparison instead uses the source and log digests and report counts, and requires every declared module exactly once. Run it from the output directory after a field build.

```sh
python3 -I -B - <<'PY'
import hashlib, json
from pathlib import Path
p = Path("proofs")
src = (p / "inputs.json").read_bytes()
assert hashlib.sha256(src).hexdigest() == "a7a552bd97cd3dea41f7037a0985257fbb100ac9aaad400e9d082f6ae5524762"
d = json.loads(src)
r = [json.loads(row) for row in (p / "records.jsonl").read_text().splitlines()]
assert len(r) == len(d) == 6091 and {k for k, v in r} == set(d)
assert all(d[k]["sha256"] == v["lean"] for k, v in r)
assert sum(v["reports"] for k, v in r) == 21158
s = "".join(f"{k} {v['lean']} {v['log']} {v['reports']}\n" for k, v in sorted(r))
assert hashlib.sha256(s.encode()).hexdigest() == "b8a99a188e92a62cdc6f9feec80540b6d9abe2d79a4a4da88697431708c2e6fb"
print("all sources and reports matched")
PY
```

The resulting equalities are about explicit integer matrices and their characteristic-zero interpretations. The mathematical identification of those coordinates with the prescribed jet complex remains a separate argument. See the [word construction](WORDS.md) and [independent AI scope review](Review.md).
