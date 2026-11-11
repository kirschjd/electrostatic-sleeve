#!/usr/bin/env python3
"""Score assembly scripts (assembly/*.json) without building anything.

Each step uses one action from a fixed vocabulary and records what locates the
part, hands needed, whether the film is supported, the alignment it needs and
how often it repeats. Times are standard guesses (STD_S) until a real step has
been timed; put measured times in MEASURED_S and rerun.

Run:  python3 tools/assembly_score.py          (markdown table)
"""
import glob, json, os

# seconds per action, Claude's guesses (Design for Assembly style standard times)
STD_S = {"cut": 60, "slit": 90, "place": 30, "wrap": 60, "tape": 20, "clamp": 45,
         "slide": 60, "connect": 60, "check": 60,
         "wind": 20,      # per turn
         "edge": 60}      # per metre of edge treated
MEASURED_S = {}           # action -> seconds, from John's timed dry runs
PENALTY_UNSUPPORTED = 2.0 # film hanging or tensioned in the hand
PENALTY_FREEHAND = 3.0    # nothing locates the part
BUDGET_MIN = 60

def step_seconds(s):
    base = MEASURED_S.get(s["action"], STD_S[s["action"]])
    base *= s.get("turns", 1) * s.get("metres", 1)
    if not s["film_supported"]:
        base *= PENALTY_UNSUPPORTED
    if s["located_by"] == "freehand":
        base *= PENALTY_FREEHAND
    return base * s["repeat"]

rows = []
here = os.path.dirname(os.path.abspath(__file__))
for path in sorted(glob.glob(os.path.join(here, "..", "assembly", "*.json"))):
    d = json.load(open(path))
    st = d["steps"]
    unknown = [s["action"] for s in st if s["action"] not in STD_S]
    assert not unknown, f"{path}: unknown action {unknown}"
    tols = [s["tol_mm"] for s in st if s["tol_mm"] > 0]
    rows.append({
        "Layout": d["name"],
        "Steps (with repeats)": sum(s["repeat"] for s in st),
        "Est. minutes": round(sum(step_seconds(s) for s in st) / 60),
        "Minutes added per extra layer pair": round(sum(step_seconds(s) for s in st if s["per_layer_pair"]) / 60),
        "Steps on unsupported film": sum(s["repeat"] for s in st if not s["film_supported"]),
        "Freehand steps": sum(s["repeat"] for s in st if s["located_by"] == "freehand"),
        "Steps needing 3 hands": sum(s["repeat"] for s in st if s["hands"] > 2),
        "Tightest alignment (mm)": min(tols),
        "Cuts and slits": sum(s["repeat"] for s in st if s["action"] in ("cut", "slit")),
        "Cut edge to treat (m)": d["arc_edge_m"],
        "Electrical connections": d["connections"],
        "Film layers": d["film_layers"],
    })

keys = [k for k in rows[0] if k != "Layout"]
print("| | " + " | ".join(r["Layout"] for r in rows) + " |")
print("|---|" + "---|" * len(rows))
for k in keys:
    print(f"| {k} | " + " | ".join(str(r[k]) for r in rows) + " |")
print(f"\nBudget: {BUDGET_MIN} min, no freehand steps, no 3-hand steps.")
