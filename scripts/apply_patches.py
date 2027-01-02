#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Offline unified-diff validator and series patch helper for mesa-ohos."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

HUNK_HEADER_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")
GIT_FOOTER_VER_RE = re.compile(r"^\d+\.\d+")
ALLOWED_PATCH_LICENSES = frozenset({
    "MIT",
    "BSD-3-Clause",
    "GPL-2.0 WITH Linux-syscall-note",
    "MIT AND GPL-2.0 WITH Linux-syscall-note",
})
LICENSE_LINE_RE = re.compile(r"^License:\s*(.+?)\s*$")
SPDX_RE = re.compile(r"SPDX-License-Identifier:\s*([^\r\n*]+)")


class PatchValidationError(ValueError):
    """Raised when a patch series or unified diff fails structural validation."""


@dataclass(frozen=True)
class PatchStats:
    path: Path
    files_touched: int
    hunks: int
    license_tag: str


def _safe_resolve_under(base_dir: Path, rel_entry: str) -> Path:
    if not rel_entry or rel_entry.startswith(("/", "~")) or "\\" in rel_entry or "\x00" in rel_entry:
        raise PatchValidationError(f"Unsafe patch entry path: {rel_entry!r}")
    parts = Path(rel_entry).parts
    if not parts or any(part in ("", ".", "..") for part in parts):
        raise PatchValidationError(f"Path traversal rejected in series entry: {rel_entry!r}")
    cur = base_dir
    for part in parts:
        cur = cur / part
        if cur.is_symlink():
            raise PatchValidationError(f"Symlink rejected in patch path: {rel_entry!r}")
    resolved = cur.resolve()
    base_resolved = base_dir.resolve()
    try:
        resolved.relative_to(base_resolved)
    except ValueError as exc:
        raise PatchValidationError(f"Patch entry escapes root: {rel_entry!r}") from exc
    if not resolved.is_file():
        raise PatchValidationError(f"Patch file does not exist: {rel_entry}")
    return resolved


def load_series_entries(series_path: Path) -> list[str]:
    """Read non-empty, non-comment entries from a patch series file."""
    if not series_path.is_file() or series_path.is_symlink():
        raise PatchValidationError(f"Invalid series file: {series_path}")
    entries: list[str] = []
    for raw in series_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        entries.append(line)
    if not entries:
        raise PatchValidationError(f"Series file contains no patch entries: {series_path}")
    return entries


def _extract_preamble_license(lines: list[str]) -> str:
    for ln in lines:
        if ln.startswith(("diff --git ", "--- ")):
            break
        match = LICENSE_LINE_RE.match(ln)
        if match:
            return match.group(1).strip()
    return ""


def _validate_spdx_lines(path: Path, lines: list[str], preamble_lic: str) -> str:
    lic = preamble_lic
    if lic and lic not in ALLOWED_PATCH_LICENSES:
        raise PatchValidationError(f"{path}: disallowed License header {lic!r}")
    for idx, ln in enumerate(lines, 1):
        match = SPDX_RE.search(ln)
        if not match:
            continue
        expr = match.group(1).split("*/", 1)[0].strip()
        if expr not in {"MIT", "BSD-3-Clause", "GPL-2.0 WITH Linux-syscall-note"}:
            raise PatchValidationError(f"{path}:{idx}: disallowed SPDX tag {expr!r}")
        if not lic:
            lic = expr
    if not lic:
        raise PatchValidationError(f"{path}: missing License preamble or SPDX-License-Identifier tag")
    return lic


def _consume_hunk(path: Path, lines: list[str], start_idx: int) -> int:
    header = lines[start_idx]
    match = HUNK_HEADER_RE.match(header)
    if not match:
        raise PatchValidationError(f"{path}:{start_idx + 1}: malformed hunk header: {header!r}")
    exp_old = int(match.group(2)) if match.group(2) is not None else 1
    exp_new = int(match.group(4)) if match.group(4) is not None else 1
    got_old = 0
    got_new = 0
    idx = start_idx + 1
    while idx < len(lines):
        hl = lines[idx]
        if hl.startswith(("diff --git ", "@@ ")):
            break
        if hl == "-- " and got_old == exp_old and got_new == exp_new:
            break
        if hl.startswith("\\ "):
            idx += 1
            continue
        if hl.startswith(" "):
            got_old += 1
            got_new += 1
        elif hl.startswith("-"):
            got_old += 1
        elif hl.startswith("+"):
            got_new += 1
        elif hl == "":
            if got_old < exp_old and got_new < exp_new:
                got_old += 1
                got_new += 1
            else:
                break
        else:
            raise PatchValidationError(
                f"{path}:{idx + 1}: unexpected unified diff line prefix: {hl[:40]!r}"
            )
        idx += 1
    if got_old != exp_old or got_new != exp_new:
        raise PatchValidationError(
            f"{path}:{start_idx + 1}: hunk count mismatch: expected (-{exp_old}, +{exp_new}), "
            f"got (-{got_old}, +{got_new})"
        )
    return idx


def validate_patch_file(patch_path: Path) -> PatchStats:
    """Validate unified diff structure, hunk line counts, and license header."""
    try:
        raw = patch_path.read_bytes()
    except OSError as exc:
        raise PatchValidationError(f"Unable to read {patch_path}: {exc}") from exc
    if b"\x00" in raw:
        raise PatchValidationError(f"{patch_path}: binary NUL byte detected")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise PatchValidationError(f"{patch_path}: non-UTF-8 content") from exc

    lines = text.splitlines()
    lic = _validate_spdx_lines(patch_path, lines, _extract_preamble_license(lines))

    files_touched = 0
    hunks = 0
    in_diff = False
    idx = 0
    while idx < len(lines):
        ln = lines[idx]
        if ln == "-- " and idx + 1 < len(lines) and GIT_FOOTER_VER_RE.match(lines[idx + 1]):
            break
        if ln.startswith("diff --git "):
            files_touched += 1
            in_diff = True
            idx += 1
            continue
        if in_diff and ln.startswith("@@ "):
            idx = _consume_hunk(patch_path, lines, idx)
            hunks += 1
            continue
        idx += 1

    if files_touched == 0 or hunks == 0:
        raise PatchValidationError(
            f"{patch_path}: incomplete unified diff (files={files_touched}, hunks={hunks})"
        )
    return PatchStats(path=patch_path, files_touched=files_touched, hunks=hunks, license_tag=lic)


def validate_series(series_path: Path, *, relative_to: Path | None = None) -> list[PatchStats]:
    """Resolve and validate every patch listed in a series manifest."""
    base_dir = relative_to if relative_to is not None else series_path.parent
    results: list[PatchStats] = []
    for entry in load_series_entries(series_path):
        patch_path = _safe_resolve_under(base_dir, entry)
        results.append(validate_patch_file(patch_path))
    return results


def _run_git_apply(target_dir: Path, patches: list[PatchStats], *, check_only: bool) -> None:
    for item in patches:
        cmd = ["git", "-C", str(target_dir), "apply"]
        if check_only:
            cmd.append("--check")
        cmd.append(str(item.path))
        proc = subprocess.run(cmd, capture_output=True, text=True)
        if proc.returncode != 0:
            raise PatchValidationError(
                f"git apply failed for {item.path.name}: {proc.stderr.strip()}"
            )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate unified-diff patch series offline and optionally check/apply to a source tree."
    )
    parser.add_argument("--series", type=Path, required=True, help="Path to series file")
    parser.add_argument(
        "--relative-to",
        type=Path,
        default=None,
        help="Base directory for resolving series entries (defaults to series parent)",
    )
    parser.add_argument("--target-dir", type=Path, default=None, help="Optional git source tree to run git apply")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate patches offline (and use --check when --target-dir is provided)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        stats = validate_series(args.series, relative_to=args.relative_to)
        if args.target_dir is not None:
            _run_git_apply(args.target_dir, stats, check_only=bool(args.dry_run))
    except PatchValidationError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    total_hunks = sum(s.hunks for s in stats)
    mode = "dry-run" if args.dry_run or args.target_dir is None else "applied"
    print(f"PATCH_SERIES_OK ({mode}, patches={len(stats)}, hunks={total_hunks})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
