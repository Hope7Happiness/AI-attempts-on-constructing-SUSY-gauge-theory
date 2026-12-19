"""Rigorous real grid for the site-reflected pulse. #305, Li Botao, Codex GPT-6."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import subprocess
import tempfile


def arctan_inverse(x):
    return sum(Q((-1)**k, (2*k+1)*x**(2*k+1)) for k in range(24))


def nodes():
    # Machin's identity and alternating remainders.
    pi = 16*arctan_inverse(5)-4*arctan_inverse(239)
    error = Q(16, 49*5**49) + Q(4, 49*239**49)
    pi = Q(round(pi*2**80), 2**80)
    error += Q(1, 2**81)
    assert pi + error < Q(22, 7)
    assert error + Q(22, 7)**49/factorial(49) < Q(1, 2**52)
    for j in range(80):
        angle = (2*j+1)*pi/160
        t = [(-1)**(i//2)*angle**i/factorial(i) for i in range(49)]
        yield tuple(round(2**50*sum(t[i::2])) for i in (0, 1))


def main():
    data = "".join(f"{c} {s}\n" for c, s in nodes())
    src = Path(__file__).resolve().with_suffix(".cpp")
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/"site_hessian"
        subprocess.run(["c++", "-std=c++17", "-O3", "-fno-fast-math",
                        "-ffp-contract=off", str(src), "-o", str(exe)], check=True)
        subprocess.run([str(exe)], input=data, text=True, check=True)


if __name__ == "__main__":
    main()
