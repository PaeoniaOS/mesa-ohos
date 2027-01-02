**English** | [简体中文](README.zh-CN.md)

# VirtIO-GPU Venus & Zink Recipes (`venus/`)

Status: **Experimental (recipe template only; no validated OHOS patch series yet).**

- [`recipe.json`](recipe.json): Unified build manifest for VirtIO-GPU `Venus` Vulkan and `Zink` translation layers (with notes for `llvmpipe`/`lavapipe` software fallback and experimental Imagination `PowerVR` bring-up).
- [`meson-venus-ohos.ini`](meson-venus-ohos.ini): Meson project options template (`gallium-drivers = ['zink']`, `vulkan-drivers = ['virtio']`).

No unverified patches are fabricated or shipped in this directory.
