"""Rebuild the proof of GapOfTheory from source and check it.  Python >= 3.9, Lean 4.19.0.

Run from anywhere in a checkout whose Lake dependencies of n1/research/mass_gap_formal_20261227 are built:

    python3 n1/research/gap_of_theory_20261227/verify.py --jobs 8

The driver copies every project source that GapOfTheory.lean needs (this directory, and the upstream modules pinned in
sources.json of the native point-transfer supplement) to a new empty directory, compiles each with `--trust=0`, and
checks the final statement and its axioms from one more file. No earlier project object is used.
"""
import argparse, concurrent.futures as futures, hashlib, json, os, re, subprocess, sys, tempfile, time
from graphlib import TopologicalSorter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PROJECT = HERE.parent / "mass_gap_formal_20261227"
LOCK = HERE.parent / "mass_gap_h1_native_point_transfer_20261228" / "sources.json"
LOCK_SHA = "174b0e0150d2372ae8469916d970af0264084ab40f5a1b5087694b0c08d6d4cf"
STATEMENT = {"GoT.Defs": "d2638ef024f250ff79caca7730c4ebfb537a1ebbeca669d30977ea5e45cb9465", "GoT.Stmt.Root": "c81ffbce9e56bb094aaafa7ea72a625be9564cdaa58fa501eee2ad3e5ac5c079"}
ENTRY, THEOREM, TYPES = "GapOfTheory", "GoT.gapOfTheory", ("GoT.GapOfTheory", "GoT.Stmt.Root")
OURS = ("GoT", "WardDag", "WardLib", "WardProof", ENTRY)
EXTERNAL = ("Mathlib", "Lean", "Init", "Std", "Batteries", "Aesop", "Qq")
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
BANNED = re.compile(r"\b(sorry|admit|axiom|unsafe|partial|native_decide|opaque|extern|implemented_by|csimp|initialize|"
                    r"builtin_\w+|ofReduceBool|ofReduceNat|run_tac|run_cmd|run_meta|run_elab|by_elab|elab|elab_rules|macro|"
                    r"macro_rules|syntax|declare_syntax_cat|simproc|dsimproc|unif_hint|notation|notation3|infix|infixl|"
                    r"infixr|prefix|postfix|binder_predicate)\b|\bdebug\b|#(?!print axioms\b)[a-z]\w*")
# The one file here with notations and string literals. It is pinned, not scanned; it copies names of newer Mathlib.
PINNED_HERE = {"GoT.Compat": "74ce41a524e5f6137c6ebd1e91eb06ecf84cbd087fb05174d6850076a076e4a8"}


def ensure(ok, message):
    if not ok:
        raise SystemExit("FAIL " + message)


def code(name, text):
    """The text without comments. Exact because strings, characters that open them and quoted names are refused."""
    ensure("/-/" not in text and "/--/" not in text and "/-!/" not in text, f"ambiguous comment in {name}")
    out, i, depth = [], 0, 0
    while i < len(text):
        two = text[i:i + 2]
        if two == "/-":
            depth, i = depth + 1, i + 2
        elif two == "-/" and depth:
            depth, i = depth - 1, i + 2
            out.append(" ")
        elif depth:
            i += 1
        elif two == "--":
            i = text.find("\n", i) if "\n" in text[i:] else len(text)
        else:
            ensure(text[i] not in '"\u00ab', f"string or quoted name in {name}")
            out.append(text[i])
            i += 1
    ensure(depth == 0, f"open comment in {name}")
    return "".join(out)


def sources():
    """Module name -> text, for all project modules the entry needs. Every upstream file must match its pinned hash."""
    lock = LOCK.read_bytes()
    ensure(hashlib.sha256(lock).hexdigest() == LOCK_SHA, "unexpected upstream source lock")
    pinned, texts, deps, todo = json.loads(lock), {}, {}, [ENTRY]
    while todo:
        name = todo.pop()
        if name in texts:
            continue
        ours = name.split(".")[0] in OURS
        ensure(ours or name in pinned, f"unknown module {name}")
        path = HERE.joinpath(*name.split(".")).with_suffix(".lean") if ours else ROOT / pinned[name]["path"]
        data = path.read_bytes()
        sha = hashlib.sha256(data).hexdigest()
        want = {**STATEMENT, **PINNED_HERE}.get(name) if ours else pinned[name]["sha256"]
        ensure(want in (None, sha), f"source mismatch for {name}")
        if ours and name not in PINNED_HERE:
            plain = code(name, data.decode())
            found = BANNED.search(plain)
        else:  # the hash fixes the text; this is a second look only
            plain = re.sub(r"/-.*?-/|--[^\n]*", "", data.decode(), flags=re.S)
            found = re.search(r"\b(sorry|admit|axiom|unsafe|native_decide|opaque)\b", plain)
        ensure(not found, f"unexpected token {found and found.group()} in {name}")
        texts[name] = data
        deps[name] = [m for m in re.findall(r"(?m)^import\s+([\w.]+)", plain) if m.split(".")[0] not in EXTERNAL]
        todo += deps[name]
    for name in STATEMENT:
        ensure(name in texts, f"the statement file {name} is not imported")
    return texts, deps


def run(args, cwd, env=None):
    p = subprocess.run(args, cwd=cwd, env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return p.returncode, p.stdout.strip()


def compiler(lean):
    """The absolute path of the compiler. An elan proxy is resolved by the toolchain file of the formal project."""
    code, prefix = run([lean, "--print-prefix"], PROJECT)
    ensure(code == 0, prefix)
    path = Path(prefix) / "bin" / "lean"
    code, version = run([path, "--version"], HERE)
    ensure(code == 0 and "version 4.19.0," in version, version)
    print(version, flush=True)
    return path


def libraries(given):
    if not given:
        for pkg in json.loads((PROJECT / "lake-manifest.json").read_bytes())["packages"]:
            directory = PROJECT / ".lake/packages" / pkg["name"]
            ensure(run(["git", "rev-parse", "HEAD"], directory) == (0, pkg["rev"]), f"package mismatch for {pkg['name']}")
            given.append(directory / ".lake/build/lib/lean")
    given = [p.resolve() for p in given if p.is_dir()]
    ensure(any((p / "Mathlib.olean").exists() for p in given), "no built Mathlib found")
    for p in given:
        for top in (*OURS, "XuGap", "LocalBounds", "D4Bridge", "MassGapBootstrap", "ChiralRootDescent"):
            ensure(not (p / top).exists() and not (p / (top + ".olean")).exists(), f"project objects in a library: {top}")
    return given


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--jobs", type=int, default=4)
    a.add_argument("--lean", default="lean", help="Lean 4.19.0 executable")
    a.add_argument("--library", action="append", type=Path, default=[],
                   help="build/lib/lean directory of a dependency, repeated; default: the Lake packages of the formal project")
    a.add_argument("--out", type=Path, help="keep sources, objects and reports in this new directory")
    a.add_argument("--sources-only", action="store_true", help="check hashes, imports and tokens; compile nothing")
    a = a.parse_args()
    start = time.monotonic()
    texts, deps = sources()
    own = sum(m.split(".")[0] in OURS for m in texts)
    print(f"Sources verified: {own} modules here, {len(texts) - own} pinned upstream modules.", flush=True)
    if a.sources_only:
        return
    with tempfile.TemporaryDirectory() as scratch:
        stage = Path(scratch)
        if a.out:
            stage = a.out.resolve()
            stage.mkdir()
        lean, libs = compiler(a.lean), libraries(a.library)
        for name, data in texts.items():
            dst = stage.joinpath(*name.split(".")).with_suffix(".lean")
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(data)
        (stage / "reports").mkdir()
        env = {k: v for k, v in os.environ.items() if not k.startswith("LEAN")}
        env.update(LEAN_PATH=os.pathsep.join(map(str, [stage, *libs])), LEAN_NUM_THREADS="1")

        def build(name):
            src = Path(*name.split(".")).with_suffix(".lean")
            code, out = run([lean, "-j1", "--trust=0", "-o", src.with_suffix(".olean"), src], stage, env)
            (stage / "reports" / (name + ".log")).write_text(out + "\n")
            if code or "declaration uses 'sorry'" in out:
                raise RuntimeError(f"{name}\n{out[-3000:]}")
            return out

        graph, tasks, done = TopologicalSorter(deps), {}, 0
        graph.prepare()
        with futures.ThreadPoolExecutor(a.jobs) as pool:
            while graph.is_active():
                for name in graph.get_ready():
                    tasks[pool.submit(build, name)] = name
                for task in futures.wait(tasks, return_when=futures.FIRST_COMPLETED)[0]:
                    name = tasks.pop(task)
                    if task.exception():
                        for t in tasks:
                            t.cancel()
                        raise SystemExit(f"FAIL {task.exception()}")
                    graph.done(name)
                    done += 1
                    if done % 100 == 0 or name.split(".")[0] in OURS:
                        print(done, name, flush=True)
        check = f"import {ENTRY}\n" + "".join(f"example : {t} := {THEOREM}\n" for t in TYPES) + f"#print axioms {THEOREM}\n"
        (stage / "FinalCheck.lean").write_text(check)
        try:
            out = build("FinalCheck")
        except RuntimeError as error:
            raise SystemExit(f"FAIL {error}")
        m = re.fullmatch(rf"'{re.escape(THEOREM)}' depends on axioms: \[([^\]]*)\]", " ".join(out.split()))
        ensure(m and set(m.group(1).split(", ")) <= ALLOWED, f"final check: {out}")
        print(out)
        print(f"PASS {done} modules compiled from source; {THEOREM} : {' and '.join(TYPES)}, no hypothesis; standard axioms only.")
        print(f"Elapsed {time.monotonic() - start:.0f}s")


if __name__ == "__main__":
    main()
