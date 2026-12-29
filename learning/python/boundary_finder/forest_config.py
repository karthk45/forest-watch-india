"""Editable forest metadata and project paths for Forest Watch India.

Names, state lists, and confirmation status are kept here so discovery tools
can share one source of configuration. Only Nallamala is the confirmed pilot;
the other entries remain provisional working-list items.
"""

from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parents[2]
DATA_FORESTS_DIR = PROJECT_ROOT / "data" / "forests"


FORESTS = [
    {
        "name": "Nallamala Forest",
        "aliases": ["Nallamala"],
        "states": ["Andhra Pradesh", "Telangana"],
        "status": "confirmed-pilot",
        "folder_name": "Nallamala",
    },
    {
        "name": "Great Himalayan National Park",
        "states": ["Himachal Pradesh"],
        "status": "provisional",
        "folder_name": "Great_Himalayan_National_Park",
    },
    {
        "name": "Dudhwa Forest Landscape",
        "states": ["Uttar Pradesh"],
        "status": "provisional",
        "folder_name": "Dudhwa_Forest_Landscape",
    },
    {
        "name": "Aravalli Forest Landscape",
        "states": ["Rajasthan", "Haryana"],
        "status": "provisional",
        "folder_name": "Aravalli_Forest_Landscape",
    },
    {
        "name": "Kanha National Park",
        "states": ["Madhya Pradesh"],
        "status": "provisional",
        "folder_name": "Kanha_National_Park",
    },
    {
        "name": "Silent Valley National Park",
        "states": ["Kerala"],
        "status": "provisional",
        "folder_name": "Silent_Valley_National_Park",
    },
    {
        "name": "Nilgiri Biosphere Reserve",
        "states": ["Tamil Nadu", "Kerala", "Karnataka"],
        "status": "provisional",
        "folder_name": "Nilgiri_Biosphere_Reserve",
    },
    {
        "name": "Pichavaram Mangrove Forest",
        "states": ["Tamil Nadu"],
        "status": "provisional",
        "folder_name": "Pichavaram_Mangrove_Forest",
    },
]


def find_forest(name):
    """Return a configured forest by case-insensitive name, or None."""
    normalized_name = name.strip().casefold()
    for forest in FORESTS:
        names = [forest["name"], *forest.get("aliases", [])]
        if any(candidate.casefold() == normalized_name for candidate in names):
            return forest
    return None


def boundary_folder(forest):
    """Return the configured boundary folder without creating it."""
    return DATA_FORESTS_DIR / forest["folder_name"] / "boundary"
