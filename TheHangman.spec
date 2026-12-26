# Build on Windows with: pyinstaller --noconfirm --clean TheHangman.spec
from PyInstaller.utils.hooks import collect_all
kivy_datas, kivy_binaries, kivy_hidden = collect_all('kivy')
a = Analysis(['main.py'], pathex=[], binaries=kivy_binaries, datas=kivy_datas + [('words.txt', '.')], hiddenimports=kivy_hidden, hookspath=[], hooksconfig={}, runtime_hooks=[], excludes=[], noarchive=False)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, a.binaries, a.datas, [], name='TheHangman', debug=False, bootloader_ignore_signals=False, strip=False, upx=True, console=False)
