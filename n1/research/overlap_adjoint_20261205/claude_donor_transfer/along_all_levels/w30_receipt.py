"""W30 receipt: sha256 of every file in this folder (__pycache__ and receipt.json excluded) and peak RSS per run
(from the /usr/bin/time -l outputs time_<tag>.txt; every run under run_guard.sh, kill at 1900 MB; thread variables set to 2 inside every script).
run_batch_det.sh / run_batch_kernels.sh: loops over the det_b* / k_b*_Nc* tags (sequential)."""
import os, json, hashlib, re
HERE = os.path.dirname(os.path.abspath(__file__))


def cmd(tag):
    m = re.match(r"free_b(\d+)$", tag)
    if m:
        return "python3 -B w30_free.py %s" % m.group(1)
    m = re.match(r"det_b(\d+)$", tag)
    if m:
        return "python3 -B w30_check_det.py %s" % m.group(1)
    m = re.match(r"k_b(\d+)_Nc(\d+)$", tag)
    if m:
        return "python3 -B w30_kernels.py %s %s" % m.groups()
    m = re.match(r"lat_b(\d+)_R(\d+)_Nc(\d+)_RA(\d+)_RC(\d+)_NE(\d+)$", tag)
    if m:
        return "python3 -B w30_lattice.py %s %s %s %s %s %s" % m.groups()
    return {"check_sym": "python3 -B w30_check_sym.py", "check_kern": "python3 -B w30_check_kern.py",
            "assemble": "python3 -B w30_assemble.py"}.get(tag, "?")


runs = []
for f in sorted(os.listdir(HERE)):
    m = re.match(r"time_(.+)\.txt$", f)
    if not m:
        continue
    tag = m.group(1); txt = open(os.path.join(HERE, f)).read()
    rss = re.search(r"(\d+)\s+maximum resident set size", txt); real = re.search(r"([\d.]+) real", txt)
    env = "W30_CHUNK=512 " if tag == "k_b0_Nc12" else ""
    runs.append({"tag": tag, "cmd": "%s./run_guard.sh %s %s" % (env, tag, cmd(tag)), "time_file": f,
                 "log": ("log_%s.txt" % tag) if os.path.exists(os.path.join(HERE, "log_%s.txt" % tag)) else None,
                 "peak_rss_bytes": int(rss.group(1)) if rss else None,
                 "peak_rss_MB": round(int(rss.group(1)) / 2 ** 20, 1) if rss else None,
                 "real_s": float(real.group(1)) if real else None})
files = {}
for f in sorted(os.listdir(HERE)):
    p = os.path.join(HERE, f)
    if f in ("__pycache__", "receipt.json") or os.path.islink(p) or os.path.isdir(p):
        continue
    files[f] = hashlib.sha256(open(p, "rb").read()).hexdigest()
out = {"runs": runs, "max_peak_rss_MB": max(r["peak_rss_MB"] for r in runs if r["peak_rss_MB"]),
       "untimed": ["w30_receipt.py (this script, < 50 MB)"], "sha256": files}
json.dump(out, open(os.path.join(HERE, "receipt.json"), "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "sha256"}, indent=1))
print(len(files), "files hashed")
