"""Export all Hamner grave records without changing their source identifiers."""
import csv
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "dist"
GRAVES = SITE / "id" / "grav"
OUT = ROOT / "exports"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def pack(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def main():
    source = SITE / "visby-gravstenar-lankade-data.jsonld"
    linked = read(source)
    index = {}
    for node in linked["@graph"]:
        if node.get("@type") == "schema:VisualArtwork":
            number = int(node["identifier"][0].removeprefix("Hamner "))
            assert number not in index, number
            index[number] = node
    home = (SITE / "index.html").read_text(encoding="utf-8")
    embedded, _ = json.JSONDecoder().raw_decode(home.split("const embeddedData=", 1)[1])
    raw_rows = {int(row["identifier"].removeprefix("Hamner ")): row for row in embedded["@graph"]}
    assert set(index) == set(raw_rows) == set(range(1, 415)) and len(embedded["@graph"]) == 414
    records = []
    for number, node in sorted(index.items()):
        slug = f"hamner-{number}"
        graph = read(GRAVES / f"{slug}.jsonld")
        assert graph == read(GRAVES / f"{slug}.json")
        assert any(row.get("@id") == node["@id"] for row in graph["@graph"])
        records.append({
            "hamner_number": number,
            "project_id": f"visby:grave:{slug}",
            "original_iri": node["@id"],
            "landing_path": f"id/grav/{slug}.html",
            "name_sv": node["name"].get("sv", ""),
            "name_en": node["name"].get("en", ""),
            "catalog_record": raw_rows[number],
            "linked_index_record": node,
            "evidence_graph": graph,
        })
    OUT.mkdir(exist_ok=True)
    with (OUT / "gravstenar.json").open("w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
        f.write("\n")
    with (OUT / "gravstenar.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows({k: pack(v) if isinstance(v, dict) else v for k, v in row.items()} for row in records)
    shutil.copyfile(source, OUT / "gravstenar.jsonld")
    print(f"{len(records)} gravposter, {len(linked['@graph'])} noder i ursprunglig JSON-LD")


if __name__ == "__main__":
    main()
