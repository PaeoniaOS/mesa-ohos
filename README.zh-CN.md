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
  <img alt="状态：活跃（已通过离线验证）" src="https://img.shields.io/badge/%E7%8A%B6%E6%80%81-%E6%B4%BB%E8%B7%83%20(%E7%A6%BB%E7%BA%BF%E9%AA%8C%E8%AF%81)-23644C" />
  <a href="LICENSE"><img alt="许可证：MIT" src="https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF%E8%AF%81-MIT-23644C" /></a>
  <a href="https://paeoniaos.com/zh/architecture/graphics-and-sidecar"><img alt="文档站" src="https://img.shields.io/badge/%E6%96%87%E6%A1%A3-paeoniaos.com-D62846" /></a>
</p>

<p align="center">
  <a href="https://paeoniaos.com/zh/architecture/graphics-and-sidecar">图形栈架构</a> |
  <a href="https://github.com/PaeoniaOS/core">核心运行时</a> |
  <a href="https://github.com/PaeoniaOS/PaeoniaOS">旗舰主仓</a> |
  <a href="https://github.com/PaeoniaOS-Devices">PaeoniaOS-Devices</a>
</p>

> [!NOTE]
> PaeoniaOS **并非独立操作系统**或发行版，不开发新操作系统。本仓库仅收录 **UTF-8 纯文本资产**（零二进制）：经脱敏的 OpenHarmony WSI 契约与补丁、Mesa 27.0 PanVK 与 ANGLE-on-PanVK 构建配方、参数化 Meson 交叉编译模板、Khronos Vulkan ICD JSON 清单与离线校验单测，服务 **路线 A（纯开源）** 图形栈。详见 [`NOTICE`](NOTICE) 与 [`PaeoniaOS/.github/LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md)。

> [!IMPORTANT]
> **验证边界说明。** CI 执行仓库卫生、DCO 1.1、SPDX 许可证头、ICD JSON 与配方 Schema 校验、统一 diff 补丁序列校验、交叉配置渲染冒烟与 `python3 -O -B` 单元测试。**CI 不执行全量 Mesa 3D / ANGLE 编译或真机 GPU 渲染验证**，完整编译需用户自行准备上游源码仓与 OpenHarmony NDK/musl 工具链。

## 在核心运行时栈中的位置

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/core-runtime-stack-zh-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/core-runtime-stack-zh-light.svg" />
    <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/core-runtime-stack-zh-light.svg" alt="PaeoniaOS 核心运行时全景与 Mesa 3D 图形路径" width="100%" />
  </picture>
</p>

## 目录布局与状态

| 目录 | 状态 | 范围 |
| :--- | :--- | :--- |
| [`wsi-ohos/`](wsi-ohos/README.zh-CN.md) | 活跃 | OpenHarmony NativeWindow / BufferHandle ABI 契约、`vulkan_ohos_ext_contract.h`、AFBC 与 sync fence 说明及跨栈补丁索引。 |
| [`panvk/`](panvk/README.zh-CN.md) | 已测（离线） | Mesa 27.0 PanVK 配方、上游洁净 `MIT` 补丁 `mr1..mr4`、独立隔离的本地 kbase+OHOS 后端补丁，以及子目录 [`angle-on-panvk/`](panvk/angle-on-panvk/README.zh-CN.md)（`BSD-3-Clause`）。 |
| [`turnip/`](turnip/README.zh-CN.md) | 实验性 | 高通 Adreno `Turnip` / `Freedreno FD5xx` Meson 选项与 `recipe.json` 模板（不收录未经验证的虚构补丁）。 |
| [`venus/`](venus/README.zh-CN.md) | 实验性 | VirtIO-GPU `Venus` / `Zink` Meson 选项与 `recipe.json` 模板，含 `PowerVR` 说明（不收录未验证补丁）。 |
| [`icd/`](icd/README.zh-CN.md) | 活跃 | Khronos Vulkan ICD JSON 模板（`panfrost`、`freedreno`、`lvp`）、`icd.schema.json` 与 GLVND EGL 配置示例。 |
| [`scripts/`](scripts/README.zh-CN.md) | 活跃 | 参数化 Meson 交叉编译模板（`cross/*.ini`）、`render_cross_file.py`、`apply_patches.py` 与 `verify_mesa_ohos.py`。 |
| [`tests/`](tests/) | 活跃 | PEP 420 离线正向与负向边界单元测试套件（`test_mesa_ohos.py`）。 |

## 快速上手（离线校验与交叉配置渲染）

```bash
# 1. 执行全仓完整性、Schema、补丁、SPDX 与卫生校验
python3 -O -B scripts/verify_mesa_ohos.py --root .

# 2. 按 series 离线预检补丁（传入 --target-dir /path/to/mesa 可联动 git apply --check）
python3 -O -B scripts/apply_patches.py --series panvk/patches/series --dry-run

# 3. 渲染参数化 Meson 交叉编译配置文件
python3 -O -B scripts/render_cross_file.py \
  --template scripts/cross/aarch64-linux-ohos-ndk.ini \
  --set OHOS_NDK_ROOT=/opt/ohos-ndk \
  --set LLVM_BIN=/opt/ohos-ndk/llvm/bin \
  --set OHOS_SYSROOT=/opt/ohos-ndk/sysroot \
  --set MESA_SRC=/opt/src/mesa \
  --set BUILD_DIR=/opt/build/mesa \
  --set WORKSPACE_MAP_ROOT=/opt \
  --output /opt/build/cross-ohos.ini

# 4. 运行离线与负向边界单元测试
python3 -O -B -m unittest discover -s tests -v
```

## 多许可证说明

- 主许可证：**[`MIT`](LICENSE)**（`LICENSES/MIT.txt`），覆盖本仓自研脚本、交叉配置模板、构建配方、ICD 清单、`wsi-ohos/` 与 `panvk/patches/mr1..mr4`。
- `panvk/angle-on-panvk/patches/`：**[`BSD-3-Clause`](LICENSES/BSD-3-Clause.txt)**（与上游 ANGLE 协议一致，宽松且兼容 `MIT`）。
- `panvk/patches/local/0001-panvk-kbase-ohos-backend.patch` 内的 `include/drm-uapi/mali_kbase_ioctl.h`：**[`GPL-2.0 WITH Linux-syscall-note`](LICENSES/GPL-2.0-WITH-Linux-syscall-note.txt)**（Linux 内核用户态 API 头文件标准豁免）。
- 完整归属清单详见 [`NOTICE`](NOTICE)。

## 参考资料与致谢

- [Mesa 3D 官网](https://www.mesa3d.org/) 与 [Mesa 3D 上游 GitLab](https://gitlab.freedesktop.org/mesa/mesa)（`MIT`）
- [ANGLE 项目](https://chromium.googlesource.com/angle/angle)（`BSD-3-Clause`）
- [Mesa Freedreno / Turnip 文档](https://docs.mesa3d.org/drivers/freedreno.html) 与 [Panfrost / PanVK 文档](https://docs.mesa3d.org/drivers/panfrost.html)（`MIT`）
- [Mesa PowerVR 文档](https://docs.mesa3d.org/drivers/powervr.html)、[Venus 文档](https://docs.mesa3d.org/drivers/venus.html) 与 [Zink 文档](https://docs.mesa3d.org/drivers/zink.html)（`MIT`）
- [Khronos Vulkan](https://www.vulkan.org/)、[Linux DRM/KMS 文档](https://docs.kernel.org/gpu/index.html) 与 [OpenHarmony 官网](https://www.openharmony.cn/)

## 协作

> [!TIP]
> 新增跨芯片平台顶层 GPU 驱动方向前，请先提交 [公共模块认领 RFC](https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml)。

- 提交须附带 DCO 1.1 签名（`git commit -s`），完整保留原作者 Git 署名。
- 独立开源项目，与任何芯片或设备厂商无隶属关系。
