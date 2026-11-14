#!/usr/bin/env python3
"""Give each part of the composite skeleton its own slicer settings.

Usage: build_composite_3mf.py ASSEMBLED.3mf OUT.3mf [SPONGE_DENSITY_PERCENT]

ASSEMBLED.3mf comes from `BambuStudio --assemble` on composite_base.stl, composite_core.stl
and composite_arcs.stl (one object, three parts). This writes per-part overrides:
  base : solid
  core : no walls, no top or bottom, sparse gyroid  (the sponge)
  arcs : two walls, no top or bottom, no infill
"""
import re, sys, zipfile

src, dst = sys.argv[1:3]
density = sys.argv[3] if len(sys.argv) > 3 else "5"
SETTINGS = {
    "composite_base.stl": {"wall_loops": "2", "top_shell_layers": "3", "bottom_shell_layers": "3",
                           "sparse_infill_density": "100%"},
    "composite_core.stl": {"wall_loops": "0", "top_shell_layers": "0", "bottom_shell_layers": "0",
                           "top_shell_thickness": "0", "bottom_shell_thickness": "0",
                           "sparse_infill_density": density + "%", "sparse_infill_pattern": "gyroid"},
    "composite_arcs.stl": {"wall_loops": "2", "top_shell_layers": "0", "bottom_shell_layers": "0",
                           "top_shell_thickness": "0", "bottom_shell_thickness": "0",
                           "sparse_infill_density": "0%"},
}
zin = zipfile.ZipFile(src)
cfg = zin.read("Metadata/model_settings.config").decode()
done = []
for name, keys in SETTINGS.items():
    marker = f'<metadata key="name" value="{name}"/>'
    if marker not in cfg:
        continue   # a probe print may leave a part out
    extra = "".join(f'\n      <metadata key="{k}" value="{v}"/>' for k, v in keys.items())
    cfg = cfg.replace(marker, marker + extra)
    done.append(name)
with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == "Metadata/model_settings.config":
            data = cfg.encode()
        zout.writestr(item.filename, data)
print("per-part settings written for", ", ".join(done), f"(sponge {density}%)")
