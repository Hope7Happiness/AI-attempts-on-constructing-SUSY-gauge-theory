#!/usr/bin/env python3
"""W27 scratch: receipt.json = sha256 of w27 files and of the W24 scratch files imported/loaded, peak RSS and wall time per run
(parsed from the /usr/bin/time -l output appended to each log)."""
import hashlib, json, os, re, platform, sys
H = os.path.dirname(os.path.abspath(__file__)) + '/'
import os; W24 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'blocked_involution_vs_art') + '/'
def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()
files = {f: sha(H + f) for f in sorted(os.listdir(H)) if os.path.isfile(H + f) and f != 'receipt.json'}
w24 = ['w24_lattice.py', 'w24_assemble.py', 'ekernel_N48_R24.npz', 'ekernel_N48_R24.json', 'free_s_N40.json',
       'free_y_N32_n32.json', 'free_g_Nc12.json', 'exact_out.json']
runs = [("w27_thresholds.py", "", "log_thresholds.txt", "thresholds_out.json"),
        ("w27_synth.py", "", "log_synth.txt", "synth_out.json"),
        ("w27_free.py", "13", "log_free13.txt", "free_out_13.json"),
        ("w27_free_sym.py", "", "log_free_sym.txt", "free_sym_out.json"),
        ("w27_lattice.py", "all", "log_lattice.txt", "lattice_out_all.json")]
R = []
for s, a, log, out in runs:
    t = open(H + log).read()
    rss = re.search(r'(\d+)\s+maximum resident set size', t); real = re.search(r'([\d.]+) real', t)
    R.append({"cmd": "/usr/bin/time -l python3 -I %s %s" % (s, a), "log": log, "output": out,
              "peak_rss_bytes": int(rss.group(1)) if rss else None,
              "peak_rss_MB": round(int(rss.group(1)) / 2**20, 1) if rss else None,
              "real_s": float(real.group(1)) if real else None})
R.append({"cmd": "python3 -I w27_table.py (post-processing of lattice_out_all.json -> lattice_table.json)", "peak_rss_MB": "< 100 (not timed)"})
sup = {}
for f in sorted(os.listdir(H + 'superseded')):
    if f.startswith('log_'):
        m = re.search(r'(\d+)\s+maximum resident set size', open(H + 'superseded/' + f).read())
        sup[f] = round(int(m.group(1)) / 2**20, 1) if m else None
rec = {"superseded_runs_peak_rss_MB (earlier probes / partial runs, outputs not used)": sup,
       "author": "Claude subagent W27 (Anthropic)", "issue": "#305", "route": "adjoint_overlap", "row": "C15 coarse-level gaps",
       "python": sys.version.split()[0], "platform": platform.platform(),
       "w27_files_sha256": files, "w24_inputs_sha256": {f: sha(W24 + f) for f in w24}, "runs": R,
       "limit": "every process < 2 GB RSS; at most 2 compute processes at a time"}
json.dump(rec, open(H + 'receipt.json', 'w'), indent=1)
print(json.dumps(R, indent=1))
