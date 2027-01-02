**English** | [简体中文](README.zh-CN.md)

# Qualcomm Adreno Freedreno / Turnip Recipes (`turnip/`)

Status: **Experimental (recipe template only; no validated OHOS patch series yet).**

- [`recipe.json`](recipe.json): Unified build manifest targeting Mesa 27.0.0-devel (`Turnip` Vulkan for Adreno `SM8250`/`SM8550`/`SM8850`, and Gallium `Freedreno FD5xx` for legacy `SDM660` Adreno 512).
- [`meson-turnip-ohos.ini`](meson-turnip-ohos.ini): Meson project options template (`freedreno-kmds` set to `['msm', 'kgsl']`).

No unverified patches are fabricated or shipped in this directory. Dedicated OpenHarmony WSI and kernel DRM/KGSL validation are required before promoting `turnip/` to `tested`.
