**English** | [简体中文](README.zh-CN.md)

# OpenHarmony WSI Integration (`wsi-ohos/`)

Pure-text interface contracts and patch index for OpenHarmony `OHNativeWindow`, `OH_NativeBuffer`, AFBC modifier negotiation, and sync fence handling shared by Mesa PanVK and ANGLE-on-Vulkan.

## Contents

- [`CONTRACT.md`](CONTRACT.md) / [`CONTRACT.zh-CN.md`](CONTRACT.zh-CN.md): Detailed ABI, AFBC 4K alignment, sync fence ownership, and `ObserverBinding` / `BufferAge` design contract.
- [`include/vulkan_ohos_ext_contract.h`](include/vulkan_ohos_ext_contract.h): `MIT` reference header defining the 64-byte SDK and 56-byte wire `BufferHandle` layouts and `PAEONIA_OHOS_RESERVE_MOD_MAGIC` (`'DJMD'`).
- [`patches/series`](patches/series): Ordered cross-stack index referencing the actual patch files under `panvk/patches/` and `panvk/angle-on-panvk/patches/`.

## Upstream Targets

| Component | Upstream Repository | Pinned Base Commit |
| :--- | :--- | :--- |
| Mesa 3D (PanVK) | `https://gitlab.freedesktop.org/mesa/mesa.git` | `afe4417302913cefee143a390ae54b4f5198ac8c` |
| ANGLE (Vulkan backend) | `https://chromium.googlesource.com/angle/angle.git` | `2590743ae56f23afd48e1659ea5ee32d9a8d1676` |
