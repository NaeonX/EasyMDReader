# EasyMDReader

[中文说明](./README_CN.md)

EasyMDReader is a lightweight desktop Markdown reader and editor built with PyQt5.

## Features

- Real-time Markdown preview with syntax highlighting
- Edit mode and read mode with quick switching
- Table of contents generation and section jumping in read mode
- Bilingual UI support: English and Simplified Chinese
- Visible splash screen during startup for better cold-start feedback
- File menu with open, save, and close actions
- Window title shows app name, file name, and current mode
- Mode switch button is placed on the top-right side of the menu bar

## Download

- Download the latest release from the repository release page
- Choose the portable package if you want to unzip and run directly
- Choose the installer package if you want a standard Windows installation

## Usage

- Portable version: download `EasyMDReader_x64_portable_v0.3.1.zip`, extract it, then run `EasyMDReader_x64.exe`
- Installer version: download `EasyMDReader_x64_installer_v0.3.1.exe`, run the installer, and complete the setup

## Requirements

- Windows
- Python 3.13 recommended
- PyQt5
- markdown
- pygments

## Install Dependencies

```powershell
python -m venv .venv
.\.venv\Scripts\pip install -r requirements.txt
```

## Run Locally

```powershell
python main.py
```

## Build

If you need to build the project yourself, use the existing PyInstaller spec and Inno Setup script.

## Output Files

- `dist/EasyMDReader_x64.exe`
- `dist/EasyMDReader_x64_portable_v0.3.1.zip`
- `dist/EasyMDReader_x64_installer_v0.3.1.exe`

## Project Structure

- `main.py`: application entrypoint and UI logic
- `EasyMDReader_x64.spec`: PyInstaller spec for the 64-bit build
- `EasyMDReader_x64_installer.iss`: Inno Setup script for the installer build
- `version_info.txt`: Windows version metadata
- `changelog.md`: release notes
- `LICENSE`: MIT license

## License

This project is licensed under the MIT License.

## Current Version

`v0.3.1`
