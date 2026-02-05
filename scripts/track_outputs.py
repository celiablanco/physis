#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import os
import shlex
import subprocess
import time
from pathlib import Path
from typing import Dict, Tuple


def hash_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def snapshot(results_dir: Path) -> Dict[str, Tuple[float, int, str]]:
    data: Dict[str, Tuple[float, int, str]] = {}
    if not results_dir.exists():
        return data
    for p in results_dir.rglob("*"):
        if p.is_file():
            stat = p.stat()
            data[str(p)] = (stat.st_mtime, stat.st_size, hash_file(p))
    return data


def diff(before: Dict[str, Tuple[float, int, str]], after: Dict[str, Tuple[float, int, str]]):
    created = []
    modified = []
    deleted = []

    before_keys = set(before.keys())
    after_keys = set(after.keys())

    for k in sorted(after_keys - before_keys):
        created.append(k)

    for k in sorted(before_keys - after_keys):
        deleted.append(k)

    for k in sorted(before_keys & after_keys):
        if before[k][2] != after[k][2]:
            modified.append(k)

    return created, modified, deleted


def run_command(cmd: str) -> int:
    print(f"Running: {cmd}")
    proc = subprocess.run(cmd, shell=True)
    return proc.returncode


def main() -> int:
    parser = argparse.ArgumentParser(description="Track files created/modified in results/ during a run")
    parser.add_argument("--cmd", required=True, help="Command to run (quoted)")
    parser.add_argument("--results", default="results", help="Results directory")
    args = parser.parse_args()

    results_dir = Path(args.results)
    before = snapshot(results_dir)
    start = time.time()

    code = run_command(args.cmd)

    end = time.time()
    after = snapshot(results_dir)

    created, modified, deleted = diff(before, after)

    print("\n=== Results Summary ===")
    print(f"Duration: {end - start:.2f}s")
    print(f"Exit code: {code}")

    if created:
        print("\nCreated:")
        for k in created:
            print(f"  {k}")
    if modified:
        print("\nModified:")
        for k in modified:
            print(f"  {k}")
    if deleted:
        print("\nDeleted:")
        for k in deleted:
            print(f"  {k}")

    if not created and not modified and not deleted:
        print("\nNo changes detected in results/.")

    return code


if __name__ == "__main__":
    raise SystemExit(main())
