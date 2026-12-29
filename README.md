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
  <img alt="Status: RFC / Directory Scaffold" src="https://img.shields.io/badge/Status-RFC%20%2F%20Directory%20Scaffold-D97706" />
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-23644C" /></a>
  <a href="https://paeoniaos.com/architecture/graphics-and-sidecar"><img alt="Docs" src="https://img.shields.io/badge/Docs-paeoniaos.com-D62846" /></a>
</p>

<p align="center">
  <a href="https://paeoniaos.com/architecture/graphics-and-sidecar">Graphics Stack</a> |
  <a href="https://github.com/PaeoniaOS/core">Core Runtime</a> |
  <a href="https://github.com/PaeoniaOS/PaeoniaOS">Hub Repo</a> |
  <a href="https://github.com/PaeoniaOS-Devices">PaeoniaOS-Devices</a>
</p>

> [!IMPORTANT]
> **Status: RFC / Directory Scaffold (No Source Code Yet).**
> This repository currently defines the planned directory boundaries and RFC documentation only. It contains **no compilable Mesa patches, build scripts, or Vulkan ICD JSON files yet**, and current CI runs documentation and repository hygiene checks only (zero code compilation).

> [!NOTE]
> PaeoniaOS is **not a standalone operating system** or distribution. Once code lands, this repository will hold `MIT`-licensed patches, Meson/GN build recipes, and text manifests only (zero binaries) for **Route A (Pure OSS)** graphics and Mesa fallback. See [`PaeoniaOS/.github/LEGAL.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md).

## Role in the Core Runtime Stack

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/core-runtime-stack-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/core-runtime-stack-light.svg" />
    <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/core-runtime-stack-light.svg" alt="PaeoniaOS Core Runtime Stack and Mesa 3D Graphics Path" width="100%" />
  </picture>
</p>

## Directory Layout & Driver Tracks

| Directory | Scope |
| :--- | :--- |
| [`wsi-ohos/`](wsi-ohos/) | OpenHarmony NativeWindow and DRM-KMS WSI patches for Mesa EGL and Vulkan, shared across all GPU tracks. |
| [`turnip/`](turnip/) | Qualcomm Adreno recipes covering `Turnip` Vulkan and `Freedreno FD5xx`. |
| [`panvk/`](panvk/) | ARM Mali `Panfrost` and `PanVK` recipes with OpenHarmony build patches. |
| [`venus/`](venus/) | VirtIO-GPU `Venus` and `Zink` recipes, paired with experimental Imagination `PowerVR` Vulkan work. |
| [`icd/`](icd/) | Pure-text Vulkan ICD JSON manifests and EGL vendor loader templates. |
| [`scripts/`](scripts/) | Meson cross-files, patch-apply helpers, and offline verification scripts. |

<details>
<summary>Target chipset &amp; GPU coverage</summary>

- **Qualcomm Adreno (`turnip/`)**: `Turnip` Vulkan for `SM8250` / `SM8550` / `SM8850` and `Freedreno FD5xx` for `SDM660` (Adreno 512).
- **Arm Mali / Immortalis (`panvk/`)**: `Panfrost` / `PanVK` fallback and pure-OSS bring-up across Mali and Immortalis SoCs.
- **VirtIO &amp; PowerVR (`venus/`)**: `Venus` / `Zink` virtualization and experimental Imagination `PowerVR` (`pvr` + Zink, such as Apple A9 `S8000` / `S8003`).
- Silicon-specific wrappers stay in `PaeoniaOS-Devices/*-bsp`, while shared WSI and Mesa build patches are maintained here to prevent duplicate forks.

</details>

## References & Credits

- [Mesa 3D Portal](https://www.mesa3d.org/) & [Mesa 3D GitLab](https://gitlab.freedesktop.org/mesa/mesa) (`MIT`)
- [Mesa Freedreno / Turnip Docs](https://docs.mesa3d.org/drivers/freedreno.html) (`MIT`)
- [Mesa Panfrost / PanVK Docs](https://docs.mesa3d.org/drivers/panfrost.html) (`MIT`)
- [Mesa PowerVR Docs](https://docs.mesa3d.org/drivers/powervr.html) (`MIT`)
- [Mesa Venus Docs](https://docs.mesa3d.org/drivers/venus.html), [Mesa Zink Docs](https://docs.mesa3d.org/drivers/zink.html), & [`virglrenderer`](https://gitlab.freedesktop.org/virgl/virglrenderer) (`MIT`)
- [Khronos Vulkan](https://www.vulkan.org/), [Linux DRM/KMS Docs](https://docs.kernel.org/gpu/index.html), & [OpenHarmony](https://www.openharmony.cn/)
- Full upstream reference catalog: [paeoniaos.com/community/references](https://paeoniaos.com/community/references)

## Workflow & License

> [!TIP]
> Open a [Shared Module RFC](https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml) before adding a new cross-silicon GPU driver track.

- Commits require DCO 1.1 sign-off (`git commit -s`) with original Git authorship preserved.
- Licensed under [MIT](LICENSE), compatible with upstream Mesa 3D. Independent open-source project, unaffiliated with any silicon or device vendor.
