# EasyMDReader

EasyMDReader is a lightweight desktop Markdown reader and editor built with PyQt5.

EasyMDReader 是一个基于 PyQt5 的轻量级桌面 Markdown 阅读与编辑工具。

## Features | 功能特性

- Real-time Markdown preview with syntax highlighting.
- Edit mode and read mode with quick switching.
- Table of contents generation and section jumping in read mode.
- Bilingual UI support: English and Simplified Chinese.
- Visible splash screen during startup for better cold-start feedback.
- File menu with open, save, and close actions.
- Window title shows app name, file name, and current mode.
- Mode switch button is placed on the top-right side of the menu bar.

- 支持实时 Markdown 预览与代码高亮。
- 提供编辑模式和阅读模式，可快速切换。
- 阅读模式支持目录生成与章节跳转。
- 支持中英文界面切换。
- 启动时提供可见加载界面，改善冷启动体验。
- 新增文件菜单，包含打开、保存和关闭程序。
- 标题栏显示程序名、文件名和当前模式。
- 模式切换按钮位于菜单栏右上角。

## Download | 下载方式

- Download the latest release from the repository release page.
- Choose the portable package if you want to unzip and run directly.
- Choose the installer package if you want a standard Windows installation.

- 请从仓库的 Release 页面下载最新版本。
- 如果你希望解压后直接使用，请下载便携版压缩包。
- 如果你希望标准安装到 Windows，请下载安装包。

## Usage | 使用方法

- Portable version: download `EasyMDReader_x64_portable_v0.2.1.zip`, extract it, then run `EasyMDReader_x64.exe`.
- Installer version: download `EasyMDReader_x64_installer_v0.2.1.exe`, run the installer, and complete the setup.

- 便携版：下载 `EasyMDReader_x64_portable_v0.2.1.zip`，解压后运行 `EasyMDReader_x64.exe`。
- 安装版：下载 `EasyMDReader_x64_installer_v0.2.1.exe`，运行安装程序并完成安装。

## Requirements | 运行环境

- Windows
- Python 3.13 recommended
- PyQt5
- markdown
- pygments

## Install Dependencies | 安装依赖

```powershell
python -m venv .venv
.\.venv\Scripts\pip install -r requirements.txt
```

## Run Locally | 本地运行

```powershell
python main.py
```

## Build | 打包

If you need to build the project yourself, use the existing PyInstaller spec and Inno Setup script.

如果你需要自行构建项目，可以使用仓库内已有的 PyInstaller 配置和 Inno Setup 安装脚本。

## Output Files | 输出文件

- `dist/EasyMDReader_x64.exe`
- `dist/EasyMDReader_x64_portable_v0.2.1.zip`
- `dist/EasyMDReader_x64_installer_v0.2.1.exe`

## Project Structure | 项目结构

- `main.py`: application entrypoint and UI logic.
- `EasyMDReader_x64.spec`: PyInstaller spec for the 64-bit build.
- `EasyMDReader_x64_installer.iss`: Inno Setup script for the installer build.
- `version_info.txt`: Windows version metadata.
- `changelog.md`: release notes.
- `LICENSE`: MIT license.

- `main.py`：程序入口和界面逻辑。
- `EasyMDReader_x64.spec`：64 位 PyInstaller 打包配置。
- `EasyMDReader_x64_installer.iss`：安装包脚本。
- `version_info.txt`：Windows 版本资源信息。
- `changelog.md`：版本变更记录。
- `LICENSE`：MIT 开源许可证。

## License | 开源许可证

This project is licensed under the MIT License.

本项目采用 MIT License 开源。

## Current Version | 当前版本

`v0.2.1`
