"""Exact finite arithmetic only; not a physical-integral verification."""
from fractions import Fraction as F
import json
from pathlib import Path

checks = []

def check(name, actual, expected):
    assert actual == expected, (name, actual, expected)
    checks.append({"name": name, "exact_value": str(actual), "passed": True})

first = F(35, 16) * F(8, 3)
second = F(105, 4) * F(8, 3)**2 + F(35, 16) * F(8, 3)
third = 210 * F(8, 3)**3 + 3 * F(105, 4) * F(8, 3)**2
check("single-link first derivative", first, F(35, 6))
check("single-link second derivative", second, F(385, 2))
check("single-link third derivative", third, F(40880, 9))
check("244-link first derivative", 244 * first, F(4270, 3))
check("244-link second derivative", 244*second + 244*243*first**2, F(2064545))
check("double-radius first derivative", 244*first/2, F(2135, 3))
check("double-radius second derivative", (244*second + 244*243*first**2)/4, F(2064545, 4))
check("full gauge dimension", 244*3, 732)
check("coarse derivative extraction from fine roots", 81*2*2, 324)
check("weak plus density precision", F(45, 44)*F(16, 15), F(12, 11))
check("density share of joint precision", F(1, 192)/F(15, 64), F(1, 45))
check("marked Gaussian precision share", F(1, 16)/2, F(1, 32))
check("localized determinant bound", F(32, 31)**3 < 4, True)
check("primitive reserve", F(1, 2)+F(1, 32)+F(1, 64), F(35, 64))
check("strict primitive reserve", F(35, 64) < 1, True)
x = F(1, 4)
check("first rooted moment", x/(1-x)**2, F(4, 9))
check("second rooted moment", x*(1+x)/(1-x)**3, F(20, 27))
check("third rooted moment", x*(1+4*x+x*x)/(1-x)**4, F(44, 27))

receipt = {"author": "ChatGPT GPT-6 Astra Pro /root/majorana",
 "date": "2026-12-11", "input_main": "30547abd7e244914dc7db866fa854e93794b83bb",
 "scope": "Exact scalar arithmetic; no physical integral or analytic theorem is evaluated.",
 "passed": len(checks), "checks": checks}
target = Path(__file__).with_name("marked_assembly_arithmetic_check.json")
target.write_text(json.dumps(receipt, indent=2) + "\n")
print(json.dumps({"passed": len(checks), "receipt": str(target)}))
