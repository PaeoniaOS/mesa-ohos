#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Render parameterized Meson cross-file templates for OpenHarmony builds."""

from __future__ import annotations

import argparse
import ast
import configparser
import os
import re
import sys
from collections.abc import Mapping
from pathlib import Path

PLACEHOLDER_RE = re.compile(r"@([A-Z][A-Z0-9_]*)@")
UNSAFE_VALUE_CHARS = frozenset({"'", "\n", "\r", "\x00"})


class CrossFileError(ValueError):
    """Raised when a cross-file template cannot be safely rendered or parsed."""


def extract_placeholders(template_text: str) -> list[str]:
    """Return sorted unique placeholder names found in a cross-file template."""
    return sorted(set(PLACEHOLDER_RE.findall(template_text)))


def _validate_value(name: str, value: str) -> str:
    if not value:
        raise CrossFileError(f"Empty value supplied for placeholder @{name}@")
    if any(ch in UNSAFE_VALUE_CHARS or ord(ch) < 0x20 for ch in value):
        raise CrossFileError(f"Unsafe character in value for placeholder @{name}@")
    return value


def _validate_meson_ini(rendered: str) -> None:
    """Validate Meson cross-file syntax (sections may contain spaces, values are Python-like literals)."""
    parser = configparser.ConfigParser(interpolation=None, delimiters=("=",))
    parser.optionxform = str  # preserve case-sensitive keys
    try:
        parser.read_string(rendered)
    except configparser.Error as exc:
        raise CrossFileError(f"Rendered cross-file failed INI parse: {exc}") from exc
    if not parser.sections():
        raise CrossFileError("Rendered cross-file contains no INI sections")
    for section in parser.sections():
        for key, raw_val in parser.items(section):
            val = raw_val.strip()
            # Meson accepts lowercase true/false alongside Python literals.
            norm_val = "True" if val == "true" else "False" if val == "false" else val
            try:
                ast.literal_eval(norm_val)
            except (SyntaxError, ValueError) as exc:
                raise CrossFileError(
                    f"Invalid literal value for [{section}] {key}: {val!r}"
                ) from exc


def render_template(template_text: str, values: Mapping[str, str]) -> str:
    """Substitute all @KEY@ placeholders strictly and validate Meson cross-file syntax."""
    required = extract_placeholders(template_text)
    missing = [name for name in required if name not in values or not values[name]]
    if missing:
        raise CrossFileError("Missing required placeholders: " + ", ".join(missing))

    sanitized = {name: _validate_value(name, values[name]) for name in required}

    def _replace(match: re.Match[str]) -> str:
        return sanitized[match.group(1)]

    rendered = PLACEHOLDER_RE.sub(_replace, template_text)
    leftover = extract_placeholders(rendered)
    if leftover:
        raise CrossFileError("Unresolved placeholders remain: " + ", ".join(leftover))

    _validate_meson_ini(rendered)
    return rendered


def _parse_kv_pairs(items: list[str]) -> dict[str, str]:
    parsed: dict[str, str] = {}
    for item in items:
        if "=" not in item:
            raise CrossFileError(f"Expected KEY=VALUE for --set, got: {item!r}")
        key, val = item.split("=", 1)
        key = key.strip()
        if not re.fullmatch(r"[A-Z][A-Z0-9_]*", key):
            raise CrossFileError(f"Invalid placeholder key: {key!r}")
        parsed[key] = val
    return parsed


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Render a parameterized Meson cross-file template."
    )
    parser.add_argument("--template", type=Path, required=True, help="Template .ini path")
    parser.add_argument("--output", type=Path, default=None, help="Output .ini path (stdout if omitted)")
    parser.add_argument(
        "--set",
        dest="assignments",
        action="append",
        default=[],
        metavar="KEY=VALUE",
        help="Override placeholder value (repeatable; takes precedence over environment)",
    )
    parser.add_argument(
        "--list-placeholders",
        action="store_true",
        help="List required @PLACEHOLDER@ tokens and exit",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        template_text = args.template.read_text(encoding="utf-8")
        if args.list_placeholders:
            for name in extract_placeholders(template_text):
                print(name)
            return 0
        merged = dict(os.environ)
        merged.update(_parse_kv_pairs(args.assignments))
        rendered = render_template(template_text, merged)
        if args.output is not None:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(rendered, encoding="utf-8")
        else:
            sys.stdout.write(rendered)
    except (OSError, CrossFileError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
