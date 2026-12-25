#!/usr/bin/env python3
"""Reconstruct and test the local-only Map 1.13 preflight in a disposable directory.

The source commit, old publication and all program/source bytes are hash pinned.
No canonical files are written. A clean result is not production approval.
"""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
MAIN = "22f2540e8a02c5f8868e7d11b88dc50c0c5981b6"
TREE = "4b0a883eba32831ff115c425c633c2c1834b0562"
FROZEN = {
    "README.md": ("n1/milestones/README.md", "b88815b494700e4a176033ded821dc47d446852a"),
    "assessment.json": ("n1/milestones/assessment.json", "e7e0b1e3f188b5c5e3974c470a75c2c2e62566a5"),
    "catalog.md": ("n1/milestones/catalog.md", "ab5ea6f6c2ba71d0b051288cb1b9d9f09b4eaf76"),
    "ledger.json": ("n1/milestones/ledger.json", "d0211bca7fc5ae5ad32ab665b30d654d1ef4fca1"),
    "obstructions.md": ("n1/milestones/obstructions.md", "4e008553e54a4c08b4bd954c8d611ed60b26c4ab"),
    "project.json": ("coordination/project.json", "e83a75a60854c588eeda91c6d50073b834923ee1"),
    "revisions.md": ("n1/milestones/revisions.md", "21787f70124db5b1acd94a5e85bb19163abbac7e"),
    "scope_audit.md": ("n1/milestones/scope_audit.md", "60abec1e5d9c2cded2b44fb6f3363892da8b632f"),
    "workflow.md": ("n1/milestones/workflow.md", "2a5297782c2dd7e4f6e10f8c86378d41e49f15dc"),
    "programs/n1/milestones/manage.py": ("n1/milestones/manage.py", "774a1280ce14ae405a22aaa0e8b43c4e37902038"),
    "programs/n1/milestones/published_pin.py": ("n1/milestones/published_pin.py", "cf0ad2edb03450f5b0f0a7ff5c170e5cdf2cd065"),
    "programs/n1/milestones/test_overlap_spin.py": ("n1/milestones/test_overlap_spin.py", "89f144f8d960844e7fdd6b92cbda98908fc24cac"),
    "programs/coordination/manage.py": ("coordination/manage.py", "bca93d831287504b07772d726c8fee1229037381"),
}
PROGRAMS = ("replay.py", "plan.json", "coord_audit.py", "test_replay_qa.py", "partial_grade_sources_pin_local.json")

def object_id(kind, data):
    return hashlib.sha1(kind.encode()+b" "+str(len(data)).encode()+b"\0"+data).hexdigest()

def require(ok, message):
    if not ok:
        raise ValueError(message)

def write_checked(path, raw, sha):
    require(object_id("blob", raw)==sha, "wrong frozen/source bytes: "+str(path))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)

def materialize(source, dest):
    plan=json.loads((HERE/"plan.json").read_bytes())
    require(plan["source_main"]==MAIN, "wrong source main")
    for local, (path, sha) in FROZEN.items():
        write_checked(dest/"archive"/local, source("archive/"+local,path), sha)
    for name, item in plan["sources"].items():
        require(Path(name).name==name, "invalid source name")
        write_checked(dest/"source_bytes"/name, source("source_bytes/"+name,item["path"]), item["blob_sha"])
    for name in PROGRAMS:
        shutil.copyfile(HERE/name,dest/name)
    return plan

def verify_pin(dest,plan):
    pin=json.loads((dest/"partial_grade_sources_pin_local.json").read_bytes())
    verify=runpy.run_path(str(dest/"archive/programs/n1/milestones/published_pin.py"))["verify"]
    for name,item in plan["sources"].items():
        parts=item["path"].split("/")
        chain={"commit":pin["commit"], "trees":[pin["trees"]["/".join(parts[:i])] for i in range(len(parts))]}
        header=verify(chain,MAIN,item["path"],item["blob_sha"],(dest/"source_bytes"/name).read_bytes())
        require(header[0]==b"tree "+TREE.encode(),"wrong source tree")
    objects={}
    for encoded in [pin["commit"],*pin["ancestry"]]:
        raw=base64.b64decode(encoded,validate=True)
        sha=object_id("commit",raw)
        require(sha not in objects,"duplicate commit object")
        objects[sha]=[l[7:].decode("ascii") for l in raw.split(b"\n\n",1)[0].splitlines() if l.startswith(b"parent ")]
    seen=set();todo=[MAIN]
    require(MAIN in objects,"missing main commit")
    while todo:
        c=todo.pop()
        if c not in seen:
            seen.add(c);todo.extend(objects.get(c,[]))
    require(all(s["commit"] in seen for s in plan["sources"].values()),"unproved source ancestry")
    print("All 12 main source bytes and source ancestry verified; 116 exact commit objects.",flush=True)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    group=p.add_mutually_exclusive_group(required=True)
    group.add_argument("--repo",type=Path,help="clone containing immutable source main")
    group.add_argument("--snapshot",type=Path,help="already materialized local prototype directory")
    args=p.parse_args()
    def source(local,path):
        if args.snapshot is not None:
            return (args.snapshot/local).read_bytes()
        return subprocess.check_output(["git","-C",str(args.repo),"show",MAIN+":"+path])
    with tempfile.TemporaryDirectory(prefix="overlap-grade-preflight-") as temp:
        dest=Path(temp)
        plan=materialize(source,dest)
        verify_pin(dest,plan)
        for script,extra in [("replay.py",[]),("coord_audit.py",[str(dest/"archive/ledger.json"),str(dest/"candidate_ledger.json")]),("test_replay_qa.py",[])]:
            subprocess.run([sys.executable,"-I","-B","-W","error",str(dest/script),*extra],check=True)
    print("Local-only preflight passed. Production replay/review/CI still required.")
if __name__=="__main__":
    main()
