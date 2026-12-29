"""Interactive entry point for the staged forest-boundary workflow."""

from pathlib import Path

import requests

from boundary_discovery import discover, save_result
from boundary_extraction import download_arcgis_layer, list_arcgis_layers, read_kml_polygons
from export_results import export_boundary
from forest_config import boundary_folder, find_forest
from google_earth import open_search
from polygon_processing import validate_feature_collection


def choose_arcgis_geometry(candidates, session):
    """Let the operator review a catalogue item and select its polygon layer."""
    usable = [candidate for candidate in candidates if candidate.get("url")]
    if not usable:
        print("No catalogue candidates included a service URL that can be retrieved.")
        return None

    print("\nReview these service candidates. A title match alone is not proof of boundary fit:")
    for index, candidate in enumerate(usable, start=1):
        title = candidate.get("title") or "(untitled)"
        item_type = candidate.get("type") or "unknown type"
        print(f"{index}. {title} [{item_type}]")
        print(f"   {candidate['url']}")
    choice = input("Select a candidate number, or press Enter to stop: ").strip()
    if not choice:
        return None
    if not choice.isdigit() or not 1 <= int(choice) <= len(usable):
        print("That candidate number is not valid.")
        return None

    candidate = usable[int(choice) - 1]
    if input("Does the source description appear to match this forest study area? (y/N): ").strip().casefold() != "y":
        print("Candidate declined; no geometry was retrieved.")
        return None

    layers = list_arcgis_layers(candidate["url"], session)
    if not layers:
        print("The selected service did not list any layers.")
        return None
    print("\nAvailable service layers:")
    for index, layer in enumerate(layers, start=1):
        print(f"{index}. {layer['name']} (layer id {layer['id']})")
    layer_choice = input("Select a layer number, or press Enter to stop: ").strip()
    if not layer_choice:
        return None
    if not layer_choice.isdigit() or not 1 <= int(layer_choice) <= len(layers):
        print("That layer number is not valid.")
        return None

    layer = layers[int(layer_choice) - 1]
    if input("Do you want to retrieve this layer for geometry validation? (y/N): ").strip().casefold() != "y":
        print("Layer declined; no geometry was retrieved.")
        return None

    collection = download_arcgis_layer(layer["url"], session)
    source = {
        "provider": candidate.get("owner", "ArcGIS Online"),
        "title": candidate.get("title", ""),
        "url": layer["url"],
        "item_page": candidate.get("item_page", ""),
        "type": candidate.get("type", ""),
        "modified": candidate.get("modified_epoch", ""),
        "retrieval_status": "Retrieved as unverified candidate geometry",
    }
    return collection, source


def show_selected_forest(forest):
    """Run the operator-reviewed collection, validation, and export workflow."""
    destination = boundary_folder(forest)
    print()
    print(f"Forest: {forest['name']}")
    print(f"States: {', '.join(forest['states'])}")
    print(f"Configuration status: {forest['status']}")
    print(f"Boundary folder: {destination}")
    if destination.is_dir():
        print("Folder status: already exists")
    else:
        print("Folder status: not found; no folder was created")
    print("\nStarting the Google Earth Pro inspection step...")
    print(open_search(forest["name"]))
    print("\nInspect the result carefully. A place label or highlighted search result is not a boundary polygon.")
    feature_collection = None
    source = {}
    kml_path = input(
        "If you confirmed and exported an actual boundary polygon as KML, enter its file path; otherwise press Enter: "
    ).strip().strip('"')
    if kml_path:
        candidate = Path(kml_path).expanduser()
        if candidate.is_file() and candidate.suffix.casefold() == ".kml":
            try:
                feature_collection = read_kml_polygons(candidate)
                source = {
                    "provider": "Operator-supplied Google Earth Pro export",
                    "title": candidate.name,
                    "url": str(candidate.resolve()),
                    "type": "KML polygon document",
                    "retrieval_status": "Read from local KML; source authority remains unverified",
                }
            except (OSError, ValueError) as error:
                print(f"KML extraction failed: {error}")
                print("Continuing with catalogue fallback.")
        else:
            print("That path is not an existing KML file; continuing with catalogue fallback.")

    if feature_collection is None:
        print("Searching the ArcGIS Online public catalogue for leads...")
        session = requests.Session()
        try:
            result = discover(forest, session)
            report_path = save_result(result)
            print(f"Catalogue candidates found: {result['candidate_count']}")
            print(f"Discovery report saved: {report_path}")
            if result["errors"]:
                print(f"Some catalogue queries failed: {len(result['errors'])}")
            chosen = choose_arcgis_geometry(result["candidates"], session)
            if chosen is None:
                print("No geometry was selected. No boundary outputs were created.")
                return
            feature_collection, source = chosen
        except (requests.RequestException, OSError, ValueError, RuntimeError) as error:
            print(f"Catalogue retrieval did not complete: {error}")
            print("No boundary outputs were created.")
            return

    try:
        validation = validate_feature_collection(feature_collection)
    except (TypeError, ValueError) as error:
        print(f"Geometry validation rejected the candidate: {error}")
        print("No boundary outputs were created.")
        return

    print(f"Geometry type: {validation['geometry_type']}")
    print(f"Polygon count: {validation['polygon_count']}")
    print(f"Candidate area: {validation['area_km2']:.3f} km²")
    print("Status: geometry is valid, but source authority and boundary fit remain unverified.")
    if input("Export these candidate files for human review? (y/N): ").strip().casefold() != "y":
        print("Export cancelled; no boundary outputs were created.")
        return

    try:
        exported = export_boundary(forest, validation, source)
    except (FileExistsError, OSError, ValueError) as error:
        print(f"Export stopped: {error}")
        return
    print("Candidate files saved:")
    for path in exported["paths"].values():
        print(f"- {path}")
    print(f"Map status: {exported['map_status']}")


def main():
    """Prompt until a known forest is selected or the user exits."""
    print("FOREST WATCH INDIA")
    print("AUTOMATED BOUNDARY COLLECTION SYSTEM")

    while True:
        entered_name = input("\nEnter the forest name: ").strip()
        forest = find_forest(entered_name)
        if forest is not None:
            show_selected_forest(forest)
            return

        print("That forest name is not in the configured working list.")
        choice = input("Enter R to retry or X to exit: ").strip().casefold()
        if choice != "r":
            print("Exiting without changing project files.")
            return


if __name__ == "__main__":
    main()
