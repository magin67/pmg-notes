"""Run write-capable checks against a disposable copy, never against the vault."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SKIP = {".git", ".obsidian", ".trash", ".quartz-cache", "__pycache__", "private",
        "templates", ".venv", "node_modules", "sortspec.md"}


def excluded(folder, entries):
    return [s for s in entries if s in SKIP or (Path(folder) / s).is_symlink()
            or getattr(Path(folder) / s, "is_junction", lambda: False)()]


@contextmanager
def temporary_copy(*directories):
    scratch = os.environ.get("PMG_CHECK_TMP")
    if os.name == "nt" and len(scratch or tempfile.gettempdir()) > 68:
        raise RuntimeError("Set PMG_CHECK_TMP to a short writable temporary path outside the vault")
    if scratch and Path(scratch).resolve().is_relative_to(ROOT):
        raise ValueError("PMG_CHECK_TMP must be outside the repository")
    with tempfile.TemporaryDirectory(prefix="pmg-", dir=scratch) as tmp:
        base = Path(tmp)
        for directory in directories:
            shutil.copytree(ROOT / directory, base / directory, ignore=excluded)
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1",
                   MPLBACKEND="Agg", MPLCONFIGDIR=str(base / "plot-cache"))
        env.pop("PYTHONOPTIMIZE", None)
        yield base, env


def math_checks(groups=None, jobs=3):
    with temporary_copy("checks", "pmg-library") as (base, env):
        scripts = sorted(p for p in (base / "checks").glob("*/verify*.py")
                         if groups is None or p.parent.name in groups)
        if not scripts:
            yield "ERROR", "No verify*.py scripts found for this selection"
            return

        def run(script):
            location = script.relative_to(base).as_posix()
            try:
                result = subprocess.run([sys.executable, "-B", "-X", "utf8", location],
                                        cwd=base, env=env, stdout=subprocess.PIPE,
                                        stderr=subprocess.STDOUT, encoding="utf-8",
                                        errors="replace", timeout=600)
            except subprocess.TimeoutExpired:
                return "ERROR", location + " timed out after 600 seconds"
            if result.returncode:
                return "ERROR", location + "\n" + result.stdout[-1400:]
            return "OK", location

        with ThreadPoolExecutor(max_workers=jobs) as pool:
            yield from pool.map(run, scripts)


@contextmanager
def built_site():
    """Use installed modules, with all generated Quartz files in a temporary directory."""
    if not (ROOT / "node_modules").is_dir():
        raise RuntimeError("Quartz modules are missing. Run npm ci in the repository first.")
    with temporary_copy("quartz", "pmg-library") as (base, env):
        for name in ("package.json", "tsconfig.json", "quartz.config.yaml",
                     "quartz.config.default.yaml", ".gitignore", "globals.d.ts", "quartz.ts"):
            shutil.copyfile(ROOT / name, base / name)
        node = shutil.which("node")
        if not node:
            raise RuntimeError("Install Node.js 22 or later to build the site")
        # A Windows junction needs no developer mode. It is removed before temp cleanup.
        modules = base / "node_modules"
        subprocess.run([node, "-e", "require('fs').symlinkSync(process.argv[1], "
                        "'node_modules', process.platform==='win32'?'junction':'dir')",
                        str(ROOT / "node_modules")], cwd=base, check=True)
        try:
            proc = subprocess.run([node, "--no-deprecation", "quartz/bootstrap-cli.mjs",
                                   "build", "-d", "pmg-library", "--concurrency", "3"],
                                  cwd=base, env=env, stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT, encoding="utf-8",
                                  errors="replace", timeout=600)
            if proc.returncode or not (base / "public/index.html").is_file():
                raise RuntimeError("Quartz build failed\n" + proc.stdout[-2000:])
            yield base / "public"
        finally:
            if os.name == "nt":
                modules.rmdir()
            else:
                modules.unlink()
