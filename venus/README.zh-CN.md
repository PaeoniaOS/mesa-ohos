[English](README.md) | **简体中文**

# VirtIO-GPU Venus 与 Zink 配方（`venus/`）

状态：**实验性（仅提供配方模板，尚未收录经验证的 OHOS 补丁序列）。**

- [`recipe.json`](recipe.json)：面向 VirtIO-GPU `Venus` Vulkan 与 `Zink` 转译层的统一构建清单（附 `llvmpipe`/`lavapipe` 软光栅回退与 Imagination `PowerVR` 实验性说明）。
- [`meson-venus-ohos.ini`](meson-venus-ohos.ini)：Meson 项目选项模板（`gallium-drivers = ['zink']`、`vulkan-drivers = ['virtio']`）。

本目录不虚构或收录未经验证的补丁。
