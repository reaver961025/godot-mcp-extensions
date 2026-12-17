---
tool_group: better_terrain
addon: mcp_ext_better_terrain
pack: godot-mcp-extensions
tools: 25
---

## Grupo `better_terrain` — extensión Better Terrain (25)

Adaptador del addon **Better Terrain** de Portponky: terrenos con categorías y decoración, tipos de tile con conexión y simetría, y pintado con su solver. Responde `UNSUPPORTED` si el addon no está instalado y activado en el proyecto.

Grupo a demanda: actívalo con `discover_tools` (`{"request": ["better_terrain"]}`). Los tipos son los del esquema JSON que tu cliente MCP recibe en `tools/list`; las descripciones de parámetro van tal cual viajan en el esquema (en inglés).

**Leyenda:** 🔎 solo lectura · ♻️ idempotente · ⚠️ destructivo · 🖥️ requiere editor.

Instalación del addon: [README de mcp_ext_better_terrain](../addons/mcp_ext_better_terrain/README.md).

#### `better_terrain_read`

Lee la configuración de Better Terrain de un TileSet (path) o del TileSet de una capa (node): terrenos con nombre, color, tipo, categorías e icono, las categorías, la decoración y las direcciones de conexión que usa cada tipo de terreno. · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | no | TileSet resource path (res://...tres or .res) |
| `node` | string | no | TileMapLayer path relative to the root of the open scene; its TileSet is edited |

#### `better_terrain_terrain_list`

Lista los terrenos de un TileSet (índice, nombre, color, tipo, categorías, número de tiles), opcionalmente solo los de un tipo. · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | no | TileSet resource path (res://...tres or .res) |
| `node` | string | no | TileMapLayer path relative to the root of the open scene; its TileSet is edited |
| `type` | string | no | match_tiles, match_vertices or category |

#### `better_terrain_terrain_get`

Lee un terreno (el índice -1 es la decoración). · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | no | TileSet resource path (res://...tres or .res) |
| `node` | string | no | TileMapLayer path relative to the root of the open scene; its TileSet is edited |
| `index` | string | **sí** | terrain index, or the (unique) name of a terrain (better_terrain.terrain_list) |

#### `better_terrain_categories`

Lista las categorías de un TileSet: los terrenos de tipo "category" con los que otros terrenos pueden emparejar. · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | no | TileSet resource path (res://...tres or .res) |
| `node` | string | no | TileMapLayer path relative to the root of the open scene; its TileSet is edited |

#### `better_terrain_terrain_add`

Añade un terreno a un TileSet y devuelve su índice. type: match_tiles (por defecto), match_vertices o category; categories nombra las categorías con las que el terreno empareja. Un icono es una ruta de recurso o {source_id, coord}.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | no | TileSet resource path (res://...tres or .res) |
| `node` | string | no | TileMapLayer path relative to the root of the open scene; its TileSet is edited |
| `name` | string | **sí** | — |
| `color` | string | no | #rrggbb or a color name (a color is picked when omitted) |
| `type` | string | no | — |
| `categories` | array<string|integer> | no | categories this terrain matches as: category names or indexes (only terrains of type "category") |
| `icon` | any | no | — |
| `move_to` | integer | no | insert at this index instead of the end |
| `save` | boolean | no (por defecto `true`) | write the TileSet back to its file (false = keep the change in memory only) |

#### `better_terrain_terrain_update`

Cambia un terreno: renombrarlo, cambiar su color o tipo, fijar las categorías con las que empareja, darle un icono (null lo quita) o moverlo a otro índice. Lo que no se pasa queda como está.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | no | TileSet resource path (res://...tres or .res) |
| `node` | string | no | TileMapLayer path relative to the root of the open scene; its TileSet is edited |
| `index` | string | **sí** | terrain index, or the (unique) name of a terrain (better_terrain.terrain_list) |
| `name` | string | no | — |
| `color` | string | no | — |
| `type` | string | no | — |
| `categories` | array<string|integer> | no | categories this terrain matches as: category names or indexes (only terrains of type "category") |
| `icon` | any | no | resource path, {source_id, coord} or null |
| `move_to` | integer | no | — |
| `save` | boolean | no (por defecto `true`) | write the TileSet back to its file (false = keep the change in memory only) |

#### `better_terrain_terrain_swap`

Intercambia las posiciones de dos terrenos; los tiles y reglas que los usan los siguen.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | no | TileSet resource path (res://...tres or .res) |
| `node` | string | no | TileMapLayer path relative to the root of the open scene; its TileSet is edited |
| `index` | string | **sí** | terrain index, or the (unique) name of a terrain (better_terrain.terrain_list) |
| `other` | string | **sí** | terrain index, or the (unique) name of a terrain (better_terrain.terrain_list) |
| `save` | boolean | no (por defecto `true`) | write the TileSet back to its file (false = keep the change in memory only) |

#### `better_terrain_terrain_remove`

Elimina un terreno. Los tiles que lo representan pasan a ser tiles normales y los demás terrenos se renumeran. · ⚠️ destructivo

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | no | TileSet resource path (res://...tres or .res) |
| `node` | string | no | TileMapLayer path relative to the root of the open scene; its TileSet is edited |
| `index` | string | **sí** | terrain index, or the (unique) name of a terrain (better_terrain.terrain_list) |
| `save` | boolean | no (por defecto `true`) | write the TileSet back to its file (false = keep the change in memory only) |

#### `better_terrain_decoration_update`

Cambia la decoración integrada (el nombre, color e icono que muestran los tiles que rellenan celdas vacías junto a un terreno). Los tiles se convierten en decoración con better_terrain.tile_type_set.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | no | TileSet resource path (res://...tres or .res) |
| `node` | string | no | TileMapLayer path relative to the root of the open scene; its TileSet is edited |
| `name` | string | no | — |
| `color` | string | no | — |
| `icon` | any | no | resource path, {source_id, coord} or null |
| `save` | boolean | no (por defecto `true`) | write the TileSet back to its file (false = keep the change in memory only) |

#### `better_terrain_tiles_list`

Lista los tiles de un TileSet que representan un terreno (opcionalmente de un terreno, incluida "decoration") con su conexión y simetría. · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | no | TileSet resource path (res://...tres or .res) |
| `index` | string | no | a terrain index or name, "decoration" (tiles that fill empty cells next to a terrain) or "none" (the tile belongs to no terrain) |

#### `better_terrain_tile_get`

Lee los datos de Better Terrain de un tile: el terreno que representa, sus direcciones de conexión y su simetría. · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | TileSet resource path (res://...tres or .res) |
| `source_id` | integer | **sí** | atlas source id in the TileSet |
| `x` | integer | **sí** | tile column in the atlas source |
| `y` | integer | **sí** | tile row in the atlas source |
| `alt_id` | integer | no (por defecto `0`) | alternative tile id (0 = the base tile) |

#### `better_terrain_tile_type_set`

Convierte tiles en representantes de un terreno ("decoration" para los que rellenan celdas vacías, "none" para sacarlos de todos los terrenos). Pasa x, y para un tile o rect = {x, y, w, h} para un bloque.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | TileSet resource path (res://...tres or .res) |
| `source_id` | integer | **sí** | atlas source id in the TileSet |
| `alt_id` | integer | no (por defecto `0`) | alternative tile id (0 = the base tile) |
| `x` | integer | no | tile column in the atlas source |
| `y` | integer | no | tile row in the atlas source |
| `rect` | object{ x: integer, y: integer, w: integer, h: integer } | no | — |
| `index` | string | **sí** | a terrain index or name, "decoration" (tiles that fill empty cells next to a terrain) or "none" (the tile belongs to no terrain) |
| `save` | boolean | no (por defecto `true`) | write the TileSet back to its file (false = keep the change in memory only) |

#### `better_terrain_tile_peering_add`

Añade reglas de emparejamiento a un tile: en cada dirección indicada, la celda vecina debe contener uno de los terrenos dados. Los tiles sin reglas encajan en cualquier sitio.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | TileSet resource path (res://...tres or .res) |
| `source_id` | integer | **sí** | atlas source id in the TileSet |
| `x` | integer | **sí** | tile column in the atlas source |
| `y` | integer | **sí** | tile row in the atlas source |
| `alt_id` | integer | no (por defecto `0`) | alternative tile id (0 = the base tile) |
| `peering` | array<string> | **sí** | peering directions: right_side, bottom_right_corner, ... (better_terrain.read lists the valid ones) |
| `types` | array<string|integer> | **sí** | terrain indexes or names that may sit in that direction; "empty" for an empty cell |
| `save` | boolean | no (por defecto `true`) | write the TileSet back to its file (false = keep the change in memory only) |

#### `better_terrain_tile_peering_remove`

Elimina reglas de emparejamiento de un tile: las direcciones indicadas, bien todos sus terrenos, bien solo los dados.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | TileSet resource path (res://...tres or .res) |
| `source_id` | integer | **sí** | atlas source id in the TileSet |
| `x` | integer | **sí** | tile column in the atlas source |
| `y` | integer | **sí** | tile row in the atlas source |
| `alt_id` | integer | no (por defecto `0`) | alternative tile id (0 = the base tile) |
| `peering` | array<string> | **sí** | peering directions: right_side, bottom_right_corner, ... (better_terrain.read lists the valid ones) |
| `types` | array | no | — |
| `save` | boolean | no (por defecto `true`) | write the TileSet back to its file (false = keep the change in memory only) |

#### `better_terrain_tile_peering_set`

Reemplaza todas las reglas de emparejamiento de un tile: peering = {"right_side": ["Grass"], "bottom_side": ["Grass"]} (las direcciones que se omiten no tienen regla).

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | TileSet resource path (res://...tres or .res) |
| `source_id` | integer | **sí** | atlas source id in the TileSet |
| `x` | integer | **sí** | tile column in the atlas source |
| `y` | integer | **sí** | tile row in the atlas source |
| `alt_id` | integer | no (por defecto `0`) | alternative tile id (0 = the base tile) |
| `peering` | object | **sí** | direction -> array of terrain indexes or names |
| `save` | boolean | no (por defecto `true`) | write the TileSet back to its file (false = keep the change in memory only) |

#### `better_terrain_tile_symmetry_set`

Fija cómo puede espejarse o rotarse un tile al colocarse: none, mirror, flip, reflect, rotate_clockwise, rotate_counter_clockwise, rotate_180, rotate_all o all.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | TileSet resource path (res://...tres or .res) |
| `source_id` | integer | **sí** | atlas source id in the TileSet |
| `x` | integer | **sí** | tile column in the atlas source |
| `y` | integer | **sí** | tile row in the atlas source |
| `alt_id` | integer | no (por defecto `0`) | alternative tile id (0 = the base tile) |
| `symmetry` | string | **sí** | — |
| `save` | boolean | no (por defecto `true`) | write the TileSet back to its file (false = keep the change in memory only) |

#### `better_terrain_assign_blob`

Convierte un bloque de tiles (rect = {x, y, w, h}, 2x2 o 3x3) en el autotile de un terreno: cada tile recibe las reglas de emparejamiento de su lugar en el bloque (centro, borde, esquina), para que el solver elija el tile correcto. Funciona con terrenos match_tiles y match_vertices.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | TileSet resource path (res://...tres or .res) |
| `source_id` | integer | **sí** | atlas source id in the TileSet |
| `alt_id` | integer | no (por defecto `0`) | alternative tile id (0 = the base tile) |
| `rect` | object{ x: integer, y: integer, w: integer, h: integer } | **sí** | — |
| `index` | string | **sí** | terrain index, or the (unique) name of a terrain (better_terrain.terrain_list) |
| `save` | boolean | no (por defecto `true`) | write the TileSet back to its file (false = keep the change in memory only) |

#### `better_terrain_cell_get`

Lee el terreno de una celda de una capa: el índice de terreno o empty / non_terrain, y el tile que contiene. · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `node` | string | **sí** | TileMapLayer path relative to the root of the open scene; its TileSet is edited |
| `x` | integer | no | — |
| `y` | integer | no | — |
| `coords` | array<integer> | no | — |

#### `better_terrain_cells_read`

Lista las celdas usadas de una capa con el terreno que contiene cada una (opcionalmente dentro de un rect). · 🔎 solo lectura

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `node` | string | **sí** | TileMapLayer path relative to the root of the open scene; its TileSet is edited |
| `rect` | object | no | — |
| `limit` | integer | no (por defecto `5000`) | — |

#### `better_terrain_cell_set`

Pinta una celda con un terreno ("decoration" o una celda vacía con -1 / "empty"); el solver de autotile corre sobre la celda y sus vecinas salvo que update sea false.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `node` | string | **sí** | TileMapLayer path relative to the root of the open scene; its TileSet is edited |
| `x` | integer | no | — |
| `y` | integer | no | — |
| `coords` | array<integer> | no | — |
| `index` | string | **sí** | terrain index or name; -1 / "empty" erases the cell |
| `update` | boolean | no (por defecto `true`) | — |

#### `better_terrain_cells_set`

Pinta celdas con un terreno (cells = [[x, y], ...] o rect = {x, y, w, h}); el solver corre sobre ellas y sus vecinas salvo que update sea false.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `node` | string | **sí** | TileMapLayer path relative to the root of the open scene; its TileSet is edited |
| `cells` | array | no | — |
| `rect` | object | no | — |
| `index` | string | **sí** | terrain index or name; -1 / "empty" erases the cells |
| `update` | boolean | no (por defecto `true`) | — |

#### `better_terrain_cells_replace`

Cambia las celdas que ya muestran un tile de otro terreno a la misma forma del terreno dado (un borde de hierba pasa a borde de piedra), sin correr el solver.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `node` | string | **sí** | TileMapLayer path relative to the root of the open scene; its TileSet is edited |
| `cells` | array | no | — |
| `rect` | object | no | — |
| `index` | string | **sí** | terrain index, or the (unique) name of a terrain (better_terrain.terrain_list) |

#### `better_terrain_fill`

Relleno por propagación desde una celda: cada celda conectada a ella que contenga el mismo terreno pasa al terreno nuevo, y luego el solver corre sobre la zona rellenada.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `node` | string | **sí** | TileMapLayer path relative to the root of the open scene; its TileSet is edited |
| `x` | integer | **sí** | — |
| `y` | integer | **sí** | — |
| `index` | string | **sí** | — |
| `max_cells` | integer | no (por defecto `20000`) | — |
| `update` | boolean | no (por defecto `true`) | — |

#### `better_terrain_update`

Ejecuta el solver de Better Terrain sobre celdas (cells = [[x, y], ...] o rect), o sobre toda la capa si no se da ninguna.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `node` | string | **sí** | TileMapLayer path relative to the root of the open scene; its TileSet is edited |
| `cells` | array | no | — |
| `rect` | object | no | — |

#### `better_terrain_save`

Escribe un recurso TileSet a disco tras ediciones hechas con save = false.

| Parámetro | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `path` | string | **sí** | TileSet resource path (res://...tres or .res) |
