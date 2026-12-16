import json
import os
import sys
from pathlib import Path


def _resource_path(name: str) -> Path:
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent.parent))
    return base / name


if getattr(sys, "frozen", False):
    user_data = Path(os.environ.get("APPDATA", Path.home())) / "OFFICE Launcher"
    user_data.mkdir(parents=True, exist_ok=True)
    CONFIG_PATH = user_data / "config.json"
else:
    CONFIG_PATH = Path(__file__).resolve().parent.parent / "config.json"


def load_config():
    if not CONFIG_PATH.exists():
        source = _resource_path("config.json")
        if source.exists():
            CONFIG_PATH.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
    with CONFIG_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_config(data):
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with CONFIG_PATH.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
