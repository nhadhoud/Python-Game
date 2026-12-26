import json
import os
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

DEFAULTS = {
    "difficulty": "normal",
    "width": 800,
    "height": 600,
    "red": 0,
    "blue": 255,
    "green": 0,
    "player_name": ""
}


def settingsPath():
    home = Path.home()
    if sys.platform == "win32":
        folder = Path(os.getenv("LOCALAPPDATA") or home / "AppData" / "Local")
    elif sys.platform == "darwin":
        folder = home / "Library" / "Application Support"
    else:
        folder = Path(os.getenv("XDG_CONFIG_HOME") or home / ".config")
    return folder / "Python-Game" / "settings.json"


def settingsValues(data):
    if not isinstance(data, dict):
        return list(DEFAULTS.values())
    values = DEFAULTS.copy()
    if data.get("difficulty") in ("easy", "normal", "hard", "very hard"):
        values["difficulty"] = data["difficulty"]
    for key in ("width", "height"):
        value = data.get(key)
        if type(value) is int and value > 0:
            values[key] = value
    for key in ("red", "blue", "green"):
        value = data.get(key)
        if type(value) is int and 0 <= value <= 255:
            values[key] = value
    if isinstance(data.get("player_name"), str):
        values["player_name"] = data["player_name"]
    return list(values.values())


def loadSettings():
    try:
        return settingsValues(json.loads(settingsPath().read_text(encoding="utf-8")))
    except FileNotFoundError:
        pass
    except (OSError, ValueError):
        print("Could not read settings JSON; using defaults.")
        return list(DEFAULTS.values())

    settings = list(DEFAULTS.values())
    try:
        lines = Path(__file__).with_name("Settings.txt").read_text().splitlines()
        if len(lines) < 6:
            raise ValueError
        legacy = [lines[0], *map(int, lines[1:6]), lines[6] if len(lines) > 6 else ""]
        settings = settingsValues(dict(zip(DEFAULTS, legacy)))
    except FileNotFoundError:
        pass
    except (OSError, ValueError):
        print("Could not read legacy settings; using defaults.")

    saveSettings(settings)
    return settings


def saveSettings(settings):
    path = settingsPath()
    tempPath = None
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as file:
            tempPath = Path(file.name)
            json.dump(dict(zip(DEFAULTS, settings)), file, indent=2, ensure_ascii=False)
            file.write("\n")
        tempPath.replace(path)
    except OSError:
        print("Could not save settings JSON.")
    finally:
        if tempPath is not None:
            try:
                tempPath.unlink(missing_ok=True)
            except OSError:
                pass
