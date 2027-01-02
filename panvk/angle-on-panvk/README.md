**English** | [简体中文](README.zh-CN.md)

# ANGLE-on-PanVK for OpenHarmony (`panvk/angle-on-panvk/`)

Status: **Tested (offline cross-build & host tests; device runtime bring-up tracked separately).**
License: **`BSD-3-Clause`** (matching upstream ANGLE; full text in [`LICENSES/BSD-3-Clause.txt`](../../LICENSES/BSD-3-Clause.txt)).

This directory is nested under `panvk/` to preserve the six top-level directories defined in `AGENTS.md` pending any Shared Module RFC for a standalone `angle/` track.

## Contents

- [`recipe.json`](recipe.json): Build manifest pinned to upstream ANGLE commit `2590743ae56f23afd48e1659ea5ee32d9a8d1676` with minimal Vulkan-only `DEPS` pins (`vulkan-headers`, `spirv-headers`, `spirv-tools`, `vulkan_memory_allocator`, `zlib`).
- [`patches/series`](patches/series):
  - `0001-ohos-native-wsi-afbc-sync.patch`: Native OHOS WSI surface, `OhosDjmdUtils`, 4K AFBC metadata parsing, and sync fence handling.
  - `0002-ohos-panvk-direct-icd-loader.patch`: Direct `libvulkan_panfrost.so` ICD loading, `vk_icdGetInstanceProcAddr` fallback, and Mali-G925 feature guards.
  - `0003-ohos-panvk-wsi-afbc-hardening.patch`: Safe `BufferHandle` probing, 56-byte to 64-byte marshaling, P010 format fix (`0x96B3`), single-FD ownership tracking, strict AFBC modifier allowlist, and MSAA config filtering.

## Known Technical Boundaries

- **GLES 3.2 negotiation**: Conformant runtime negotiation caps at **OpenGL ES 3.1** until the Vulkan ICD exposes all four prerequisites: `geometryShader`, `tessellationShader`, `VK_EXT_transform_feedback`, and `VK_EXT_primitives_generated_query` (or `pipelineStatisticsQuery`).
- **Pixel Local Storage (PLS)**: Supports `GL_ANGLE_shader_pixel_local_storage` and `_coherent` via TBDR `InputAttachment` without external DRAM round trips; does not implement `GL_EXT_shader_pixel_local_storage`.
