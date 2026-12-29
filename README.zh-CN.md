[English](README.md) | **简体中文**

# PaeoniaOS / mesa-ohos

**跨芯片通用 Mesa 3D OpenHarmony WSI、Vulkan / OpenGL ES 开源驱动补丁与 ICD 构建配方仓（`MIT`）**

> **社区定位与合规说明**：**把鸿蒙带到更多设备。** PaeoniaOS 是将 HarmonyOS 与 OpenHarmony 移植到非原生硬件的开源社区（并非独立操作系统）。本公开仓库仅接收纯源码、补丁与构建配方（零二进制），提交强制要求 DCO 1.1 签署（`git commit -s`），详见 [`LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md)。

---

## 目录导航

| 目录 | 职责范围 |
| :--- | :--- |
| [`wsi-ohos/`](wsi-ohos/README.zh-CN.md) | 面向 OpenHarmony NativeWindow 与 DRM-KMS 的 Mesa EGL / Vulkan 窗口系统集成（WSI）补丁。 |
| [`turnip/`](turnip/README.zh-CN.md) | 高通 Adreno 开源图形驱动配方与 OHOS 编译补丁，覆盖新代 `Turnip` Vulkan（`SM8250`/`SM8550`/`SM8850`）与旧代 `Freedreno`（`FD5xx`，如 `SDM660` Adreno 512）。 |
| [`panvk/`](panvk/README.zh-CN.md) | ARM Mali Panfrost / PanVK 开源图形驱动配方与 OHOS 编译补丁。 |
| [`venus/`](venus/README.zh-CN.md) | VirtIO-GPU Venus / Zink 半虚拟化与 Vulkan 叠层 OpenGL ES 配方（亦协同 Imagination `PowerVR` `pvr` + Zink 方案，如 Apple A9）。 |
| [`icd/`](icd/README.zh-CN.md) | 纯文本 Vulkan ICD JSON 清单（覆盖 `Turnip`、`PanVK`、`PowerVR`、`Venus`）与 EGL 驱动加载配置模板。 |
| [`scripts/`](scripts/README.zh-CN.md) | Meson 交叉编译配置文件、补丁应用脚本与离线语法校验工具。 |

## 驱动覆盖范围与协同定位

- **通用 WSI 与加载器底座（`wsi-ohos/`、`icd/`）**：各 GPU 驱动方向统一共享的 OpenHarmony NativeWindow / DRM-KMS 窗口系统集成补丁与 ICD 清单模板。
- **高通 Adreno（`Turnip` 与旧代 `Freedreno` `FD5xx`）**：新代 Adreno Vulkan（`Turnip`）与旧代 Adreno 开源驱动（`Freedreno` `FD5xx`，如骁龙 660 `SDM660` Adreno 512）在本仓共用 OHOS WSI 与 Meson 构建基础设施，板级胶水留在各 `PaeoniaOS-Devices/qualcomm-*-bsp`。
- **Imagination `PowerVR`（`pvr` + Zink）**：面向 Apple A9（`S8000` / `S8003`）等平台的实验性 PowerVR Vulkan + Zink 图形加速方向，与本仓 `wsi-ohos/`、`venus/`（Zink 叠层）及 `icd/` 协同演进。
- **ARM Mali（`PanVK` / `Panfrost`）与 VirtIO-GPU（`Venus` / `Zink`）**：与上述方向共用同一套 OHOS WSI 与交叉编译流水线，避免多仓重复打补丁。

## 协同与防重复约定

- 开启新的跨芯片 GPU 驱动方向前，建议先提交 [跨芯片公共模块认领防撞卡](https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml)。
- `PaeoniaOS-Devices/*-bsp` 芯片仓应直接复用本仓 Mesa 配方，避免重复维护多套补丁。
- 外部开发者按自身节奏自主提交并完整保留原始署名与 `Signed-off-by`。

## 开源许可

采用 [MIT License](LICENSE) 发布，与上游 Mesa 3D 社区许可保持兼容。
