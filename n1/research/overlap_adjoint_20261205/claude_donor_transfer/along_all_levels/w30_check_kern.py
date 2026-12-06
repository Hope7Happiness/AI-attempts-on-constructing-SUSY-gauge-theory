"""W30: compare w30_kernels.py b=1 Nc=4 (kernels_b1_Nc4.json) with W28 kernels2_Nc4.json (along_uniform_inverse/)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w30_sym as S
a = json.load(open(os.path.join(S.route_dir("along_uniform_inverse"), "kernels2_Nc4.json")))
b = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kernels_b1_Nc4.json")))
mx = 0
for k in ("b", "xK", "w", "s", "c", "c2"):
    x, y = a["schur"][k]["schur"], b["schur"][k]["schur"]; mx = max(mx, abs(x - y) / abs(x)); print(k, x, y)
for k in ("Pi(xK,b)", "Pi(w,s)", "Pi(bdag,b)", "Pi(c,c)"):
    x, y = a[k]["Pi"], b[k]["Pi"]; mx = max(mx, abs(x - y) / abs(x)); print(k, x, y)
print("max rel dev", mx)
