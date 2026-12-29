[English](README.md) | **简体中文**

# PaeoniaOS / mesa-ohos

**跨芯片通用 Mesa 3D OpenHarmony WSI、Vulkan / OpenGL ES 开源驱动补丁与 ICD 构建配方仓（`MIT`）**

> **社区定位与合规说明**：**把鸿蒙带到更多设备。** PaeoniaOS 是将 HarmonyOS 与 OpenHarmony 移植到非原生硬件的开源社区（并非独立操作系统）。本公开仓库仅接收纯源码、补丁与构建配方（零二进制），提交强制要求 DCO 1.1 签署（`git commit -s`），详见 [`LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md)。

---

## 目录导航

| 目录 | 职责范围 |
| :--- | :--- |
| [`wsi-ohos/`](wsi-ohos/README.zh-CN.md) | 面向 OpenHarmony NativeWindow 与 DRM-KMS 的 Mesa EGL / Vulkan 窗口系统集成（WSI）补丁。 |
| [`turnip/`](turnip/README.zh-CN.md) | 高通 Adreno Freedreno / Turnip 开源 Vulkan 驱动配方与 OHOS 编译补丁。 |
| [`panvk/`](panvk/README.zh-CN.md) | ARM Mali Panfrost / PanVK 开源图形驱动配方与 OHOS 编译补丁。 |
| [`venus/`](venus/README.zh-CN.md) | 面向早期点亮与容器图形的 VirtIO-GPU Venus / Zink 构建配方。 |
| [`icd/`](icd/README.zh-CN.md) | 纯文本 Vulkan ICD JSON 清单与 EGL 驱动加载配置模板。 |
| [`scripts/`](scripts/README.zh-CN.md) | Meson 交叉编译配置文件、补丁应用脚本与离线语法校验工具。 |

## 协同与防重复约定

- 开启新的跨芯片 GPU 驱动方向前，建议先提交 [跨芯片公共模块认领防撞卡](https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml)。
- `PaeoniaOS-Devices/*-bsp` 芯片仓应直接复用本仓 Mesa 配方，避免重复维护多套补丁。
- 外部开发者按自身节奏自主提交并完整保留原始署名与 `Signed-off-by`。

## 开源许可

采用 [MIT License](LICENSE) 发布，与上游 Mesa 3D 社区许可保持兼容。
