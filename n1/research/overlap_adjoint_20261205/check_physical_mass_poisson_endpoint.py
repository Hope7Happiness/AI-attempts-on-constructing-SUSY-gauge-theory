"""Exact finite-degree and endpoint-law checks, including a vacuum-null field."""

from fractions import Fraction
from math import comb, prod
from itertools import product


def vacuum_degree(squares, mass):
    """Probability generating coefficients from independent quartet occupations."""
    choices = [mass**2 * (1-u) / (u + mass**2 * (1-u)) for u in squares]
    probabilities = [Fraction(0)] * (2 * len(squares) + 1)
    for occupied in product((0, 1), repeat=len(squares)):
        probabilities[2 * sum(occupied)] += prod(
            chance if chosen else 1-chance for chance, chosen in zip(choices, occupied)
        )
    return probabilities


def top_degree(occupations, mass, contact):
    """Terminal-occupation tilt followed by a conditional binomial draw."""
    half_rank = 2
    probabilities = [Fraction(0)] * (1 + max(i+o for _, i, o in occupations))
    for weight, inside, outside in occupations:
        tilt = weight * (1+contact)**(half_rank-inside) * mass**outside * (mass+contact)**inside
        chance = mass / (mass+contact)
        for alive in range(inside + 1):
            probabilities[outside+alive] += (
                tilt * comb(inside, alive) * chance**alive * (1-chance)**(inside-alive)
            )
    normalization = sum(probabilities)
    return [value / normalization for value in probabilities]


def check_endpoint_law(mass, weights, density, degree_law):
    total = sum(weight * density(field, mass) for field, weight in enumerate(weights))
    for field, weight in enumerate(weights):
        degrees = degree_law(field, mass)
        assert sum(degrees) == 1 and all(chance >= 0 for chance in degrees)
        field_probability = weight * density(field, mass) / total
        for endpoint in (0, mass/7, mass/2, mass):
            cumulative = sum(chance * (endpoint/mass)**k for k, chance in enumerate(degrees))
            assert field_probability * cumulative == weight * density(field, endpoint) / total


def main():
    weights = [Fraction(3, 8), Fraction(5, 8)]
    spectra = [(Fraction(1, 5), Fraction(2, 3)), (0, Fraction(1))]
    occupations = [[(Fraction(2, 15), 0, 0), (Fraction(9, 15), 1, 1), (Fraction(4, 15), 2, 2)],
                   [(Fraction(1, 2), 2, 0), (Fraction(1, 2), 1, 1)]]
    contact = Fraction(1, 7)

    def vacuum(field, m):
        return prod(u + (1-u)*m**2 for u in spectra[field])

    def top(field, m):
        return sum(w * (1+contact)**(2-i) * m**o * (m+contact)**i
                   for w, i, o in occupations[field])

    assert vacuum(1, 0) == 0 and top(1, 0) > 0
    for mass in (Fraction(1, 32), Fraction(2, 7), Fraction(5, 6)):
        for field, law in enumerate(occupations):
            assert sum(w * mass**(i+o) for w, i, o in law) == vacuum(field, mass)
        check_endpoint_law(mass, weights, vacuum, lambda i, m: vacuum_degree(spectra[i], m))
        check_endpoint_law(mass, weights, top, lambda i, m: top_degree(occupations[i], m, contact))
    print("Verified 48 exact joint field and next-mass probabilities, including a vacuum-null endpoint.")


if __name__ == "__main__":
    main()
