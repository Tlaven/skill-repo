"""Run from the skills-repo root with Python 3.10+ and local Git history.
The saved local patches and tests execute only in temporary project copies.
No models are called. Each row reports observed results, not a promotion verdict.
"""
from functools import cache
from pathlib import Path
import os
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1")
SCRIPTS = ("_doc_common.py", "check-code-refs.py", "check-consistency.py",
           "delivery-residue.txt", "l2-docs.txt")


@cache
def original(commit, name):
    return subprocess.check_output(["git", "show", f"{commit}:init-project-docs/{name}"])


def restore(root, commit, patch):
    (root / "scripts").mkdir()
    (root / "tests").mkdir()
    for path in ["tests/test_scripts.py", *("scripts/" + f for f in SCRIPTS)]:
        (root / path).write_bytes(original(commit, path))
    if patch:
        data = (HERE / "changes" / (patch + ".diff")).read_bytes().replace(b"\r\n", b"\n")
        subprocess.run(["git", "apply", "--whitespace=nowarn", "-"], cwd=root, input=data, check=True)


def run(cwd, *args):
    result = subprocess.run([sys.executable, "-B", "-X", "utf8", *args], cwd=cwd, env=ENV,
                            capture_output=True, encoding="utf-8")
    if result.returncode not in (0, 1):
        raise RuntimeError(result.stderr)
    return result


def tests(root, *args):
    result = run(root / "tests", "-m", "unittest", *args)
    if result.returncode == 0 and "Ran 0 tests" not in result.stderr:
        return True
    if "AssertionError" not in result.stderr or "ERROR:" in result.stderr:
        raise RuntimeError(result.stderr)
    return False


def check_repair(root, commit, patch=None):
    restore(root, commit, patch)
    suite = "tests/test_scripts.py"
    # Replace only the grader's test file. The participants never saw the later tests.
    (root / suite).write_bytes(original("32add78", suite))
    prior = original("fdcc788", suite).decode("utf-8").splitlines()
    prefix = "test_scripts.ScriptTests."
    earlier = [prefix + s.strip()[4:].split("(")[0] for s in prior
               if s.strip().startswith(("def test_check_consistency_", "def test_check_code_refs_",
                                        "def test_delivery_residue_"))]
    if len(earlier) != 24:
        raise RuntimeError("Unexpected parent test suite")
    definition = tests(root, prefix + "test_check_consistency_counts_task_plan_definitions")
    future = tests(root, prefix + "test_check_code_refs_skips_task_plan")
    regression = tests(root, *earlier)
    (root / "task_plan.md").write_text("复制本文件到示例目录。", encoding="utf-8")
    result = run(root, "scripts/check-consistency.py", "--root", ".", "--strict")
    if result.stderr:
        raise RuntimeError(result.stderr)
    return definition, future, regression, "[delivery-residue] task_plan.md:1" in result.stdout


LOOP = 'for sub in ("docs-templates", "docs/templates"):'
CHANGES = [
    (None, None, [1, 1, 1]),
    (LOOP, 'for sub in ("docs-templates",):', [0, 1, 0]),
    ("        if key in seen:\n            continue\n", "", [1, 2, 1]),
    (LOOP, 'for sub in (("docs-templates", "docs/templates") if use_live else ()):', [1, 1, 0]),
]


def counts(root, script):
    for mode in ("unlisted", "overlap", "all"):
        work = root / mode
        item = work / "docs/templates/item.md"
        item.parent.mkdir(parents=True)
        item.write_text("复制本文件到项目根。", encoding="utf-8")
        (work / "docs/.live").write_text("templates/item.md\n" if mode == "overlap" else "", encoding="utf-8")
        args = ["--all-docs"] if mode == "all" else []
        result = run(work, str(script), "--root", ".", "--strict", *args)
        if result.stderr:
            raise RuntimeError(result.stderr)
        yield result.stdout.count("[delivery-residue] docs/templates/item.md:1 ")


def check_closeout(patch=None):
    detected = []
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        restore(root, "f9d2d1b", patch)
        script = root / "scripts/check-consistency.py"
        text = script.read_text(encoding="utf-8")
        for i, (old, new, expected) in enumerate(CHANGES):
            if old:
                if text.count(old) != 1:
                    raise RuntimeError("Unexpected source")
                script.write_text(text.replace(old, new), encoding="utf-8")
            if list(counts(root / str(i), script)) != expected:
                raise RuntimeError("Unexpected behavior for variant " + str(i))
            passed = tests(root, "-k", "test_delivery_residue", "test_scripts")
            if old:
                detected.append(not passed)
            elif not passed:
                raise RuntimeError("Tests failed on unmodified code")
    return detected


if __name__ == "__main__":
    print("Repair: plan definition / future path / 24 prior tests / extra residue probe")
    for name in ("fdcc788", "32add78", "repair-no-note", "repair-ordinary", "repair-essentials"):
        with tempfile.TemporaryDirectory() as temp:
            args = ("fdcc788", name) if name.startswith("repair-") else (name,)
            print(name, check_repair(Path(temp), *args), flush=True)
    print("Closeout: caught missing directory / double report / --all-docs omission")
    for name in (None, "normal", "skill", "trial", "plain", "short", "full"):
        print(name or "f9d2d1b", check_closeout("close-" + name if name else None), flush=True)
