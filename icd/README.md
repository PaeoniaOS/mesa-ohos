**English** | [简体中文](README.zh-CN.md)

# Vulkan ICD & EGL Loader Manifests (`icd/`)

Pure-text JSON manifests following the Khronos Vulkan Loader and GLVND EGL vendor specifications (all `MIT`-licensed per `NOTICE`).

| File | Purpose |
| :--- | :--- |
| [`icd.schema.json`](icd.schema.json) | JSON Schema (Draft 2020-12) for Khronos Vulkan ICD manifests (`*_icd*.json`). |
| [`panfrost_icd.aarch64.json`](panfrost_icd.aarch64.json) | Arm Mali PanVK ICD pointing to `/vendor/lib64/libvulkan_panfrost.so`. |
| [`freedreno_icd.aarch64.json`](freedreno_icd.aarch64.json) | Qualcomm Adreno Turnip ICD pointing to `/vendor/lib64/libvulkan_freedreno.so`. |
| [`lvp_icd.aarch64.json`](lvp_icd.aarch64.json) | Software lavapipe Vulkan ICD pointing to `/vendor/lib64/libvulkan_lvp.so`. |
| [`50_mesa_ohos_egl.json`](50_mesa_ohos_egl.json) | GLVND-compatible EGL vendor manifest pointing to `/vendor/lib64/libEGL_angle.so`. |
