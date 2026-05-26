name = "houdini"
version = "20.5.487"

requires = [
    "python-3.11",
]

tools = [
    "houdini",
    "houdinifx",
    "houdinicore",
    "hmaster-ng",
    "hescape",
    "hython",
    "hython3.11",
    "mantra",
    "karma",
    "karma_cc",
]

_category = "app"
_data = {
    "label": "SideFX Houdini 20.5.487",
    "color": "#FF6600",
}
_profile = {
    "user_app_dirs": {
        "darwin": "~/Library/Preferences/houdini",
        "linux": "~/houdini",
        "win32": "~/Documents/houdini",
    },
    "env_var": "HOUDINI_USER_PREF_DIR",
    "version_subdir_format": "{version}",
    "plugin_dirs": ["dso", "otls", "scripts"],
    "exclude_dirs": ["backup", "temp"],
}


def commands():
    import os
    import sys

    global env

    _houdini_locations = {
        "darwin": [
            "/Applications/Houdini/Houdini20.5.487/Frameworks/Houdini.framework/Versions/20.5/Resources",
            "/Applications/Houdini/Houdini20.5.487",
        ],
        "linux": [
            "/opt/hfs20.5.487",
            "/usr/local/hfs20.5.487",
        ],
        "win32": [
            "C:/Program Files/Side Effects Software/Houdini 20.5.487",
        ],
    }

    platform = sys.platform
    locations = _houdini_locations.get(platform, [])

    hfs = None
    for loc in locations:
        if os.path.exists(loc):
            hfs = loc
            break

    if "HFS" in os.environ:
        hfs = os.environ["HFS"]

    if not hfs:
        raise RuntimeError(
            f"Houdini 20.5 not found.\nSearched: {locations}\nSet HFS to override."
        )

    env.HFS.set(hfs)
    env.HOUDINI_VERSION.set("20.5")
    env.PATH.prepend(f"{hfs}/bin")

    if platform == "win32":
        env.PYTHONPATH.prepend(f"{hfs}/python311/lib/site-packages")
    else:
        env.PYTHONPATH.prepend(f"{hfs}/python/lib/python3.11/site-packages")

    env.HOUDINI_DSO_PATH.prepend(f"{hfs}/dso")
    env.HOUDINI_OTL_PATH.prepend(f"{hfs}/otls")
    env.HOUDINI_SCRIPT_PATH.prepend(f"{hfs}/scripts")

    if platform == "darwin":
        env.DYLD_LIBRARY_PATH.prepend(f"{hfs}/lib")
    elif platform == "linux":
        env.LD_LIBRARY_PATH.prepend(f"{hfs}/lib")

    env.HOUDINI_NO_START_PAGE_SPLASH.set("1")
    env.HOUDINI_ANONYMOUS_STATISTICS.set("0")
