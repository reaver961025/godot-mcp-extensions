#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the per-extension release ZIPs plus the full pack.

Every ZIP is rooted at the project root (it contains addons/mcp_ext_<id>/...)
so users can unpack it straight into their Godot project. The pack ZIP
contains all three extension addons.

Output: dist/<id>-<version>.zip (one per extension) and
        dist/godot_mcp_extensions_pack-<version>.zip

The version comes from each addon's mcp_extension.json.
"""

import json
import os
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
EXTENSIONS = ["better_terrain", "dialogic", "quest_weaver"]
ZIP_DATE = (2026, 1, 1, 0, 0, 0)  # deterministic timestamps


def build_zip(zpath, arcroot, addon_dir):
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for base, _dirs, files in os.walk(addon_dir):
            for name in sorted(files):
                full = os.path.join(base, name)
                rel = os.path.relpath(full, addon_dir)
                arc = "%s/%s" % (arcroot, rel.replace(os.sep, "/"))
                info = zipfile.ZipInfo(arc, date_time=ZIP_DATE)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                with open(full, "rb") as f:
                    z.writestr(info, f.read())
    return zpath


def main():
    os.makedirs(DIST, exist_ok=True)
    built = []
    for ext in EXTENSIONS:
        addon_dir = os.path.join(ROOT, "addons", "mcp_ext_%s" % ext)
        manifest = json.load(open(os.path.join(addon_dir, "mcp_extension.json"), encoding="utf-8"))
        version = manifest["version"]
        zpath = os.path.join(DIST, "%s-%s.zip" % (ext, version))
        build_zip(zpath, "addons/mcp_ext_%s" % ext, addon_dir)
        built.append((zpath, os.path.getsize(zpath)))
        print("built %s (%.1f KiB)" % (zpath, os.path.getsize(zpath) / 1024))

    pack_version = None
    versions = set()
    for ext in EXTENSIONS:
        manifest = json.load(open(os.path.join(ROOT, "addons", "mcp_ext_%s" % ext, "mcp_extension.json"), encoding="utf-8"))
        versions.add(manifest["version"])
    if len(versions) == 1:
        pack_version = versions.pop()
    else:
        pack_version = "mixed"
    pack_path = os.path.join(DIST, "godot_mcp_extensions_pack-%s.zip" % pack_version)
    with zipfile.ZipFile(pack_path, "w", zipfile.ZIP_DEFLATED) as z:
        for ext in EXTENSIONS:
            addon_dir = os.path.join(ROOT, "addons", "mcp_ext_%s" % ext)
            for base, _dirs, files in os.walk(addon_dir):
                for name in sorted(files):
                    full = os.path.join(base, name)
                    rel = os.path.relpath(full, addon_dir)
                    arc = "addons/mcp_ext_%s/%s" % (ext, rel.replace(os.sep, "/"))
                    info = zipfile.ZipInfo(arc, date_time=ZIP_DATE)
                    info.compress_type = zipfile.ZIP_DEFLATED
                    info.external_attr = 0o644 << 16
                    with open(full, "rb") as f:
                        z.writestr(info, f.read())
    built.append((pack_path, os.path.getsize(pack_path)))
    print("built %s (%.1f KiB)" % (pack_path, os.path.getsize(pack_path) / 1024))
    print("\nmanifest of dist:")
    for p, _s in built:
        print("  ", os.path.basename(p))


if __name__ == "__main__":
    main()
