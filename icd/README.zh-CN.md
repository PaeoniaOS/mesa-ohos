[English](README.md) | **简体中文**

# Vulkan ICD 与 EGL 加载清单（`icd/`）

遵循 Khronos Vulkan Loader 与 GLVND EGL 规范的纯文本 JSON 模板（按 `NOTICE` 归属 `MIT` 协议）。

| 文件 | 用途 |
| :--- | :--- |
| [`icd.schema.json`](icd.schema.json) | 面向 Khronos Vulkan ICD 清单（`*_icd*.json`）的 JSON Schema（Draft 2020-12）。 |
| [`panfrost_icd.aarch64.json`](panfrost_icd.aarch64.json) | Arm Mali PanVK ICD，指向 `/vendor/lib64/libvulkan_panfrost.so`。 |
| [`freedreno_icd.aarch64.json`](freedreno_icd.aarch64.json) | 高通 Adreno Turnip ICD，指向 `/vendor/lib64/libvulkan_freedreno.so`。 |
| [`lvp_icd.aarch64.json`](lvp_icd.aarch64.json) | 软光栅 lavapipe Vulkan ICD，指向 `/vendor/lib64/libvulkan_lvp.so`。 |
| [`50_mesa_ohos_egl.json`](50_mesa_ohos_egl.json) | 兼容 GLVND 的 EGL 供应商清单，指向 `/vendor/lib64/libEGL_angle.so`。 |
