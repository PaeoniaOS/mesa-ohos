[English](README.md) | **简体中文**

# 交叉编译与离线校验脚本（`scripts/`）

全部脚本均遵循 `MIT` 协议，兼容 PEP 420 与 `python3 -O -B`（零裸 `assert`）。

| 路径 | 用途 |
| :--- | :--- |
| [`cross/aarch64-linux-ohos-clang.ini`](cross/aarch64-linux-ohos-clang.ini) | 面向 Mesa 27.0 + Rust Kraid 的参数化 Meson 交叉模板（含 `BTI`/`PAC`/`emulated-tls` 与路径映射）。 |
| [`cross/aarch64-linux-ohos-ndk.ini`](cross/aarch64-linux-ohos-ndk.ini) | 面向纯 C/C++ OpenHarmony NDK 构建的精简交叉模板。 |
| [`render_cross_file.py`](render_cross_file.py) | 从环境变量或 CLI 替换 `@PLACEHOLDER@`，拒绝注入字符与未解析占位符，并校验 Meson INI 与字面量语法。 |
| [`apply_patches.py`](apply_patches.py) | 离线统一 diff 与 `series` 校验工具，支持 `--dry-run` 与可选 `git apply --check`。 |
| [`verify_mesa_ohos.py`](verify_mesa_ohos.py) | 全仓离线校验器，覆盖零二进制、路径泄漏、间隔号、SPDX 头、ICD JSON、统一配方 Schema、补丁、Markdown 表格与交叉模板渲染。 |
