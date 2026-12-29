**English** | [简体中文](README.zh-CN.md)

# PaeoniaOS / mesa-ohos

**Cross-Silicon Mesa 3D OpenHarmony WSI, Vulkan / OpenGL ES Driver Patches & ICD Recipes (`MIT`)**

> **Community Positioning & Compliance**: **Bringing HarmonyOS to more devices.** PaeoniaOS is an open-source community porting HarmonyOS and OpenHarmony to non-native hardware (not a standalone operating system). This public repository contains pure source code, Meson/GN build recipes, and patches only (zero binaries); commits require DCO 1.1 sign-off (`git commit -s`). See [`LEGAL.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md).

---

## Directory Layout

| Directory | Purpose |
| :--- | :--- |
| [`wsi-ohos/`](wsi-ohos/) | OpenHarmony NativeWindow / DRM-KMS Window System Integration (WSI) patches for Mesa EGL & Vulkan. |
| [`turnip/`](turnip/) | Qualcomm Adreno Vulkan (`Turnip` for modern Adreno `SM8250`/`SM8550`/`SM8850`) and legacy OpenGL ES / Gallium (`Freedreno` `FD5xx`, such as `SDM660` Adreno 512) driver recipes and OHOS build patches. |
| [`panvk/`](panvk/) | ARM Mali Panfrost / PanVK open-source driver recipes and OHOS build patches. |
| [`venus/`](venus/) | VirtIO-GPU Venus / Zink paravirtualized and Vulkan-layered OpenGL ES recipes (also coordinating with Imagination `PowerVR` `pvr` + Zink bring-up such as Apple A9). |
| [`icd/`](icd/) | Pure-text Vulkan ICD JSON manifests (`Turnip`, `PanVK`, `PowerVR`, `Venus`) and EGL vendor loader configuration templates. |
| [`scripts/`](scripts/) | Cross-compilation Meson cross-files, patch-apply helpers, and offline verification scripts. |

## Driver Coverage & Collaboration Scope

- **Shared WSI & Loader Foundation (`wsi-ohos/`, `icd/`)**: Common OpenHarmony NativeWindow / DRM-KMS WSI patches and ICD templates shared across all GPU families.
- **Qualcomm Adreno (`Turnip` & `Freedreno` `FD5xx`)**: Modern Adreno Vulkan (`Turnip`) and legacy Adreno (`Freedreno` `FD5xx`, e.g., Snapdragon 660 `SDM660` Adreno 512) share OHOS WSI/Meson infrastructure in this repository while silicon-specific wrappers live in `PaeoniaOS-Devices/qualcomm-*-bsp`.
- **Imagination `PowerVR` (`pvr` + Zink)**: Collaborates with `wsi-ohos/`, `venus/` (Zink layering), and `icd/` for experimental PowerVR Vulkan + Zink graphics bring-up on platforms such as Apple A9 (`S8000` / `S8003`).
- **ARM Mali (`PanVK` / `Panfrost`) & VirtIO-GPU (`Venus` / `Zink`)**: Open-source Mali and paravirtualized graphics tracks reusing the same OHOS WSI and cross-compilation pipeline.

## Collaboration & Zero Duplication

- File a quick [Shared Module Claim / RFC](https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml) before adding a new cross-silicon GPU driver track.
- Silicon BSP repos under `PaeoniaOS-Devices/*-bsp` should consume shared Mesa recipes here rather than duplicating patches.
- External maintainers migrate their own Mesa patches autonomously with original Git authorship and `Signed-off-by` intact.

## License

Licensed under the [MIT License](LICENSE), compatible with upstream Mesa 3D contributions.
