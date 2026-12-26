"""Independent finite normalization fixture for #932.

Authenticate the original checker and evaluate only its literal remainder
comparison with exact rational synthetic norms. This tests the necessity
of the divisor; it is not an estimate on the actual interacting rows.
"""
import ast
from fractions import Fraction as F
from hashlib import sha1
from pathlib import Path
import unittest

ORIGINAL = '9c24bc6c1a4bab1eb81d730397128925ce81087a'
MESSAGE = 'type of the remainder (8)'


def original():
    raw = (Path(__file__).parent / 'check_overlap_complete_breaking_dec26.py').read_bytes()
    digest = sha1(b'blob %d\0' % len(raw) + raw).hexdigest()
    if digest != ORIGINAL:
        raise ValueError('unexpected original checker hash')
    return raw.decode('utf-8')


def expression(source):
    functions = [n for n in ast.parse(source).body
                 if isinstance(n, ast.FunctionDef) and n.name == 'check_breaking']
    if len(functions) != 1:
        raise ValueError('missing or ambiguous check_breaking')
    matches = [n.args[0] for n in ast.walk(functions[0])
               if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
               and n.func.id == 'check' and len(n.args) == 2 and not n.keywords
               and isinstance(n.args[1], ast.Constant) and n.args[1].value == MESSAGE]
    if len(matches) != 1:
        raise ValueError('missing or ambiguous remainder comparison')
    return matches[0]


def evaluate(node, env):
    """No execution of the original source; accept only needed AST nodes."""
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return F(str(node.value))
    if isinstance(node, ast.Name) and node.id in env:
        return env[node.id]
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -evaluate(node.operand, env)
    if isinstance(node, ast.BinOp):
        a, b = evaluate(node.left, env), evaluate(node.right, env)
        if isinstance(node.op, ast.Mult): return a * b
        if isinstance(node.op, ast.Div): return a / b
        if isinstance(node.op, ast.Sub): return a - b
        if isinstance(node.op, ast.Pow) and b.denominator == 1:
            return a ** int(b)
    if (isinstance(node, ast.Call) and not node.keywords and len(node.args) == 1
            and ast.dump(node.func) == ast.dump(ast.parse('np.linalg.norm', mode='eval').body)
            and isinstance(node.args[0], ast.Name) and node.args[0].id == 'rest'):
        return abs(env['rest'])  # one-dimensional rest vector, exact Euclidean norm
    if (isinstance(node, ast.Compare) and len(node.ops) == 1
            and isinstance(node.ops[0], ast.LtE)):
        return evaluate(node.left, env) <= evaluate(node.comparators[0], env)
    raise ValueError('unsupported node: ' + ast.dump(node))


def fixture(expr, rest, norm, depth=10):
    # s=0 and depth=10 make the original exponent exactly -1.
    # With big=100, its bound is exactly 50/100=1/2.
    return evaluate(expr, dict(rest=rest, norm=norm, big=F(100), s=F(0), depth=F(depth)))


class RemainderNormalization(unittest.TestCase):
    def test_exact_absolute_comparison(self):
        expr = expression(original())
        self.assertTrue(fixture(expr, F(1, 1000), F(1, 100)))
        self.assertTrue(fixture(expr, F(1, 200), F(1, 100)))  # equality
        self.assertFalse(fixture(expr, F(1, 10), F(1, 100)))

    def test_scale_invariance(self):
        expr = expression(original())
        for scale in (F(1, 100), F(1), F(100)):
            self.assertTrue(fixture(expr, scale * F(1, 1000), scale * F(1, 100)))
            self.assertFalse(fixture(expr, scale * F(1, 10), scale * F(1, 100)))

    def test_detect_missing_normalization(self):
        source = original()
        old = 'np.linalg.norm(rest) / norm <='
        self.assertEqual(source.count(old), 1)
        mutated = source.replace(old, 'np.linalg.norm(rest) <=', 1)
        args = (F(1, 10), F(1, 100))
        self.assertFalse(fixture(expression(source), *args))
        self.assertTrue(fixture(expression(mutated), *args))
        # Raw bound 1/2 incorrectly accepts 1/10, whereas the ratio is 10.
        self.assertLessEqual(args[0], F(1, 2))
        self.assertGreater(args[0] / args[1], F(1, 2))


if __name__ == '__main__':
    unittest.main(verbosity=2)
