"""Supplemental exact sign fixtures for #921. No continuum inference.

Run next to the unchanged author checker. This checker examines the original
finite helpers, rather than duplicating the analytic proof.
"""
import ast
from fractions import Fraction as F
from hashlib import sha1
from itertools import product
from pathlib import Path
import runpy
import unittest

ORIGINAL = Path(__file__).with_name("check_overlap_higher_fields_dec26.py")
ORIGINAL_BLOB = "c7c509e77faba25c7a498d5ee631a8f32bd122ff"


def blob(path):
    data = path.read_bytes()
    return sha1(b"blob %d\0" % len(data) + data).hexdigest()


def author_helpers(source):
    """Load unchanged top-level helpers and the two local heat-test helpers.

    The latter are nested in the author's test method, so compile their AST
    definitions unchanged into independently supplied finite coordinate data.
    This tests their actual sign conventions rather than a second copy of
    their implementations.
    """
    namespace = runpy.run_path(str(source))
    tree = ast.parse(source.read_bytes(), filename=str(source))
    higher, = [n for n in tree.body
               if isinstance(n, ast.ClassDef) and n.name == "Higher"]
    method, = [n for n in higher.body
               if isinstance(n, ast.FunctionDef) and n.name == "test_heat_sandwich"]
    nested = [n for n in method.body
              if isinstance(n, ast.FunctionDef) and n.name in {"act", "derivative"}]
    if {n.name for n in nested} != {"act", "derivative"} or len(nested) != 2:
        raise AssertionError("author heat-test helper definitions changed")
    # Independent finite fixture. The charge is odd, Q^2=0, and preserves H.
    H = (1, 1, 2, 2)
    Q = ((0, 2, 0, 0), (0, 0, 0, 0), (0, 0, 0, 3), (0, 0, 0, 0))
    pairs = tuple(product(range(4), repeat=2))
    local = {"H": H, "Q": Q, "pairs": pairs}
    exec(compile(ast.Module(body=nested, type_ignores=[]),
                 str(source), "exec"), local)
    return namespace | local


class SignFixtures:
    """Absolute finite expectations, independent of shared relational checks."""

    @staticmethod
    def shuffle(a):
        # Swap two odd labels once: minus. Swapping even/odd labels is plus.
        if a["shuffle"]((2, 1), 3) != -1:
            raise AssertionError("one odd/odd swap must have sign -1")
        if a["shuffle"]((2, 1), 1) != 1:
            raise AssertionError("an even/odd swap must have sign +1")
        if a["shuffle"]((4, 2, 1), 7) != -1:
            raise AssertionError("reversing three odd labels has three crossings")

    @staticmethod
    def comparison(a):
        # At depth zero there is no merger weight. Each cell's shell/input
        # center products at x=0,1,2 are respectively 8,15,0 and 9,12,-9.
        # The comparison fields subtract 11 and 12, and spectator weights
        # are 7 and 6. Both all-odd and mixed source parity have no crossings
        # because every surviving block is contiguous in source order.
        expected = (8 + 15 + 0 - 11) * 7 * (9 + 12 - 9 - 12) * 6
        for parity in (9, 63):
            if a["forest"](parity, 0, False) != expected:
                raise AssertionError("absolute direct comparison-field sign")
            if a["forest"](parity, 0, True) != expected:
                raise AssertionError("absolute regrouped comparison-field sign")

    @staticmethod
    def graded_bracket(a):
        pairs = a["pairs"]
        # Even diagonal O: [Q,O] has coefficients 2 and 3, not 6 and 21.
        even = {(i, j): i + 1 if i == j else 0 for i, j in pairs}
        expected_even = {(i, j): {(0, 1): 2, (2, 3): 3}.get((i, j), 0)
                         for i, j in pairs}
        if a["act"](even, 0) != expected_even:
            raise AssertionError("absolute even commutator sign")
        # Odd Q^T: {Q,Q^T} = diag(4,4,9,9), not a signed difference.
        odd = {(i, j): {(1, 0): 2, (3, 2): 3}.get((i, j), 0)
               for i, j in pairs}
        expected_odd = {(i, j): (4, 4, 9, 9)[i] if i == j else 0
                        for i, j in pairs}
        if a["act"](odd, 1) != expected_odd:
            raise AssertionError("absolute odd anticommutator sign")

    @staticmethod
    def heat_derivative(a):
        # The author's convention is H[j] - H[i], rather than its negative
        # or sum. Probe both off-diagonal orientations and one diagonal.
        pairs = a["pairs"]
        op = {(i, j): {(0, 2): F(2, 3), (2, 0): F(5, 7), (1, 1): 1}.get((i, j), 0)
              for i, j in pairs}
        expected = {(i, j): {(0, 2): F(2, 3), (2, 0): -F(5, 7)}.get((i, j), 0)
                    for i, j in pairs}
        if a["derivative"](op) != expected:
            raise AssertionError("absolute heat derivative energy difference")


class HigherSignAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if blob(ORIGINAL) != ORIGINAL_BLOB:
            raise AssertionError("original checker is not the exact reviewed blob")
        cls.helpers = author_helpers(ORIGINAL)

    def test_shuffle(self):
        SignFixtures.shuffle(self.helpers)

    def test_comparison_field(self):
        SignFixtures.comparison(self.helpers)

    def test_graded_bracket(self):
        SignFixtures.graded_bracket(self.helpers)

    def test_heat_derivative(self):
        SignFixtures.heat_derivative(self.helpers)


if __name__ == "__main__":
    unittest.main(verbosity=2)
