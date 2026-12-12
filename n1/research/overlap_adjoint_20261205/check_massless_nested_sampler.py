"""Exact periodic SU(2) plaquette inversion and nested rejection stopping laws."""

from fractions import Fraction as F
from itertools import product
from math import prod


def mul(left, right):
    w, x, y, z = left
    a, b, c, d = right
    return (w*a - x*b - y*c - z*d, w*b + x*a + y*d - z*c,
            w*c - x*d + y*a + z*b, w*d + x*c - y*b + z*a)


def inverse(q):
    assert sum(a*a for a in q) == 1
    return (q[0], -q[1], -q[2], -q[3])


def ordered(*factors):
    value = (1, 0, 0, 0)
    for factor in factors:
        value = mul(value, factor)
    return value


def check_faces():
    sites = list(product(range(2), repeat=3))
    nt = 3
    rotations = [(F(3, 5), F(4, 5), 0, 0), (F(5, 13), 0, F(12, 13), 0),
                 (F(7, 25), 0, 0, F(24, 25))]
    assert mul(*rotations[:2]) != mul(*reversed(rotations[:2]))
    rotations += [inverse(q) for q in rotations]
    # Arbitrary periodic links give independent known inputs to the inversion test.
    links = {(x, t, i): rotations[(j + 2*t + i) % len(rotations)]
             for j, x in enumerate(sites) for t in range(nt) for i in range(4)}

    def neighbor(x, i):
        return x[:i] + ((x[i] + 1) % 2,) + x[i + 1:]

    def face(field, x, t, i):
        return ordered(field[x, t, 3], field[x, (t + 1) % nt, i],
                       inverse(field[neighbor(x, i), t, 3]), inverse(field[x, t, i]))

    target = {(x, t, i): face(links, x, t, i)
              for x in sites for t in range(nt - 1) for i in range(3)}
    rebuilt = {key: q for key, q in links.items() if key[1] == 0 or key[2] == 3}
    for t in range(nt - 1):
        for x in sites:
            for i in range(3):
                rebuilt[x, t + 1, i] = ordered(inverse(rebuilt[x, t, 3]), target[x, t, i],
                                               rebuilt[x, t, i], rebuilt[neighbor(x, i), t, 3])
    assert rebuilt == links
    key = (sites[0], nt - 1, 3)
    rebuilt[key] = mul(rotations[0], rebuilt[key])
    assert all(face(rebuilt, *label) == value for label, value in target.items())
    assert face(rebuilt, sites[0], nt - 1, 0) != face(links, sites[0], nt - 1, 0)
    return len(target)


def check_stopping():
    # proposal probability, independent screen probability, p0, T0, signed F0/T0
    fields = [(F(1, 3), F(2, 3), F(0), F(2, 5), F(-1)),
              (F(1, 4), F(3, 4), F(3, 5), F(1, 3), F(2, 3)),
              (F(5, 12), F(4, 5), F(4, 5), F(5, 6), F(-1, 5))]
    c_b, rank = F(1, 3), 4
    scale = c_b**(rank // 2)
    vacuum_marks, top_marks, misses = [], [], []
    for proposal, screen, p0, top, _ in fields:
        assert 0 <= scale * p0 <= top <= 1
        hit_vacuum = hit_top = miss = 0
        # Integrate the shared uniform exactly on every constant-event interval.
        cuts = sorted({0, scale * p0, top, 1})
        for lo, hi in zip(cuts, cuts[1:]):
            u = F(lo + hi, 2)
            probability = proposal * screen * (hi - lo)
            if u < top:
                hit_top += probability
            else:
                miss += probability
            if u < scale * p0:
                assert u < top
                hit_vacuum += probability
        vacuum_marks.append(hit_vacuum)
        top_marks.append(hit_top)
        misses.append(miss + proposal * (1 - screen))

    a, t, miss = sum(vacuum_marks), sum(top_marks), sum(misses)
    vacuum = sum(q * screen * p0 for q, screen, p0, _, _ in fields)
    terminal = sum(q * screen * top for q, screen, _, top, _ in fields)
    assert a == scale * vacuum and t == terminal and miss == 1 - t
    assert vacuum_marks[0] == 0 < top_marks[0]
    success = a / t
    # Rejected proposals leave the count unchanged; a top-only hit increments it.
    previous = 0
    for count in range(1, 9):
        mass = ((a if count == 1 else 0) + (t - a) * previous) / (1 - miss)
        assert mass == success * (1 - success)**(count - 1)
        previous = mass
    mean = t / (scale * vacuum)
    second = (2 - success) / success**2
    assert mean == t + (1 - a) * mean
    assert second == t + 2 * (t - a) * mean + (1 - a) * second
    assert second - mean**2 == (1 - success) / success**2

    signed_sum = 0
    for i, (q, screen, p0, top, reading) in enumerate(fields):
        # Last vacuum mark and all stopped top marks obey separate renewal equations.
        last = q * screen * p0 / vacuum
        hits = q * screen * top / (scale * vacuum)
        assert last == vacuum_marks[i] + (1 - a) * last
        assert hits == top_marks[i] + (1 - a) * hits
        signed_sum += reading * hits
    one_proposal = sum(prob * field[-1] for prob, field in zip(top_marks, fields))
    assert signed_sum == one_proposal + (1 - a) * signed_sum
    signed_integral = sum(q * screen * top * reading for q, screen, _, top, reading in fields)
    assert scale * signed_sum == signed_integral / vacuum
    return mean, second, signed_sum


def collar_probabilities(group, bump):
    """Integrate the two-component proposal and its Bernoulli accept probability."""
    norm = sum(value**2 for value in bump.values())
    result = {}
    for shift in group:
        proposed = accepted = overlap = 0
        for v in group:
            a, b = bump[v], bump[mul(inverse(shift), v)]
            density = F(a*a + b*b, 2 * norm)
            proposed += density
            if density:
                accept = F(2*a*b, a*a + b*b)
                assert 0 <= accept <= 1
                accepted += density * accept
            overlap += a*b
        assert proposed == 1 and accepted == F(overlap, norm)
        result[shift] = accepted
    return result


def check_box_proposal():
    # All eight shifts of Q8, with both common-zero and disjoint-support pairs.
    units = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    group = units + [tuple(-a for a in u) for u in units]
    bump = dict(zip(group, [3, 1, 2, 0, 0, 0, 0, 0]))
    collars = collar_probabilities(group, bump)
    assert collars[units[0]] == 1 and collars[group[4]] == 0

    # Periodic four-cell strip. The open boxes are cells 0 and 2. Each owns
    # four links. Four remaining horizontal links cross between the boxes.
    identity, minus = units[0], group[4]
    z2_collar = collar_probabilities([identity, minus], {identity: 3, minus: 1})
    face_collar = {1: z2_collar[identity], -1: z2_collar[minus]}
    assert face_collar == {1: 1, -1: F(3, 5)}
    energy = {1: 0, -1: 1}
    interior = {p: face_collar[p] * F(1, 2)**energy[p] for p in (1, -1)}
    target = {p: face_collar[p] * F(1, 3)**energy[p] for p in (1, -1)}
    # Sum over counting measure; uniform link factors cancel on normalization.
    one_box = sum(interior[prod(links)] for links in product((1, -1), repeat=4))
    proposal_normalizer = one_box**2 * 2**4
    scale, envelope = F(1, 3), F(2, 3)
    proposal_total = top_mass = vacuum_mass = signed_mass = 0
    top_target = vacuum_target = signed_target = 0
    null_fields = 0
    for links in product((1, -1), repeat=12):
        lower, upper, vertical = links[:4], links[4:8], links[8:]
        faces = [lower[i] * vertical[(i + 1) % 4] * upper[i] * vertical[i] for i in range(4)]
        proposal = interior[faces[0]] * interior[faces[2]] / proposal_normalizer
        crossing = interior[faces[1]] * interior[faces[3]]
        excitation = sum(energy[p] for p in faces)
        # exp(-beta')=1/2, exp(-beta)=1/3. The top can exceed its tilted envelope.
        tilt = F(2, 3)**excitation / envelope
        p0 = F(3, 4) if faces[0] == 1 else F(0)
        top = F(1, 2) if excitation == 0 else F(1)
        reading = F(faces[0] + 2 * faces[3], 3)
        assert 0 <= tilt * scale * p0 <= tilt * top <= 1
        vacuum_hit = proposal * crossing * tilt * scale * p0
        top_only = proposal * crossing * tilt * (top - scale * p0)
        top_hit = top_only + vacuum_hit
        direct = prod(target[p] for p in faces)
        assert vacuum_hit * proposal_normalizer * envelope == direct * scale * p0
        assert top_hit * proposal_normalizer * envelope == direct * top
        if p0 == 0:
            assert vacuum_hit == 0 < top_only
            null_fields += 1
        proposal_total += proposal
        top_mass += top_hit
        vacuum_mass += vacuum_hit
        signed_mass += top_hit * reading
        top_target += direct * top
        vacuum_target += direct * p0
        signed_target += direct * top * reading
    assert proposal_total == 1 and 0 < vacuum_mass < top_mass < 1
    assert top_mass / vacuum_mass == top_target / (scale * vacuum_target)
    assert scale * signed_mass / vacuum_mass == signed_target / vacuum_target
    assert null_fields == 2**11
    return null_fields, vacuum_mass, top_mass


if __name__ == "__main__":
    print(f"Recovered {check_faces()} nonseam faces, then changed a seam face with those fixed.")
    mean, second, signed = check_stopping()
    print(f"Exact stopped top count moments {mean}, {second}; signed stopped sum {signed}.")
    null, vacuum, top = check_box_proposal()
    print(f"Checked 4,096 box-product fields ({null} vacuum-null) and all Q8 collar shifts.")
    print(f"Vacuum and terminal acceptance probabilities {vacuum} and {top}.")
