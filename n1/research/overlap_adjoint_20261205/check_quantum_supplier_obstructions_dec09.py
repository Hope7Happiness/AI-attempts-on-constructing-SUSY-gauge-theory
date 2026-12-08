#!/usr/bin/env python3
"""Exact finite algebra for the no-score quantum-supplier obstruction note.

This checks a complete 3 by 3 compact-link rectangle and a separate bounded
stationary-process example.  The latter is not the physical overlap law.
"""
import json
import sympy as s

checks = []


def check(value, label):
    if not value:
        raise AssertionError(label)
    checks.append(label)


def equal(left, right):
    return (left-right).applyfunc(s.expand) == s.zeros(*left.shape)


pauli = [s.Matrix([[0,1],[1,0]]),
         s.Matrix([[0,-s.I],[s.I,0]]),s.diag(1,-1)]
generators = [-s.I*p/2 for p in pauli]


def rotation(axis, numerator):
    t = s.Rational(numerator,4096)
    return ((1-t*t)*s.eye(2)+2*s.I*t*pauli[axis])/(1+t*t)


def product(values):
    result = s.eye(2)
    for value in values:
        result = (result*value).applyfunc(s.expand)
    return result


def rectangle():
    horizontal = {(i,j):s.eye(2) for i in range(3) for j in range(4)}
    vertical = {(i,j):s.eye(2) for i in range(4) for j in range(3)}
    horizontal[0,0] = rotation(0,1)
    vertical[1,2] = rotation(1,2)
    horizontal[2,3] = rotation(2,3)
    for number,value in enumerate([*horizontal.values(),*vertical.values()]):
        check(equal(value.H*value,s.eye(2)) and s.expand(value.det()-1)==0,
              f'complete-compact-rectangle-link-{number}')
    boundary = product([horizontal[i,0] for i in range(3)]+
                       [vertical[3,j] for j in range(3)]+
                       [horizontal[i,3].H for i in range(2,-1,-1)]+
                       [vertical[0,j].H for j in range(2,-1,-1)])
    filling = s.eye(2)
    for j in range(3):
        for i in range(2,-1,-1):
            stem = product([vertical[0,k] for k in range(j)]+
                           [horizontal[k,j] for k in range(i)])
            face = product([horizontal[i,j],vertical[i+1,j],
                            horizontal[i,j+1].H,vertical[i,j].H])
            filling = product([filling,stem,face,stem.H])
    check(equal(filling,boundary),'noncommuting-nine-face-coarse-plaquette-identity')
    check(s.Rational(9,120)==s.Rational(3,40),'coarse-support-cap-three-fortieths')
    check(s.Rational(12,4096)<s.Rational(1,120),
          'rational-rectangle-fixture-within-fine-plaquette-cap')


def coarse_response():
    links = [rotation(axis,axis+1) for axis in range(3)]
    t = s.symbols('t',real=True)
    changed = product([(s.eye(2)+t*generators[j])*links[j] for j in range(3)])
    direct = changed.diff(t).subs(t,0)
    response = generators[0]+links[0]*generators[1]*links[0].H
    response += links[0]*links[1]*generators[2]*links[1].H*links[0].H
    check(equal(direct,response*product(links)),
          'complete-coarse-link-tangent-including-three-transports')
    check(not equal(response,s.zeros(2)),
          'coarse-link-response-does-not-preserve-fixed-fiber')


def temporal_profiles():
    first = s.sqrt(3)*(2+s.I)/5
    second = s.sqrt(15)*(4+s.I)/17
    check(s.simplify(first*first-s.Rational(3,4)/(s.Rational(3,4)-s.I))==0,
          'first-profile-exact-transform')
    check(s.simplify(second*second-s.Rational(15,8)/(s.Rational(15,8)-s.I))==0,
          'second-profile-exact-transform')
    matrix = s.Matrix([[s.re(first*first),s.re(first*second)],
                       [s.re(second*first),s.re(second*second)]])/2
    expected = s.Matrix([[s.Rational(9,50),21*s.sqrt(5)/170],
                         [21*s.sqrt(5)/170,s.Rational(225,578)]])
    check(equal(matrix,expected),'complete-independent-profile-reflected-Gram')
    check(matrix[0,0]>0 and matrix[1,1]>0,
          'both-individual-common-profile-norms-positive')
    check(s.simplify(matrix.det())==-s.Rational(9,1445),
          'independent-profile-Gram-determinant-negative')
    coefficients = s.Matrix([-35*s.sqrt(5)/51,1])
    check(s.simplify((coefficients.T*matrix*coefficients)[0])==-s.Rational(10,289),
          'independent-profile-exact-negative-reflected-form')
    check(1+35*s.sqrt(5)/51<3,'sum-of-profile-coefficient-absolute-values')
    check(s.Rational(3,1000)*(6+s.Rational(3,1000))==s.Rational(18009,1000000),
          'smooth-positive-time-profile-perturbation-budget')
    check(s.Rational(18009,1000000)<s.Rational(10,289),
          'strictly-positive-time-smoothing-preserves-negative-form')


if __name__ == '__main__':
    rectangle()
    coarse_response()
    temporal_profiles()
    print(json.dumps({'assertions':len(checks),'arithmetic':'exact rational and algebraic complex',
                      'check_labels':checks,
                      'scope':'Finite noncommuting compact-link identities and a separate stationary-process logical counterexample only. No physical functional integral, continuum positivity counterexample or milestone gain is claimed.'},indent=2))
