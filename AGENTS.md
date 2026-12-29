# AGENTS.md - PaeoniaOS/mesa-ohos

## 1. Identity & Real Status
- **Status: RFC / Directory Scaffold (No Source Code Yet) [SCAFFOLD_ONLY]**
- **Repository**: `PaeoniaOS/mesa-ohos` (planned cross-silicon home for Mesa 3D OpenHarmony WSI patches, open GPU recipes, and Vulkan ICD JSON templates under Route A Pure OSS).
- **Project scope**: PaeoniaOS is **not a standalone OS**; once code lands, this repo holds `MIT`-licensed patches, build recipes, and text manifests only (zero binaries).

## 2. Directory Ownership & Key Symbols
- `wsi-ohos/`: Planned OpenHarmony NativeWindow and DRM-KMS WSI patches (currently bilingual `README*.md` only).
- `turnip/`: Planned Qualcomm Adreno `Turnip` Vulkan and `Freedreno FD5xx` recipes (currently `README*.md` only).
- `panvk/`: Planned Arm Mali `Panfrost` / `PanVK` recipes (currently `README*.md` only).
- `venus/`: Planned VirtIO-GPU `Venus`, `Zink`, and experimental `PowerVR` recipes (currently `README*.md` only).
- `icd/`: Planned pure-text Vulkan ICD JSON and EGL loader templates (currently `README*.md` only).
- `scripts/`: Planned Meson cross-files and offline patch helpers (currently `README*.md` only).
- `.github/workflows/ci.yml`: Shared hygiene gate + Python/Shell syntax checker.

## 3. Clean-Container Verified Commands & CI Boundary
- `python3 -c "import os, py_compile, subprocess; ..."`: Checks syntax of any `.py` and `.sh` files present (currently 0 code files; prints `SYNTAX_CHECK_PASS`).
- **CI verifies**: Reusable org hygiene & DCO 1.1 gate, Markdown table column balance, and `.py`/`.sh` syntax checks.
- **CI does NOT verify**: Mesa 3D compilation, Meson/Ninja builds, Vulkan ICD loading, shader execution, or GPU hardware rendering.

## 4. Hard Invariants
- **DCO 1.1**: Every non-merge commit requires `Signed-off-by:` (`git commit -s`).
- **SPDX firewall**: All future patches, scripts, and manifests must be `MIT`-compatible (`SPDX-License-Identifier: MIT`) to match upstream Mesa 3D; never import `GPL-*` code or proprietary vendor GPU blobs.
- **Cross-repo sync**: Keep `README.md`, `README.zh-CN.md`, `PaeoniaOS/PaeoniaOS/manifests/components.toml`, and `PaeoniaOS/docs` aligned whenever status moves beyond `[SCAFFOLD_ONLY]`.
- **Zero-blob & hygiene**: Zero `.so`/`.bin`/compiled artifacts, zero private-repo clickable 404 URLs, zero personal `/home/<user>/` paths, zero middle dots (`U+00B7`/`U+30FB`).

## 5. Anti-Hallucination & Known Limits
- Do **not** claim compilable Mesa patches, Meson cross-files, or Vulkan ICD JSON files exist in this repository yet.
- Per-SoC vendor GPU wrappers belong in `PaeoniaOS-Devices/*-bsp`, not here; open a Shared Module RFC in `PaeoniaOS/.github` before adding a new driver track.
- Remove the `[SCAFFOLD_ONLY]` banner only after real buildable recipes and host CI build verification land.

## 6. PR Discipline
- Keep PRs in `Draft` until CI hygiene/syntax checks pass and bilingual `README*.md` files are updated.
- Never write bare GitHub user handles or org-team mentions in commits, PR bodies, or docs.
- Preserve Scheme 1 single-maintainer `.github/CODEOWNERS`; never switch it to an org-team entry.
