import sys
from PyInstaller.utils.hooks import collect_submodules

block_cipher = None

# подтягиваем всё из PySide6
hiddenimports = collect_submodules('PySide6')

a = Analysis(
    ['python/main.py'],
    pathex=['.'],
    binaries=[
        ('build/Desktop_Qt_6_11_0-Debug/cpp/mycpp*.so', '.'),   # Linux/macOS
    ],
    datas=[],
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='qt_app',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,  # ← GUI приложение
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='qt_app',
)