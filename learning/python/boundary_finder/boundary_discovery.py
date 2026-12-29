"""
Forest Watch India — Boundary Source Discovery (Stage 4)

Searches ArcGIS Online's public catalogue for possible boundary datasets.
It records candidate sources only. It does not approve or download boundaries.

Run from the project folder:
    .venv\\Scripts\\python.exe learning\\python\\boundary_finder\\boundary_discovery.py

Run for one forest:
    .venv\\Scripts\\python.exe learning\\python\\boundary_finder\\boundary_discovery.py --forest Nallamala
"""

import argparse
import csv
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

from forest_config import FORESTS, PROJECT_ROOT, find_forest

SCRIPT_DIR = Path(__file__).resolve().parent
REPORTS_DIR = SCRIPT_DIR / "reports"

SEARCH_URL = "https://www.arcgis.com/sharing/rest/search"
HEADERS = {"User-Agent": "ForestWatchIndiaBoundaryDiscovery/0.1 (educational research)"}


def safe_name(value):
    return re.sub(r'[<>:"/\\\\|?*]', "_", value).strip(" .") or "forest"


def make_queries(forest):
    name = forest["name"]
    queries = [
        f'"{name}" AND (boundary OR boundaries OR polygon)',
        f'"{name}" AND (forest OR reserve OR park)',
    ]
    for state in forest["states"]:
        queries.append(f'"{name}" AND "{state}"')
    return queries


def search_catalogue(session, query):
    response = session.get(
        SEARCH_URL,
        params={"f": "json", "q": query, "num": 30, "sortField": "modified", "sortOrder": "desc"},
        headers=HEADERS,
        timeout=30,
    )
    response.raise_for_status()
    data = response.json()
    if "error" in data:
        raise RuntimeError(data["error"].get("message", "ArcGIS catalogue error"))
    return data.get("results", [])


def to_candidate(item, query):
    item_id = item.get("id", "")
    item_type = item.get("type", "")
    url = item.get("url") or ""
    return {
        "item_id": item_id,
        "title": item.get("title", ""),
        "type": item_type,
        "owner": item.get("owner", ""),
        "url": url,
        "item_page": f"https://www.arcgis.com/home/item.html?id={item_id}" if item_id else "",
        "snippet": item.get("snippet", ""),
        "description": item.get("description", ""),
        "modified_epoch": item.get("modified", ""),
        "access": item.get("access", ""),
        "search_query": query,
        "review_status": "NOT_REVIEWED",
    }


def discover(forest, session):
    unique = {}
    errors = []
    for query in make_queries(forest):
        try:
            for item in search_catalogue(session, query):
                candidate = to_candidate(item, query)
                key = candidate["item_id"] or candidate["title"]
                if key:
                    unique[key] = candidate
        except (requests.RequestException, ValueError, RuntimeError) as exc:
            errors.append(f"{query}: {exc}")
        time.sleep(0.4)

    candidates = sorted(unique.values(), key=lambda x: x["title"].lower())
    return {
        "forest": forest,
        "searched_at_utc": datetime.now(timezone.utc).isoformat(),
        "catalogue": "ArcGIS Online public item catalogue",
        "candidate_count": len(candidates),
        "candidates": candidates,
        "errors": errors,
        "important_note": (
            "These are unverified leads. A matching title does not prove that a "
            "dataset contains the correct forest boundary. Check source authority, "
            "geographic coverage, date, geometry and licensing before use."
        ),
    }


def save_result(result):
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    folder = REPORTS_DIR / safe_name(result["forest"]["name"]) / run_id
    folder.mkdir(parents=True, exist_ok=True)

    json_path = folder / "discovery_results.json"
    csv_path = folder / "candidates.csv"
    json_path.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")

    columns = [
        "item_id", "title", "type", "owner", "url", "item_page", "snippet",
        "modified_epoch", "access", "search_query", "review_status",
    ]
    with csv_path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(result["candidates"])
    return json_path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--forest", help="Search one forest only, e.g. Nallamala")
    args = parser.parse_args()

    selected = FORESTS
    if args.forest:
        forest = find_forest(args.forest)
        if forest is None:
            raise SystemExit("Forest not found. Check the name in the FORESTS list.")
        selected = [forest]

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    session = requests.Session()

    print("Forest Watch India — Boundary Source Discovery")
    print(f"Forests to search: {len(selected)}")
    print("Catalogue: ArcGIS Online public item catalogue")
    print("Discovery only: no boundary is automatically approved.\\n")

    for forest in selected:
        print(f"Searching: {forest['name']} ...")
        result = discover(forest, session)
        output = save_result(result)
        print(f"  Candidates found: {result['candidate_count']}")
        print(f"  Report saved: {output}")
        if result["errors"]:
            print(f"  Search errors: {len(result['errors'])}")

    print("\\nFinished. Review candidates.csv and discovery_results.json for each forest.")
    print("Every candidate remains UNVERIFIED until its source and coverage are checked.")


if __name__ == "__main__":
    main()
