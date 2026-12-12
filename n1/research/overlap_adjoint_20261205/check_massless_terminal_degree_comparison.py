"""Replay the source-strength search, exact ratio and joint-law bounds using rational input."""

from fractions import Fraction
from itertools import product


def choose_chain(degree, volume, read):
    """read(n) returns approximate occupation frequencies at squared dilution B**(-n)."""
    floor = Fraction(1, 8*(degree + 1))
    cap = 4*degree*volume
    readings = {}

    def query(node):
        if node not in readings:
            readings[node] = read(node)
        return readings[node]

    anchor = 0
    while query(anchor)[0] < Fraction(1, 2):
        if anchor == cap:
            raise ValueError("Vacuum anchor not found on this grid")
        anchor = min(cap, max(1, 2*anchor))
    if anchor == 0:
        return anchor, [], readings

    leaves = set()
    pending = [(anchor, 0)]
    while pending:
        next_level = []
        for left, right in pending:
            shared = any(min(a, b) >= 3*floor for a, b in zip(query(left), query(right)))
            if shared:
                leaves.update((left, right))
            else:
                if left - right <= 1 or len(next_level) == 2*degree:
                    raise ValueError("Degree readings inconsistent with the search guarantees")
                middle = (left + right)//2
                next_level.extend(((left, middle), (middle, right)))
        pending = next_level

    ordered = sorted(leaves, reverse=True)
    chain = []
    index = 0
    while index < len(ordered) - 1:
        left = ordered[index]
        neighbor = ordered[index + 1]
        common = next(j for j in range(degree + 1)
                      if min(query(left)[j], query(neighbor)[j]) >= 3*floor)
        index = max(i for i in range(index + 1, len(ordered))
                    if query(ordered[i])[common] >= 3*floor)
        chain.append((left, ordered[index], common))
    return anchor, chain, readings


def replay(coefficients, volume, perturb):
    degree = len(coefficients) - 1
    base = 1 + Fraction(1, 2*degree)
    floor = Fraction(1, 8*(degree + 1))

    def exact(node):
        weights = [coef / base**(node*j) for j, coef in enumerate(coefficients)]
        return [weight/sum(weights) for weight in weights]

    def read(node):
        values = exact(node)
        if perturb:
            # Transfer at most the permitted absolute tolerance between two categories.
            source = max(range(len(values)), key=values.__getitem__)
            destination = (source + 1 + node % degree) % len(values)
            values[destination] += floor
            values[source] -= floor
        return values

    anchor, chain, readings = choose_chain(degree, volume, read)
    assert len(readings) <= 4 + (degree + 2)*(4*degree*volume).bit_length()
    assert len(set(j for _, _, j in chain)) == len(chain) <= degree + 1
    ratio = 1/exact(anchor)[0]
    for left, right, j in chain:
        assert min(exact(left)[j], exact(right)[j]) >= 2*floor
        ratio *= base**((left - right)*j) * exact(left)[j]/exact(right)[j]
    assert ratio == Fraction(sum(coefficients), coefficients[0])

    # Disjoint degree slices carry field laws independent of the dilution.
    # The explicit two-field conditional distribution depends on the degree.
    ordered = sorted(set(readings) | {0}, reverse=True)
    previous = [Fraction(1)] + [Fraction(0)]*degree
    path_variation = 0
    for node in ordered:
        current = exact(node)
        assert all(sum(current[j:]) >= sum(previous[j:]) for j in range(degree + 1))
        difference = [current[j] - previous[j] for j in range(degree + 1)]
        field_law = [Fraction(j + 1, degree + 2) for j in range(degree + 1)]
        joint = sum(abs(difference[j])*(field_law[j] if side else 1-field_law[j])
                    for j, side in product(range(degree + 1), (0, 1))) / 2
        assert joint == sum(abs(value) for value in difference)/2
        path_variation += joint
        previous = current
    assert path_variation <= sum(j*p for j, p in enumerate(exact(0)))
    return len(readings), len(chain)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    examples = (
        ([5, 0, 0, 0, 0], 16), ([3, 3, 3, 3, 3], 16),
        ([1, 0, 0, 2**90, 0], 128), ([1, 2**60, 2**99, 2**121, 2**128], 128),
    )
    counts = [replay(coefficients, v, perturb) for coefficients, v in examples
              for perturb in (False, True)]
    print(f"PASS: exact terminal ratios, skipped degrees, ties and tolerance perturbations; queries and factors {counts}.")
    print("PASS: the joint gauge and occupation law obeys the integrated total variation bound.")
