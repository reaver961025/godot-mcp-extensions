# MCP Extension: Better Terrain

Adaptador del addon **Better Terrain** de Portponky: terrenos con categorías y decoración, tipos de tile con conexión y simetría, y pintado con su solver. Responde `UNSUPPORTED` si el addon no está instalado y activado en el proyecto.

| | |
| --- | --- |
| Addon | `addons/mcp_ext_better_terrain/` |
| Versión | `1.0.0` |
| Herramientas MCP | 25 (grupo a demanda `better_terrain`) |
| Requiere | [better-terrain](https://github.com/Portponky/better-terrain) instalado en el proyecto (`res://addons/better-terrain`) |
| Core | [godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended) 2.0.0+ |

## Instalación

### Opción A — marketplace del panel (recomendado)

Abre el panel **Godot MCP** (pestaña principal junto a 2D/3D) → pestaña **Catálogo** → busca `better_terrain` → botón **Instalar** (o doble clic en la fila). El panel descarga el ZIP del release, lo extrae en `addons/`, recarga el catálogo y notifica a los clientes MCP (`tools/list_changed`).

### Opción B — ZIP del release

Descarga `better_terrain-1.0.0.zip` desde [releases](https://github.com/reaver961025/godot-mcp-extensions/releases) y descomprímelo en la raíz del proyecto: el ZIP contiene `addons/mcp_ext_better_terrain/`.

### Opción C — clonar el repo

```bash
git clone https://github.com/reaver961025/godot-mcp-extensions /tmp/godot-mcp-extensions
cp -r /tmp/godot-mcp-extensions/addons/mcp_ext_better_terrain <tu-proyecto>/addons/
```

Después: habilita el plugin **MCP Extension** en *Proyecto → Ajustes del proyecto → Plugins* (opcional; el core descubre la suite aunque el plugin esté desactivado) y pulsa `refresh_tools`.

## Herramientas (25)

Los nombres viajan con `_` en el cable (`quest.read` → `quest_read`). Tipos según el esquema JSON que recibe el cliente; **negrita** = obligatorio, `=valor` = por defecto. Referencia completa con descripción por parámetro: [docs/better_terrain_tools.md](../../docs/better_terrain_tools.md).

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
