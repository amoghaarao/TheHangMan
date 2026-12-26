# Build on Windows with: pyinstaller --noconfirm --clean TheHangman.spec
from kivy.tools.packaging.pyinstaller_hooks import get_deps_minimal, get_hooks

kivy_hooks = get_hooks()
kivy_deps = get_deps_minimal()
a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=kivy_deps['binaries'],
    datas=[('words.txt', '.')],
    hiddenimports=kivy_deps['hiddenimports'],
    hookspath=kivy_hooks['hookspath'],
    hooksconfig={},
    runtime_hooks=kivy_hooks['runtime_hooks'],
    excludes=kivy_deps['excludes'],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, a.binaries, a.datas, [], name='TheHangman', debug=False, bootloader_ignore_signals=False, strip=False, upx=True, console=False)
