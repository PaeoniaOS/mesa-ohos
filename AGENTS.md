# AGENTS.md - PaeoniaOS/mesa-ohos

## 1. Identity & Real Status
- **Status: Active Patch, Recipe & Manifest Repository (Offline Verified)**
- **Repository**: `PaeoniaOS/mesa-ohos` (cross-silicon home for Mesa 3D OpenHarmony WSI contracts/patches, PanVK/ANGLE-on-PanVK recipes, Meson cross-file templates, pure-text Vulkan ICD manifests, and offline verification tooling under Route A Pure OSS).
- **Project scope**: PaeoniaOS is **not a standalone OS**. This repository holds UTF-8 patches, build recipes, cross-file templates, and pure-text manifests only (zero binaries).

## 2. Directory Ownership & Key Symbols
- `wsi-ohos/`: OpenHarmony NativeWindow / BufferHandle WSI interface contract (`include/vulkan_ohos_ext_contract.h`, `CONTRACT*.md`) and cross-stack patch index (`patches/series`).
- `panvk/`: Mesa 27.0 Panfrost / PanVK / Kraid build recipe (`recipe.json`, `status: "tested"` offline), Meson options (`meson-panvk-ohos.ini`), upstream-clean `MIT` patches (`patches/mr1..mr4`), and isolated local kbase+OHOS backend patch (`patches/local/`).
- `panvk/angle-on-panvk/`: ANGLE-on-PanVK OHOS WSI `BSD-3-Clause` patch series (`patches/0001..0003`) and build recipe (`recipe.json`), nested under `panvk/` to preserve the 6 top-level directories pending any Shared Module RFC.
- `turnip/`: Experimental Qualcomm Adreno `Turnip` / `Freedreno FD5xx` recipe template (`recipe.json`, `status: "experimental"`, zero fabricated patches).
- `venus/`: Experimental VirtIO-GPU `Venus` / `Zink` recipe template (`recipe.json`, `status: "experimental"`, zero fabricated patches) plus `PowerVR` notes.
- `icd/`: Khronos Vulkan ICD JSON manifests (`panfrost_icd.aarch64.json`, `freedreno_icd.aarch64.json`, `lvp_icd.aarch64.json`), JSON Schema (`icd.schema.json`), and GLVND EGL vendor manifest (`50_mesa_ohos_egl.json`).
- `scripts/`: Parameterized Meson cross-file templates (`cross/*.ini`), `render_cross_file.py`, `apply_patches.py`, and `verify_mesa_ohos.py`.
- `tests/`: PEP 420 offline unit & negative boundary test suite (`test_mesa_ohos.py`).
- `LICENSES/` & `NOTICE`: Multi-license inventory (`MIT`, `BSD-3-Clause`, and `GPL-2.0 WITH Linux-syscall-note` for the Mali kbase UAPI header).

## 3. Clean-Container Verified Commands & CI Boundary
- `python3 -O -B scripts/verify_mesa_ohos.py --root .`: Validates zero binaries, zero leaked workstation paths, zero middle dots, SPDX headers, ICD JSON manifests, unified `recipe.json` schema, patch series integrity, Markdown table balance, and cross-file rendering.
- `python3 -O -B scripts/apply_patches.py --series <path> --dry-run`: Offline unified-diff parser and hunk line-count validator.
- `python3 -O -B -m unittest discover -s tests -v`: Runs positive and negative boundary unit tests without assertions stripped failure.
- **CI verifies**: Reusable org hygiene & DCO 1.1 gate, syntax, offline verifier, patch-series structural integrity, and unit tests.
- **CI does NOT verify**: Full upstream Mesa 3D or ANGLE compilation (requires external upstream checkouts and OHOS NDK/musl toolchain), live Vulkan ICD loading, or GPU hardware rendering.

## 4. Hard Invariants
- **DCO 1.1**: Every non-merge commit requires `Signed-off-by:` (`git commit -s`).
- **SPDX & multi-license firewall**: Original scripts, cross-files, recipes, ICDs, `wsi-ohos/`, and `panvk/patches/mr1..mr4` are `MIT`. `panvk/angle-on-panvk/patches/` is `BSD-3-Clause` (`LICENSES/BSD-3-Clause.txt`). `include/drm-uapi/mali_kbase_ioctl.h` inside `panvk/patches/local/` carries upstream `GPL-2.0 WITH Linux-syscall-note` (`LICENSES/GPL-2.0-WITH-Linux-syscall-note.txt`). Never import disallowed copyleft code or proprietary GPU blobs.
- **Zero-blob & hygiene**: Zero `.so`/`.bin`/compiled artifacts, zero private-repo clickable 404 URLs, zero personal workstation home paths, zero internal codenames, zero middle dots (`U+00B7`/`U+30FB`).
- **Cross-repo sync**: Keep `README.md`, `README.zh-CN.md`, `PaeoniaOS/PaeoniaOS/manifests/components.toml`, and `PaeoniaOS/docs` aligned when repository status advances.

## 5. Anti-Hallucination & Known Limits
- Mark `turnip/` and `venus/` honestly as `experimental` recipe templates until validated OHOS patches land.
- Do not claim CI compiles full Mesa 3D or ANGLE binaries or validates live hardware rendering.
- Per-SoC vendor GPU wrappers belong in `PaeoniaOS-Devices/*-bsp`; open a Shared Module RFC in `PaeoniaOS/.github` before adding a new top-level driver track.

## 6. PR Discipline
- Keep PRs in `Draft` until CI hygiene, verifier, and unit tests pass and bilingual `README*.md` files are updated.
- Never write bare GitHub user handles or org-team mentions in commits, PR bodies, or docs.
- Preserve Scheme 1 single-maintainer `.github/CODEOWNERS`.
