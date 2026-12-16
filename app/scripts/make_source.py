"""Writes the AltStore/SideStore source JSON for the newest app build.

SideStore and AltStore read this file to show Instaclean and offer updates.
Usage: make_source.py VERSION BUILD IPA_PATH DOWNLOAD_URL > source.json
"""
import json, os, sys, datetime

version, build, ipa, url = sys.argv[1:5]
repo = "https://github.com/SmaranKudapa/Instaclean"
raw = "https://raw.githubusercontent.com/SmaranKudapa/Instaclean/main"
source = {
    "name": "Instaclean",
    "identifier": "io.github.smarankudapa.instaclean.source",
    "subtitle": "Instagram without Reels",
    "description": "Instaclean is Instagram without Reels: no toolbar, no Reels, optional Stories and feed switches.",
    "sourceURL": repo + "/releases/latest/download/source.json",
    "iconURL": raw + "/app/Resources/Assets.xcassets/AppIcon.appiconset/icon-1024.png",
    "website": repo,
    "tintColor": "#1fae9b",
    "apps": [{
        "name": "Instaclean",
        "bundleIdentifier": "io.github.smarankudapa.instaclean",
        "developerName": "Smaran Kudapa",
        "subtitle": "Instagram without Reels",
        "localizedDescription": (
            "Instagram's website in a full-screen app with Instaclean built in: Reels are gone, "
            "search shows accounts only, and Stories and the Home feed can be switched off. "
            "Script fixes download automatically; app updates appear here."
        ),
        "iconURL": raw + "/app/Resources/Assets.xcassets/AppIcon.appiconset/icon-1024.png",
        "tintColor": "#1fae9b",
        "category": "social",
        "versions": [{
            "version": version,
            "buildVersion": build,
            "date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "localizedDescription": "Latest build of Instaclean.",
            "downloadURL": url,
            "size": os.path.getsize(ipa),
            "minOSVersion": "16.0",
        }],
        "appPermissions": {
            "entitlements": [],
            "privacy": {
                "NSCameraUsageDescription": "Instagram uses the camera when you take a photo or video to post.",
                "NSMicrophoneUsageDescription": "Instagram uses the microphone when you record a video.",
                "NSPhotoLibraryUsageDescription": "Instagram uses your photos when you choose something to post or send.",
            },
        },
    }],
    "news": [],
}
json.dump(source, sys.stdout, indent=2)
