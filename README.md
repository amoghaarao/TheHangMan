# The Hangman — desktop and Android project

This is a graphical Kivy conversion of the supplied `hangman.py`, using the supplied `words.txt` word bank. It keeps the ten-mistake limit, opening letter reveal for longer words, hint action (costs one mistake), used-letter tracking, and replay via NEW GAME.

## Build the Windows EXE
Run on Windows (not Linux):

```powershell
py -m pip install --upgrade pip
py -m pip install kivy==2.3.1 pyinstaller
pyinstaller --noconfirm --clean TheHangman.spec
```

Output: `dist\TheHangman.exe`.

## Build the Android APK
Use Linux or WSL2 with Java 17 and Android build dependencies installed:

```bash
python3 -m pip install --upgrade pip setuptools wheel "Cython<3" buildozer
buildozer -v android debug
```

Output: `bin/*.apk`. The first Android build downloads the Android SDK/NDK and can take some time.

## One-click cloud build
Push this folder to a GitHub repository, open **Actions**, choose **Build Windows EXE and Android APK**, then click **Run workflow**. When both jobs finish, download the two artifacts from the workflow run. No source changes are needed.


## Easier Windows build
On a Windows PC with Python installed, double-click `BUILD_EXE_ON_WINDOWS.bat`. It installs the build tools and creates `dist\TheHangman.exe`. This batch file is a builder, not the EXE itself.
