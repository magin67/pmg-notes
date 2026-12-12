"""Run source checks, isolated computations and a local Quartz build."""
import argparse
from collections import Counter
from pathlib import Path
import subprocess
import sys

from .execution import ROOT, math_checks, built_site
from .library import Library


def changed(lib, base):
    def git(*args):
        return subprocess.check_output(["git", "--no-optional-locks", *args], cwd=ROOT)

    if not base:
        base = "origin/v5" if subprocess.run(
            ["git", "rev-parse", "--verify", "--quiet", "origin/v5"], cwd=ROOT,
            stdout=subprocess.DEVNULL).returncode == 0 else "HEAD"
    changes = git("diff", "--name-only", "-z", "--no-renames", base, "--", "pmg-library")
    changes += git("ls-files", "-z", "--others", "--exclude-standard", "--", "pmg-library")
    paths = {f.removeprefix("pmg-library/").removesuffix(".md")
             for f in changes.decode("utf-8").split("\0") if f}
    incoming = {n for n, refs in lib.refs.items() if any(t in paths or not t for _, t, _, _ in refs)}
    return (paths | incoming) & lib.pages.keys()


def source_checks(args):
    lib = Library()
    selected = set(lib.pages)
    if args.changed:
        selected &= changed(lib, args.base)
    if args.series:
        series = lib.select_series(args.series)
        if not series:
            raise ValueError(f"No series found for {args.series}")
        selected &= series
    selected |= {lib.mate[n] for n in selected if n in lib.mate}
    modes = {k for k in ("metadata", "links", "terminology", "translation", "navigation")
             if getattr(args, k)}
    if not modes or args.all:
        modes = {"metadata", "links", "terminology", "translation", "navigation"}
    for name in sorted(selected):
        for kind in sorted(modes & {"metadata", "links", "terminology"}):
            getattr(lib, "check_" + kind)(lib.pages[name])
        if "translation" in modes and name.startswith("ru/") and name in lib.mate:
            lib.check_translation(name, args.details)
    if "navigation" in modes:
        lib.check_navigation()
    for level, name, message in lib.issues:
        yield level, f"{name}: {message}"
    n = len(set(lib.mate) & selected) // 2
    refs = sum(len(lib.refs[k]) for k in selected)
    yield "OK", f"Scanned {len(selected)} pages, {n} language pairs, {refs} internal references"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="source, math and temporary Quartz build")
    parser.add_argument("--no-write", action="store_true", help="always in effect for the repository")
    parser.add_argument("--changed", action="store_true", help="changed pages, translations and referrers")
    parser.add_argument("--base", help="Git baseline for --changed (default origin/v5 or HEAD)")
    parser.add_argument("--series", help="map code (A06 or А06), exact navigator name or translation_key")
    for mode in ("metadata", "links", "terminology", "translation", "navigation"):
        parser.add_argument("--" + mode, action="store_true", help="select source check")
    parser.add_argument("--details", action="store_true", help="report even small translation differences")
    parser.add_argument("--math", action="store_true", help="execute trusted verify*.py in a temporary copy")
    parser.add_argument("--jobs", type=int, default=3, help="parallel Python processes")
    parser.add_argument("--render", action="store_true", help="build a temporary site and check HTML")
    parser.add_argument("--site", type=Path, help="check this existing HTML directory instead of building")
    parser.add_argument("--strict", action="store_true", help="exit with status 1 for REVIEW messages too")
    parser.add_argument("--verbose", action="store_true", help="show successful scripts")
    args = parser.parse_args(argv)
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    if args.base and (not args.changed or args.base.startswith("-")):
        parser.error("--base requires --changed and a Git revision")
    if args.render and args.site:
        parser.error("select either --render or --site")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    counts = Counter()

    def report(rows):
        for level, message in rows:
            counts[level] += 1
            if level != "OK" or args.verbose or not message.startswith("checks/"):
                print(level, message, flush=True)

    try:
        report(source_checks(args))
        if args.math or args.all:
            print("Running Python checks in a disposable copy", flush=True)
            before = counts.copy()
            report(math_checks(jobs=args.jobs))
            passed = counts["OK"] - before["OK"]
            print(f"Python checks passed: {passed}/{passed + counts['ERROR'] - before['ERROR']}", flush=True)
        if args.render or args.site or args.all:
            from .site import check_site
            if args.site:
                report(check_site(args.site))
            else:
                print("Building a temporary site", flush=True)
                with built_site() as public:
                    report(check_site(public))
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError, ImportError) as exc:
        print("ERROR", str(exc)[:2400], file=sys.stderr)
        return 2
    print(f"Errors {counts['ERROR']}, review {counts['REVIEW']}")
    return int(bool(counts["ERROR"] or (args.strict and counts["REVIEW"])))


if __name__ == "__main__":
    sys.exit(main())
