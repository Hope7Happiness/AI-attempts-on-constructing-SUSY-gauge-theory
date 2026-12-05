"""W29. receipt.json: sha256 of scripts, imported W24 module, outputs; peak RSS and wall time per run (from /usr/bin/time -l logs)."""
import os, re, json, glob, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
W24 = os.path.normpath(os.path.join(HERE, '..', 'blocked_involution_vs_art'))


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


RUNS = [
    ("python3 strip29.py 11 32 64", "log_strip_11_32_K64.txt"),
    ("python3 skernel29.py 128 strip_11_32_K64.json", "log_skernel_N128.txt"),
] + [(f"python3 gcol29.py {st} 15 {c}" + (" 3" if st == "resid" else ""), f"log_g_Nc15_{n}_{st}.txt")
     for c, n in (("0,0,0,0", "o0000"), ("1,0,0,0", "o1000"), ("1,1,0,0", "o1100"), ("1,1,1,0", "o1110"), ("1,1,1,1", "o1111"), ("B", "B"))
     for st in ("solve", "norms", "resid")] + [
    ("python3 sigma29.py run 1/20 100 4 112 80", "log_sigma_run.txt"),
    ("python3 sigma29.py sum", "log_sigma_sum.txt"),
    ("python3 assemble29.py 15 3", "log_assemble.txt"),
]


def parse(log):
    t = open(os.path.join(HERE, log)).read()
    rss = re.search(r"(\d+)\s+maximum resident set size", t)
    real = re.search(r"([\d.]+)\s+real", t)
    return (int(rss.group(1)) if rss else None), (float(real.group(1)) if real else None)


def main():
    rec = {"scripts": {f: sha(os.path.join(HERE, f)) for f in
                       ("common29.py", "strip29.py", "skernel29.py", "gcol29.py", "sigma29.py", "assemble29.py", "tables29.py",
                        "run_g.sh", "chain.sh", "receipt29.py")},
           "imported_read_only": {"blocked_involution_vs_art/w24_common.py": sha(os.path.join(W24, "w24_common.py")),
                                  "blocked_involution_vs_art/assemble_out.json": sha(os.path.join(W24, "assemble_out.json"))},
           "runs": [], "outputs": {}}
    peak = 0
    for cmd, log in RUNS:
        rss, real = parse(log)
        peak = max(peak, rss or 0)
        rec["runs"].append({"cmd": cmd, "log": log, "log_sha256": sha(os.path.join(HERE, log)), "peak_rss_bytes": rss,
                            "peak_rss_MB": None if rss is None else round(rss / 2 ** 20, 1), "wall_s": real})
    rec["max_peak_rss_MB"] = round(peak / 2 ** 20, 1)
    outs = ["strip_11_32_K64.json", "strip_11_32_K64.npy", "skernel_N128.json", "sigma_s.json", "assemble_Nc15.json"]
    outs += sorted(os.path.basename(p) for p in glob.glob(os.path.join(HERE, "gnorm_Nc15_*.json")))
    outs += sorted(os.path.basename(p) for p in glob.glob(os.path.join(HERE, "gres_Nc15_*_b3.json")))
    for f in outs:
        rec["outputs"][f] = sha(os.path.join(HERE, f))
    for p in sorted(glob.glob(os.path.join(HERE, "tmp_cols", "n_Nc15_*.npy")) + glob.glob(os.path.join(HERE, "tmp_cols", "meta_Nc15_*.json"))):
        rec["outputs"]["tmp_cols/" + os.path.basename(p)] = sha(p)
    h = hashlib.sha256()
    nodes = sorted(glob.glob(os.path.join(HERE, "sig_nodes", "*.json")))
    for p in nodes:
        h.update(os.path.basename(p).encode()); h.update(sha(p).encode())
    rec["outputs"]["sig_nodes/* (combined: name+sha256 in order)"] = {"files": len(nodes), "sha256": h.hexdigest()}
    json.dump(rec, open(os.path.join(HERE, "receipt.json"), "w"), indent=1)
    print(json.dumps({"max_peak_rss_MB": rec["max_peak_rss_MB"], "runs": len(rec["runs"])}, indent=1))


if __name__ == "__main__":
    main()
