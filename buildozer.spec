[app]

# (str) Title of your application
title = Rescue Connect

# (str) Package name
package.name = rescueconnect

# (str) Package domain (needed for android/ios packaging)
package.domain = org.rescueconnect

# (source.dir) Source code directory (where the main.py is)
source.dir = .

# (list) Source includes patterns, e.g. ['images/*', 'data/*']
source.include_exts = py,png,jpg,kv,atlas,html

# (list) List of inclusions using pattern matching
#source.include_patterns = assets/*,images/*.png

# (list) Source excludes patterns, e.g. ['tests/*', 'bin/*']
source.exclude_exts = spec

# (list) List of directory to exclude (let empty to not exclude anything)
source.exclude_dirs = tests, bin, cache, venv

# (list) List of exclusions using pattern matching
# source.exclude_patterns = license,images/*/*.jpg

# (str) Application versioning (method 1)
version = 0.1

# (str) Application versioning (method 2)
# version.regex = __version__ = ['"](.*)['"]
# version.filename = %(source.dir)s/main.py

# (list) Application requirements
# comma separated e.g. requirements = sqlite3,kivy
requirements = python3,kivy,kivymd,requests,geopy,pillow,plyer

# (str) Supported orientation (landscape, portrait or all)
orientation = portrait

# (list) list of service to declare
#services = NAME:ENTRYPOINT_TO_SERVICE [,NAME2:ENTRY_POINT_TO_SERVICE2] [...]


#
# Android specific
#

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (str) Supported orientations. Possible values are: landscape, portrait, all, sensor, sensorPortrait, sensorLandscape
android.orientation = portrait

# (list) Permissions
android.permissions = INTERNET,ACCESS_FINE_LOCATION,ACCESS_COARSE_LOCATION,CAMERA,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE,ACCESS_NETWORK_STATE

# (int) Target Android API, should be as high as possible.
android.api = 31

# (int) Minimum API your APK will support.
android.minapi = 21

# (int) Android SDK version to use
android.sdk = 33

# (str) Android NDK version to use
android.ndk = 25b

# (bool) Use --private data storage (True) or --dir public storage (False)
android.private_storage = True

# (str) Android app theme, default is ok for Kivy-based app
# android.theme = "@android:style/Theme.NoTitleBar"

# (bool) Copy library instead of making a libpymodules.so
android.copy_libs = 1

# (str) The Android arch to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
android.archs = arm64-v8a,armeabi-v7a

# (bool) Enable AndroidX support
android.enable_androidx = True

# (str) Android logcat filters to use
#android.logcat_filters = *:S python:D

# (str) android.uses_sdk deprecated and replaced by android.minapi and android.api (if not set defaults to 4 as before). Still available for backward compatibility.
# android.uses_sdk = False

# (bool) Indicate if the app needs internet connection
android.network_access_permission = True

#
# Python for android (p4a) specific
#

# (str) python for android git repo URL
p4a.url = https://github.com/kivy/python-for-android

# (str) python for android branch to use, defaults to master
p4a.branch = develop

# (str) python for android git specific commit to use, defaults to HEAD, must be within --branch
# p4a.commit = HEAD

# (str) python for android directory (if empty, it will be automatically cloned from the url above)
#p4a.dir = ../python-for-android


#
# iOS specific
#

# (bool) Force iPhone orientation (True) or honor system orientation (False)
ios.kivy_ios_dir = ../kivy-ios

# Alternately, specify the URL and branch of a git checkout:
ios.kivy_ios_url = https://github.com/kivy/kivy-ios
ios.kivy_ios_branch = master

# Another platform dependency: ios-deploy
# Uncomment to use a custom checkout
ios.ios_deploy_dir = ../ios-deploy

# (bool) Whether or not to sign the code
ios.sign_allowed = False


[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning upon buildozer run if buildozer.spec is older than buildozer.py
warn_on_root = 1

# (str) Path to build artifact storage, absolute or relative to spec file
# build_dir = .buildozer

# (str) Path to build output (i.e. where you want the built apk, ipa or exe to be placed)
bin_dir = ./bin
