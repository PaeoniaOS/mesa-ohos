[English](README.md) | **简体中文**

# Arm Mali Panfrost / PanVK 配方（`panvk/`）

状态：**已测（完成离线交叉编译与宿主单测；真机运行态回归独立追踪）。**

## 目录内容

- [`recipe.json`](recipe.json)：统一 schema 构建清单，锁定 Mesa 27.0.0-devel（`afe4417302913cefee143a390ae54b4f5198ac8c`）。
- [`meson-panvk-ohos.ini`](meson-panvk-ohos.ini)：Meson 项目选项（启用 `panfrost` Vulkan 驱动、Rust `Kraid` 编译器与着色器缓存，禁用 X11/Wayland）。
- [`patches/series`](patches/series)：上游洁净 `MIT` 补丁序列（`mr1..mr4`）：
  - `mr1-afbc-header-align.patch`：在 `pan/lib` 与 `panvk` 贯通可选 `afbc_header_align_B`。
  - `mr2-v13-hsr-prepass-safety.patch`：Valhall v13 默认 HSR prepass 安全修复、DVS Fail-Closed 门控与 draw 级 VRS 打包（`VK_KHR_fragment_shading_rate` 暂未暴露）。
  - `mr3-panvk-soft-rt-skeleton.patch`：`PANVK_DEBUG=soft_rt` 开关与软件 BVH 头文件骨架。
  - `mr4-kraid-v13-rtu-gate.patch`：Rust Kraid 净室 v13 RTU 能力门控与单元测试。
- [`patches/local/series`](patches/local/series)：严格隔离的本地 `kbase + OHOS` 后端补丁（`0001-panvk-kbase-ohos-backend.patch`，`MIT`；其中 `include/drm-uapi/mali_kbase_ioctl.h` 为 `GPL-2.0 WITH Linux-syscall-note`）。**禁止**直接提交上游 Mesa MR。
- [`angle-on-panvk/`](angle-on-panvk/README.zh-CN.md)：嵌套的 ANGLE-on-PanVK OHOS WSI 补丁集与配方（`BSD-3-Clause`）。

## 芯片调优说明（Mali-G925 / Valhall v13）

- `afbc_header_align_bytes`：`4096`（可选，默认 `0` 保持上游布局）。
- `kbase_cs_queue_group_create_bytes`：`120`（探测序 `120 -> 40 -> 112 -> 32`）及 6 页（`24 KiB`）GPU-only `dvs_buf`。
- 交换链 AFBC 可选开启：设置 `PANVK_OHOS_ALLOW_AFBC=1`；默认保持线性兼容。
- 可复现构建：设置 `LC_ALL=C`、`ZERO_AR_DATE=1`、`SOURCE_DATE_EPOCH=1766563200`，并通过 `scripts/render_cross_file.py` 生成路径映射参数。
