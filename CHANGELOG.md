# Changelog

## 1.2.0 — extensions 1.1.0 — 2026-12-19

Meticulous docs pass over the three suites, rebuilt from ground truth, plus
real bug fixes found while auditing every tool against the upstream addons:

- **Every parameter of the 47 tools is now described in the schema itself**
  (73 parameters had no description at all: all of Dialogic's, most of Quest
  Weaver's and a third of Better Terrain's). The descriptions travel inside
  `inputSchema`, so MCP clients see them in `tools/list`; docs just mirror
  them.
- **Every tool carries its retry hint** — `mark_read_only` /
  `mark_idempotent` / `mark_destructive` — and the README/docs/tables show
  them as `[lectura]`/`[read-only]`, `[idempotente]`/`[idempotent]`,
  `[destructiva]`/`[destructive]`.
- **README.md + README.en.md rewritten** to the core repo's standard: only
  the current protocol revision is referenced (**MCP 2026-07-28**), every
  tool table is generated from the suites (`scripts/build_readme.py`,
  wired into CI), each section carries keywords, response envelope, error
  codes and a copy-paste agent recipe, and CI now fails if the READMEs and
  the code drift apart.
- **quest_weaver — five real bugs fixed** (the suite could not work at
  all against upstream 1.5.0):
  - `_has_qw()` used `ResourceLoader.exists()` on `plugin.cfg`, which is a
    plain config file and always answers false — every guarded tool answered
    `UNSUPPORTED`. Now it checks the file system, like the Dialogic suite.
  - Four node script paths pointed at folders that do not exist upstream:
    `start_node` (`nodes/flow/…` → `nodes/common/start_node/…`),
    `set_variable_node` (`nodes/action/…` → `nodes/logic/…`),
    `event_listener_node` (`nodes/event/…` → `nodes/flow/…`) and
    `comment_node` (`nodes/utility/…` → `nodes/common/comment/…`).
  - `quest_add_task` set a `description` property that TaskNodeResource
    does not have (hard runtime error). The parameter is gone; each
    objective now takes `{id, description, trigger_type, requirements,
    trigger_params}` and the placeholder objective auto-created by the
    node's `_init()` is dropped when the caller brings their own.
  - `quest_set_rewards` assigned a plain JSON array to the typed
    `Array[Dictionary]` rewards (runtime error risk); it now validates and
    copies element by element.
  - The manifest required the addon at `res://addons/godot_nexus_quest_weaver`
    while upstream installs at `res://addons/quest_weaver` (fixed in
    `mcp_extension.json` and everywhere in the docs).
- **dialogic — glossary fixes**: `dialogic_add_glossary_entry` ignored its
  `key` parameter (the entry was keyed by `name` alone); now `key` is the
  trigger word, `name` the display title, and duplicate keys answer
  `ALREADY_EXISTS` instead of a bare `{"success": false}`.
  `dialogic_list_glossary` crashed on glossaries using aliases (entries
  values can be alias strings, not dictionaries); it now skips them and
  also reports the `title` field.
- **Doc generator hardening**: union types like `array<string|integer>` used
  to break every markdown table they touched (the pipe splits cells); types
  are now escaped and rendered as `array de string\|integer`, matching the
  core repo's convention. The addon READMEs no longer show a Quest Weaver
  example under Dialogic.
- No tool was renamed and no tool was added: 25 + 11 + 11.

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
