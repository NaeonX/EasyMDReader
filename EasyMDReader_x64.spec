# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_data_files

icon_path = 'assets/app.ico'
splash_path = 'assets/splash.png'
version_path = 'version_info.txt'

datas = [('assets/app.ico', 'assets')]
datas += collect_data_files('markdown')
datas += collect_data_files('pygments')

binaries = []

hiddenimports = [
    'PyQt5.QtCore',
    'PyQt5.QtGui',
    'PyQt5.QtWidgets',
    'markdown.extensions.codehilite',
    'markdown.extensions.fenced_code',
    'markdown.extensions.toc',
    'pygments.formatters.html',
    'pygments.lexers.python',
    'pygments.lexers.javascript',
    'pygments.lexers.html',
    'pygments.lexers.css',
    'pygments.lexers.markup',
    'pygments.lexers.shell',
    'pygments.lexers.configs',
    'pygments.styles.default',
]

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'IPython',
        'PIL',
        'matplotlib',
        'numpy',
        'pandas',
        'psutil',
        'scipy',
        'tkinter',
        'tornado',
        'win32com',
        'yaml',
    ],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

splash = Splash(
    splash_path,
    binaries=a.binaries,
    datas=a.datas,
    text_pos=(48, 210),
    text_size=11,
    text_color='white',
    always_on_top=True,
)

exe = EXE(
    pyz,
    a.scripts,
    splash,
    [],
    exclude_binaries=True,
    name='EasyMDReader_x64',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=icon_path,
    version=version_path,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    splash.binaries,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='EasyMDReader_x64',
)
