"""Current eight study-region identities and project paths.

Boundary candidates remain subject to the documented limitations and AOI
readiness checks; this configuration does not imply legal boundary approval.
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
        "status": "selected-candidate",
        "folder_name": "Nallamala_Forest",
    },
    {
        "name": "Great Himalayan National Park",
        "states": ["Himachal Pradesh"],
        "status": "selected-candidate-with-limitations",
        "folder_name": "Great_Himalayan_National_Park",
    },
    {
        "name": "Dudhwa National Park",
        "states": ["Uttar Pradesh"],
        "status": "selected-candidate-needs-scope-fix",
        "folder_name": "Dudhwa_Forest_Landscape",
    },
    {
        "name": "Sariska Tiger Reserve",
        "states": ["Rajasthan"],
        "status": "selected-candidate-with-limitations",
        "folder_name": "Sariska_Tiger_Reserve",
    },
    {
        "name": "Kanha National Park",
        "states": ["Madhya Pradesh"],
        "status": "selected-candidate-with-limitations",
        "folder_name": "Kanha_National_Park",
    },
    {
        "name": "Periyar Tiger Reserve",
        "states": ["Kerala"],
        "status": "selected-candidate-needs-full-boundary",
        "folder_name": "Periyar_Tiger_Reserve",
    },
    {
        "name": "Nilgiri Biosphere Reserve",
        "states": ["Tamil Nadu", "Kerala", "Karnataka"],
        "status": "selected-candidate-multipart",
        "folder_name": "Nilgiri_Biosphere_Reserve",
    },
    {
        "name": "Bhitarkanika Wildlife Sanctuary",
        "states": ["Odisha"],
        "status": "selected-candidate-with-limitations",
        "folder_name": "Bhitarkanika_Wildlife_Sanctuary",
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
