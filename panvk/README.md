**English** | [简体中文](README.zh-CN.md)

# Arm Mali Panfrost / PanVK Recipes (`panvk/`)

Status: **Tested (offline cross-build & host tests; device runtime bring-up tracked separately).**

## Contents

- [`recipe.json`](recipe.json): Unified build manifest pinned to Mesa 27.0.0-devel (`afe4417302913cefee143a390ae54b4f5198ac8c`).
- [`meson-panvk-ohos.ini`](meson-panvk-ohos.ini): Meson project options (`panfrost` Vulkan driver, Rust `Kraid` compiler enabled, shader cache enabled, X11/Wayland disabled).
- [`patches/series`](patches/series): Upstream-clean `MIT` patch series (`mr1..mr4`):
  - `mr1-afbc-header-align.patch`: Optional `afbc_header_align_B` propagation across `pan/lib` and `panvk`.
  - `mr2-v13-hsr-prepass-safety.patch`: Valhall v13 default HSR prepass safety fixes, fail-closed DVS gating, and draw-level VRS packing (`VK_KHR_fragment_shading_rate` remains unexposed).
  - `mr3-panvk-soft-rt-skeleton.patch`: `PANVK_DEBUG=soft_rt` switch and software BVH header skeleton.
  - `mr4-kraid-v13-rtu-gate.patch`: Clean-room Rust Kraid v13 RTU capability gate and unit test.
- [`patches/local/series`](patches/local/series): Isolated local-only `kbase + OHOS` backend patch (`0001-panvk-kbase-ohos-backend.patch`, `MIT` with `include/drm-uapi/mali_kbase_ioctl.h` under `GPL-2.0 WITH Linux-syscall-note`). Do **not** submit to upstream Mesa MRs.
- [`angle-on-panvk/`](angle-on-panvk/): Nested ANGLE-on-PanVK OHOS WSI patch series and recipe (`BSD-3-Clause`).

## Chip-Specific Tuning Notes (Mali-G925 / Valhall v13)

- `afbc_header_align_bytes`: `4096` (optional, default `0` preserves upstream layout).
- `kbase_cs_queue_group_create_bytes`: `120` (with fallback probing `120 -> 40 -> 112 -> 32`) and `6`-page (`24 KiB`) GPU-only `dvs_buf`.
- Opt-in AFBC swapchain allocation: set `PANVK_OHOS_ALLOW_AFBC=1`; linear-compatible remains the safe default.
- Reproducibility: set `LC_ALL=C`, `ZERO_AR_DATE=1`, `SOURCE_DATE_EPOCH=1766563200`, and render prefix-map flags with `scripts/render_cross_file.py`.
