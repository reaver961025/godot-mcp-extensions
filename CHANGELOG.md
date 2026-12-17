# Changelog

## 1.1.0 — 2026-12-18

The pack became a set of **individual, separately installable extensions**:

- Each extension is now its own Godot addon: `addons/mcp_ext_better_terrain/`,
  `addons/mcp_ext_dialogic/`, `addons/mcp_ext_quest_weaver/` — install only the
  one you want (the old monolithic `addons/godot_mcp_extensions/` is gone).
- Every extension ships a `mcp_extension.json` manifest (id, version, group,
  tool count, requirements, `min_core_version`) and its own README with a
  typed parameter table of all its tools.
- **GitHub releases per extension**: `better_terrain-v1.0.0`,
  `dialogic-v1.0.0`, `quest_weaver-v1.0.0` and `pack-v1.0.0`, each with a
  ready-to-unzip ZIP rooted at the project (`addons/mcp_ext_<id>/…`).
- The **godot-mcp-extended editor panel gained a marketplace** (panel tab
  "Catálogo"): it lists these releases, compares installed vs available
  versions and downloads/installs/updates/uninstalls on demand.
- `scripts/build_release.py` and `scripts/publish_releases.py` automate
  release creation; `scripts/gen_tool_docs.py` generates the typed tool docs
  straight from the GDScript suites (CI checks they stay in sync).
- Fixed the quest-weaver upstream link (it is
  [undomick/godot_nexus_quest_weaver](https://github.com/undomick/godot_nexus_quest_weaver)).

No tool changes: the 47 tools and their schemas are identical to 1.0.0.

## 1.0.0 — 2026-12-17

First release of the standalone extension pack. The three third-party addon
suites moved out of the godot-mcp-extended repository (2.0.0) into this pack:

- `better_terrain` — 25 tools over Portponky's Better Terrain (terrains,
  categories, decoration, peering/symmetry, terrain painting).
- `dialogic` — 11 tools for Dialogic 2 (timelines, characters, variables).
- `quest_weaver` — 11 tools for Nexus Quest Weaver (quest blueprint graphs).

Install: copy `addons/godot_mcp_extensions/` into your project and enable the
plugin. The godot-mcp-extended core (2.0.0+) discovers the suites through
`res://addons/*/mcp_extensions/**` and hot-reloads them with `refresh_tools`.
Per-suite enable/disable lives in the Godot MCP editor panel.
