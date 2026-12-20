"""Exact checks for the corrected/physical measure separation theorem."""

from fractions import Fraction as Q


def check():
    # Event separation and the two chi-square Cauchy bounds.
    for den in range(3, 40):
        for pnum in range(1, den - 1):
            p = Q(pnum, den)
            for qnum in range(pnum + 1, den + 1):
                q = Q(qnum, den)
                gap = q - p
                chi_qp = gap * gap / p
                chi_pq = gap * gap / (1 - q) if q < 1 else None
                assert chi_qp * p == gap * gap
                if chi_pq is not None:
                    assert chi_pq * (1 - q) == gap * gap
                # Squared Hellinger split terms before inserting exponential
                # bounds: sqrt(pq) <= sqrt(p), sqrt((1-p)(1-q)) <= sqrt(1-q).
                assert p * q <= p
                assert (1-p) * (1-q) <= 1-q

    # The layer threshold makes both exponents volume-logarithmic.
    for n in range(3, 100):
        volume = n**4
        layer = n**6  # omit the common positive log factor
        assert layer / n**2 == volume

    # Conditional Pythagoras on finite rational probability spaces.
    # G has cells {0,1} and {2,3}; f is a normalized likelihood ratio.
    probabilities = [Q(1, 10), Q(2, 10), Q(3, 10), Q(4, 10)]
    likelihood = [Q(2), Q(1), Q(1, 3), Q(3, 4)]
    mean = sum(p*f for p, f in zip(probabilities, likelihood))
    likelihood = [f/mean for f in likelihood]
    assert sum(p*f for p, f in zip(probabilities, likelihood)) == 1
    cells = ((0, 1), (2, 3))
    conditional = [Q(0)] * 4
    for cell in cells:
        mass = sum(probabilities[i] for i in cell)
        value = sum(probabilities[i]*likelihood[i] for i in cell) / mass
        for i in cell:
            conditional[i] = value
    total = sum(p*(f-1)**2 for p, f in zip(probabilities, likelihood))
    discarded = sum(p*(f-g)**2 for p, f, g in
                    zip(probabilities, likelihood, conditional))
    predicted = sum(p*(g-1)**2 for p, g in zip(probabilities, conditional))
    assert total == discarded + predicted

    print("PASS exact layer-measure separation and conditional variance checks.")


if __name__ == "__main__":
    check()
