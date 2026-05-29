# Geometric Dash — iOS/App Store Build Steps

This package is cleaned for iOS packaging, but the final IPA must be built on macOS using Xcode and an Apple Developer account.

## 1. Requirements

- macOS
- Xcode 26 or later for App Store uploads from April 28, 2026 onward
- Apple Developer Program account
- Homebrew
- Python 3
- kivy-ios

## 2. Install tools on Mac

```bash
brew install autoconf automake libtool pkg-config
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install kivy-ios
```

## 3. Build Kivy for iOS

From the parent folder of this project:

```bash
toolchain build python3 kivy
```

## 4. Create the Xcode project

```bash
toolchain create GeometricDash ./GeometricDash_iOS_Ready
```

Then open:

```bash
open GeometricDash-ios/GeometricDash.xcodeproj
```

## 5. Configure in Xcode

Set the following:

- Bundle Identifier: use your own unique ID, for example `com.yourschool.geometricdash`
- Team: your Apple Developer team
- Display Name: Geometric Dash
- Version: 1.0.0
- Build: 1
- Deployment target: choose the oldest iOS version you want to support
- Orientation: Landscape
- Signing: Automatically manage signing
- App icon: replace the placeholder with a proper 1024x1024 icon and required icon set

## 6. Archive and upload

In Xcode:

1. Select `Any iOS Device` as the target.
2. Product → Archive.
3. Distribute App.
4. App Store Connect.
5. Upload.

## 7. App Store Connect checklist

Prepare:

- App name
- Subtitle
- Description
- Keywords
- Support URL
- Privacy Policy URL
- Screenshots for required iPhone/iPad sizes
- Age rating
- App category: Games
- Test account if Apple Review needs login access

## 8. Notes about this conversion

The project was adjusted for mobile by:

- Using writable app data storage for `users.json` and `highscore.txt`
- Keeping desktop window sizing only for desktop testing
- Updating the instruction text from keyboard-only controls to tap controls
- Removing IDE/cache files from the release package
- Keeping the bundled background audio files

The final App Store approval still depends on Apple review requirements, signing, screenshots, privacy information, and successful testing on real iOS devices.
