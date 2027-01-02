/*
 * Copyright (c) 2026 PaeoniaOS Contributors
 * SPDX-License-Identifier: MIT
 *
 * Pure-text reference header documenting the OpenHarmony NativeBuffer /
 * BufferHandle wire ABI and optional 4K AFBC modifier tag shared across
 * Mesa PanVK and ANGLE-on-Vulkan OHOS WSI patches.
 */

#ifndef PAEONIA_OHOS_WSI_CONTRACT_H
#define PAEONIA_OHOS_WSI_CONTRACT_H

#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

/* Optional fourcc tag embedded in BufferHandle.reserve[] carrying a DRM AFBC modifier. */
#define PAEONIA_OHOS_RESERVE_MOD_MAGIC 0x444A4D44U /* 'DJMD' */

/* Khronos / legacy bit positions for VK_OHOS_native_buffer external memory handles. */
#define PAEONIA_VK_EXT_MEM_OH_NATIVE_BUFFER_BIT_KHR    0x00008000U
#define PAEONIA_VK_EXT_MEM_OH_NATIVE_BUFFER_BIT_LEGACY 0x00002000U

/* Common OpenHarmony NativeBuffer usage flags relevant to WSI swapchains. */
#define PAEONIA_OHOS_HBM_USE_CPU_READ    (1ULL << 0)
#define PAEONIA_OHOS_HBM_USE_CPU_WRITE   (1ULL << 1)
#define PAEONIA_OHOS_HBM_USE_MEM_DMA     (1ULL << 3)
#define PAEONIA_OHOS_HBM_USE_HW_RENDER   (1ULL << 8)
#define PAEONIA_OHOS_HBM_USE_HW_TEXTURE  (1ULL << 9)
#define PAEONIA_OHOS_HBM_USE_HW_COMPOSER (1ULL << 10)

/* Standard 64-byte OpenHarmony SDK BufferHandle layout (includes trailing key field). */
struct paeonia_ohos_buffer_handle_64 {
    int32_t fd;
    int32_t width;
    int32_t stride;
    int32_t height;
    int32_t size;
    int32_t format;
    uint64_t usage;
    void *vir_addr;
    int32_t key;
    uint64_t phy_addr;
    uint32_t reserve_fds;
    uint32_t reserve_ints;
    int32_t reserve[0];
};

/* Compact 56-byte wire BufferHandle layout (without key field). */
struct paeonia_ohos_buffer_handle_56 {
    int32_t fd;
    int32_t width;
    int32_t stride;
    int32_t height;
    int32_t size;
    int32_t format;
    uint64_t usage;
    void *vir_addr;
    uint64_t phy_addr;
    uint32_t reserve_fds;
    uint32_t reserve_ints;
    int32_t reserve[0];
};

/* Optional extension header for passing explicit AFBC header alignment to vkCreateImage. */
struct paeonia_ohos_afbc_policy {
    uint64_t drm_modifier;
    uint32_t header_align_bytes; /* 0 = upstream default, 4096 = 4K page-aligned */
    uint32_t plane_count;        /* 1 = packed single-plane AFBC YUV/RGB */
};

#ifdef __cplusplus
}
#endif

#endif /* PAEONIA_OHOS_WSI_CONTRACT_H */
