# Geometric Dash

This package now includes two ways to run the game:

- `index.html` is the iOS-friendly web app version for Safari, Home Screen installs, and GitHub Pages.
- `main.py` is the original Kivy/Python source package prepared for iOS packaging.

## Play The Web App

Open `index.html` in a browser, or serve the folder locally:

```bash
python -m http.server 8000
```

Then visit:

```text
http://localhost:8000
```

The web app uses the bundled `Background.ogg` / `Background.mp3` music files.

## iPhone / iPad Install

After it is deployed to GitHub Pages, open the Pages URL in Safari, then choose Share > Add to Home Screen.

## Python Version

Run locally on desktop:

```bash
pip install -r requirements.txt
python main.py
```

## Controls

- iPhone/iPad: tap to start, jump, and restart after game over.
- Desktop: keyboard controls still work for testing.

## App Store Publishing

Use `IOS_BUILD_STEPS.md` to build the Xcode project and upload to App Store Connect.
