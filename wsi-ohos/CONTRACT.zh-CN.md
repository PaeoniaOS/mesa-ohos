[English](CONTRACT.md) | **简体中文**

# OpenHarmony NativeWindow 与 DRM/KMS WSI 接口契约

## 1. BufferHandle ABI（56 字节线缆版 vs 64 字节 SDK 版）

OpenHarmony ARM64 平台可能传入带 `int32_t key`（偏移 `+0x28`）的 64 字节 SDK `OHBufferHandle`，或省略 `key` 字段的 56 字节紧凑线缆 `BufferHandle`。

- Mesa PanVK（`panvk/patches/local/0001-panvk-kbase-ohos-backend.patch`）面向 `VK_OHOS_native_buffer` 定义了 64 字节 `struct OHBufferHandle`。
- ANGLE-on-PanVK（`OhosDjmdUtils`）安全探测原始客户端缓冲指针（8 字节对齐、`>= 0x10000`、调用虚表函数前用 `dladdr()` 验证、`fcntl`/`fstat` 校验 FD），并将 56 字节句柄无损编组为 64 字节布局（`key = 0`）且完整保留 `reserve[]`。

## 2. AFBC 4K 头部对齐与修饰符策略

部分显示控制器要求 AFBC 头部与数据体按 4096 字节页对齐（例如 `1440x3200` RGBA8888 `16x16` 下 `body_offset = 0x47000`，而非 `0x46500`）。

- 可选字段 `afbc_header_align_B` 贯通 `pan_afbc.h` -> `pan_layout.h` -> `pan_mod.c` -> `pan_desc.c` -> `pan_texture.c` -> `panvk_image.{h,c}`（为 `0` 时与上游原布局字节级等价）。
- 当 `BufferHandle.reserve[]` 携带魔数 `0x444A4D44`（`'DJMD'`）时，驱动严格拒收非 Arm、非 AFBC、`SC`、`CBR`、`TILED`、`64x4`、`DB`、`BCH`、`USM`、脏高位、YUV `YTR`、YUV `SPARSE` 及 3 平面 YUV AFBC（Fail-Closed 返回 `VK_ERROR_INVALID_EXTERNAL_HANDLE`）。
- 单平面 AFBC NV12 / P010 映射至紧凑 `R8G8B8_420_UNORM_PACKED` / `R10G10B10_420_UNORM_PACKED`（仅绑定 plane 0）。线性 4:2:0 YUV 奇数 `sliceHeight` 一律拒收。
- 交换链分配默认保持线性兼容，仅在显式设置 `PANVK_OHOS_ALLOW_AFBC=1` 时启用 AFBC 协商。

## 3. Sync Fence 与外部内存所有权

- 单 FD 导入必须在 `vkAllocateMemory` 返回 `VK_SUCCESS` 时立即置位 `fdConsumed = true`；若随后 `vkBindImageMemory` 失败，仅释放 `VkDeviceMemory` 而严禁重复关闭外部 FD。
- 提交帧时严禁将图像转换至 `ExternalPreInitialized`（`VK_IMAGE_LAYOUT_UNDEFINED` 违反 `VUID-01198`），交由 `flushAndSubmitCommands()` -> `finalizeAllForeignImages()` -> `releaseToForeign()` 迁移。
- 非 IO 一致 GPU 在 `PRESENT_SRC_KHR`、`EXTERNAL` 与 `FOREIGN` 屏障发出 `L2=CLEAN | LSC=CLEAN`，并在跨子队列 `cs_sync64_wait` 后将 `flush_id` 归零消除 ITCM 竞态。

## 4. ObserverBinding、BufferAge 与 RenderPass 失效设计备忘

在下游分叉演进 `WindowSurfaceVkOhos`（超出 `0003-ohos-panvk-wsi-afbc-hardening.patch` 范围）时，应遵守以下不变量：

- 为 `mOhosColorImageMS`、`mOhosDepthStencilImage` 与堆分配的 `BufferSlot::image` 绑定 `angle::ObserverBinding`（声明于对应图像成员之后，确保逆序析构先解绑；槽位移动时重绑；`releaseImage()` 前显式解绑）。
- 覆写 `onSubjectStateChange()` 并保护 `mOhosRenderer != nullptr`，避免基类解引用空 `mRenderer`。
- 在 `ensureBufferAcquired()` 前记录 `mOhosBufferAgeQueried`，使 `1x` 表面满足 `EGL_KHR_partial_update` 保留旧槽契约，并在槽位失效或多采样模式下诚实返回 `age = 0`。
- 结束 RenderPass 前仅失效深度与模板附件（减少无效回写），严禁在 `vkCmdResolveImage` 前失效 `mOhosColorImageMS`。
