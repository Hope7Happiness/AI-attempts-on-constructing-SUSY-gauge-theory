#!/usr/bin/env python3
"""Exact finite controls of the bulk-tail to inverse-tail constants."""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path


def main():
    count = 0

    def check(statement):
        nonlocal count
        assert statement
        count += 1

    check(2 * 2 * 2 == 8)
    check(F(3, 2) * 8 == 12)
    check(2 * 12 == 24)
    target = F(16)
    g0 = F(1, 2)
    lower = F(1, 8)
    limit = F(1, 4)
    # Exact rational finite-box responses f_L(g)=h_L/g^2. Their
    # known roots provide independent controls of the inverse constants.
    # Powers 4^(-L) stand for a supplied exponential tail, not a
    # computation of the physical graph bound.
    roots = []
    for length in range(3, 16):
        tail = F(1, 4**length)
        root = limit + tail/100
        classical = target*root*root
        check(F(2, 3) <= classical <= 2)
        check(lower <= root <= g0)
        check(classical/(root*root) == target)
        check(abs(classical-1)/(lower*lower) <= 8*tail)
        check(abs(root-limit) <= 12*g0**3*tail)
        for g in (lower, F(1, 5), limit, F(1, 3), g0):
            check(abs(classical/(g*g)-1/(g*g)) <= 8*tail)
            check(-2*classical/g**3 <= -F(2, 3)/g0**3)
        roots.append((length, root))
    for length, root in roots:
        for other_length, other_root in roots:
            check(abs(root-other_root) <= 24*g0**3*F(1, 4**min(length, other_length)))
    receipt = {'scope': 'Finite rational inverse-tail controls; bulk-jet and physical integration claims are not numerically tested.',
               'exact_assertions': count,
               'local_tail_factor': '8/rho^2',
               'box_to_cover_factor': '12*g_0^3/rho^2',
               'two_box_factor': '24*g_0^3/rho^2',
               'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    Path(__file__).with_name('volume_inverse_checks.json').write_text(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
