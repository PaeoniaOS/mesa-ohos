[English](README.md) | **简体中文**

# 面向 OpenHarmony 的 ANGLE-on-PanVK（`panvk/angle-on-panvk/`）

状态：**已测（完成离线交叉编译与宿主单测；真机运行态回归独立追踪）。**
许可证：**`BSD-3-Clause`**（与上游 ANGLE 协议一致，全文见 [`LICENSES/BSD-3-Clause.txt`](../../LICENSES/BSD-3-Clause.txt)）。

为严格遵守 `AGENTS.md` 约定的六个顶层目录（在独立 `angle/` 公共模块 RFC 立项前），本组件收口于 `panvk/angle-on-panvk/`。

## 目录内容

- [`recipe.json`](recipe.json)：构建清单，锁定上游 ANGLE 提交 `2590743ae56f23afd48e1659ea5ee32d9a8d1676` 与最小 Vulkan 依赖提交（`vulkan-headers`、`spirv-headers`、`spirv-tools`、`vulkan_memory_allocator`、`zlib`）。
- [`patches/series`](patches/series)：
  - `0001-ohos-native-wsi-afbc-sync.patch`：原生 OHOS WSI 表面、`OhosDjmdUtils`、4K AFBC 元数据解析与 sync fence 处理。
  - `0002-ohos-panvk-direct-icd-loader.patch`：直连加载 `libvulkan_panfrost.so`、`vk_icdGetInstanceProcAddr` 回退与 Mali-G925 特性防护。
  - `0003-ohos-panvk-wsi-afbc-hardening.patch`：安全 `BufferHandle` 探测、56 字节至 64 字节编组、P010 格式修正（`0x96B3`）、单 FD 所有权追踪、严格 AFBC 修饰符白名单与 MSAA 配置过滤。

## 已知技术边界

- **GLES 3.2 协商上限**：在 Vulkan ICD 全部具备 `geometryShader`、`tessellationShader`、`VK_EXT_transform_feedback` 与 `VK_EXT_primitives_generated_query`（或 `pipelineStatisticsQuery`）四项前置能力前，合规范运行态上限为 **OpenGL ES 3.1**。
- **Pixel Local Storage（PLS）**：基于 TBDR `InputAttachment` 支持 `GL_ANGLE_shader_pixel_local_storage` 与 `_coherent`，不声称支持 `GL_EXT_shader_pixel_local_storage`。
