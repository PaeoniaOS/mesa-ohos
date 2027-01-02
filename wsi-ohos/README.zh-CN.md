[English](README.md) | **简体中文**

# OpenHarmony WSI 集成契约（`wsi-ohos/`）

收录 Mesa PanVK 与 ANGLE-on-Vulkan 共用的 OpenHarmony `OHNativeWindow`、`OH_NativeBuffer`、AFBC 修饰符协商及 sync fence 所有权契约与跨栈补丁索引。

## 目录内容

- [`CONTRACT.md`](CONTRACT.md) / [`CONTRACT.zh-CN.md`](CONTRACT.zh-CN.md)：详述 ABI、4K AFBC 对齐、sync fence 所有权与 `ObserverBinding` / `BufferAge` 设计契约。
- [`include/vulkan_ohos_ext_contract.h`](include/vulkan_ohos_ext_contract.h)：`MIT` 参考头文件，定义 64 字节 SDK 与 56 字节线缆 `BufferHandle` 布局及 `PAEONIA_OHOS_RESERVE_MOD_MAGIC`（`'DJMD'`）。
- [`patches/series`](patches/series)：跨栈补丁索引，指向 `panvk/patches/` 与 `panvk/angle-on-panvk/patches/` 下的真实补丁文件。

## 上游基准

| 组件 | 上游仓库 | 锁定基准提交 |
| :--- | :--- | :--- |
| Mesa 3D（PanVK） | `https://gitlab.freedesktop.org/mesa/mesa.git` | `afe4417302913cefee143a390ae54b4f5198ac8c` |
| ANGLE（Vulkan 后端） | `https://chromium.googlesource.com/angle/angle.git` | `2590743ae56f23afd48e1659ea5ee32d9a8d1676` |
