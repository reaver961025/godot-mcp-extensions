# godot-mcp-extensions

**Extensiones MCP individuales para [godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended)**. Cada extensión es un addon Godot independiente: se instala por separado, tiene su propio **release en GitHub** (ZIP listo para descomprimir) y aparece en el **marketplace del panel** del core, que la detecta, descarga e instala a demanda con un clic.

| Extensión | Addon | Herramientas | Requiere | Release estable |
| --- | --- | --- | --- | --- |
| [Better Terrain](#better-terrain) | `addons/mcp_ext_better_terrain/` | 25 | [better-terrain](https://github.com/Portponky/better-terrain) | [better_terrain-v1.0.0](https://github.com/reaver961025/godot-mcp-extensions/releases/tag/better_terrain-v1.0.0) |
| [Dialogic 2](#dialogic-2) | `addons/mcp_ext_dialogic/` | 11 | [Dialogic 2](https://github.com/dialogic-godot/dialogic) | [dialogic-v1.0.0](https://github.com/reaver961025/godot-mcp-extensions/releases/tag/dialogic-v1.0.0) |
| [Nexus Quest Weaver](#nexus-quest-weaver) | `addons/mcp_ext_quest_weaver/` | 11 | [godot_nexus_quest_weaver](https://github.com/undomick/godot_nexus_quest_weaver) | [quest_weaver-v1.0.0](https://github.com/reaver961025/godot-mcp-extensions/releases/tag/quest_weaver-v1.0.0) |
| [Pack completo](#pack-completo) | las tres | 47 | las tres de arriba | [pack-v1.0.0](https://github.com/reaver961025/godot-mcp-extensions/releases/tag/pack-v1.0.0) |

> English version: [README.en.md](README.en.md)

Cada extensión tiene su manifest (`mcp_extension.json`), su `plugin.cfg`, su suite GDScript y su documentación de herramientas con **parámetros tipados**. El core (2.0+) las descubre automáticamente vía `res://addons/*/mcp_extensions/**`; no hace falta tocar nada del servidor Go ni recompilar.

---

## Instalación

### Opción A — marketplace del panel (recomendado)

El panel **Godot MCP** (pestaña principal junto a 2D/3D) trae una pestaña **Catálogo** que consulta los releases de este repo:

1. Abre el panel → pestaña **Catálogo** → **Actualizar catálogo**.
2. La tabla muestra cada extensión con su versión instalada y disponible: `Instalar`, `Actualizar` o `Desinstalar` (botones en la fila, o doble clic para instalar/actualizar).
3. Al instalar: el panel descarga el ZIP del release, lo extrae en `addons/` (con backup del anterior en `res://.godot-mcp/marketplace_backup/`), rescanea el sistema de archivos, recarga la suite y notifica a los clientes MCP (`tools/list_changed`) — sin reiniciar el editor.

La pestaña **Extensiones** sigue funcionando para habilitar/deshabilitar suites instaladas (doble clic) y para instalar ZIPs arbitrarios por URL.

### Opción B — ZIP del release (una extensión concreta)

Descarga el ZIP de la extensión que quieras desde [releases](https://github.com/reaver961025/godot-mcp-extensions/releases) y descomprímelo **en la raíz del proyecto**; cada ZIP contiene su `addons/mcp_ext_<id>/`:

```bash
cd tu-proyecto-godot
curl -L -o /tmp/better_terrain.zip \
  https://github.com/reaver961025/godot-mcp-extensions/releases/download/better_terrain-v1.0.0/better_terrain-1.0.0.zip
unzip /tmp/better_terrain.zip -d .
```

### Opción C — clonar el repo y copiar lo que necesites

```bash
git clone https://github.com/reaver961025/godot-mcp-extensions /tmp/godot-mcp-extensions
cp -r /tmp/godot-mcp-extensions/addons/mcp_ext_dialogic tu-proyecto-godot/addons/
```

### Después de instalar (B y C)

1. Opcional: habilita el plugin **MCP Extension: …** en *Proyecto → Ajustes del proyecto → Plugins* (el core descubre la suite aunque el plugin esté desactivado).
2. En tu cliente MCP: `refresh_tools` (recarga en caliente) y `discover_tools {"request": ["<grupo>"]}` para activar el grupo.
3. Verifica qué addons de terceros tiene el proyecto con `detect_addons`.

---

## Better Terrain

Adaptador del addon **Better Terrain** de Portponky (`res://addons/better-terrain`): terrenos con categorías y decoración, tipos de tile con conexión (peering) y simetría, y pintado con su solver sobre los TileMapLayer de la escena abierta. Responde `UNSUPPORTED` si el addon no está instalado y activado.

[Reference completa por parámetro](docs/better_terrain_tools.md) · [README del addon](addons/mcp_ext_better_terrain/README.md)

**25 herramientas** — grupo a demanda `better_terrain`. Tipos según el esquema JSON del catálogo; **negrita** = obligatorio, `=valor` = por defecto.

| Herramienta | Parámetros (tipo) | Qué hace |
| --- | --- | --- |
| `better_terrain_read` | `path: string`, `node: string` | Lee la configuración de Better Terrain de un TileSet (path) o del TileSet de una capa (node): terrenos con nombre, color, tipo, categorías e icono, las categorías, la decoración y las direcciones de conexión que usa cada tipo de terreno. |
| `better_terrain_terrain_list` | `path: string`, `node: string`, `type: string` | Lista los terrenos de un TileSet (índice, nombre, color, tipo, categorías, número de tiles), opcionalmente solo los de un tipo. |
| `better_terrain_terrain_get` | `path: string`, `node: string`, `index: string`** | Lee un terreno (el índice -1 es la decoración). |
| `better_terrain_categories` | `path: string`, `node: string` | Lista las categorías de un TileSet: los terrenos de tipo "category" con los que otros terrenos pueden emparejar. |
| `better_terrain_terrain_add` | `path: string`, `node: string`, `name: string`**, `color: string`, `type: string`, `categories: array<string|integer>`, `icon: any`, `move_to: integer`, `save: boolean`=true | Añade un terreno a un TileSet y devuelve su índice. type: match_tiles (por defecto), match_vertices o category; categories nombra las categorías con las que el terreno empareja. Un icono es una ruta de recurso o {source_id, coord}. |
| `better_terrain_terrain_update` | `path: string`, `node: string`, `index: string`**, `name: string`, `color: string`, `type: string`, `categories: array<string|integer>`, `icon: any`, `move_to: integer`, `save: boolean`=true | Cambia un terreno: renombrarlo, cambiar su color o tipo, fijar las categorías con las que empareja, darle un icono (null lo quita) o moverlo a otro índice. Lo que no se pasa queda como está. |
| `better_terrain_terrain_swap` | `path: string`, `node: string`, `index: string`**, `other: string`**, `save: boolean`=true | Intercambia las posiciones de dos terrenos; los tiles y reglas que los usan los siguen. |
| `better_terrain_terrain_remove` | `path: string`, `node: string`, `index: string`**, `save: boolean`=true | Elimina un terreno. Los tiles que lo representan pasan a ser tiles normales y los demás terrenos se renumeran. |
| `better_terrain_decoration_update` | `path: string`, `node: string`, `name: string`, `color: string`, `icon: any`, `save: boolean`=true | Cambia la decoración integrada (el nombre, color e icono que muestran los tiles que rellenan celdas vacías junto a un terreno). Los tiles se convierten en decoración con better_terrain.tile_type_set. |
| `better_terrain_tiles_list` | `path: string`, `index: string` | Lista los tiles de un TileSet que representan un terreno (opcionalmente de un terreno, incluida "decoration") con su conexión y simetría. |
| `better_terrain_tile_get` | `path: string`**, `source_id: integer`**, `x: integer`**, `y: integer`**, `alt_id: integer`=0 | Lee los datos de Better Terrain de un tile: el terreno que representa, sus direcciones de conexión y su simetría. |
| `better_terrain_tile_type_set` | `path: string`**, `source_id: integer`**, `alt_id: integer`=0, `x: integer`, `y: integer`, `rect: object{ x: integer, y: integer, w: integer, h: integer }`, `index: string`**, `save: boolean`=true | Convierte tiles en representantes de un terreno ("decoration" para los que rellenan celdas vacías, "none" para sacarlos de todos los terrenos). Pasa x, y para un tile o rect = {x, y, w, h} para un bloque. |
| `better_terrain_tile_peering_add` | `path: string`**, `source_id: integer`**, `x: integer`**, `y: integer`**, `alt_id: integer`=0, `peering: array<string>`**, `types: array<string|integer>`**, `save: boolean`=true | Añade reglas de emparejamiento a un tile: en cada dirección indicada, la celda vecina debe contener uno de los terrenos dados. Los tiles sin reglas encajan en cualquier sitio. |
| `better_terrain_tile_peering_remove` | `path: string`**, `source_id: integer`**, `x: integer`**, `y: integer`**, `alt_id: integer`=0, `peering: array<string>`**, `types: array`, `save: boolean`=true | Elimina reglas de emparejamiento de un tile: las direcciones indicadas, bien todos sus terrenos, bien solo los dados. |
| `better_terrain_tile_peering_set` | `path: string`**, `source_id: integer`**, `x: integer`**, `y: integer`**, `alt_id: integer`=0, `peering: object`**, `save: boolean`=true | Reemplaza todas las reglas de emparejamiento de un tile: peering = {"right_side": ["Grass"], "bottom_side": ["Grass"]} (las direcciones que se omiten no tienen regla). |
| `better_terrain_tile_symmetry_set` | `path: string`**, `source_id: integer`**, `x: integer`**, `y: integer`**, `alt_id: integer`=0, `symmetry: string`**, `save: boolean`=true | Fija cómo puede espejarse o rotarse un tile al colocarse: none, mirror, flip, reflect, rotate_clockwise, rotate_counter_clockwise, rotate_180, rotate_all o all. |
| `better_terrain_assign_blob` | `path: string`**, `source_id: integer`**, `alt_id: integer`=0, `rect: object{ x: integer, y: integer, w: integer, h: integer }`**, `index: string`**, `save: boolean`=true | Convierte un bloque de tiles (rect = {x, y, w, h}, 2x2 o 3x3) en el autotile de un terreno: cada tile recibe las reglas de emparejamiento de su lugar en el bloque (centro, borde, esquina), para que el solver elija el tile correcto. Funciona con terrenos match_tiles y match_vertices. |
| `better_terrain_cell_get` | `node: string`**, `x: integer`, `y: integer`, `coords: array<integer>` | Lee el terreno de una celda de una capa: el índice de terreno o empty / non_terrain, y el tile que contiene. |
| `better_terrain_cells_read` | `node: string`**, `rect: object`, `limit: integer`=5000 | Lista las celdas usadas de una capa con el terreno que contiene cada una (opcionalmente dentro de un rect). |
| `better_terrain_cell_set` | `node: string`**, `x: integer`, `y: integer`, `coords: array<integer>`, `index: string`**, `update: boolean`=true | Pinta una celda con un terreno ("decoration" o una celda vacía con -1 / "empty"); el solver de autotile corre sobre la celda y sus vecinas salvo que update sea false. |
| `better_terrain_cells_set` | `node: string`**, `cells: array`, `rect: object`, `index: string`**, `update: boolean`=true | Pinta celdas con un terreno (cells = [[x, y], ...] o rect = {x, y, w, h}); el solver corre sobre ellas y sus vecinas salvo que update sea false. |
| `better_terrain_cells_replace` | `node: string`**, `cells: array`, `rect: object`, `index: string`** | Cambia las celdas que ya muestran un tile de otro terreno a la misma forma del terreno dado (un borde de hierba pasa a borde de piedra), sin correr el solver. |
| `better_terrain_fill` | `node: string`**, `x: integer`**, `y: integer`**, `index: string`**, `max_cells: integer`=20000, `update: boolean`=true | Relleno por propagación desde una celda: cada celda conectada a ella que contenga el mismo terreno pasa al terreno nuevo, y luego el solver corre sobre la zona rellenada. |
| `better_terrain_update` | `node: string`**, `cells: array`, `rect: object` | Ejecuta el solver de Better Terrain sobre celdas (cells = [[x, y], ...] o rect), o sobre toda la capa si no se da ninguna. |
| `better_terrain_save` | `path: string`** | Escribe un recurso TileSet a disco tras ediciones hechas con save = false. |

## Dialogic 2

Herramientas para **Dialogic 2**: timelines (.dtl), personajes (.dch), variables, estilos y glosario. Los recursos de texto se editan directamente sobre los archivos; las variables viven en los ajustes del proyecto. Responde `UNSUPPORTED` si Dialogic no está instalado.

[Reference completa por parámetro](docs/dialogic_tools.md) · [README del addon](addons/mcp_ext_dialogic/README.md)

**11 herramientas** — grupo a demanda `dialogic`. Tipos según el esquema JSON del catálogo; **negrita** = obligatorio, `=valor` = por defecto.

| Herramienta | Parámetros (tipo) | Qué hace |
| --- | --- | --- |
| `dialogic_list_timelines` | `dir: string`="res://" | Lista los timelines de Dialogic (archivos .dtl). |
| `dialogic_read_timeline` | `path: string`** | Lee el texto de un timeline (.dtl) con números de línea. |
| `dialogic_write_timeline` | `path: string`**, `content: string`** | Escribe un timeline (.dtl): un evento por línea; eventos join/leave/text, opciones indentadas con tabs. |
| `dialogic_list_characters` | `dir: string`="res://" | Lista los personajes de Dialogic (archivos .dch). |
| `dialogic_read_character` | `path: string`** | Lee un personaje (.dch): nombre visible, color, retratos, descripción. |
| `dialogic_create_character` | `path: string`**, `display_name: string`**, `color: string`, `portrait_image: string` | Crea un personaje (.dch) con nombre visible, color y opcionalmente una imagen de retrato. |
| `dialogic_get_variables` | — | Lee el diccionario de variables de Dialogic definido en los ajustes del proyecto. |
| `dialogic_set_variable` | `name: string`**, `value: any`** | Fija una variable por defecto de Dialogic (una ruta con puntos crea diccionarios anidados). |
| `dialogic_list_styles` | — | Lista los estilos de Dialogic (archivos .tres con un script dialogic_style). |
| `dialogic_list_glossary` | — | Lista los archivos de glosario y sus entradas (nombre, título, texto). |
| `dialogic_add_glossary_entry` | `path: string`**, `key: string`**, `name: string`**, `text: string`** | Añade una entrada a un glosario (.tres). |

## Nexus Quest Weaver

Herramientas para **Nexus Quest Weaver** (`res://addons/godot_nexus_quest_weaver`): blueprints de misión (.quest), objetivos, recompensas y estado en runtime. Los blueprints son recursos binarios, así que todo pasa por las clases de recurso del propio addon dentro del editor. Responde `UNSUPPORTED` si el addon no está instalado.

[Reference completa por parámetro](docs/quest_weaver_tools.md) · [README del addon](addons/mcp_ext_quest_weaver/README.md)

**11 herramientas** — grupo a demanda `quest_weaver`. Tipos según el esquema JSON del catálogo; **negrita** = obligatorio, `=valor` = por defecto.

| Herramienta | Parámetros (tipo) | Qué hace |
| --- | --- | --- |
| `quest_list` | `dir: string`="res://quests" | Lista los blueprints de misiones (archivos .quest) con sus ids y títulos. |
| `quest_read` | `path: string`** | Lee un blueprint: nodo de contexto (id, título, descripción, recompensas, tipo), nodos del grafo y conexiones. |
| `quest_create` | `path: string`**, `quest_id: string`**, `title: string`**, `description: string`, `main: boolean`=false | Crea un blueprint de misión nuevo con un nodo de contexto (tipo de misión MAIN o SIDE) y un nodo Start. |
| `quest_set_info` | `path: string`**, `title: string`, `description: string`, `quest_id: string` | Actualiza el id, título o descripción de una misión. |
| `quest_add_task` | `path: string`**, `task_id: string`**, `description: string`, `objectives: array` | Añade un nodo Task con objetivos. Disparador del objetivo: MANUAL=0, ITEM_COLLECT=1, LOCATION_ENTER=2, INTERACT=3, KILL=4. |
| `quest_add_node` | `path: string`**, `node_type: string`**, `node_id: string`**, `properties: object` | Añade un nodo de flujo: branch, random, parallel, synchronize, event_listener, set_variable, jump, anchor, comment. |
| `quest_connect` | `path: string`**, `from: string`**, `from_port: integer`=0, `to: string`**, `to_port: integer`=0 | Conecta dos nodos (del puerto de salida al puerto de entrada). |
| `quest_remove_node` | `path: string`**, `node_id: string`** | Elimina un nodo (y sus conexiones) del grafo. |
| `quest_set_rewards` | `path: string`**, `rewards: array`** | Fija el array de recompensas de la misión (lista de {label, amount} o diccionarios libres). |
| `quest_save` | `path: string`** | Guarda un blueprint tras editarlo (también reescanea para que el grafo del editor se actualice). |
| `quest_get_state` | — | Lee el estado en vivo de las misiones (requiere el juego en ejecución con un QuestController): disponibles/activas/completadas/fallidas. |

## Pack completo

`pack-v1.0.0` publica `godot_mcp_extensions_pack-1.0.0.zip` con las tres extensiones dentro (`addons/mcp_ext_better_terrain/`, `addons/mcp_ext_dialogic/`, `addons/mcp_ext_quest_weaver/`). Instalable igual que las individuales, desde el marketplace o descomprimiendo en la raíz del proyecto.

```bash
curl -L -o /tmp/pack.zip \
  https://github.com/reaver961025/godot-mcp-extensions/releases/download/pack-v1.0.0/godot_mcp_extensions_pack-1.0.0.zip
unzip /tmp/pack.zip -d .
```

---

## Cómo funciona

El servidor MCP ([godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended)) y su addon de editor descubren automáticamente cualquier script que extienda `MCPExtension` dentro de:

- `res://addons/*/mcp_extensions/**` — addons de extensión instalables como los de este repo,
- `res://mcp_extensions/**` — suites sueltas del proyecto,
- `res://addons/godot_mcp_extended/extensions/**` — suites builtin del core.

Cada suite registra sus herramientas en un **grupo a demanda**: el grupo no aparece en `tools/list` hasta que el cliente lo activa con `discover_tools` (`{"request": ["better_terrain"]}`), y `{"request": [], "reset": true}` desactiva todo. Las suites se hot-reload-ean con `refresh_tools`.

**Habilitar/deshabilitar por suite**: doble clic en la fila de la pestaña *Extensiones* del panel (persistente en `res://.godot-mcp/extensions.cfg`). El catálogo se refresca en caliente y los clientes reciben `tools/list_changed`.

## Requisitos por extensión

| Extensión | Necesita en el proyecto | Verificación |
| --- | --- | --- |
| `better_terrain` | `res://addons/better-terrain` presente y habilitado | `detect_addons` |
| `dialogic` | Dialogic 2 instalado | `detect_addons` |
| `quest_weaver` | Nexus Quest Weaver instalado | `detect_addons` |

Todas las herramientas responden con un sobre limpio `{"success": false, "code": "UNSUPPORTED", ...}` cuando su addon no está instalado, en lugar de fallar.

## Manifest de una extensión (`mcp_extension.json`)

Cada addon declara su identidad para el marketplace y para humanos:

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

El marketplace del panel compara la `version` instalada con la del release y ofrece **Actualizar** cuando difieren.

## Publicar un release de una extensión

```bash
python3 scripts/build_release.py            # construye dist/<id>-<version>.zip + pack
python3 scripts/publish_releases.py         # crea los releases en GitHub y sube los zips
```

Convenciones: tag `<id>-v<semver>` (p. ej. `better_terrain-v1.0.0`), asset `<id>-<semver>.zip`, y el ZIP contiene `addons/mcp_ext_<id>/…` para descomprimir en la raíz del proyecto. El pack usa tag `pack-v<semver>`.

## Escribe tu propia extensión

1. Crea `addons/mcp_ext_mi_addon/mcp_extensions/mi_suite.gd` con `class_name` propio que extienda `MCPExtension`, y registra herramientas con `registry.add("mi_addon.tool", _handler, MCPToolOptions…)`.
2. Añade `plugin.cfg`, `plugin.gd` y el manifest `mcp_extension.json` (copia la estructura de cualquier addon de este repo).
3. Guía completa de autoría: [docs/EXTENDING.md del core](https://github.com/reaver961025/godot-mcp-extended/blob/main/docs/EXTENDING.md) y el skill `godot-extension-authoring` que el core expone por MCP.

## Documentación

- [docs/better_terrain_tools.md](docs/better_terrain_tools.md) — las 25 herramientas, tabla de parámetros con tipos.
- [docs/dialogic_tools.md](docs/dialogic_tools.md) — las 11 herramientas de Dialogic.
- [docs/quest_weaver_tools.md](docs/quest_weaver_tools.md) — las 11 herramientas de Quest Weaver.
- [docs/TOOL_REFERENCE.md del core](https://github.com/reaver961025/godot-mcp-extended/blob/main/docs/TOOL_REFERENCE.md) — las 252 herramientas del core con tipos.

## Licencias

Código de este repo: MIT (ver [LICENSE](LICENSE)). Los addons de terceros con los que estas herramientas operan no se distribuyen aquí: [Better Terrain](https://github.com/Portponky/better-terrain) (Unlicense), [Dialogic 2](https://github.com/dialogic-godot/dialogic) (MIT) y [Nexus Quest Weaver](https://github.com/undomick/godot_nexus_quest_weaver) (MIT). Ver [NOTICE.md](NOTICE.md).
