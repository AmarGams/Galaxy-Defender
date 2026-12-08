[app]

title = Galaxy Defender
package.name = galaxydefender
package.domain = org.amargams

source.dir = kivy_app
source.include_exts = py,png,jpg,jpeg,gif,mp3,wav,ogg,txt
icon.filename = icon_launcher.png
presplash.filename = icon_launcher.png

source.exclude_dirs = tests, bin, .github, .git, .buildozer
source.exclude_patterns = Galaxy-Defender-Pydroid3.zip,*.yml,*.yaml,*.md,*.zip,*.ipynb

version = 1.4
android.numeric_version = 4

requirements = python3,kivy

orientation = landscape
fullscreen = 1

android.permissions = INTERNET,VIBRATE

android.api = 35
android.minapi = 24
android.accept_sdk_license = True
android.archs = arm64-v8a
android.extra_manifest_application_arguments = android:hardwareAccelerated="false"

p4a.branch = develop
p4a.bootstrap = sdl2

[buildozer]

log_level = 2
warn_on_root = 0
