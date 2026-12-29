"""Small ordered test algebra with exact commuting and exterior variables."""
from fractions import Fraction
from functools import lru_cache


@lru_cache(maxsize=4096)
def orientation(a, b):
    if a & b:
        return 0
    sign = 1
    while a:
        bit = a & -a
        if (b & (bit - 1)).bit_count() % 2:
            sign = -sign
        a ^= bit
    return sign


class Ring:
    def __init__(self, even, odd, square_zero=()):
        self.size = len(even)
        self.zero_exp = (0,) * self.size
        self.nil = tuple(even.index(k) for k in square_zero)
        self.even, self.odd = tuple(even), tuple(odd)
        self.zero = Poly(self, {})
        self.one = Poly(self, {(0, self.zero_exp): Fraction(1)})

    def __getitem__(self, name):
        mask, exp = 0, self.zero_exp
        if name in self.odd:
            mask = 1 << self.odd.index(name)
        else:
            j = self.even.index(name)
            exp = exp[:j] + (1,) + exp[j + 1:]
        return Poly(self, {(mask, exp): Fraction(1)})

    def fold(self, scalar):
        if isinstance(scalar, Poly):
            if scalar.ring is not self:
                raise ValueError("incompatible rings")
            return scalar
        return Poly(self, {(0, self.zero_exp): Fraction(scalar)}) if scalar else self.zero

    def series(self, terms):
        return Poly(self, {k: v for k, v in terms.items() if v})

    def variables(self, names):
        return [self[n] for n in names]


class Poly:
    __slots__ = ("ring", "data")

    def __init__(self, ring, data):
        self.ring, self.data = ring, data

    def __eq__(self, other):
        return self.data == self.ring.fold(other).data

    def __repr__(self):
        return str(list(self.data.items())[:5])

    def __neg__(self):
        return Poly(self.ring, {t: -c for t, c in self.data.items()})

    def __add__(self, other):
        other = self.ring.fold(other)
        d = self.data.copy()
        for k, c in other.data.items():
            d[k] = d.get(k, 0) + c
        return self.ring.series(d)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        if not isinstance(other, Poly):
            if other == 0:
                return self.ring.zero
            return Poly(self.ring, {t: c * other for t, c in self.data.items()})
        other = self.ring.fold(other)
        d = {}
        for (i, a), c in self.data.items():
            for (j, b), z in other.data.items():
                s = orientation(i, j)
                if not s or any(a[h] and b[h] for h in self.ring.nil):
                    continue
                t = (i | j, tuple(x + y for x, y in zip(a, b, strict=True)))
                v = c * z
                d[t] = d.get(t, 0) + (v if s == 1 else -v)
        return self.ring.series(d)

    def __rmul__(self, other):
        if isinstance(other, Poly):
            return other * self
        return self * other

    def d(self, name):
        """Left derivative. Square-zero even labels are used only for extraction at zero."""
        if name in self.ring.odd:
            bit = 1 << self.ring.odd.index(name)
            return Poly(self.ring, {(m ^ bit, a): c * orientation(bit, m ^ bit)
                                    for (m, a), c in self.data.items() if m & bit})
        j = self.ring.even.index(name)
        return Poly(self.ring, {(m, a[:j] + (a[j] - 1,) + a[j + 1:]): c * a[j]
                                for (m, a), c in self.data.items() if a[j]})

    def sub(self, values):
        r = self.ring
        even = [values[n] if n in values else r[n] for n in r.even]
        odd = [values[n] if n in values else r[n] for n in r.odd]
        out = r.zero
        for (m, a), c in self.data.items():
            t = r.fold(c)
            for v, degree in zip(even, a, strict=True):
                for _ in range(degree):
                    t = t * v
            while m:
                k = m & -m
                t = t * odd[k.bit_length() - 1]
                m ^= k
            out = out + t
        return out

    def body(self):
        return self.data.get((0, self.ring.zero_exp), Fraction(0))

    def inv(self):
        t = 1 / self.body()
        u = self.ring.one - self * t
        p = out = self.ring.one
        for _ in range(len(self.ring.odd) + len(self.ring.nil) + 1):
            p = p * u
            if not p.data:
                return out * t
            out = out + p
        raise ValueError("non-nilpotent fluctuation")

    def exp_nil(self):
        p = out = self.ring.one
        for j in range(1, len(self.ring.odd) + len(self.ring.nil) + 2):
            p = p * self * Fraction(1, j)
            if not p.data:
                return out
            out = out + p
        raise ValueError("non-nilpotent exponent")

    def log_unit(self):
        if self.body() != 1:
            raise ValueError("unit scalar body required")
        u = 1 - self
        p, out = self.ring.one, self.ring.zero
        for j in range(1, len(self.ring.odd) + len(self.ring.nil) + 2):
            p = p * u
            if not p.data:
                return out
            out = out - p * Fraction(1, j)
        raise ValueError("non-nilpotent fluctuation")
