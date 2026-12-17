# godot-mcp-extensions

**Individual MCP extensions for [godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended)**. Every extension is a standalone Godot addon: install only the one you want, each has its own **GitHub release** (drop-in ZIP) and shows up in the core's **panel marketplace**, which detects, downloads and installs them on demand.

| Extension | Addon | Tools | Requires | Stable release |
| --- | --- | --- | --- | --- |
| [Better Terrain](#better-terrain) | `addons/mcp_ext_better_terrain/` | 25 | [better-terrain](https://github.com/Portponky/better-terrain) | [better_terrain-v1.0.0](https://github.com/reaver961025/godot-mcp-extensions/releases/tag/better_terrain-v1.0.0) |
| [Dialogic 2](#dialogic-2) | `addons/mcp_ext_dialogic/` | 11 | [Dialogic 2](https://github.com/dialogic-godot/dialogic) | [dialogic-v1.0.0](https://github.com/reaver961025/godot-mcp-extensions/releases/tag/dialogic-v1.0.0) |
| [Nexus Quest Weaver](#nexus-quest-weaver) | `addons/mcp_ext_quest_weaver/` | 11 | [godot_nexus_quest_weaver](https://github.com/undomick/godot_nexus_quest_weaver) | [quest_weaver-v1.0.0](https://github.com/reaver961025/godot-mcp-extensions/releases/tag/quest_weaver-v1.0.0) |
| [Full pack](#full-pack) | all three | 47 | all of the above | [pack-v1.0.0](https://github.com/reaver961025/godot-mcp-extensions/releases/tag/pack-v1.0.0) |

> Versión en español: [README.md](README.md)

Each extension ships its own manifest (`mcp_extension.json`), `plugin.cfg`, GDScript suite and tool documentation with **fully typed parameters**. The core (2.0+) discovers them automatically through `res://addons/*/mcp_extensions/**` — no Go code, no rebuilds.

---

## Installation

### Option A — panel marketplace (recommended)

The **Godot MCP** panel (main editor tab next to 2D/3D) has a **Catálogo** (catalog) tab that queries this repository's releases:

1. Open the panel → **Catálogo** tab → **Actualizar catálogo** (refresh catalog).
2. The table shows each extension with its installed vs available version: **Instalar** / **Actualizar** / **Desinstalar** (per-row buttons, or double-click to install/update).
3. Installing: the panel downloads the release ZIP, extracts it into `addons/` (backing up the previous copy to `res://.godot-mcp/marketplace_backup/`), rescans the filesystem, hot-reloads the suite and notifies MCP clients (`tools/list_changed`) — no editor restart.

The **Extensiones** tab still handles enable/disable of installed suites (double-click) and arbitrary ZIP installs by URL.

### Option B — release ZIP (a single extension)

Grab the ZIP you want from [releases](https://github.com/reaver961025/godot-mcp-extensions/releases) and unpack it **at the project root**; every ZIP contains its own `addons/mcp_ext_<id>/`:

```bash
cd your-godot-project
curl -L -o /tmp/better_terrain.zip \
  https://github.com/reaver961025/godot-mcp-extensions/releases/download/better_terrain-v1.0.0/better_terrain-1.0.0.zip
unzip /tmp/better_terrain.zip -d .
```

### Option C — clone the repo and copy what you need

```bash
git clone https://github.com/reaver961025/godot-mcp-extensions /tmp/godot-mcp-extensions
cp -r /tmp/godot-mcp-extensions/addons/mcp_ext_dialogic your-godot-project/addons/
```

### After installing (B and C)

1. Optional: enable the **MCP Extension: …** plugin under *Project → Project Settings → Plugins* (the core discovers the suite even with the plugin disabled).
2. In your MCP client: `refresh_tools` (hot reload), then `discover_tools {"request": ["<group>"]}`.
3. `detect_addons` reports which third-party addons the project has.

---

## Better Terrain

Adapter for Portponky's **Better Terrain** addon (`res://addons/better-terrain`): terrains with categories and decoration, tile types with peering and symmetry, and painting through its solver on the open scene's TileMapLayer nodes. Answers `UNSUPPORTED` when the addon is not installed/enabled.

[Full per-parameter reference](docs/better_terrain_tools.md) · [Addon README](addons/mcp_ext_better_terrain/README.md)

**25 tools** — on-demand group `better_terrain`. Types are the JSON schema types your client receives in tools/list; **bold** = required, `=value` = default.

| Tool | Parameters (types) | Description |
| --- | --- | --- |
| `better_terrain_read` | `path: string`, `node: string` | Read the Better Terrain setup of a TileSet (path) or of a layer's TileSet (node): terrains with name, color, type, categories and icon, the categories, the decoration and the peering directions each terrain type uses. |
| `better_terrain_terrain_list` | `path: string`, `node: string`, `type: string` | List the terrains of a TileSet (index, name, color, type, categories, number of tiles), optionally only those of one type. |
| `better_terrain_terrain_get` | `path: string`, `node: string`, `index: string`** | Read one terrain (index -1 is the decoration). |
| `better_terrain_categories` | `path: string`, `node: string` | List the categories of a TileSet: the terrains of type \"category\" that other terrains can match as. |
| `better_terrain_terrain_add` | `path: string`, `node: string`, `name: string`**, `color: string`, `type: string`, `categories: array<string|integer>`, `icon: any`, `move_to: integer`, `save: boolean`=true | Add a terrain to a TileSet and return its index. type: match_tiles (default), match_vertices or category; categories name the categories the terrain matches as. An icon is a resource path or {source_id, coord}. |
| `better_terrain_terrain_update` | `path: string`, `node: string`, `index: string`**, `name: string`, `color: string`, `type: string`, `categories: array<string|integer>`, `icon: any`, `move_to: integer`, `save: boolean`=true | Change a terrain: rename it, change its color or type, set the categories it matches as, give it an icon (null removes it) or move it to another index. Whatever is not passed stays as it is. |
| `better_terrain_terrain_swap` | `path: string`, `node: string`, `index: string`**, `other: string`**, `save: boolean`=true | Swap the positions of two terrains; the tiles and rules that use them follow. |
| `better_terrain_terrain_remove` | `path: string`, `node: string`, `index: string`**, `save: boolean`=true | Remove a terrain. The tiles that stood for it become plain tiles and the other terrains are renumbered. |
| `better_terrain_decoration_update` | `path: string`, `node: string`, `name: string`, `color: string`, `icon: any`, `save: boolean`=true | Change the built-in decoration (the name, color and icon shown for tiles that fill empty cells next to a terrain). Tiles become decoration tiles with better_terrain.tile_type_set. |
| `better_terrain_tiles_list` | `path: string`, `index: string` | List the tiles of a TileSet that stand for a terrain (optionally of one terrain, \"decoration\" included) with their peering and symmetry. |
| `better_terrain_tile_get` | `path: string`**, `source_id: integer`**, `x: integer`**, `y: integer`**, `alt_id: integer`=0 | Read one tile's Better Terrain data: the terrain it stands for, its peering directions and its symmetry. |
| `better_terrain_tile_type_set` | `path: string`**, `source_id: integer`**, `alt_id: integer`=0, `x: integer`, `y: integer`, `rect: object{ x: integer, y: integer, w: integer, h: integer }`, `index: string`**, `save: boolean`=true | Make tiles stand for a terrain (\"decoration\" for tiles that fill empty cells, \"none\" to take them out of every terrain). Pass x, y for one tile or rect = {x, y, w, h} for a block of tiles. |
| `better_terrain_tile_peering_add` | `path: string`**, `source_id: integer`**, `x: integer`**, `y: integer`**, `alt_id: integer`=0, `peering: array<string>`**, `types: array<string|integer>`**, `save: boolean`=true | Add matching rules to a tile: in each listed direction the neighbouring cell must hold one of the given terrains. Tiles without rules fit anywhere. |
| `better_terrain_tile_peering_remove` | `path: string`**, `source_id: integer`**, `x: integer`**, `y: integer`**, `alt_id: integer`=0, `peering: array<string>`**, `types: array`, `save: boolean`=true | Remove matching rules of a tile: the listed directions, either all of their terrains or only the given ones. |
| `better_terrain_tile_peering_set` | `path: string`**, `source_id: integer`**, `x: integer`**, `y: integer`**, `alt_id: integer`=0, `peering: object`**, `save: boolean`=true | Replace every matching rule of a tile: peering = {\"right_side\": [\"Grass\"], \"bottom_side\": [\"Grass\"]} (directions left out have no rule). |
| `better_terrain_tile_symmetry_set` | `path: string`**, `source_id: integer`**, `x: integer`**, `y: integer`**, `alt_id: integer`=0, `symmetry: string`**, `save: boolean`=true | Set how a tile may be mirrored or rotated when it is placed: none, mirror, flip, reflect, rotate_clockwise, rotate_counter_clockwise, rotate_180, rotate_all or all. |
| `better_terrain_assign_blob` | `path: string`**, `source_id: integer`**, `alt_id: integer`=0, `rect: object{ x: integer, y: integer, w: integer, h: integer }`**, `index: string`**, `save: boolean`=true | Make a block of tiles (rect = {x, y, w, h}, 2x2 or 3x3) the autotile of one terrain: every tile gets the matching rules of its place in the block (centre, edge, corner), so the solver picks the right tile. Works for match_tiles and match_vertices terrains. |
| `better_terrain_cell_get` | `node: string`**, `x: integer`, `y: integer`, `coords: array<integer>` | Read the terrain of one cell of a layer: the terrain index or empty / non_terrain, and the tile it holds. |
| `better_terrain_cells_read` | `node: string`**, `rect: object`, `limit: integer`=5000 | List the used cells of a layer with the terrain each one holds (optionally inside a rect). |
| `better_terrain_cell_set` | `node: string`**, `x: integer`, `y: integer`, `coords: array<integer>`, `index: string`**, `update: boolean`=true | Paint one cell with a terrain (\"decoration\" or an empty cell with -1 / \"empty\"); the autotile solver runs over the cell and its neighbours unless update is false. |
| `better_terrain_cells_set` | `node: string`**, `cells: array`, `rect: object`, `index: string`**, `update: boolean`=true | Paint cells with a terrain (cells = [[x, y], ...] or rect = {x, y, w, h}); the autotile solver runs over them and their neighbours unless update is false. |
| `better_terrain_cells_replace` | `node: string`**, `cells: array`, `rect: object`, `index: string`** | Change cells that already show a tile of another terrain into the same shape of the given terrain (a grass edge becomes a stone edge), without running the solver. |
| `better_terrain_fill` | `node: string`**, `x: integer`**, `y: integer`**, `index: string`**, `max_cells: integer`=20000, `update: boolean`=true | Flood-fill from a cell: every cell connected to it that holds the same terrain gets the new terrain, then the solver runs over the filled area. |
| `better_terrain_update` | `node: string`**, `cells: array`, `rect: object` | Run the Better Terrain solver on cells (cells = [[x, y], ...] or rect), or on the whole layer when neither is given. |
| `better_terrain_save` | `path: string`** | Write a TileSet resource to disk after edits made with save = false. |

## Dialogic 2

Tools for **Dialogic 2**: timelines (.dtl), characters (.dch), variables, styles and glossary. Text resources are edited directly on file; variables live in project settings. Answers `UNSUPPORTED` when Dialogic is not installed.

[Full per-parameter reference](docs/dialogic_tools.md) · [Addon README](addons/mcp_ext_dialogic/README.md)

**11 tools** — on-demand group `dialogic`. Types are the JSON schema types your client receives in tools/list; **bold** = required, `=value` = default.

| Tool | Parameters (types) | Description |
| --- | --- | --- |
| `dialogic_list_timelines` | `dir: string`="res://" | List Dialogic timelines (.dtl files). |
| `dialogic_read_timeline` | `path: string`** | Read a timeline (.dtl) text with line numbers. |
| `dialogic_write_timeline` | `path: string`**, `content: string`** | Write a timeline (.dtl). One event per line; join/leave/text events, choices indented with tabs. |
| `dialogic_list_characters` | `dir: string`="res://" | List Dialogic characters (.dch files). |
| `dialogic_read_character` | `path: string`** | Read a character (.dch): display name, color, portraits, description. |
| `dialogic_create_character` | `path: string`**, `display_name: string`**, `color: string`, `portrait_image: string` | Create a character (.dch) with display name, color and optional portrait image. |
| `dialogic_get_variables` | — | Read the Dialogic variables dictionary defined in project settings. |
| `dialogic_set_variable` | `name: string`**, `value: any`** | Set a default Dialogic variable (a dotted path creates nested dictionaries). |
| `dialogic_list_styles` | — | List Dialogic styles (.tres files with a dialogic_style script). |
| `dialogic_list_glossary` | — | List glossary files and their entries (name, title, text). |
| `dialogic_add_glossary_entry` | `path: string`**, `key: string`**, `name: string`**, `text: string`** | Add an entry to a glossary (.tres). |

## Nexus Quest Weaver

Tools for **Nexus Quest Weaver** (`res://addons/godot_nexus_quest_weaver`): quest blueprints (.quest), objectives, rewards and runtime state. Blueprints are binary resources, so every operation goes through the addon's own resource classes inside the editor. Answers `UNSUPPORTED` when the addon is not installed.

[Full per-parameter reference](docs/quest_weaver_tools.md) · [Addon README](addons/mcp_ext_quest_weaver/README.md)

**11 tools** — on-demand group `quest_weaver`. Types are the JSON schema types your client receives in tools/list; **bold** = required, `=value` = default.

| Tool | Parameters (types) | Description |
| --- | --- | --- |
| `quest_list` | `dir: string`="res://quests" | List quest blueprints (.quest files) with their quest ids and titles. |
| `quest_read` | `path: string`** | Read a quest blueprint: context node (id, title, description, rewards, type), graph nodes and connections. |
| `quest_create` | `path: string`**, `quest_id: string`**, `title: string`**, `description: string`, `main: boolean`=false | Create a new quest blueprint with a context node (MAIN or SIDE quest type) and a Start node. |
| `quest_set_info` | `path: string`**, `title: string`, `description: string`, `quest_id: string` | Update a quest's id, title or description. |
| `quest_add_task` | `path: string`**, `task_id: string`**, `description: string`, `objectives: array` | Add a Task node with objectives. Objective trigger: MANUAL=0, ITEM_COLLECT=1, LOCATION_ENTER=2, INTERACT=3, KILL=4. |
| `quest_add_node` | `path: string`**, `node_type: string`**, `node_id: string`**, `properties: object` | Add a flow node: branch, random, parallel, synchronize, event_listener, set_variable, jump, anchor, comment. |
| `quest_connect` | `path: string`**, `from: string`**, `from_port: integer`=0, `to: string`**, `to_port: integer`=0 | Connect two nodes (from output port to input port). |
| `quest_remove_node` | `path: string`**, `node_id: string`** | Remove a node (and its connections) from the graph. |
| `quest_set_rewards` | `path: string`**, `rewards: array`** | Set the quest's rewards array (list of {label, amount} or free-form dictionaries). |
| `quest_save` | `path: string`** | Save a quest blueprint after edits (also rescans so the editor graph updates). |
| `quest_get_state` | — | Read live quest state (requires the game running with a QuestController): available/active/completed/failed quests. |

## Full pack

`pack-v1.0.0` publishes `godot_mcp_extensions_pack-1.0.0.zip` with all three extensions (`addons/mcp_ext_better_terrain/`, `addons/mcp_ext_dialogic/`, `addons/mcp_ext_quest_weaver/`). Install it the same way, from the marketplace or by unpacking at the project root.

```bash
curl -L -o /tmp/pack.zip \
  https://github.com/reaver961025/godot-mcp-extensions/releases/download/pack-v1.0.0/godot_mcp_extensions_pack-1.0.0.zip
unzip /tmp/pack.zip -d .
```

---

## How it works

The MCP server ([godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended)) and its editor addon automatically discover any script extending `MCPExtension` inside:

- `res://addons/*/mcp_extensions/**` — installable extension addons like the ones in this repo,
- `res://mcp_extensions/**` — loose project suites,
- `res://addons/godot_mcp_extended/extensions/**` — core builtin suites.

Every suite registers its tools into an **on-demand group**: the group stays out of `tools/list` until the client activates it with `discover_tools` (`{"request": ["better_terrain"]}`); `{"request": [], "reset": true}` deactivates everything. Suites hot-reload with `refresh_tools`.

**Per-suite enable/disable**: double-click a row in the panel's *Extensiones* tab (persisted in `res://.godot-mcp/extensions.cfg`). The catalog refreshes live and clients receive `tools/list_changed`.

## Requirements per extension

| Extension | Needs in the project | Check with |
| --- | --- | --- |
| `better_terrain` | `res://addons/better-terrain` installed and enabled | `detect_addons` |
| `dialogic` | Dialogic 2 installed | `detect_addons` |
| `quest_weaver` | Nexus Quest Weaver installed | `detect_addons` |

Every tool answers with a clean `{"success": false, "code": "UNSUPPORTED", ...}` envelope when its addon is missing, instead of erroring out.

## Extension manifest (`mcp_extension.json`)

Each addon declares its identity for the marketplace and for humans:

```json
{
  "id": "better_terrain",
  "name": "MCP Extension: Better Terrain",
  "version": "1.0.0",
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

The panel marketplace compares the installed `version` against the release and offers **Actualizar** (update) when they differ.

## Publishing an extension release

```bash
python3 scripts/build_release.py            # builds dist/<id>-<version>.zip + pack
python3 scripts/publish_releases.py         # creates the GitHub releases and uploads the zips
```

Conventions: tag `<id>-v<semver>` (e.g. `better_terrain-v1.0.0`), asset `<id>-<semver>.zip`, and the ZIP contains `addons/mcp_ext_<id>/…` so it unpacks at the project root. The pack uses tag `pack-v<semver>`.

## Write your own extension

1. Create `addons/mcp_ext_my_addon/mcp_extensions/my_suite.gd` with its own `class_name` extending `MCPExtension`, registering tools with `registry.add("my_addon.tool", _handler, MCPToolOptions…)`.
2. Add `plugin.cfg`, `plugin.gd` and the `mcp_extension.json` manifest (copy the structure of any addon in this repo).
3. Authoring guide: [docs/EXTENDING.md in the core](https://github.com/reaver961025/godot-mcp-extended/blob/main/docs/EXTENDING.md) and the `godot-extension-authoring` skill the core exposes over MCP.

## Documentation

- [docs/better_terrain_tools.md](docs/better_terrain_tools.md) — the 25 Better Terrain tools, typed parameter tables.
- [docs/dialogic_tools.md](docs/dialogic_tools.md) — the 11 Dialogic tools.
- [docs/quest_weaver_tools.md](docs/quest_weaver_tools.md) — the 11 Quest Weaver tools.
- [Core TOOL_REFERENCE.md](https://github.com/reaver961025/godot-mcp-extended/blob/main/docs/TOOL_REFERENCE.md) — the core's 252 tools with types.

## Licenses

Code in this repo: MIT (see [LICENSE](LICENSE)). The third-party addons these tools operate on are not distributed here: [Better Terrain](https://github.com/Portponky/better-terrain) (Unlicense), [Dialogic 2](https://github.com/dialogic-godot/dialogic) (MIT) and [Nexus Quest Weaver](https://github.com/undomick/godot_nexus_quest_weaver) (MIT). See [NOTICE.md](NOTICE.md).
