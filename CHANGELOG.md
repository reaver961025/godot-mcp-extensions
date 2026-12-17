# Changelog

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
