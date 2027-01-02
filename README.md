**English** | [简体中文](README.zh-CN.md)

<p align="center">
  <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-icon.svg" width="68" height="68" alt="PaeoniaOS Emblem" />
</p>

<h1 align="center">PaeoniaOS/mesa-ohos</h1>

<p align="center">
  Cross-silicon Mesa 3D OpenHarmony WSI patches, open GPU recipes, and Vulkan ICD templates
</p>

<p align="center">
  <a href="https://github.com/PaeoniaOS/mesa-ohos/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/PaeoniaOS/mesa-ohos/actions/workflows/ci.yml/badge.svg" /></a>
  <img alt="Status: Active (Offline Verified)" src="https://img.shields.io/badge/Status-Active%20(Offline%20Verified)-23644C" />
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-23644C" /></a>
  <a href="https://paeoniaos.com/architecture/graphics-and-sidecar"><img alt="Docs" src="https://img.shields.io/badge/Docs-paeoniaos.com-D62846" /></a>
</p>

<p align="center">
  <a href="https://paeoniaos.com/architecture/graphics-and-sidecar">Graphics Stack</a> |
  <a href="https://github.com/PaeoniaOS/core">Core Runtime</a> |
  <a href="https://github.com/PaeoniaOS/PaeoniaOS">Hub Repo</a> |
  <a href="https://github.com/PaeoniaOS-Devices">PaeoniaOS-Devices</a>
</p>

> [!NOTE]
> PaeoniaOS is **not a standalone operating system** or distribution. This repository ships **pure-text UTF-8 assets only** (zero binaries): sanitized OpenHarmony WSI contracts and patches, Mesa 27.0 PanVK and ANGLE-on-PanVK build recipes, parameterized Meson cross-file templates, Khronos Vulkan ICD JSON manifests, and offline verification tests for **Route A (Pure OSS)** graphics. See [`NOTICE`](NOTICE) and [`PaeoniaOS/.github/LEGAL.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md).

> [!IMPORTANT]
> **Verification boundary.** CI runs repository hygiene, DCO 1.1, SPDX header checks, ICD JSON and recipe schema validation, unified-diff patch-series checks, cross-file rendering smoke tests, and unit tests under `python3 -O -B`. **Full Mesa 3D / ANGLE compilation and GPU hardware rendering are not executed in CI** and require supplying external upstream checkouts plus an OpenHarmony NDK/musl toolchain.

## Role in the Core Runtime Stack

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/core-runtime-stack-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/core-runtime-stack-light.svg" />
    <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/core-runtime-stack-light.svg" alt="PaeoniaOS Core Runtime Stack and Mesa 3D Graphics Path" width="100%" />
  </picture>
</p>

## Directory Layout & Status

| Directory | Status | Scope |
| :--- | :--- | :--- |
| [`wsi-ohos/`](wsi-ohos/) | Active | OpenHarmony NativeWindow / BufferHandle ABI contract, `vulkan_ohos_ext_contract.h`, AFBC/sync fence notes, and cross-stack patch index. |
| [`panvk/`](panvk/) | Tested (offline) | Mesa 27.0 PanVK recipe, `mr1..mr4` upstream-clean `MIT` patches, isolated local kbase+OHOS backend patch, and nested [`angle-on-panvk/`](panvk/angle-on-panvk/) (`BSD-3-Clause`). |
| [`turnip/`](turnip/) | Experimental | Qualcomm Adreno `Turnip` / `Freedreno FD5xx` Meson options and `recipe.json` template (no unverified patches). |
| [`venus/`](venus/) | Experimental | VirtIO-GPU `Venus` / `Zink` Meson options and `recipe.json` template, plus `PowerVR` notes (no unverified patches). |
| [`icd/`](icd/) | Active | Khronos Vulkan ICD JSON templates (`panfrost`, `freedreno`, `lvp`), `icd.schema.json`, and GLVND EGL vendor config. |
| [`scripts/`](scripts/) | Active | Parameterized Meson cross-file templates (`cross/*.ini`), `render_cross_file.py`, `apply_patches.py`, and `verify_mesa_ohos.py`. |
| [`tests/`](tests/) | Active | PEP 420 unit and negative boundary test suite (`test_mesa_ohos.py`). |

## Quick Start (Offline Verification & Cross-File Rendering)

```bash
# 1. Verify repository integrity, schemas, patches, SPDX headers, and hygiene
python3 -O -B scripts/verify_mesa_ohos.py --root .

# 2. Dry-run validate a patch series (add --target-dir /path/to/mesa to run git apply --check)
python3 -O -B scripts/apply_patches.py --series panvk/patches/series --dry-run

# 3. Render a parameterized Meson cross-file template
python3 -O -B scripts/render_cross_file.py \
  --template scripts/cross/aarch64-linux-ohos-ndk.ini \
  --set OHOS_NDK_ROOT=/opt/ohos-ndk \
  --set LLVM_BIN=/opt/ohos-ndk/llvm/bin \
  --set OHOS_SYSROOT=/opt/ohos-ndk/sysroot \
  --set MESA_SRC=/opt/src/mesa \
  --set BUILD_DIR=/opt/build/mesa \
  --set WORKSPACE_MAP_ROOT=/opt \
  --output /opt/build/cross-ohos.ini

# 4. Run offline unit & negative boundary tests
python3 -O -B -m unittest discover -s tests -v
```

## Multi-License Notice

- Primary license: **[`MIT`](LICENSE)** (`LICENSES/MIT.txt`), covering all scripts, cross-file templates, recipes, ICD manifests, `wsi-ohos/`, and `panvk/patches/mr1..mr4`.
- `panvk/angle-on-panvk/patches/`: **[`BSD-3-Clause`](LICENSES/BSD-3-Clause.txt)** (matches upstream ANGLE; permissive and `MIT`-compatible).
- `include/drm-uapi/mali_kbase_ioctl.h` inside `panvk/patches/local/0001-panvk-kbase-ohos-backend.patch`: **[`GPL-2.0 WITH Linux-syscall-note`](LICENSES/GPL-2.0-WITH-Linux-syscall-note.txt)** (standard Linux kernel userspace API header exemption).
- Full attribution details are recorded in [`NOTICE`](NOTICE).

## References & Credits

- [Mesa 3D Portal](https://www.mesa3d.org/) & [Mesa 3D GitLab](https://gitlab.freedesktop.org/mesa/mesa) (`MIT`)
- [ANGLE Project](https://chromium.googlesource.com/angle/angle) (`BSD-3-Clause`)
- [Mesa Freedreno / Turnip Docs](https://docs.mesa3d.org/drivers/freedreno.html) & [Panfrost / PanVK Docs](https://docs.mesa3d.org/drivers/panfrost.html) (`MIT`)
- [Mesa PowerVR Docs](https://docs.mesa3d.org/drivers/powervr.html), [Venus Docs](https://docs.mesa3d.org/drivers/venus.html), & [Zink Docs](https://docs.mesa3d.org/drivers/zink.html) (`MIT`)
- [Khronos Vulkan](https://www.vulkan.org/), [Linux DRM/KMS Docs](https://docs.kernel.org/gpu/index.html), & [OpenHarmony](https://www.openharmony.cn/)

## Workflow

> [!TIP]
> Open a [Shared Module RFC](https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml) before adding a new top-level cross-silicon GPU driver track.

- Commits require DCO 1.1 sign-off (`git commit -s`) with original Git authorship preserved.
- Independent open-source project, unaffiliated with any silicon or device vendor.
