# godot-mcp-extensions

**Individual MCP extensions** for [godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended): each one is a standalone Godot addon that teaches your agent to drive a specific third-party addon — **Better Terrain**, **Dialogic 2** or **Nexus Quest Weaver** — over the current protocol revision (**MCP 2026-07-28**). Install them separately, each with its own **GitHub release**, and the core's editor-panel **marketplace** detects, downloads, installs and updates them on demand.

- **47 tools in 3 extensions**: [Better Terrain](#better-terrain) (25), [Dialogic 2](#dialogic-2) (11) and [Nexus Quest Weaver](#nexus-quest-weaver) (11), each in its own **on-demand group** with discovery keywords.
- **Every tool documented with its parameters and their types**: the tables below reproduce the JSON schema that travels on the wire and are generated from the GDScript suites (`scripts/gen_tool_docs.py` + `scripts/build_readme.py`), so they cannot drift from the code. Every tool carries its hint: `[read-only]` queries only, `[idempotent]` safe to retry with the same arguments, `[destructive]` irreversible.
- **Parameter descriptions live in the schema itself**: the descriptions you see in the tables travel inside `inputSchema`, so your MCP client receives them in `tools/list`; they are not just docs. The full parameter-by-parameter reference lives in [docs/](docs/).
- **Nothing to recompile**: drop the addon into `addons/` (or install from the panel) and the suite appears live with `refresh_tools`; the Go server never changes.
- **Failures stay clean**: when the third-party addon is missing from the project, tools answer `{"success": false, "code": "UNSUPPORTED"}` instead of breaking, and every error arrives in the `{success, error, code}` envelope.

> Versión en español: [README.md](README.md)

## Extensions

| Extension | Group | Tools | Needs in the project | Release |
| --- | --- | --- | --- | --- |
| [Better Terrain](#better-terrain) | `better_terrain` | 25 | Portponky's [Better Terrain](https://github.com/Portponky/better-terrain) at `res://addons/better-terrain` | [better_terrain-v1.1.0](https://github.com/reaver961025/godot-mcp-extensions/releases/tag/better_terrain-v1.1.0) |
| [Dialogic 2](#dialogic-2) | `dialogic` | 11 | [Dialogic 2](https://github.com/dialogic-godot/dialogic) at `res://addons/dialogic` | [dialogic-v1.1.0](https://github.com/reaver961025/godot-mcp-extensions/releases/tag/dialogic-v1.1.0) |
| [Nexus Quest Weaver](#nexus-quest-weaver) | `quest_weaver` | 11 | [Nexus Quest Weaver](https://github.com/undomick/godot_nexus_quest_weaver) at `res://addons/quest_weaver` | [quest_weaver-v1.1.0](https://github.com/reaver961025/godot-mcp-extensions/releases/tag/quest_weaver-v1.1.0) |
| [Full pack](#full-pack) | all three | 47 | all of the above | [pack-v1.1.0](https://github.com/reaver961025/godot-mcp-extensions/releases/tag/pack-v1.1.0) |

---

## Installation

### Option A — panel marketplace (recommended)

The **Godot MCP** panel (main-screen tab, next to 2D/3D) has a **Catalog** tab that queries this repo's releases:

1. Open the panel → **Catalog** tab → **Refresh catalog**.
2. The table lists every extension with its installed and available versions: **Install**, **Update** or **Uninstall** (buttons on the row, or double-click to install/update).
3. On install: the panel downloads the release ZIP, extracts it into `addons/` (backing up the previous copy in `res://.godot-mcp/marketplace_backup/`), rescans the file system, hot-reloads the suite and notifies MCP clients (`tools/list_changed`) — no editor restart.

The **Extensions** tab remains available to enable/disable installed suites (double-click) and to install arbitrary ZIPs by URL.

### Option B — release ZIP (one specific extension)

Download the ZIP you want from [releases](https://github.com/reaver961025/godot-mcp-extensions/releases) and unpack it **at the project root**; each ZIP contains its `addons/mcp_ext_<id>/`:

```bash
cd your-godot-project
curl -L -o /tmp/better_terrain.zip \
  https://github.com/reaver961025/godot-mcp-extensions/releases/download/better_terrain-v1.1.0/better_terrain-1.1.0.zip
unzip /tmp/better_terrain.zip -d .
```

### Option C — clone the repo and copy what you need

```bash
git clone https://github.com/reaver961025/godot-mcp-extensions /tmp/godot-mcp-extensions
cp -r /tmp/godot-mcp-extensions/addons/mcp_ext_dialogic your-godot-project/addons/
```

### After installing (options B and C)

1. `refresh_tools` — pulls the catalog again from the editor addon and registers the new suite without restarting anything.
2. `discover_tools {"request": ["better_terrain"]}` — activates the on-demand group; its tools appear in `tools/list` and become callable. `{"request": [], "reset": true}` deactivates every group.
3. `detect_addons` — lists the third-party addons present in the project; an extension only works when the addon it adapts is installed (otherwise it answers `UNSUPPORTED`).
4. Optional: enable the **MCP Extension: …** plugin in *Project → Project Settings → Plugins*. Not required: the core discovers the suite even with the plugin disabled.

## How your agent works with an extension

The pattern is always the same: `search_tools` finds the tool (and tells you its group), `discover_tools` unlocks that group, and afterwards every call answers with a JSON envelope:

```json
{"success": true, "terrains": [{"index": 0, "name": "Grass", "type": "match_tiles", "tiles": 46}], "terrain_count": 3}
{"success": false, "error": "Nexus Quest Weaver is not installed in this project", "code": "UNSUPPORTED"}
```

Codes these tools return in the envelope: `UNSUPPORTED` (third-party addon missing or disabled) · `NOT_FOUND` (missing resource, terrain, tile, timeline or quest) · `INVALID_PARAMS` (bad value or shape; the message says which) · `INVALID_PATH` (path must end in `.quest`, `.dtl`, `.dch`…) · `INVALID_STATE` (e.g. layer without a TileSet, quest without a context node, tile that belongs to no terrain) · `ALREADY_EXISTS` (duplicate glossary key) · `NODE_NOT_FOUND` (graph node id) · `GAME_NOT_RUNNING` (`quest_get_state` with the game stopped) · `LOAD_FAILED` · `SAVE_FAILED` · `WRITE_FAILED`.

**Keywords per group** — `discover_tools` and `search_tools` accept the group name or any of these keywords:

| Group | Keywords |
| --- | --- |
| `better_terrain` | better terrain · terrain · autotile · peering · symmetry · tilemap · tiles |
| `dialogic` | dialogue · dialog · conversation · vn · visual novel · cutscene |
| `quest_weaver` | quest · objective · mission · task · rpg |

---

## Better Terrain

Adapter for Portponky's **Better Terrain** addon: terrains with categories and decoration, tile types with peering and symmetry, and painting through its solver on the open scene's TileMapLayer nodes. Read-only tools inspect the setup; terrain tools edit the TileSet (`path` = a `.tres`/`.res` resource, or `node` = a layer of the open scene, with `save = true` by default); painting tools work on the open scene and mark it unsaved.

**25 tools** — on-demand group `better_terrain`. `[read-only]` queries only, `[idempotent]` safe to retry with the same arguments, `[destructive]` irreversible. Types are the JSON schema types your client receives in tools/list; **bold** = required, `= value` = default.

| Tool | Description | Parameters |
| --- | --- | --- |
| `better_terrain_read` `[read-only]` | Read the Better Terrain setup of a TileSet (path) or of a layer's TileSet (node): terrains with name, color, type, categories and icon, the categories, the decoration and the peering directions each terrain type uses. | path: string<br>node: string |
| `better_terrain_terrain_list` `[read-only]` | List the terrains of a TileSet (index, name, color, type, categories, number of tiles), optionally only those of one type. | path: string<br>node: string<br>type: string |
| `better_terrain_terrain_get` `[read-only]` | Read one terrain (index -1 is the decoration). | path: string<br>node: string<br>**index**: string |
| `better_terrain_categories` `[read-only]` | List the categories of a TileSet: the terrains of type \"category\" that other terrains can match as. | path: string<br>node: string |
| `better_terrain_terrain_add` | Add a terrain to a TileSet and return its index. type: match_tiles (default), match_vertices or category; categories name the categories the terrain matches as. An icon is a resource path or {source_id, coord}. | path: string<br>node: string<br>**name**: string<br>color: string<br>type: string<br>categories: array de string\|integer<br>icon: any value<br>move_to: integer<br>save: boolean = true |
| `better_terrain_terrain_update` `[idempotent]` | Change a terrain: rename it, change its color or type, set the categories it matches as, give it an icon (null removes it) or move it to another index. Whatever is not passed stays as it is. | path: string<br>node: string<br>**index**: string<br>name: string<br>color: string<br>type: string<br>categories: array de string\|integer<br>icon: any value<br>move_to: integer<br>save: boolean = true |
| `better_terrain_terrain_swap` | Swap the positions of two terrains; the tiles and rules that use them follow. | path: string<br>node: string<br>**index**: string<br>**other**: string<br>save: boolean = true |
| `better_terrain_terrain_remove` `[destructive]` | Remove a terrain. The tiles that stood for it become plain tiles and the other terrains are renumbered. | path: string<br>node: string<br>**index**: string<br>save: boolean = true |
| `better_terrain_decoration_update` `[idempotent]` | Change the built-in decoration (the name, color and icon shown for tiles that fill empty cells next to a terrain). Tiles become decoration tiles with better_terrain_tile_type_set. | path: string<br>node: string<br>name: string<br>color: string<br>icon: any value<br>save: boolean = true |
| `better_terrain_tiles_list` `[read-only]` | List the tiles of a TileSet that stand for a terrain (optionally of one terrain, \"decoration\" included) with their peering and symmetry. | path: string<br>index: string |
| `better_terrain_tile_get` `[read-only]` | Read one tile's Better Terrain data: the terrain it stands for, its peering directions and its symmetry. | **path**: string<br>**source_id**: integer<br>**x**: integer<br>**y**: integer<br>alt_id: integer = 0 |
| `better_terrain_tile_type_set` `[idempotent]` | Make tiles stand for a terrain (\"decoration\" for tiles that fill empty cells, \"none\" to take them out of every terrain). Pass x, y for one tile or rect = {x, y, w, h} for a block of tiles. | **path**: string<br>**source_id**: integer<br>alt_id: integer = 0<br>x: integer<br>y: integer<br>rect: object{x, y, w, h}<br>**index**: string<br>save: boolean = true |
| `better_terrain_tile_peering_add` `[idempotent]` | Add matching rules to a tile: in each listed direction the neighbouring cell must hold one of the given terrains. Tiles without rules fit anywhere. | **path**: string<br>**source_id**: integer<br>**x**: integer<br>**y**: integer<br>alt_id: integer = 0<br>**peering**: array de string<br>**types**: array de string\|integer<br>save: boolean = true |
| `better_terrain_tile_peering_remove` `[idempotent]` | Remove matching rules of a tile: the listed directions, either all of their terrains or only the given ones. | **path**: string<br>**source_id**: integer<br>**x**: integer<br>**y**: integer<br>alt_id: integer = 0<br>**peering**: array de string<br>types: array<br>save: boolean = true |
| `better_terrain_tile_peering_set` `[idempotent]` | Replace every matching rule of a tile: peering = {\"right_side\": [\"Grass\"], \"bottom_side\": [\"Grass\"]} (directions left out have no rule). | **path**: string<br>**source_id**: integer<br>**x**: integer<br>**y**: integer<br>alt_id: integer = 0<br>**peering**: object<br>save: boolean = true |
| `better_terrain_tile_symmetry_set` `[idempotent]` | Set how a tile may be mirrored or rotated when it is placed: none, mirror, flip, reflect, rotate_clockwise, rotate_counter_clockwise, rotate_180, rotate_all or all. | **path**: string<br>**source_id**: integer<br>**x**: integer<br>**y**: integer<br>alt_id: integer = 0<br>**symmetry**: string<br>save: boolean = true |
| `better_terrain_assign_blob` `[idempotent]` | Make a block of tiles (rect = {x, y, w, h}, 2x2 or 3x3) the autotile of one terrain: every tile gets the matching rules of its place in the block (centre, edge, corner), so the solver picks the right tile. Works for match_tiles and match_vertices terrains. | **path**: string<br>**source_id**: integer<br>alt_id: integer = 0<br>**rect**: object{x, y, w, h}<br>**index**: string<br>save: boolean = true |
| `better_terrain_cell_get` `[read-only]` | Read the terrain of one cell of a layer: the terrain index or empty / non_terrain, and the tile it holds. | **node**: string<br>x: integer<br>y: integer<br>coords: array de integer |
| `better_terrain_cells_read` `[read-only]` | List the used cells of a layer with the terrain each one holds (optionally inside a rect). | **node**: string<br>rect: object{x, y, w, h}<br>limit: integer = 5000 |
| `better_terrain_cell_set` `[idempotent]` | Paint one cell with a terrain (\"decoration\" or an empty cell with -1 / \"empty\"); the autotile solver runs over the cell and its neighbours unless update is false. | **node**: string<br>x: integer<br>y: integer<br>coords: array de integer<br>**index**: string<br>update: boolean = true |
| `better_terrain_cells_set` `[idempotent]` | Paint cells with a terrain (cells = [[x, y], ...] or rect = {x, y, w, h}); the autotile solver runs over them and their neighbours unless update is false. | **node**: string<br>cells: array<br>rect: object{x, y, w, h}<br>**index**: string<br>update: boolean = true |
| `better_terrain_cells_replace` `[idempotent]` | Change cells that already show a tile of another terrain into the same shape of the given terrain (a grass edge becomes a stone edge), without running the solver. | **node**: string<br>cells: array<br>rect: object{x, y, w, h}<br>**index**: string |
| `better_terrain_fill` `[idempotent]` | Flood-fill from a cell: every cell connected to it that holds the same terrain gets the new terrain, then the solver runs over the filled area. | **node**: string<br>**x**: integer<br>**y**: integer<br>**index**: string<br>max_cells: integer = 20000<br>update: boolean = true |
| `better_terrain_update` `[idempotent]` | Run the Better Terrain solver on cells (cells = [[x, y], ...] or rect), or on the whole layer when neither is given. | **node**: string<br>cells: array<br>rect: object{x, y, w, h} |
| `better_terrain_save` `[idempotent]` | Write a TileSet resource to disk after edits made with save = false. | **path**: string |

**Recipe: a new terrain with autotile and painting** — create the terrain, turn a 3×3 atlas block into its autotile (the solver picks the right tile from the neighbourhood shape) and paint with it:

```json
discover_tools                      {"request": ["better_terrain"]}
better_terrain_read                 {"path": "res://tilesets/overworld.tres"}
better_terrain_terrain_add         {"path": "res://tilesets/overworld.tres", "name": "Stone", "type": "match_tiles"}
better_terrain_assign_blob         {"path": "res://tilesets/overworld.tres", "source_id": 0,
                                     "rect": {"x": 0, "y": 4, "w": 3, "h": 3}, "index": "Stone"}
better_terrain_cells_set            {"node": "World/Ground", "rect": {"x": -16, "y": -8, "w": 32, "h": 24},
                                     "index": "Stone"}
better_terrain_cell_get             {"node": "World/Ground", "coords": [3, 5]}
```

Batch edits with `save = false` and flush them all with `better_terrain_save`; re-run the solver any time with `better_terrain_update` (one cell, a list or the whole layer). Parameter-by-parameter reference: [docs/better_terrain_tools.md](docs/better_terrain_tools.md) · [addon README](addons/mcp_ext_better_terrain/README.md).

## Dialogic 2

Tools for **Dialogic 2**: timelines (`.dtl`), characters (`.dch`), variables, styles and glossary. Text resources are written straight to their files (triggering a file-system rescan); variables live in the `dialogic/variables` project setting and the glossary in `dialogic/glossary/glossary_files`.

**11 tools** — on-demand group `dialogic`. `[read-only]` queries only, `[idempotent]` safe to retry with the same arguments, `[destructive]` irreversible. Types are the JSON schema types your client receives in tools/list; **bold** = required, `= value` = default.

| Tool | Description | Parameters |
| --- | --- | --- |
| `dialogic_list_timelines` `[read-only]` | List Dialogic timelines (.dtl files). | dir: string = "res://" |
| `dialogic_read_timeline` `[read-only]` | Read a timeline (.dtl) text with line numbers. | **path**: string |
| `dialogic_write_timeline` `[idempotent]` | Write a timeline (.dtl). One event per line; join/leave/text events, choices indented with tabs. Replaces the whole file. | **path**: string<br>**content**: string |
| `dialogic_list_characters` `[read-only]` | List Dialogic characters (.dch files). | dir: string = "res://" |
| `dialogic_read_character` `[read-only]` | Read a character (.dch): display name, color, portraits, description. | **path**: string |
| `dialogic_create_character` `[idempotent]` | Create a character (.dch) with display name, color and optional portrait image; overwrites an existing file at the same path. | **path**: string<br>**display_name**: string<br>color: string<br>portrait_image: string |
| `dialogic_get_variables` `[read-only]` | Read the Dialogic variables dictionary defined in project settings. | — no parameters |
| `dialogic_set_variable` `[idempotent]` | Set a default Dialogic variable (a dotted path creates nested dictionaries). | **name**: string<br>**value**: any value |
| `dialogic_list_styles` `[read-only]` | List Dialogic styles (.tres files with a dialogic_style script). | — no parameters |
| `dialogic_list_glossary` `[read-only]` | List glossary files and their entries (key, name, title, text). | — no parameters |
| `dialogic_add_glossary_entry` | Add an entry to a glossary (.tres); fails when the key already exists. | **path**: string<br>**key**: string<br>**name**: string<br>**text**: string |

**Recipe: a character and their first conversation** — create the character, write their timeline (one event per line) and set a variable the dialogue can read:

```json
discover_tools                      {"request": ["dialogic"]}
dialogic_create_character           {"path": "res://dialogic/characters/mira.dch", "display_name": "Mira",
                                     "color": "#7ec8e3", "portrait_image": "res://art/mira.png"}
dialogic_write_timeline             {"path": "res://dialogic/timelines/intro.dtl",
                                     "content": "join Mira left\nMira: The agent wrote me!\nMira: One event per line.\nleave Mira"}
dialogic_set_variable               {"name": "player.met_mira", "value": true}
dialogic_read_timeline              {"path": "res://dialogic/timelines/intro.dtl"}
```

Parameter-by-parameter reference: [docs/dialogic_tools.md](docs/dialogic_tools.md) · [addon README](addons/mcp_ext_dialogic/README.md).

## Nexus Quest Weaver

Tools for **Nexus Quest Weaver** (`res://addons/quest_weaver`): quest blueprints (`.quest`), objectives, rewards and runtime state. Blueprints are binary resources, so everything goes through the addon's own resource classes inside the editor: editing tools change the resource in memory and `quest_save` writes it to disk.

**11 tools** — on-demand group `quest_weaver`. `[read-only]` queries only, `[idempotent]` safe to retry with the same arguments, `[destructive]` irreversible. Types are the JSON schema types your client receives in tools/list; **bold** = required, `= value` = default.

| Tool | Description | Parameters |
| --- | --- | --- |
| `quest_list` `[read-only]` | List quest blueprints (.quest files) with their quest ids and titles. | dir: string = "res://quests" |
| `quest_read` `[read-only]` | Read a quest blueprint: context node (id, title, description, rewards, type), graph nodes and connections. | **path**: string |
| `quest_create` `[idempotent]` | Create a new quest blueprint with a context node (MAIN or SIDE quest type) and a Start node; writes the .quest file to disk. Calling it again with the same arguments rewrites the same blueprint. | **path**: string<br>**quest_id**: string<br>**title**: string<br>description: string<br>main: boolean = false |
| `quest_set_info` `[idempotent]` | Update a quest's id, title or description; write the file with quest_save afterwards. Whatever is not passed stays as it is. | **path**: string<br>title: string<br>description: string<br>quest_id: string |
| `quest_add_task` `[idempotent]` | Add a Task node (a list of objectives to complete) to the quest graph; write the file with quest_save afterwards. Adding a node with an existing id replaces it. | **path**: string<br>**task_id**: string<br>objectives: array |
| `quest_add_node` `[idempotent]` | Add a flow node: branch, random, parallel, synchronize, event_listener, set_variable, jump, anchor, comment. Adding a node with an existing id replaces it. | **path**: string<br>**node_type**: string<br>**node_id**: string<br>properties: object |
| `quest_connect` `[idempotent]` | Connect two nodes (from an output port to an input port). Connecting the same ports twice changes nothing. | **path**: string<br>**from**: string<br>from_port: integer = 0<br>**to**: string<br>to_port: integer = 0 |
| `quest_remove_node` `[destructive]` | Remove a node (and its connections) from the graph; write the file with quest_save afterwards. | **path**: string<br>**node_id**: string |
| `quest_set_rewards` `[idempotent]` | Set the quest's rewards array (list of {label, amount} or free-form dictionaries); write the file with quest_save afterwards. | **path**: string<br>**rewards**: array |
| `quest_save` `[idempotent]` | Save a quest blueprint after edits (also rescans so the editor graph updates). | **path**: string |
| `quest_get_state` `[read-only]` | Read live quest state (requires the game running with a QuestController): available/active/completed/failed quests. | — no parameters |

**Recipe: a complete quest** — create the blueprint (context node + Start), add a task with a collect objective, connect Start to the task, set rewards and save:

```json
discover_tools                      {"request": ["quest_weaver"]}
quest_create                        {"path": "res://quests/first_steps.quest", "quest_id": "first_steps",
                                     "title": "First Steps", "description": "Learn the ropes of Willowbrook", "main": true}
quest_add_task                      {"path": "res://quests/first_steps.quest", "task_id": "mill_grind",
                                     "objectives": [{"id": "wheat_10", "description": "Grind 10 wheat",
                                                     "trigger_type": 1, "requirements": {"wheat": 10}}]}
quest_connect                       {"path": "res://quests/first_steps.quest", "from": "start", "to": "mill_grind"}
quest_set_rewards                   {"path": "res://quests/first_steps.quest", "rewards": [{"label": "Gold", "amount": 50}]}
quest_save                          {"path": "res://quests/first_steps.quest"}
quest_read                          {"path": "res://quests/first_steps.quest"}
```

Objective triggers are MANUAL=0, ITEM_COLLECT=1, LOCATION_ENTER=2, INTERACT=3, KILL=4; `requirements` maps an item or enemy id to a count, and `trigger_params` carries `location_id` or `target_path`. Parameter-by-parameter reference: [docs/quest_weaver_tools.md](docs/quest_weaver_tools.md) · [addon README](addons/mcp_ext_quest_weaver/README.md).

## Full pack

[pack-v1.1.0](https://github.com/reaver961025/godot-mcp-extensions/releases/tag/pack-v1.1.0) ships `godot_mcp_extensions_pack-1.1.0.zip` with all three extensions inside (`addons/mcp_ext_better_terrain/`, `addons/mcp_ext_dialogic/`, `addons/mcp_ext_quest_weaver/`). Install it like the individual ones: from the marketplace or by unpacking at the project root.

```bash
curl -L -o /tmp/pack.zip \
  https://github.com/reaver961025/godot-mcp-extensions/releases/download/pack-v1.1.0/godot_mcp_extensions_pack-1.1.0.zip
unzip /tmp/pack.zip -d .
```

---

## How it works

The core's editor addon ([godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended)) automatically discovers any script extending `MCPExtension` inside:

- `res://addons/*/mcp_extensions/**` — installable extension addons like the ones in this repo,
- `res://mcp_extensions/**` — loose project suites,
- `res://addons/godot_mcp_extended/extensions/**` — the core's builtin suites.

Each suite registers its tools in an **on-demand group**: the group does not appear in `tools/list` until the client activates it with `discover_tools`, and `refresh_tools` hot-reloads everything after installing, uninstalling or editing a suite. Per-suite enable/disable: double-click the row in the panel's *Extensions* tab (persisted in `res://.godot-mcp/extensions.cfg`); the catalog refreshes live and clients receive `tools/list_changed`.

Every addon declares its identity in `mcp_extension.json` (the panel marketplace uses it to compare versions and offer **Update**):

```json
{
  "id": "better_terrain",
  "name": "MCP Extension: Better Terrain",
  "version": "1.1.0",
  "group": "better_terrain",
  "tools": 25,
  "suite_script": "mcp_extensions/better_terrain_suite.gd",
  "requires": {"addon": "better-terrain", "path": "res://addons/better-terrain",
               "url": "https://github.com/Portponky/better-terrain"},
  "min_core_version": "2.0.0",
  "repository": "https://github.com/reaver961025/godot-mcp-extensions",
  "releases": "https://github.com/reaver961025/godot-mcp-extensions/releases"
}
```

## Publishing extension releases

```bash
python3 scripts/build_release.py            # builds dist/<id>-<version>.zip + pack
python3 scripts/publish_releases.py         # creates the GitHub releases and uploads the zips
```

Conventions: tag `<id>-v<semver>` (e.g. `better_terrain-v1.1.0`), asset `<id>-<semver>.zip`, and the ZIP contains `addons/mcp_ext_<id>/…` so it unpacks at the project root. The pack uses tag `pack-v<semver>` and bundles all three. `publish_releases.py` reads the token from the `origin` remote or `GITHUB_TOKEN` and is idempotent (safe to re-run).

## Write your own extension

1. Create `addons/mcp_ext_my_addon/mcp_extensions/my_suite.gd` with its own `class_name` extending `MCPExtension`, and register tools with `registry.add("my_addon.tool", _handler, MCPToolOptions…)`; use `with_schema` for the input schema (with a `"description"` on every parameter — it is what your MCP client will display) and `mark_read_only()` / `mark_idempotent()` / `mark_destructive()` for retry hints.
2. Add `plugin.cfg`, `plugin.gd` and the `mcp_extension.json` manifest (copy the structure of any addon in this repo).
3. Document and publish: `python3 scripts/gen_tool_docs.py` regenerates `docs/<id>_tools.md` and the addon README from the suite; `build_release.py` and `publish_releases.py` cut the release.
4. Full authoring guide: [docs/EXTENDING.md in the core](https://github.com/reaver961025/godot-mcp-extended/blob/main/docs/EXTENDING.md) and the `godot-extension-authoring` skill the core exposes over MCP.

## Documentation

- [docs/better_terrain_tools.md](docs/better_terrain_tools.md) — all 25 Better Terrain tools, parameter by parameter.
- [docs/dialogic_tools.md](docs/dialogic_tools.md) — the 11 Dialogic 2 tools.
- [docs/quest_weaver_tools.md](docs/quest_weaver_tools.md) — the 11 Quest Weaver tools.
- [Core README](https://github.com/reaver961025/godot-mcp-extended/blob/main/README.en.md) — the core's 259 tools, client setup and protocol.
- [CHANGELOG.md](CHANGELOG.md) — what changed in each version.

## Licenses

Code in this repo: MIT (see [LICENSE](LICENSE)). The third-party addons these tools operate on are not distributed here: [Better Terrain](https://github.com/Portponky/better-terrain) (Unlicense), [Dialogic 2](https://github.com/dialogic-godot/dialogic) (MIT) and [Nexus Quest Weaver](https://github.com/undomick/godot_nexus_quest_weaver) (MIT). See [NOTICE.md](NOTICE.md).
