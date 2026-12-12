"""W28 receipt: sha256 of every file in this folder (route symlink, __pycache__ and receipt.json excluded) and peak RSS per run
(from the /usr/bin/time -l outputs time_<tag>.txt)."""
import os, json, hashlib, re
HERE = os.path.dirname(os.path.abspath(__file__))
CMD = {"check_sym": "python3 w28_check_sym.py",
       "kernels_Nc2": "python3 w28_kernels.py 2", "kernels_Nc4": "python3 w28_kernels.py 4", "kernels_Nc6": "python3 w28_kernels.py 6",
       "epi_N32": "python3 w28_epi.py 32", "check_kernels": "python3 w28_check_kernels.py", "assemble": "python3 w28_assemble.py",
       "lattice_probe": "python3 w28_lattice.py 2 4", "lattice_R6_Nc8": "python3 w28_lattice.py 6 8"}
for n in (4, 6, 8, 10, 12):
    CMD["kernels2_Nc%d" % n] = "python3 w28_kernels2.py %d" % n
runs = []
for f in sorted(os.listdir(HERE)):
    m = re.match(r"time_(.+)\.txt$", f)
    if not m:
        continue
    tag = m.group(1); txt = open(os.path.join(HERE, f)).read()
    rss = re.search(r"(\d+)\s+maximum resident set size", txt); real = re.search(r"([\d.]+) real", txt)
    runs.append({"tag": tag, "cmd": "/usr/bin/time -l " + CMD.get(tag, "?"), "time_file": f,
                 "log": ("log_%s.txt" % tag) if os.path.exists(os.path.join(HERE, "log_%s.txt" % tag)) else None,
                 "peak_rss_bytes": int(rss.group(1)) if rss else None,
                 "peak_rss_MB": round(int(rss.group(1)) / 2 ** 20, 1) if rss else None,
                 "real_s": float(real.group(1)) if real else None})
files = {}
for f in sorted(os.listdir(HERE)):
    p = os.path.join(HERE, f)
    if f in ("route", "__pycache__", "receipt.json") or os.path.islink(p) or os.path.isdir(p):
        continue
    files[f] = hashlib.sha256(open(p, "rb").read()).hexdigest()
out = {"runs": runs, "max_peak_rss_MB": max(r["peak_rss_MB"] for r in runs if r["peak_rss_MB"]),
       "untimed": ["w28_receipt.py (this script, < 50 MB)"], "sha256": files}
json.dump(out, open(os.path.join(HERE, "receipt.json"), "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "sha256"}, indent=1))
print(len(files), "files hashed")
