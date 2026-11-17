#!/usr/bin/env python3
"""Give each part of an assembled object its own slicer settings.

Usage: build_parts_3mf.py ASSEMBLED.3mf OUT.3mf part.stl=ROLE [part.stl=ROLE ...]
ASSEMBLED.3mf comes from `BambuStudio --assemble` on the part STLs (one object, several parts;
overlapping parts are joined when sliced). Roles:
  solid  : printed solid (bases, caps)
  walls  : thin walls only, no top, bottom or infill (arcs); walls:3 for three lines
  sponge : no walls, no top or bottom, sparse gyroid (append :DENSITY, e.g. sponge:4)
"""
import sys, zipfile

ROLES = {
    "solid": {"wall_loops": "2", "top_shell_layers": "3", "bottom_shell_layers": "3", "sparse_infill_density": "100%"},
    "walls": {"wall_loops": "2", "top_shell_layers": "0", "bottom_shell_layers": "0", "top_shell_thickness": "0",
              "bottom_shell_thickness": "0", "sparse_infill_density": "0%"},
    "sponge": {"wall_loops": "0", "top_shell_layers": "0", "bottom_shell_layers": "0", "top_shell_thickness": "0",
               "bottom_shell_thickness": "0", "sparse_infill_pattern": "gyroid"},
}

src, dst, *specs = sys.argv[1:]
zin = zipfile.ZipFile(src)
cfg = zin.read("Metadata/model_settings.config").decode()
for spec in specs:
    name, role = spec.split("=")
    role, _, dens = role.partition(":")
    keys = dict(ROLES[role])
    if role == "sponge":
        keys["sparse_infill_density"] = (dens or "5") + "%"
    if role == "walls" and dens:
        keys["wall_loops"] = dens                      # walls:3 = three lines per wall
    marker = f'<metadata key="name" value="{name}"/>'
    if marker not in cfg:
        sys.exit(f"part {name} not found in {src}")
    cfg = cfg.replace(marker, marker + "".join(f'\n      <metadata key="{k}" value="{v}"/>' for k, v in keys.items()))
with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        zout.writestr(item.filename, cfg.encode() if item.filename == "Metadata/model_settings.config" else data)
print("per-part settings:", ", ".join(specs))
