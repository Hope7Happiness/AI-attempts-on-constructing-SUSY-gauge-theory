"""Exact link gradients for the fine-site BV witness on a noncommuting field."""
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path
from runpy import run_path

import sympy as sp


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    paths = run_path(str(Path(__file__).with_name("check_mixed_ghost_translation.py")))
    generators = [-sp.I * a / 2 for a in (
        sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.diag(1, -1))]
    period = 6
    root = (2, 2, 2, 0)

    @cache
    def link(site, mu):
        axis = (sum(site) + mu) % 3
        strength = sp.Rational(1 + (3*site[mu] + sum(site) + mu) % 7, 65536)
        return ((1-strength**2)*sp.eye(2) + 4*strength*generators[axis])/(1+strength**2)

    face_value = 0
    gradient = defaultdict(int)
    occurrences = Counter()
    faces = []
    for i in range(3):
        for dx in (0, -1):
            for dt in (0, -1):
                base = list(root)
                base[i] += dx
                base[3] = (base[3]+dt) % period
                coefficient = sp.Rational(3, 4) * (1 if dt == 0 else -1)
                edges = list(paths["walk"]((i+1, 4, -i-1, -4), tuple(base), period))
                factors = [link(site, mu) if sign > 0 else link(site, mu).H
                           for site, mu, sign in edges]
                product = sp.prod(factors, start=sp.eye(2))
                wilson = sp.expand(sp.trace(product)/2)
                assert 0 <= 1-wilson <= sp.Rational(1, 28800)
                face_value += coefficient*wilson
                face_edges = [(site, mu) for site, mu, _ in edges]
                occurrences.update(face_edges)
                faces.append(face_edges)
                for n, (site, mu, sign) in enumerate(edges):
                    norm, laplacian = 0, 0
                    before = sp.prod(factors[:n], start=sp.eye(2))
                    after = sp.prod(factors[n+1:], start=sp.eye(2))
                    for k, generator in enumerate(generators):
                        edge = factors[n]
                        first = generator*edge if sign > 0 else -edge*generator
                        second = generator**2*edge if sign > 0 else edge*generator**2
                        value = sp.expand(sp.trace(before*first*after)/2)
                        norm += value**2
                        laplacian += sp.trace(before*second*after)/2
                        gradient[site, mu, k] += coefficient*value
                    assert sp.expand(norm - (1-wilson**2)/4) == 0
                    assert sp.expand(laplacian + 3*wilson/4) == 0
    assert len(faces) == 12
    for edges in faces:
        private = [e for e in edges if e[1] != 3 and e[0][3] != root[3]]
        assert len(private) == 1 and occurrences[private[0]] == 1
    squared_gradient = sp.expand(sum(value**2 for value in gradient.values()))
    assert face_value != 0 and squared_gradient > 0
    assert 57599*face_value**2 <= 48*squared_gradient
    assert face_value**2 - squared_gradient/3 <= -sp.Rational(57455, 144)*face_value**2
    print("48 oriented edge gradients and Casimirs passed on the twelve faces.")
    print("12 private edges and the signed single-site witness bound passed.")


if __name__ == "__main__":
    main()
