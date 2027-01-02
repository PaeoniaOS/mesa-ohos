[English](README.md) | **简体中文**

# 高通 Adreno Freedreno / Turnip 配方（`turnip/`）

状态：**实验性（仅提供配方模板，尚未收录经验证的 OHOS 补丁序列）。**

- [`recipe.json`](recipe.json)：统一 schema 构建清单，覆盖面向 `SM8250`/`SM8550`/`SM8850` 的 `Turnip` Vulkan 与面向 `SDM660`（Adreno 512）的 `Freedreno FD5xx`。
- [`meson-turnip-ohos.ini`](meson-turnip-ohos.ini)：Meson 项目选项模板（默认 `freedreno-kmds = ['msm', 'kgsl']`）。

本目录不虚构或收录未经验证的补丁。晋升为 `tested` 前须完成专门的 OpenHarmony WSI 与内核 DRM/KGSL 实测验证。
