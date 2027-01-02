#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Offline repository verifier for PaeoniaOS/mesa-ohos."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import apply_patches  # noqa: E402
import render_cross_file  # noqa: E402

FORBIDDEN_EXTS = (
    ".so", ".a", ".o", ".ko", ".bin", ".elf", ".fw", ".img", ".erofs",
    ".hap", ".apk", ".ta", ".dtb", ".dtbo", ".pyc", ".pyo", ".key",
    ".pem", ".der", ".p12", ".pfx", ".zip", ".tar", ".gz", ".xz", ".zst",
)
SPDX_TOKEN_RE = re.compile(r"SPDX-License-Identifier:\s*([^\r\n*]+)")
ALLOWED_FILE_SPDX = frozenset({"MIT", "BSD-3-Clause", "GPL-2.0 WITH Linux-syscall-note"})
SEMVER_RE = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+$")
VK_API_RE = re.compile(r"^1\.[0-9]+\.[0-9]+$")
SO_PATH_RE = re.compile(r"\.so(\.[0-9]+)*$")
MD_FENCE_RE = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})")
MD_TABLE_SEP_RE = re.compile(
    r"^[ \t]*\|?[ \t]*:?-{3,}:?[ \t]*(?:\|[ \t]*:?-{3,}:?[ \t]*)+\|?[ \t]*$"
)

# Constructed dynamically so this script does not embed literal forbidden path patterns.
RX_PRIV_KEY = re.compile(r"-----BEGIN (?:[A-Z0-9 ]* )?PRIVATE KEY(?: BLOCK)?-----")
RX_HOST_HOME = re.compile(
    r"(?<![A-Za-z0-9_./-])/" + "home" + r"/(?!runner\b|ubuntu\b|user\b|builder\b|paeoniaos\b)[A-Za-z0-9._-]+/"
)
RX_MAC_HOME = re.compile(
    r"(?<![A-Za-z0-9_./-])/Users/(?!runner\b|user\b|yourname\b)[A-Za-z0-9._-]+/"
)
RX_FORBIDDEN_CHARS = re.compile("[\u00b7\u30fb]")
RX_PRIVATE_TOKEN = re.compile(
    r"\b(?:" + "dij" + "un|" + "xri" + "ng|mali" + "_hybris|paeonia" + "-store|KiLiminal" + "-Lab)\b",
    re.I,
)
RX_TOKEN_LEAK = re.compile(
    r"\b(?:gh[pous]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|glpat-[A-Za-z0-9_-]{20,})\b"
)

RECIPE_REQUIRED_KEYS = (
    "schema_version", "id", "name", "status", "validation_scope",
    "license", "upstream", "build_system", "build_options",
    "patch_series", "expected_artifacts",
)


def _iter_repo_files(root: Path) -> list[Path]:
    out: list[Path] = []
    for dp, dn, fn in os.walk(root):
        dn[:] = sorted(d for d in dn if d not in {".git", "__pycache__", ".build_tmp"})
        for name in sorted(fn):
            out.append(Path(dp) / name)
    return out


def _unescaped_pipes(line: str) -> list[int]:
    positions: list[int] = []
    for idx, ch in enumerate(line):
        if ch != "|":
            continue
        slashes = 0
        k = idx - 1
        while k >= 0 and line[k] == "\\":
            slashes += 1
            k -= 1
        if slashes % 2 == 0:
            positions.append(idx)
    return positions


def _md_cols(line: str) -> int:
    s = line.strip()
    pipes = _unescaped_pipes(s)
    if not pipes:
        return 0
    start = 1 if pipes[0] == 0 else 0
    end = len(pipes) - 1 if pipes[-1] == len(s) - 1 and len(pipes) > start else len(pipes)
    return len(pipes[start:end]) + 1


def _check_md_tables(rel: str, text: str, errors: list[str]) -> None:
    lines = text.splitlines()
    in_fence = False
    fence_char = ""
    fence_len = 0
    i = 0
    while i < len(lines):
        ln = lines[i]
        fm = MD_FENCE_RE.match(ln)
        if fm:
            tok = fm.group(1)
            if not in_fence:
                in_fence, fence_char, fence_len = True, tok[0], len(tok)
            elif tok[0] == fence_char and len(tok) >= fence_len and ln.strip() == tok:
                in_fence = False
            i += 1
            continue
        if in_fence or i + 1 >= len(lines) or not MD_TABLE_SEP_RE.match(lines[i + 1]) or not _unescaped_pipes(ln):
            i += 1
            continue
        exp = _md_cols(lines[i + 1])
        if _md_cols(ln) != exp:
            errors.append(f"md_table_mismatch:{rel}:{i + 1}")
        j = i + 2
        while j < len(lines):
            row = lines[j]
            if not row.strip() or MD_FENCE_RE.match(row) or not _unescaped_pipes(row):
                break
            if _md_cols(row) != exp:
                errors.append(f"md_table_mismatch:{rel}:{j + 1}")
            j += 1
        i = j


def _check_spdx_header(rel: str, text: str, errors: list[str]) -> None:
    head = "\n".join(text.splitlines()[:12])
    match = SPDX_TOKEN_RE.search(head)
    if not match:
        errors.append(f"missing_spdx_header:{rel}")
        return
    expr = match.group(1).split("*/", 1)[0].strip()
    if expr not in ALLOWED_FILE_SPDX:
        errors.append(f"disallowed_spdx:{rel}:{expr}")


def _validate_vulkan_icd(rel: str, data: Any, errors: list[str]) -> None:
    if not isinstance(data, dict):
        errors.append(f"icd_not_object:{rel}")
        return
    if set(data.keys()) != {"file_format_version", "ICD"}:
        errors.append(f"icd_unexpected_keys:{rel}")
        return
    ver = data.get("file_format_version")
    icd = data.get("ICD")
    if not isinstance(ver, str) or not SEMVER_RE.match(ver):
        errors.append(f"icd_bad_format_version:{rel}")
    if not isinstance(icd, dict):
        errors.append(f"icd_section_invalid:{rel}")
        return
    allowed = {"library_path", "api_version", "is_portability_driver", "library_arch"}
    if not set(icd.keys()).issubset(allowed):
        errors.append(f"icd_unexpected_subkeys:{rel}")
    lib = icd.get("library_path")
    api = icd.get("api_version")
    if not isinstance(lib, str) or not SO_PATH_RE.search(lib):
        errors.append(f"icd_bad_library_path:{rel}")
    if isinstance(lib, str) and (RX_HOST_HOME.search(lib) or RX_MAC_HOME.search(lib)):
        errors.append(f"icd_host_path_leak:{rel}")
    if not isinstance(api, str) or not VK_API_RE.match(api):
        errors.append(f"icd_bad_api_version:{rel}")
    arch = icd.get("library_arch")
    if arch is not None and arch not in ("32", "64"):
        errors.append(f"icd_bad_library_arch:{rel}")


def _validate_egl_icd(rel: str, data: Any, errors: list[str]) -> None:
    if not isinstance(data, dict) or set(data.keys()) != {"file_format_version", "ICD"}:
        errors.append(f"egl_icd_invalid:{rel}")
        return
    icd = data.get("ICD")
    if not isinstance(icd, dict) or not isinstance(icd.get("library_path"), str):
        errors.append(f"egl_icd_bad_library:{rel}")
        return
    if not SO_PATH_RE.search(icd["library_path"]):
        errors.append(f"egl_icd_not_so:{rel}")


def _validate_recipe(root: Path, path: Path, errors: list[str]) -> None:
    rel = path.relative_to(root).as_posix()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"recipe_invalid_json:{rel}:{exc}")
        return
    if not isinstance(data, dict):
        errors.append(f"recipe_not_object:{rel}")
        return
    for key in RECIPE_REQUIRED_KEYS:
        if key not in data:
            errors.append(f"recipe_missing_key:{rel}:{key}")
    if data.get("schema_version") != 1:
        errors.append(f"recipe_bad_schema_version:{rel}")
    status = data.get("status")
    if status not in ("tested", "experimental"):
        errors.append(f"recipe_bad_status:{rel}:{status}")
    if data.get("license") not in ("MIT", "BSD-3-Clause"):
        errors.append(f"recipe_bad_license:{rel}")
    upstream = data.get("upstream")
    if not isinstance(upstream, dict) or not all(
        isinstance(upstream.get(k), str) and upstream[k] for k in ("name", "git_url", "version", "base_commit")
    ):
        errors.append(f"recipe_bad_upstream:{rel}")
    if data.get("build_system") not in ("meson", "gn"):
        errors.append(f"recipe_bad_build_system:{rel}")
    if not isinstance(data.get("expected_artifacts"), list) or not data["expected_artifacts"]:
        errors.append(f"recipe_empty_artifacts:{rel}")
    if not isinstance(data.get("build_options"), list) or not data["build_options"]:
        errors.append(f"recipe_empty_options:{rel}")

    for ref_key in ("cross_file", "options_file", "icd_manifest", "license_file"):
        ref_val = data.get(ref_key)
        if ref_val is not None and not (root / ref_val).is_file():
            errors.append(f"recipe_missing_ref:{rel}:{ref_key}:{ref_val}")

    series_list = data.get("patch_series")
    if not isinstance(series_list, list):
        errors.append(f"recipe_bad_patch_series:{rel}")
    else:
        if status == "tested" and not series_list:
            errors.append(f"recipe_tested_without_patches:{rel}")
        for s_rel in series_list:
            s_path = root / s_rel
            if not s_path.is_file():
                errors.append(f"recipe_missing_series:{rel}:{s_rel}")


def verify_repo(root: Path) -> list[str]:
    """Run all offline verification checks on root and return list of errors."""
    errors: list[str] = []
    if not root.is_dir():
        return [f"root_missing:{root}"]

    for req_file in ("LICENSE", "NOTICE", "LICENSES/MIT.txt", "LICENSES/BSD-3-Clause.txt", "icd/icd.schema.json"):
        if not (root / req_file).is_file():
            errors.append(f"missing_required_file:{req_file}")

    for path in _iter_repo_files(root):
        rel = path.relative_to(root).as_posix()
        low = path.name.lower()
        if path.is_symlink():
            errors.append(f"symlink_forbidden:{rel}")
            continue
        if low.endswith(FORBIDDEN_EXTS) or ".so." in low:
            errors.append(f"forbidden_binary_ext:{rel}")
            continue
        raw = path.read_bytes()
        if b"\x00" in raw:
            errors.append(f"binary_nul_byte:{rel}")
            continue
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            errors.append(f"non_utf8_file:{rel}")
            continue

        if RX_PRIV_KEY.search(text):
            errors.append(f"private_key_leak:{rel}")
        if RX_TOKEN_LEAK.search(text):
            errors.append(f"token_leak:{rel}")
        if RX_HOST_HOME.search(text) or RX_MAC_HOME.search(text):
            errors.append(f"host_home_path_leak:{rel}")
        if RX_FORBIDDEN_CHARS.search(text):
            errors.append(f"forbidden_middle_dot:{rel}")
        if RX_PRIVATE_TOKEN.search(text):
            errors.append(f"private_identifier_leak:{rel}")

        if low.endswith((".py", ".h", ".ini")):
            _check_spdx_header(rel, text, errors)
        if low.endswith(".md"):
            _check_md_tables(rel, text, errors)
        if low.endswith(".patch"):
            try:
                apply_patches.validate_patch_file(path)
            except apply_patches.PatchValidationError as exc:
                errors.append(f"patch_invalid:{rel}:{exc}")
        if path.name == "series":
            rel_base = root if rel == "wsi-ohos/patches/series" else path.parent
            try:
                apply_patches.validate_series(path, relative_to=rel_base)
            except apply_patches.PatchValidationError as exc:
                errors.append(f"series_invalid:{rel}:{exc}")
        if path.name == "recipe.json":
            _validate_recipe(root, path, errors)
        if rel.startswith("icd/") and low.endswith(".json") and path.name != "icd.schema.json":
            try:
                data = json.loads(text)
            except json.JSONDecodeError as exc:
                errors.append(f"icd_invalid_json:{rel}:{exc}")
                continue
            if "_icd" in low:
                _validate_vulkan_icd(rel, data, errors)
            elif "egl" in low:
                _validate_egl_icd(rel, data, errors)

    cross_dir = root / "scripts" / "cross"
    if cross_dir.is_dir():
        for ini in sorted(cross_dir.glob("*.ini")):
            rel = ini.relative_to(root).as_posix()
            try:
                tmpl = ini.read_text(encoding="utf-8")
                keys = render_cross_file.extract_placeholders(tmpl)
                if not keys:
                    errors.append(f"cross_file_no_placeholders:{rel}")
                    continue
                sample_vals = {k: f"/opt/ohos-ci/{k.lower()}" for k in keys}
                render_cross_file.render_template(tmpl, sample_vals)
            except (OSError, render_cross_file.CrossFileError) as exc:
                errors.append(f"cross_file_render_failed:{rel}:{exc}")

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify PaeoniaOS/mesa-ohos repository integrity offline.")
    parser.add_argument("--root", type=Path, default=Path("."), help="Repository root directory")
    args = parser.parse_args(argv)
    errors = verify_repo(args.root.resolve())
    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    print("MESA_OHOS_VERIFY=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
