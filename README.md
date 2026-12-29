**English** | [简体中文](README.zh-CN.md)

# PaeoniaOS/mesa-ohos

Cross-silicon Mesa 3D OpenHarmony WSI patches, GPU driver recipes, and Vulkan ICD templates (`MIT`). PaeoniaOS is not a standalone OS distribution; this repository contains source patches, Meson/GN recipes, and text manifests only (zero binaries), and commits require DCO 1.1 (`git commit -s`). See [`LEGAL.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md).

## Layout & Driver Tracks

| Directory | Scope |
| :--- | :--- |
| [`wsi-ohos/`](wsi-ohos/) | OpenHarmony NativeWindow / DRM-KMS WSI patches for Mesa EGL and Vulkan, shared across all GPU tracks. |
| [`turnip/`](turnip/) | Qualcomm Adreno recipes: `Turnip` Vulkan (`SM8250`/`SM8550`/`SM8850`) and `Freedreno` `FD5xx` (`SDM660` Adreno 512). |
| [`panvk/`](panvk/) | ARM Mali `Panfrost` / `PanVK` recipes and OHOS build patches. |
| [`venus/`](venus/) | VirtIO-GPU `Venus` / `Zink` recipes, also used alongside experimental Imagination `PowerVR` (`pvr` + Zink, e.g. Apple A9 `S8000`/`S8003`). |
| [`icd/`](icd/) | Text Vulkan ICD JSON manifests (`Turnip`, `PanVK`, `PowerVR`, `Venus`) and EGL vendor loader configs. |
| [`scripts/`](scripts/) | Meson cross-files, patch-apply helpers, and offline verification scripts. |

Silicon-specific wrappers stay in `PaeoniaOS-Devices/*-bsp`; shared WSI and Mesa build patches live here so SoC teams do not duplicate them.

## Workflow & License

- Open a [Shared Module RFC](https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml) before adding a new GPU driver track; maintainers submit patches with original Git authorship and `Signed-off-by` intact.
- Licensed under [MIT](LICENSE), compatible with upstream Mesa 3D.
