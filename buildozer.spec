[app]
title = The Hangman
package.name = thehangman
package.domain = org.studentgames
source.dir = .
source.include_exts = py,txt
version = 1.0
requirements = python3==3.11.13,hostpython3==3.11.13,kivy==2.3.1
orientation = portrait
fullscreen = 0
android.permissions =
android.api = 35
android.minapi = 23
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
p4a.bootstrap = sdl2

[buildozer]
log_level = 2
warn_on_root = 1