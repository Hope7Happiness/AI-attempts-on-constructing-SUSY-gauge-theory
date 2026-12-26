"""Absolute-sign fixtures for the two differentiated free-line rows in #928.

The original checker uses ranks for those rows, so two sign errors survive.
This test reads the exact two expressions in the original checked source,
without importing it. A restricted AST evaluator compares them to a separate
formal dual-number derivative of the literal flat propagator at r=-n.
It checks finite algebra only; it does not prove a continuum estimate.
"""
import ast
from hashlib import sha1
from pathlib import Path
import unittest


def mat_add(*matrices, p):
    return tuple(tuple(sum(m[a][b] for m in matrices) % p for b in range(4)) for a in range(4))


def mat_scale(x, m, p):
    return tuple(tuple(x*y % p for y in row) for row in m)


def units(p):
    # Literal Euclidean gamma_mu C^{-1}, with C=diag(eps,-eps).
    i = next(k for k in range(1,p) if k*k % p == p-1)
    def offdiag(upper, lower):
        return tuple(tuple((upper[a][b-2] if a<2<=b else lower[a-2][b] if b<2<=a else 0) % p
                           for b in range(4)) for a in range(4))
    # gamma1,2,3 use (-i sigma_j, i sigma_j), gamma4 uses (I,I).
    e1 = ((i,0),(0,-i))
    e2 = ((1,0),(0,1))
    e3 = ((0,-i),(-i,0))
    return (offdiag(e1,e1),offdiag(e2,e2),offdiag(e3,e3),
            offdiag(((0,1),(-1,0)),((0,-1),(1,0))))


def dual_mul(a,b,p):
    return (a[0]*b[0]%p,(a[0]*b[1]+a[1]*b[0])%p)


def dual_inv(a,p):
    inv=pow(a[0],-1,p)
    return (inv,-a[1]*inv*inv%p)


def direct(n,m,p):
    # r(t)=-n+t e_m; derivative of r_a/(sum r_b^2)^2 by dual arithmetic.
    r=[(-n[k]%p,int(k==m)) for k in range(4)]
    squares=[dual_mul(x,x,p) for x in r]
    norm=tuple(sum(x[j] for x in squares)%p for j in (0,1))
    reciprocal=dual_inv(dual_mul(norm,norm,p),p)
    v=[dual_mul(x,reciprocal,p) for x in r]; es=units(p)
    return tuple(mat_add(*(mat_scale(x[j],e,p) for x,e in zip(v,es)),p=p) for j in (0,1))


def expressions(source):
    tree=ast.parse(source)
    function=next(x for x in ast.walk(tree) if isinstance(x,ast.FunctionDef) and x.name=='test_both_two_derivative_blocks')
    selected={}
    for x in ast.walk(function):
        if isinstance(x,ast.Assign) and len(x.targets)==1 and isinstance(x.targets[0],ast.Name) and x.targets[0].id in ('s','ds'):
            name=x.targets[0].id
            if name in selected: raise ValueError('ambiguous expression '+name)
            selected[name]=x.value
    if set(selected)!={'s','ds'}: raise ValueError('missing derivative expressions')
    return selected


def restricted(node,variables,functions):
    if isinstance(node,ast.Constant) and type(node.value) is int: return node.value
    if isinstance(node,ast.Name) and node.id in variables: return variables[node.id]
    if isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.USub): return -restricted(node.operand,variables,functions)
    if isinstance(node,ast.BinOp) and isinstance(node.op,ast.Mult): return restricted(node.left,variables,functions)*restricted(node.right,variables,functions)
    if isinstance(node,ast.Subscript): return restricted(node.value,variables,functions)[restricted(node.slice,variables,functions)]
    if isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id in functions and not node.keywords:
        return functions[node.func.id](*(restricted(x,variables,functions) for x in node.args))
    raise ValueError('unrecognized expression '+ast.dump(node))


def checked(source,p):
    expr=expressions(source); es=units(p); axes=tuple(tuple(int(a==b) for a in range(4)) for b in range(4))
    f={'times':lambda c,a:mat_scale(c,a,p),'add':lambda *a:mat_add(*a,p=p),
       'prop':lambda n:mat_add(*(mat_scale(c,e,p) for c,e in zip(n,es)),p=p)}
    # Original differentiated rows use unit coordinate directions, so the
    # scalar removed in its rank fixture equals one. Check all ordered pairs.
    for n in axes:
        for m in range(4):
            env={'n':n,'m':m,'AXES':axes}
            yield (restricted(expr['s'],env,f),restricted(expr['ds'],env,f)), direct(n,m,p)


class AbsoluteDerivativeSigns(unittest.TestCase):
    def original(self):
        raw=(Path(__file__).parent/'check_overlap_cubic_dec26.py').read_bytes()
        self.assertEqual(sha1(b'blob %d\0' % len(raw)+raw).hexdigest(),
                         '9bd042b00a75a88b95ade0860b28edc835c8a114')
        return raw.decode('utf-8')

    def test_literal_entries(self):
        for p in (1009,1013):
            i=next(k for k in range(1,p) if k*k%p==p-1)
            s,d=direct((1,0,0,0),0,p)
            self.assertEqual(s[0][2],-i%p)
            self.assertEqual(d[0][2],-3*i%p)
            self.assertEqual(direct((1,0,0,0),1,p)[1][0][2],1)

    def test_actual_original_expressions(self):
        source=self.original()
        for p in (1009,1013):
            for actual,expected in checked(source,p): self.assertEqual(actual,expected)

    def test_targeted_rank_blind_mutations(self):
        source=self.original()
        for old,new in (('s = times(-1, prop(n))','s = prop(n)'),
                        ('times(-4*n[m], prop(n))','times(4*n[m], prop(n))')):
            self.assertIn(old,source)
            changed=source.replace(old,new,1)
            self.assertTrue(any(a!=b for a,b in checked(changed,1009)))

if __name__=='__main__': unittest.main(verbosity=2)
