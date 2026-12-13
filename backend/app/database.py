# Here we read the endpoints locations created in location_points.json
import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "help_points.json"

def load_helppoints() -> list[dict]:
    with open(DATA_FILE, encoding="utf-8") as f:
        return json.load(f)

# Find nearest help point
def nearest_helpoint(postcode):
    return postcode

if __name__ == "__main__":
    points = load_helppoints()
    print(f"Loaded {len(points)} help points:")
    for p in points:
        print(f"- {p['name']} ({p['postcode']}, {p['city']})")