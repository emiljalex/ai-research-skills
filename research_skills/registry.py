"""Registry, loading and conservative natural-language routing."""

import importlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MODULES = {
    "R001": "synthesis",
    "R002": "strategy",
    "R003": "strategy",
    "R004": "strategy",
    "R006": "synthesis",
    "R007": "strategy",
    "R010": "foundation",
    "R013": "qualitative",
    "R014": "qualitative",
    "R015": "qualitative",
    "R016": "synthesis",
    "R017": "enterprise",
    "R018": "qualitative",
    "R019": "synthesis",
    "R020": "synthesis",
    "R028": "enterprise",
    "R030": "strategic_ux",
    "R031": "strategic_ux",
    "R033": "enterprise",
    "R034": "strategic_ux",
    "R035": "strategic_ux",
    "R038": "strategic_ux",
    "R045": "enterprise",
    "R046": "enterprise",
    "R047": "enterprise",
    "R053": "enterprise",
    "R057": "infrastructure",
    "R058": "foundation",
    "R059": "foundation",
    "R061": "synthesis",
    "R062": "foundation",
    "R063": "strategy",
    "R069": "synthesis",
    "R070": "infrastructure",
    "R072": "foundation",
    "R076": "foundation"
}


def read_json(path):
    def unique_keys(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key {key!r}")
            result[key] = value
        return result

    def reject_constant(value):
        raise ValueError(f"JSON contains an invalid number {value}")

    return json.loads(Path(path).read_text(encoding="utf-8"),
                      object_pairs_hook=unique_keys, parse_constant=reject_constant)


def plan():
    return read_json(ROOT / "catalog/routes.json")


def skill(skill_id):
    if skill_id not in MODULES:
        raise ValueError(f"{skill_id} is outside the implementation scope")
    module_name = MODULES[skill_id]
    module = importlib.import_module(f".{module_name}", __package__)
    try:
        return module.HANDLERS[skill_id]
    except KeyError as error:
        raise ValueError(f"{skill_id} has no registered implementation") from error


def normalize(text):
    return " ".join(re.findall(r"[a-z0-9]+", text.lower()))


def route(text):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("route requires request text")
    config = plan()
    routes = config["routes"]
    requested = list(dict.fromkeys(re.findall(r"\bR\d{3}\b", text.upper())))
    explicit = [code for code in requested if code in routes]
    if requested:
        return {"status": "explicit" if explicit else "unavailable", "skills": explicit,
                "unavailable": [code for code in requested if code not in routes]}
    text = f" {normalize(text)} "
    matches = [code for code, triggers in routes.items()
               if any(f" {normalize(trigger)} " in text for trigger in triggers)]
    if len(matches) == 1:
        return {"status": "matched", "skills": matches}
    if matches:
        return {"status": "ambiguous", "skills": [], "candidates": matches}
    return {"status": "no-match", "skills": []}
