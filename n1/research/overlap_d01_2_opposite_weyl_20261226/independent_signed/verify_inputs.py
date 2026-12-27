"""Resolve all cited Git objects, local Markdown links, and optional R5 bytes."""
from pathlib import Path
from hashlib import sha256
import os
import tarfile
import re
from subprocess import check_output

assert __debug__
M="da372478af49823b152676f8c5c9a2e6a20e0d32"
F="20cf2742bb4ae8c631640d0029d7f09f6a8c8008"
I="2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250"
here=Path(__file__).resolve().parent
def git(*args): return check_output(["git",*args],cwd=here)
root=Path(git("rev-parse","--show-toplevel").decode().strip())
def rev(x):return git("rev-parse","--verify",x).decode().strip()
def blob(v):
    return check_output(["git","hash-object","--stdin"],input=v,cwd=here).decode().strip()
p=here.parent.relative_to(root).as_posix()
assert p=="n1/research/overlap_d01_2_opposite_weyl_20261226"
for ref,tree in [(I,"a13908134dc7fa3fa1c5d8993ea6e819ed4fe0d5"),(F,"a91100169a48e213781b40a0d2b4115d3a749842"),(M,"4b09d9ac2d75e4dcd99581f1a4644a93c8dad88d")]:
    assert rev(ref+"^{tree}")==tree
    raw=git("show",ref+":n1/milestones/catalog.md")
    start=raw.index(b"\n#### D01.2\n")+1
    end=raw.index(b"\n",raw.index(b"\n### ",start)+1)+1
    assert sha256(raw[start:end]).hexdigest()=="2bf47a3fbd7cb23f4e652eda7c08f86e090f3f36da203e996e1a4a8020fe58a7"
    print("PASS gate",ref)
inputs={"AGENTS.md","n1/AGENTS.md","CONTRIBUTING.md","COORDINATION.md","NOVEMBER-CONSTRUCTION-PRIORITY.md",
        "AGENT_BRIEFING.md","n1/research/INDEX.md",p+"/check_quartet.py"}
inputs.update("n1/milestones/"+s for s in ("README.md","catalog.md","obstructions.md","workflow.md","ledger.json"))
for doc in here.glob("*.md"):
    note=doc.read_text()
    assert note.count("$")%2==note.count("$$")%2==0
    for href in re.findall(r"\]\(([^)]+)\)",note):
        if href.startswith("https://"):continue
        path=(here/href.split("#",1)[0]).resolve()
        if path.parent==here:
            assert path.is_file(),path
        else:
            inputs.add(path.relative_to(root).as_posix())
for path in sorted(inputs):
    spec=M+":"+path
    val=git("show",spec)
    assert rev(spec)==blob(val)
    print("M",rev(spec),path)
print("PASS main files",len(inputs))
files=git("ls-tree","--full-tree","-r","--name-only",F,"--",*(p+"/"+x for x in ("resolution","independent_strip","independent_resonance","round3_technical_review_dec26.md","round4_technical_review_dec27.md"))).decode().splitlines()
assert len(files)==26 and rev(F+":"+p+"/independent_strip")=="5dd5f06e628b653e51d4ba87bf31f10729cb6d2e"
for f in files:
    assert rev(F+":"+f)==blob(git("show",F+":"+f))
assert rev(F+":"+p+"/check_quartet.py")==rev(M+":"+p+"/check_quartet.py")
print("PASS #937 original files, receipts and Wick test",len(files))
if os.getenv("R5_ARCHIVE"):
    source=Path(os.environ["R5_ARCHIVE"])
    assert sha256(source.read_bytes()).hexdigest()=="7d72145810a5e43ee468aefbda6504c33408e57055c438b6c802994fc2ea875f"
    with tarfile.open(source) as data:
        hashes={m.name:blob(data.extractfile(m).read()) for m in data if m.isfile()}
    assert hashes=={p+"/relative_shift/"+k:v for k,v in {
        "README.md":"d5d418175aa2190e3068a906b3a08746c6b7a98a",
        "RelativeShift.lean":"80ce63a5150b055e94b991d37fae699acdd96c36",
        "check_shift.py":"d4fd88190adae1bd39b12c2f3c8073af3e330a78",
        "replay.sh":"67139156c9aa481fd7d92481e16c5fb07194ad93",
        "verify_inputs.py":"764e3ea82124a837134c13a63a89ec6e3ad76064"}.items()}
    print("PASS R5 exact archive and five blobs")
else:
    print("R5 comparison skipped, supply R5_ARCHIVE to compare the separate packet")
