[English](README.md) | **简体中文**

<p align="center">
  <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-icon.svg" width="68" height="68" alt="PaeoniaOS 标志" />
</p>

<h1 align="center">PaeoniaOS/mesa-ohos</h1>

<p align="center">
  跨芯片平台共享的 Mesa 3D OpenHarmony WSI 补丁、开源 GPU 驱动配方与 Vulkan ICD 模板
</p>

<p align="center">
  <a href="https://github.com/PaeoniaOS/mesa-ohos/actions/workflows/ci.yml"><img alt="CI 状态" src="https://github.com/PaeoniaOS/mesa-ohos/actions/workflows/ci.yml/badge.svg" /></a>
  <img alt="状态：RFC 与目录骨架（源码待合入）" src="https://img.shields.io/badge/%E7%8A%B6%E6%80%81-RFC%20%E4%B8%8E%E7%9B%AE%E5%BD%95%E9%AA%A8%E6%9E%B6-D97706" />
  <a href="LICENSE"><img alt="许可证：MIT" src="https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF%E8%AF%81-MIT-23644C" /></a>
  <a href="https://paeoniaos.com/zh/architecture/graphics-and-sidecar"><img alt="文档站" src="https://img.shields.io/badge/%E6%96%87%E6%A1%A3-paeoniaos.com-D62846" /></a>
</p>

<p align="center">
  <a href="https://paeoniaos.com/zh/architecture/graphics-and-sidecar">图形栈架构</a> |
  <a href="https://github.com/PaeoniaOS/core">核心运行时</a> |
  <a href="https://github.com/PaeoniaOS/PaeoniaOS">旗舰主仓</a> |
  <a href="https://github.com/PaeoniaOS-Devices">PaeoniaOS-Devices</a>
</p>

> [!IMPORTANT]
> **状态：RFC 与目录骨架（源码待合入）。**
> 本仓库目前仅包含规划目录结构与 RFC 说明文档，**尚未合入可编译的 Mesa 补丁、构建脚本或 Vulkan ICD JSON 文件**；当前 CI 仅执行文档与仓库卫生校验，不执行代码编译。

> [!NOTE]
> PaeoniaOS **并非独立操作系统**或发行版，不开发新操作系统。后续合入源码后，本仓库将仅收录遵循 `MIT` 协议的补丁、Meson/GN 构建配方与纯文本清单（零二进制），服务 **路线 A（纯开源）** 图形启动与开源 Mesa 回退，详见 [`PaeoniaOS/.github/LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md)。

## 在核心运行时栈中的位置

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/core-runtime-stack-zh-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/core-runtime-stack-zh-light.svg" />
    <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/core-runtime-stack-zh-light.svg" alt="PaeoniaOS 核心运行时全景与 Mesa 3D 图形路径" width="100%" />
  </picture>
</p>

## 目录与驱动覆盖

| 目录 | 范围 |
| :--- | :--- |
| [`wsi-ohos/`](wsi-ohos/README.zh-CN.md) | 面向 OpenHarmony NativeWindow 与 DRM-KMS 的 Mesa EGL / Vulkan WSI 补丁，各 GPU 方向共用。 |
| [`turnip/`](turnip/README.zh-CN.md) | 高通 Adreno 驱动配方，覆盖 `Turnip` Vulkan 与 `Freedreno FD5xx`。 |
| [`panvk/`](panvk/README.zh-CN.md) | Arm Mali `Panfrost` 与 `PanVK` 配方及 OpenHarmony 编译补丁。 |
| [`venus/`](venus/README.zh-CN.md) | VirtIO-GPU `Venus` 与 `Zink` 配方，协同 Imagination `PowerVR` 实验性加速。 |
| [`icd/`](icd/README.zh-CN.md) | 纯文本 Vulkan ICD JSON 清单与 EGL 加载配置模板。 |
| [`scripts/`](scripts/README.zh-CN.md) | Meson 交叉配置文件、补丁应用脚本与离线语法检查工具。 |

<details>
<summary>芯片平台与 GPU 覆盖细目</summary>

- **高通 Adreno（`turnip/`）**：新一代 `Turnip` Vulkan 面向 `SM8250` / `SM8550` / `SM8850`，旧代 `Freedreno FD5xx` 面向 `SDM660`（Adreno 512）。
- **Arm Mali / Immortalis（`panvk/`）**：提供 Mali 与 Immortalis 平台的纯开源启动及回退驱动。
- **VirtIO 与 PowerVR（`venus/`）**：支持 `Venus` / `Zink` 虚拟化图形，并协同 Imagination `PowerVR`（`pvr` + Zink，如 Apple A9 `S8000` / `S8003`）推进实验性加速。
- 单芯片胶水代码留在对应的 `PaeoniaOS-Devices/*-bsp`，通用 WSI 与 Mesa 编译补丁统一维护在本仓。

</details>

## 参考资料与致谢

- [Mesa 3D 官网](https://www.mesa3d.org/) 与 [Mesa 3D 上游 GitLab](https://gitlab.freedesktop.org/mesa/mesa)（`MIT`）
- [Mesa Freedreno / Turnip 文档](https://docs.mesa3d.org/drivers/freedreno.html)（`MIT`）
- [Mesa Panfrost / PanVK 文档](https://docs.mesa3d.org/drivers/panfrost.html)（`MIT`）
- [Mesa PowerVR 文档](https://docs.mesa3d.org/drivers/powervr.html)（`MIT`）
- [Mesa Venus 文档](https://docs.mesa3d.org/drivers/venus.html)、[Mesa Zink 文档](https://docs.mesa3d.org/drivers/zink.html) 与 [`virglrenderer`](https://gitlab.freedesktop.org/virgl/virglrenderer)（`MIT`）
- [Khronos Vulkan](https://www.vulkan.org/)、[Linux DRM/KMS 文档](https://docs.kernel.org/gpu/index.html) 与 [OpenHarmony 官网](https://www.openharmony.cn/)
- 完整 52 条上游参考资料目录：[paeoniaos.com/zh/community/references](https://paeoniaos.com/zh/community/references)

## 协作与协议

> [!TIP]
> 新增跨芯片平台 GPU 驱动方向前，请先提交 [公共模块认领 RFC](https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml)。

- 提交须附带 DCO 1.1 签名（`git commit -s`），完整保留原作者 Git 署名。
- 采用 [MIT](LICENSE) 协议，与上游 Mesa 3D 兼容。独立开源项目，与任何芯片或设备厂商无隶属关系。
