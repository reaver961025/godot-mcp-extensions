#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prose skeletons of README.md (Spanish) and README.en.md (English).

The tool tables are NOT here: build_readme.py splices them in from the
suites themselves (via gen_tool_docs) at the {{better_terrain}},
{{dialogic}} and {{quest_weaver}} markers, so the published READMEs can
never show a tool, parameter or type that the code does not register.
Only this hand-written prose lives in this file.
"""

ES = """# godot-mcp-extensions

Extensiones MCP **individuales** para [godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended): cada una es un addon de Godot aparte que le enseña a tu agente a manejar un addon de terceros concreto — **Better Terrain**, **Dialogic 2** o **Nexus Quest Weaver** — sobre la revisión vigente del protocolo (**MCP 2026-07-28**). Se instalan por separado, cada una con su propio **release en GitHub**, y el **marketplace del panel** del core las detecta, descarga, instala y actualiza a demanda.

- **47 herramientas en 3 extensiones**: [Better Terrain](#better-terrain) (25), [Dialogic 2](#dialogic-2) (11) y [Nexus Quest Weaver](#nexus-quest-weaver) (11), cada una en su **grupo a demanda** con palabras clave de descubrimiento.
- **Cada herramienta documentada con sus parámetros y sus tipos**: las tablas de abajo reproducen el esquema JSON que viaja en el cable y se generan desde las suites GDScript (`scripts/gen_tool_docs.py` + `scripts/build_readme.py`), así no pueden desfasarse del código. Cada herramienta lleva su marca: `[lectura]` solo consulta, `[idempotente]` reintentable con los mismos argumentos, `[destructiva]` irreversible.
- **Los parámetros van descritos en el propio esquema**: las descripciones de las tablas viajan dentro de `inputSchema`, así que tu cliente MCP las recibe en `tools/list`; no son solo documentación. La referencia completa, parámetro a parámetro, está en [docs/](docs/).
- **Sin recompilar nada**: copia el addon a `addons/` (o instala desde el panel) y la suite aparece en caliente con `refresh_tools`; el servidor Go no cambia.
- **Fallo limpio**: si el addon de terceros no está en el proyecto, la herramienta responde `{"success": false, "code": "UNSUPPORTED"}` en vez de romperse, y el resto de errores llega siempre en el sobre `{success, error, code}`.

> English version: [README.en.md](README.en.md)

## Extensiones

| Extensión | Grupo | Herramientas | Necesita en el proyecto | Release |
| --- | --- | --- | --- | --- |
| [Better Terrain](#better-terrain) | `better_terrain` | 25 | [Better Terrain](https://github.com/Portponky/better-terrain) de Portponky en `res://addons/better-terrain` | [better_terrain-v1.1.0](https://github.com/reaver961025/godot-mcp-extensions/releases/tag/better_terrain-v1.1.0) |
| [Dialogic 2](#dialogic-2) | `dialogic` | 11 | [Dialogic 2](https://github.com/dialogic-godot/dialogic) en `res://addons/dialogic` | [dialogic-v1.1.0](https://github.com/reaver961025/godot-mcp-extensions/releases/tag/dialogic-v1.1.0) |
| [Nexus Quest Weaver](#nexus-quest-weaver) | `quest_weaver` | 11 | [Nexus Quest Weaver](https://github.com/undomick/godot_nexus_quest_weaver) en `res://addons/quest_weaver` | [quest_weaver-v1.1.0](https://github.com/reaver961025/godot-mcp-extensions/releases/tag/quest_weaver-v1.1.0) |
| [Pack completo](#pack-completo) | los tres | 47 | los tres de arriba | [pack-v1.1.0](https://github.com/reaver961025/godot-mcp-extensions/releases/tag/pack-v1.1.0) |

---

## Instalación

### Opción A — marketplace del panel (recomendado)

El panel **Godot MCP** (pestaña principal, junto a 2D/3D) trae una pestaña **Catálogo** que consulta los releases de este repo:

1. Abre el panel → pestaña **Catálogo** → **Actualizar catálogo**.
2. La tabla muestra cada extensión con su versión instalada y la disponible: **Instalar**, **Actualizar** o **Desinstalar** (botones en la fila, o doble clic para instalar/actualizar).
3. Al instalar: el panel descarga el ZIP del release, lo extrae en `addons/` (con backup del anterior en `res://.godot-mcp/marketplace_backup/`), rescanea el sistema de archivos, recarga la suite en caliente y notifica a los clientes MCP (`tools/list_changed`) — sin reiniciar el editor.

La pestaña **Extensiones** sigue disponible para habilitar/deshabilitar suites instaladas (doble clic) y para instalar ZIPs arbitrarios por URL.

### Opción B — ZIP del release (una extensión concreta)

Descarga el ZIP de la extensión que quieras desde [releases](https://github.com/reaver961025/godot-mcp-extensions/releases) y descomprímelo **en la raíz del proyecto**; cada ZIP contiene su `addons/mcp_ext_<id>/`:

```bash
cd tu-proyecto-godot
curl -L -o /tmp/better_terrain.zip \\
  https://github.com/reaver961025/godot-mcp-extensions/releases/download/better_terrain-v1.1.0/better_terrain-1.1.0.zip
unzip /tmp/better_terrain.zip -d .
```

### Opción C — clonar el repo y copiar lo que necesites

```bash
git clone https://github.com/reaver961025/godot-mcp-extensions /tmp/godot-mcp-extensions
cp -r /tmp/godot-mcp-extensions/addons/mcp_ext_dialogic tu-proyecto-godot/addons/
```

### Después de instalar (opciones B y C)

1. `refresh_tools` — vuelve a tirar del catálogo desde el addon del editor y registra la suite nueva sin reiniciar nada.
2. `discover_tools {"request": ["better_terrain"]}` — activa el grupo a demanda; sus herramientas aparecen en `tools/list` y se vuelven llamables. `{"request": [], "reset": true}` desactiva todos los grupos.
3. `detect_addons` — lista los addons de terceros que hay en el proyecto; una extensión solo trabaja si el addon que adapta está presente (si no, responde `UNSUPPORTED`).
4. Opcional: habilita el plugin **MCP Extension: …** en *Proyecto → Ajustes del proyecto → Plugins*. No es obligatorio; el core descubre la suite aunque el plugin esté desactivado.

## Cómo trabaja tu agente con una extensión

El patrón siempre es el mismo: `search_tools` encuentra la herramienta (y te dice a qué grupo pertenece), `discover_tools` desbloquea ese grupo y después cada llamada responde con un sobre JSON:

```json
{"success": true, "terrains": [{"index": 0, "name": "Grass", "type": "match_tiles", "tiles": 46}], "terrain_count": 3}
{"success": false, "error": "Nexus Quest Weaver is not installed in this project", "code": "UNSUPPORTED"}
```

Códigos que estas herramientas devuelven en el sobre: `UNSUPPORTED` (el addon de terceros no está instalado o activado) · `NOT_FOUND` (recurso, terreno, tile, timeline o quest inexistente) · `INVALID_PARAMS` (valor o forma de parámetro inválidos; el mensaje dice cuál) · `INVALID_PATH` (ruta que debe terminar en `.quest`, `.dtl`, `.dch`…) · `INVALID_STATE` (p. ej. capa sin TileSet, quest sin nodo de contexto, tile que no pertenece a ningún terreno) · `ALREADY_EXISTS` (clave de glosario repetida) · `NODE_NOT_FOUND` (id de nodo del grafo) · `GAME_NOT_RUNNING` (`quest_get_state` con el juego parado) · `LOAD_FAILED` · `SAVE_FAILED` · `WRITE_FAILED`.

**Palabras clave por grupo** — `discover_tools` y `search_tools` aceptan el nombre del grupo o cualquiera de estas palabras:

| Grupo | Palabras clave |
| --- | --- |
| `better_terrain` | better terrain · terrain · autotile · peering · symmetry · tilemap · tiles |
| `dialogic` | dialogue · dialog · conversation · vn · visual novel · cutscene |
| `quest_weaver` | quest · objective · mission · task · rpg |

---

## Better Terrain

Adaptador del addon **Better Terrain** de Portponky: terrenos con categorías y decoración, tipos de tile con conexión (peering) y simetría, y pintado con su solver sobre los TileMapLayer de la escena abierta. Las herramientas de solo lectura inspeccionan la configuración; las de terreno editan el TileSet (`path` = recurso `.tres`/`.res`, o `node` = capa de la escena abierta, con `save = true` por defecto); las de pintado trabajan sobre la escena abierta y la marcan como no guardada.

{{better_terrain}}

**Receta: terreno nuevo con autotile y pintado** — crea un terreno, convierte un bloque 3×3 del atlas en su autotile (el solver elige el tile correcto según el vecindario) y pinta con él:

```json
discover_tools                      {"request": ["better_terrain"]}
better_terrain_read                {"path": "res://tilesets/overworld.tres"}
better_terrain_terrain_add         {"path": "res://tilesets/overworld.tres", "name": "Stone", "type": "match_tiles"}
better_terrain_assign_blob         {"path": "res://tilesets/overworld.tres", "source_id": 0,
                                     "rect": {"x": 0, "y": 4, "w": 3, "h": 3}, "index": "Stone"}
better_terrain_cells_set           {"node": "World/Ground", "rect": {"x": -16, "y": -8, "w": 32, "h": 24},
                                     "index": "Stone"}
better_terrain_cell_get            {"node": "World/Ground", "coords": [3, 5]}
```

Acumula ediciones con `save = false` y vócalas todas con `better_terrain_save`; vuelve a correr el solver cuando quieras con `better_terrain_update` (una celda, una lista o toda la capa). Referencia parámetro a parámetro: [docs/better_terrain_tools.md](docs/better_terrain_tools.md) · [README del addon](addons/mcp_ext_better_terrain/README.md).

## Dialogic 2

Herramientas para **Dialogic 2**: timelines (`.dtl`), personajes (`.dch`), variables, estilos y glosario. Los recursos de texto se escriben directamente sobre los archivos (y desencadenan un reescaneo del sistema de archivos); las variables viven en el ajuste de proyecto `dialogic/variables` y el glosario en `dialogic/glossary/glossary_files`.

{{dialogic}}

**Receta: un personaje y su primera conversación** — crea el personaje, escribe su timeline (un evento por línea) y fija una variable que el diálogo puede leer:

```json
discover_tools                      {"request": ["dialogic"]}
dialogic_create_character           {"path": "res://dialogic/characters/mira.dch", "display_name": "Mira",
                                     "color": "#7ec8e3", "portrait_image": "res://art/mira.png"}
dialogic_write_timeline             {"path": "res://dialogic/timelines/intro.dtl",
                                     "content": "join Mira left\\nMira: ¡Me escribió el agente!\\nMira: Un evento por línea.\\nleave Mira"}
dialogic_set_variable               {"name": "player.met_mira", "value": true}
dialogic_read_timeline              {"path": "res://dialogic/timelines/intro.dtl"}
```

Referencia parámetro a parámetro: [docs/dialogic_tools.md](docs/dialogic_tools.md) · [README del addon](addons/mcp_ext_dialogic/README.md).

## Nexus Quest Weaver

Herramientas para **Nexus Quest Weaver** (`res://addons/quest_weaver`): blueprints de misión (`.quest`), objetivos, recompensas y estado en runtime. Los blueprints son recursos binarios, así que todo pasa por las clases de recurso del propio addon dentro del editor: las herramientas de edición cambian el recurso en memoria y `quest_save` lo escribe a disco.

{{quest_weaver}}

**Receta: una misión completa** — crea el blueprint (nodo de contexto + Start), añade un task con un objetivo de recolección, conecta el Start al task, fija recompensas y guarda:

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

Los disparadores de objetivo son MANUAL=0, ITEM_COLLECT=1, LOCATION_ENTER=2, INTERACT=3, KILL=4; `requirements` mapea id de objeto o enemigo a cantidad, y `trigger_params` lleva `location_id` o `target_path`. Referencia parámetro a parámetro: [docs/quest_weaver_tools.md](docs/quest_weaver_tools.md) · [README del addon](addons/mcp_ext_quest_weaver/README.md).

## Pack completo

[pack-v1.1.0](https://github.com/reaver961025/godot-mcp-extensions/releases/tag/pack-v1.1.0) publica `godot_mcp_extensions_pack-1.1.0.zip` con las tres extensiones dentro (`addons/mcp_ext_better_terrain/`, `addons/mcp_ext_dialogic/`, `addons/mcp_ext_quest_weaver/`). Se instala igual que las individuales: desde el marketplace o descomprimiendo en la raíz del proyecto.

```bash
curl -L -o /tmp/pack.zip \\
  https://github.com/reaver961025/godot-mcp-extensions/releases/download/pack-v1.1.0/godot_mcp_extensions_pack-1.1.0.zip
unzip /tmp/pack.zip -d .
```

---

## Cómo funciona

El addon del core en el editor ([godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended)) descubre automáticamente cualquier script que extienda `MCPExtension` dentro de:

- `res://addons/*/mcp_extensions/**` — addons de extensión instalables como los de este repo,
- `res://mcp_extensions/**` — suites sueltas del proyecto,
- `res://addons/godot_mcp_extended/extensions/**` — suites builtin del core.

Cada suite registra sus herramientas en un **grupo a demanda**: el grupo no aparece en `tools/list` hasta que el cliente lo activa con `discover_tools`, y `refresh_tools` recarga todo en caliente tras instalar o desinstalar una suite (también tras editarla). Habilitar/deshabilitar por suite: doble clic en la fila de la pestaña *Extensiones* del panel (persistente en `res://.godot-mcp/extensions.cfg`); el catálogo se refresca en caliente y los clientes reciben `tools/list_changed`.

Cada addon declara su identidad en `mcp_extension.json` (el marketplace del panel lo usa para comparar versiones y ofrecer **Actualizar**):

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

## Publicar releases de las extensiones

```bash
python3 scripts/build_release.py            # construye dist/<id>-<version>.zip + pack
python3 scripts/publish_releases.py         # crea los releases en GitHub y sube los zips
```

Convenciones: tag `<id>-v<semver>` (p. ej. `better_terrain-v1.1.0`), asset `<id>-<semver>.zip`, y el ZIP contiene `addons/mcp_ext_<id>/…` para descomprimir en la raíz del proyecto. El pack usa tag `pack-v<semver>` y agrupa las tres. `publish_releases.py` lee el token del remote `origin` o de `GITHUB_TOKEN` y es idempotente (puede re-ejecutarse).

## Escribe tu propia extensión

1. Crea `addons/mcp_ext_mi_addon/mcp_extensions/mi_suite.gd` con `class_name` propio que extienda `MCPExtension`, y registra herramientas con `registry.add("mi_addon.tool", _handler, MCPToolOptions…)`; usa `with_schema` para el esquema de entrada (con `"description"` en cada parámetro — es lo que tu cliente MCP mostrará), y `mark_read_only()` / `mark_idempotent()` / `mark_destructive()` para las pistas de reintento.
2. Añade `plugin.cfg`, `plugin.gd` y el manifest `mcp_extension.json` (copia la estructura de cualquier addon de este repo).
3. Documenta y publica: `python3 scripts/gen_tool_docs.py` regenera `docs/<id>_tools.md` y el README del addon desde la suite; `build_release.py` y `publish_releases.py` hacen el release.
4. Guía completa de autoría: [docs/EXTENDING.md del core](https://github.com/reaver961025/godot-mcp-extended/blob/main/docs/EXTENDING.md) y el skill `godot-extension-authoring` que el core expone por MCP.

## Documentación

- [docs/better_terrain_tools.md](docs/better_terrain_tools.md) — las 25 herramientas de Better Terrain, parámetro a parámetro.
- [docs/dialogic_tools.md](docs/dialogic_tools.md) — las 11 herramientas de Dialogic 2.
- [docs/quest_weaver_tools.md](docs/quest_weaver_tools.md) — las 11 herramientas de Quest Weaver.
- [README del core](https://github.com/reaver961025/godot-mcp-extended/blob/main/README.md) — las 259 herramientas del core, instalación de clientes y protocolo.
- [CHANGELOG.md](CHANGELOG.md) — qué cambió en cada versión.

## Licencias

Código de este repo: MIT (ver [LICENSE](LICENSE)). Los addons de terceros con los que estas herramientas operan no se distribuyen aquí: [Better Terrain](https://github.com/Portponky/better-terrain) (Unlicense), [Dialogic 2](https://github.com/dialogic-godot/dialogic) (MIT) y [Nexus Quest Weaver](https://github.com/undomick/godot_nexus_quest_weaver) (MIT). Ver [NOTICE.md](NOTICE.md).
"""

EN = """# godot-mcp-extensions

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
curl -L -o /tmp/better_terrain.zip \\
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

{{better_terrain}}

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

{{dialogic}}

**Recipe: a character and their first conversation** — create the character, write their timeline (one event per line) and set a variable the dialogue can read:

```json
discover_tools                      {"request": ["dialogic"]}
dialogic_create_character           {"path": "res://dialogic/characters/mira.dch", "display_name": "Mira",
                                     "color": "#7ec8e3", "portrait_image": "res://art/mira.png"}
dialogic_write_timeline             {"path": "res://dialogic/timelines/intro.dtl",
                                     "content": "join Mira left\\nMira: The agent wrote me!\\nMira: One event per line.\\nleave Mira"}
dialogic_set_variable               {"name": "player.met_mira", "value": true}
dialogic_read_timeline              {"path": "res://dialogic/timelines/intro.dtl"}
```

Parameter-by-parameter reference: [docs/dialogic_tools.md](docs/dialogic_tools.md) · [addon README](addons/mcp_ext_dialogic/README.md).

## Nexus Quest Weaver

Tools for **Nexus Quest Weaver** (`res://addons/quest_weaver`): quest blueprints (`.quest`), objectives, rewards and runtime state. Blueprints are binary resources, so everything goes through the addon's own resource classes inside the editor: editing tools change the resource in memory and `quest_save` writes it to disk.

{{quest_weaver}}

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
curl -L -o /tmp/pack.zip \\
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
"""
