**English** | [简体中文](CONTRACT.zh-CN.md)

# OpenHarmony NativeWindow & DRM/KMS WSI Contract

## 1. BufferHandle ABI (56-byte Wire vs 64-byte SDK)

OpenHarmony ARM64 targets may pass either the 64-byte SDK `OHBufferHandle` (with `int32_t key` at offset `+0x28`) or a compact 56-byte wire `BufferHandle` omitting `key`.

- Mesa PanVK (`panvk/patches/local/0001-panvk-kbase-ohos-backend.patch`) defines the 64-byte `struct OHBufferHandle` for `VK_OHOS_native_buffer`.
- ANGLE-on-PanVK (`OhosDjmdUtils`) safely probes raw client buffer pointers (`8`-byte alignment, `>= 0x10000`, `dladdr()` check before invoking vtable getters, `fcntl`/`fstat` FD validation) and marshals 56-byte wire handles to the 64-byte PanVK layout (`key = 0`) while preserving `reserve[]`.

## 2. AFBC 4K Header Alignment & Modifier Policy

Some display controllers require 4096-byte page alignment between AFBC headers and payloads (for example, `1440x3200` RGBA8888 `16x16` yields `body_offset = 0x47000` instead of `0x46500`).

- Optional `afbc_header_align_B` propagates through `pan_afbc.h` -> `pan_layout.h` -> `pan_mod.c` -> `pan_desc.c` -> `pan_texture.c` -> `panvk_image.{h,c}` (`0` keeps upstream behavior byte-for-byte identical).
- When `BufferHandle.reserve[]` carries magic `0x444A4D44` (`'DJMD'`), drivers strictly reject non-Arm, non-AFBC, `SC`, `CBR`, `TILED`, `64x4`, `DB`, `BCH`, `USM`, dirty upper bits, YUV `YTR`, YUV `SPARSE`, and 3-plane YUV AFBC modifiers (fail-closed `VK_ERROR_INVALID_EXTERNAL_HANDLE`).
- Single-plane AFBC NV12 / P010 map to packed `R8G8B8_420_UNORM_PACKED` / `R10G10B10_420_UNORM_PACKED` (plane 0 only). Linear 4:2:0 YUV buffers with odd `sliceHeight` are rejected.
- Swapchain allocation defaults to linear-compatible usage unless `PANVK_OHOS_ALLOW_AFBC=1` is set.

## 3. Sync Fence & External Memory Ownership

- Single-FD import must record `fdConsumed = true` immediately upon `vkAllocateMemory` returning `VK_SUCCESS`; if subsequent `vkBindImageMemory` fails, callers release `VkDeviceMemory` without double-closing the imported FD.
- Frame submission must not transition images to `ExternalPreInitialized` (`VK_IMAGE_LAYOUT_UNDEFINED` violates `VUID-01198`); transitions rely on `flushAndSubmitCommands()` -> `finalizeAllForeignImages()` -> `releaseToForeign()`.
- On non-IO-coherent GPUs, `PRESENT_SRC_KHR`, `EXTERNAL`, and `FOREIGN` barriers emit `L2=CLEAN | LSC=CLEAN`, and cross-subqueue `cs_sync64_wait` resets `flush_id = 0` to avoid ITCM skip races.

## 4. ObserverBinding, BufferAge & RenderPass Invalidation Design Notes

When evolving `WindowSurfaceVkOhos` in downstream forks (beyond `0003-ohos-panvk-wsi-afbc-hardening.patch`):

- Bind `angle::ObserverBinding` instances on `mOhosColorImageMS`, `mOhosDepthStencilImage`, and heap-allocated `BufferSlot::image` (declared after the images so reverse destruction unbinds first; re-bind on slot move; explicitly unbind before `releaseImage()`).
- Override `onSubjectStateChange()` to guard `mOhosRenderer != nullptr` rather than calling the base class method that dereferences a null `mRenderer`.
- Track `mOhosBufferAgeQueried` before `ensureBufferAcquired()` so `EGL_KHR_partial_update` retains prior slot contents on `1x` surfaces while honestly returning `age = 0` whenever a slot was invalidated or multisampled.
- Invalidate depth/stencil attachments inside the active RenderPass before ending it (avoiding redundant writeback) and never invalidate the `mOhosColorImageMS` resolve source prior to `vkCmdResolveImage`.
