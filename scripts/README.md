**English** | [简体中文](README.zh-CN.md)

# Cross-Build & Verification Scripts (`scripts/`)

All scripts are `MIT`-licensed, PEP 420 compatible, and safe under `python3 -O -B` (zero bare `assert` statements).

| Path | Purpose |
| :--- | :--- |
| [`cross/aarch64-linux-ohos-clang.ini`](cross/aarch64-linux-ohos-clang.ini) | Parameterized Meson cross-file template for Mesa 27.0 + Rust Kraid (`BTI`/`PAC`/`emulated-tls`, prefix maps). |
| [`cross/aarch64-linux-ohos-ndk.ini`](cross/aarch64-linux-ohos-ndk.ini) | Minimal C/C++-only Meson cross-file template for OpenHarmony NDK builds. |
| [`render_cross_file.py`](render_cross_file.py) | Substitutes `@PLACEHOLDER@` tokens from env/CLI flags, rejects unsafe chars or unresolved tokens, and validates Meson INI/literal syntax. |
| [`apply_patches.py`](apply_patches.py) | Offline unified-diff and `series` validator with `--dry-run` and optional `git apply --check` support. |
| [`verify_mesa_ohos.py`](verify_mesa_ohos.py) | Full-repo offline verifier covering binaries, path leaks, middle dots, SPDX headers, ICD JSON, unified `recipe.json` schema, patches, Markdown tables, and cross-file rendering. |
