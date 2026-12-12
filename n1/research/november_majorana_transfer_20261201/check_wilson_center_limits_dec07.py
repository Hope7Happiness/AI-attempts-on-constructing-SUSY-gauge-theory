"""Exact finite Wilson center-background checks; no continuum computation."""
from __future__ import annotations

from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
import json
from pathlib import Path

import sympy as s
from sympy.physics.matrices import msigma


sites = list(product(range(2), repeat=4))
bonds = [(x, mu) for x in sites for mu in range(4)]
planes = list(combinations(range(4), 2))
plaquettes = [(x, mu, nu) for x in sites for mu, nu in planes]


def shift(x, mu):
    return tuple((v+1) % 2 if j == mu else v for j,v in enumerate(x))


def boundary_edges(x, mu, nu):
    return [(x,mu), (shift(x,mu),nu), (shift(x,nu),mu), (x,nu)]


def coboundary(bond_bits):
    return {(x,mu,nu): sum(bond_bits[e] for e in boundary_edges(x,mu,nu)) % 2
            for x,mu,nu in plaquettes}


def closed(background):
    for x in sites:
        for mu,nu,rho in combinations(range(4),3):
            six = [(x,nu,rho),(shift(x,mu),nu,rho),
                   (x,mu,rho),(shift(x,nu),mu,rho),
                   (x,mu,nu),(shift(x,rho),mu,nu)]
            if sum(background[p] for p in six) % 2:
                return False
    return True


def fluxes(background):
    result = []
    for mu,nu in planes:
        transverse = [j for j in range(4) if j not in (mu,nu)]
        parallel_fluxes = []
        for values in product(range(2),repeat=2):
            parallel_fluxes.append(sum(background[(x,mu,nu)] for x in sites
                if all(x[j] == v for j,v in zip(transverse,values))) % 2)
        assert len(set(parallel_fluxes)) == 1
        result.append(parallel_fluxes[0])
    return tuple(result)


def cochain_checks():
    elementary = []
    for e in bonds:
        bits = {f:int(f == e) for f in bonds}
        elementary.append(coboundary(bits))
    for bits in product(range(2),repeat=6):
        background = {(x,mu,nu): bits[planes.index((mu,nu))]
                      *int(x[mu] == 0 and x[nu] == 0)
                      for x,mu,nu in plaquettes}
        assert closed(background)
        assert fluxes(background) == bits
        for change in elementary:
            transformed = {p:(background[p]+change[p]) % 2 for p in plaquettes}
            assert closed(transformed)
            assert fluxes(transformed) == bits
    return {"thermal_flux_representatives":64,
            "elementary_bond_changes_per_representative":64,
            "closed_flux_checks_after_bond_changes":4096,
            "scope":"The 64 elementary changes generate all bond cochains; the general statement is algebraic."}


def fundamental_link(quaternion):
    a,b,c,d,denominator = quaternion
    assert a*a+b*b+c*c+d*d == denominator*denominator
    u = (a*s.eye(2)+s.I*(b*msigma(1)+c*msigma(2)+d*msigma(3)))/denominator
    assert s.simplify(u.H*u-s.eye(2)) == s.zeros(2) and s.simplify(u.det()) == 1
    return u


def adjoint(u):
    return s.Matrix(3,3,lambda i,j:s.expand(s.trace(msigma(i+1)*u*msigma(j+1)*u.H)/2))


def helper():
    spec = spec_from_file_location("original_wilson_center_helper",
                                  Path(__file__).with_name("verify_majorana_saturation.py"))
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def complete_wilson(adjoint_links):
    original = helper()
    gamma = [original.gamma0]+original.gamma
    operator = s.MutableSparseMatrix(192,192,{})
    for x in sites:
        here = 12*sites.index(x)
        for a in range(12):
            operator[here+a,here+a] += 4
        for mu in range(4):
            there = 12*sites.index(shift(x,mu))
            seam = -1 if mu == 0 and x[0] == 1 else 1
            forward = -seam*s.kronecker_product(s.eye(4)-gamma[mu],adjoint_links[(x,mu)])/2
            backward = -seam*s.kronecker_product(s.eye(4)+gamma[mu],adjoint_links[(x,mu)].T)/2
            for a in range(12):
                for b in range(12):
                    if forward[a,b]:
                        operator[here+a,there+b] += forward[a,b]
                    if backward[a,b]:
                        operator[there+a,here+b] += backward[a,b]
    # The original charge form is a signed permutation. Apply it to all
    # 192 rows directly, avoiding a dense cubic matrix multiplication.
    charge_rows = [(next(j for j in range(12) if original.charge_site[i,j]),
                    next(original.charge_site[i,j] for j in range(12)
                         if original.charge_site[i,j])) for i in range(12)]
    row_inverse = {old:(new,sign) for new,(old,sign) in enumerate(charge_rows)}
    entries = {}
    for (i,j),value in operator.todok().items():
        new,sign = row_inverse[i % 12]
        entries[(12*(i//12)+new,j)] = sign*value
    majorana = s.MutableSparseMatrix(192,192,entries)
    assert majorana == -majorana.T
    return operator,majorana


def path_product(links, start, word):
    x = start
    out = s.eye(2)
    used = []
    for mu,orientation in word:
        if orientation == 1:
            edge = (x,mu)
            out = (out*links[edge]).applyfunc(s.expand)
            x = shift(x,mu)
        else:
            x = shift(x,mu)
            edge = (x,mu)
            out = (out*links[edge].H).applyfunc(s.expand)
        used.append(edge)
    return out, x, used


def matrix_and_loop_checks():
    quaternions = [(3,4,0,0,5),(3,0,4,0,5),(3,0,0,4,5),(1,1,1,1,2)]
    dictionary = [fundamental_link(q) for q in quaternions]
    assert dictionary[0]*dictionary[1] != dictionary[1]*dictionary[0]
    links = {e:dictionary[(i+sum(e[0])) % 4] for i,e in enumerate(bonds)}
    bits = {e:((i*i+3*i+sum((j+1)*v for j,v in enumerate(e[0]))) % 5) % 2
            for i,e in enumerate(bonds)}
    transformed = {e:(-1)**bits[e]*links[e] for e in bonds}
    adjoint_links = {e:adjoint(u) for e,u in links.items()}
    transformed_adjoint = {e:adjoint(u) for e,u in transformed.items()}
    assert transformed_adjoint == adjoint_links
    original_operator,original_majorana = complete_wilson(adjoint_links)
    transformed_operator,transformed_majorana = complete_wilson(transformed_adjoint)
    assert transformed_operator == original_operator
    assert transformed_majorana == original_majorana
    # This full-matrix equality preserves the unsquared Pfaffian and every
    # undivided source coefficient; no huge determinant is substituted for it.
    change = coboundary(bits)
    plaquette_traces = {}
    transformed_traces = {}
    for x,mu,nu in plaquettes:
        word = [(mu,1),(nu,1),(mu,-1),(nu,-1)]
        u,end,_ = path_product(links,x,word)
        up,endp,_ = path_product(transformed,x,word)
        assert end == endp == x
        assert up == (-1)**change[(x,mu,nu)]*u
        plaquette_traces[(x,mu,nu)] = s.trace(u)
        transformed_traces[(x,mu,nu)] = s.trace(up)
    # For every flux representative, the entire Wilson action before and
    # after simultaneous link/background transformation is exactly equal.
    for flux in product(range(2),repeat=6):
        background = {(x,mu,nu):flux[planes.index((mu,nu))]
                      *int(x[mu] == 0 and x[nu] == 0)
                      for x,mu,nu in plaquettes}
        before = sum(1-(-1)**background[p]*plaquette_traces[p]/2 for p in plaquettes)
        after = sum(1-(-1)**((background[p]+change[p])%2)
                    *transformed_traces[p]/2 for p in plaquettes)
        assert s.simplify(before-after) == 0
    start = (0,0,0,0)
    loops = [[(mu,1),(mu,1)] for mu in range(4)]
    loops += [[(mu,1),(nu,1),(mu,-1),(nu,-1)] for mu,nu in planes]
    loops += [loops[0]+loops[4],loops[5]+loops[2]]
    for word in loops:
        u,end,used = path_product(links,start,word)
        up,endp,_ = path_product(transformed,start,word)
        assert end == endp == start
        assert up == (-1)**sum(bits[e] for e in used)*u
    return {"full_majorana_dimension":192,
            "spatial_sites_times_thermal_extent":16,
            "rational_noncommuting_fundamental_link_types":4,
            "all_bond_adjoint_matrices_checked":64,
            "complete_thermal_wilson_matrix_unchanged":True,
            "unsquared_majorana_matrix_unchanged":True,
            "plaquette_matrix_identities":96,
            "full_action_equalities_in_flux_backgrounds":64,
            "fundamental_loop_identities":len(loops)}


def main():
    cochains = cochain_checks()
    matrices = matrix_and_loop_checks()
    print(json.dumps({"scope":"Exact finite lattice identities. No gauge integral, flux free energy, or continuum limit evaluated.",
                      "cochains":cochains,"complete_wilson_and_loops":matrices,
                      "passed":True},indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
