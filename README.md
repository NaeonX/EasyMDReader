# EasyMDReader

EasyMDReader is a lightweight desktop Markdown reader and editor built with PyQt5.

EasyMDReader 是一个基于 PyQt5 的轻量级桌面 Markdown 阅读与编辑工具。

## Features | 功能特性

- Real-time Markdown preview with syntax highlighting.
- Edit mode and read mode with quick switching.
- Table of contents generation and section jumping in read mode.
- Bilingual UI support: English and Simplified Chinese.
- Visible splash screen during startup for better cold-start feedback.

- 支持实时 Markdown 预览与代码高亮。
- 提供编辑模式和阅读模式，可快速切换。
- 阅读模式支持目录生成与章节跳转。
- 支持中英文界面切换。
- 启动时提供可见加载界面，改善冷启动体验。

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

Build the 64-bit application:

构建 64 位程序：

```powershell
pyinstaller --clean -y EasyMDReader_x64.spec
```

Create the portable package:

生成便携包：

```powershell
Compress-Archive -Path dist\EasyMDReader_x64\* -DestinationPath dist\EasyMDReader_x64_portable_v0.1.2.zip -Force
```

Create the installer with Inno Setup:

使用 Inno Setup 生成安装包：

```powershell
iscc EasyMDReader_x64_installer.iss
```

## Output Files | 输出文件

- `dist/EasyMDReader_x64.exe`
- `dist/EasyMDReader_x64_portable_v0.1.2.zip`
- `dist/EasyMDReader_x64_installer_v0.1.2.exe`

## Project Structure | 项目结构

- `main.py`: application entrypoint and UI logic.
- `EasyMDReader_x64.spec`: PyInstaller spec for the 64-bit build.
- `EasyMDReader_x64_installer.iss`: Inno Setup script for the installer build.
- `version_info.txt`: Windows version metadata.
- `changelog.md`: release notes.

- `main.py`：程序入口和界面逻辑。
- `EasyMDReader_x64.spec`：64 位 PyInstaller 打包配置。
- `EasyMDReader_x64_installer.iss`：安装包脚本。
- `version_info.txt`：Windows 版本资源信息。
- `changelog.md`：版本变更记录。

## Current Version | 当前版本

`v0.1.2`
