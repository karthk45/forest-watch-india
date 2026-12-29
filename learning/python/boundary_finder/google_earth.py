"""Best-effort Google Earth Pro launch and search for manual inspection.

Google Earth Pro does not expose a stable Python interface for determining
whether a search result contains an extractable boundary polygon. This module
opens the application and enters the forest name, then leaves that judgement
to the operator.
"""

import shutil
import subprocess
import time
from pathlib import Path


KNOWN_EXECUTABLES = (
    Path(r"C:\Program Files\Google\Google Earth Pro\client\googleearth.exe"),
    Path(r"C:\Program Files (x86)\Google\Google Earth Pro\client\googleearth.exe"),
)


def find_google_earth_executable():
    """Return a likely Google Earth Pro executable path, or None."""
    on_path = shutil.which("googleearth.exe")
    if on_path:
        return Path(on_path)
    for candidate in KNOWN_EXECUTABLES:
        if candidate.is_file():
            return candidate
    return None


def open_search(forest_name):
    """Launch Google Earth Pro and try to search for a forest by name.

    Returns a short status message. UI automation is best effort because
    keyboard focus and application layout can vary between installations.
    """
    executable = find_google_earth_executable()
    if executable is None:
        return "Google Earth Pro was not found; search must be done manually."

    try:
        subprocess.Popen([str(executable)])
    except OSError as error:
        return f"Google Earth Pro could not be launched: {error}"

    try:
        import pyautogui

        time.sleep(8)
        pyautogui.hotkey("ctrl", "f")
        pyautogui.write(forest_name, interval=0.03)
        pyautogui.press("enter")
        return "Google Earth Pro opened and the forest name was entered for search."
    except Exception as error:
        return (
            "Google Earth Pro opened, but automatic typing did not complete "
            f"({error}). Search for the forest manually."
        )
