#!/bin/sh
# receipt: sha256 of scripts/outputs and peak RSS / wall time from /usr/bin/time -l files
cd "$(dirname "$0")"
{
echo "# W26 receipt ($(date -u +%Y-%m-%dT%H:%M:%SZ)); python3 $(python3 -I -c 'import sys,numpy,mpmath;print(sys.version.split()[0],"numpy",numpy.__version__,"mpmath",mpmath.__version__)')"
echo "## sha256"
shasum -a 256 w26_cert.py w26_ivl_w11.py w26_estar.py w26_check.py w26_symbol.py w26_moments.py probe_sup.py fill_doc.py make_receipt.sh doc_template.md \
  cert_b9_03.out cert_b27_03.out estar.out check.out probe_sup.out mom_*.json blocked_art_uniform_safe.md
echo "## ../w11/ivl.py (source of w26_ivl_w11.py)"
shasum -a 256 ../w11/ivl.py 2>/dev/null
echo "## peak RSS [bytes], wall [s]"
for f in cert_b9_03.time cert_b27_03.time estar.time check.time check_probe.time probe_sup.time mom_*.time; do
  printf '%s %s %s\n' "$f" "$(awk '/maximum resident set size/{print $1}' "$f")" "$(awk '/ real /{print $1}' "$f")"
done
} > receipt.txt
cat receipt.txt
