[English](README.md) | **简体中文**

# PaeoniaOS/mesa-ohos

跨芯片 Mesa 3D OpenHarmony WSI 补丁、开源 GPU 驱动配方与 Vulkan ICD 模板（`MIT`）。PaeoniaOS 不是独立操作系统或发行版；本仓仅含补丁、Meson/GN 构建配方与文本清单（零二进制），提交须带 DCO 1.1 签名（`git commit -s`），详见 [`LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md)。

## 目录与驱动覆盖

| 目录 | 范围 |
| :--- | :--- |
| [`wsi-ohos/`](wsi-ohos/README.zh-CN.md) | 面向 OpenHarmony NativeWindow 与 DRM-KMS 的 Mesa EGL / Vulkan WSI 补丁，各 GPU 方向共用。 |
| [`turnip/`](turnip/README.zh-CN.md) | 高通 Adreno 配方：新代 `Turnip` Vulkan（`SM8250`/`SM8550`/`SM8850`）与旧代 `Freedreno` `FD5xx`（`SDM660` Adreno 512）。 |
| [`panvk/`](panvk/README.zh-CN.md) | ARM Mali `Panfrost` / `PanVK` 配方与 OHOS 编译补丁。 |
| [`venus/`](venus/README.zh-CN.md) | VirtIO-GPU `Venus` / `Zink` 配方，并协同 Imagination `PowerVR`（`pvr` + Zink，如 Apple A9 `S8000`/`S8003`）实验性加速。 |
| [`icd/`](icd/README.zh-CN.md) | 纯文本 Vulkan ICD JSON 清单（`Turnip`、`PanVK`、`PowerVR`、`Venus`）与 EGL 加载配置模板。 |
| [`scripts/`](scripts/README.zh-CN.md) | Meson 交叉配置文件、补丁应用脚本与离线语法检查工具。 |

单芯片胶水代码留在各自的 `PaeoniaOS-Devices/*-bsp`，通用 WSI 与 Mesa 编译补丁统一维护在本仓，避免多仓重复打补丁。

## 协作与协议

- 开启新的跨芯片 GPU 驱动方向前先提 [公共模块认领 RFC](https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml)；维护者按原署名与 `Signed-off-by` 自主提交。
- 采用 [MIT](LICENSE) 协议，与上游 Mesa 3D 兼容。
