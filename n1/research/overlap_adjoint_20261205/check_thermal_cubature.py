"""Verify the thermal radial partition and sum binary64 interval endpoints exactly."""
from fractions import Fraction
from pathlib import Path
import argparse
import hashlib
import math


def enclosure(path, mesh, cutoff, source_digest):
    with path.open() as stream:
        header = stream.readline().split()
        if len(header) != 3 or header[0] != "job" or header[2] != source_digest:
            raise ValueError("Unexpected source or job header")
        bounds = {}
        for line in stream:
            m, k, i, low, high = line.split()
            if (int(m), int(k)) != (mesh, cutoff) or int(i) in bounds:
                raise ValueError("Unexpected mesh, cutoff, or duplicate radial slice")
            low, high = map(float.fromhex, (low, high))
            if not (0 <= low <= high and math.isfinite(high)):
                raise ValueError("Invalid interval")
            bounds[int(i)] = Fraction(low), Fraction(high)
    if sorted(bounds) != list(range(mesh)):
        raise ValueError("Incomplete partition")
    return tuple(sum(pair[t] for pair in bounds.values()) for t in range(2))


if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path, nargs="?", default=folder / "thermal_m64.rows")
    parser.add_argument("--mesh", type=int, default=64)
    parser.add_argument("--cutoff", type=int, default=3)
    parser.add_argument("--source-digest", default="94f515bac9f93351db265414e6bcfe5ea6bb2e9994be09bc445ddabc5d0c8721")
    args = parser.parse_args()
    lo, hi = enclosure(args.results, args.mesh, args.cutoff, args.source_digest)
    print("SHA256", hashlib.sha256(args.results.read_bytes()).hexdigest())
    print(lo, "<= I <=", hi)
