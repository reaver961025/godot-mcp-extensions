# MCP Extension: Better Terrain

Adaptador del addon **Better Terrain** de Portponky: terrenos con categorías y decoración, tipos de tile con conexión y simetría, y pintado con su solver. Responde `UNSUPPORTED` si el addon no está instalado y activado en el proyecto.

| | |
| --- | --- |
| Addon | `addons/mcp_ext_better_terrain/` |
| Versión | `1.1.0` |
| Herramientas MCP | 25 (grupo a demanda `better_terrain`) |
| Requiere | [better-terrain](https://github.com/Portponky/better-terrain) instalado en el proyecto (`res://addons/better-terrain`) |
| Core | [godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended) 2.0.0+ |

## Instalación

### Opción A — marketplace del panel (recomendado)

Abre el panel **Godot MCP** (pestaña principal junto a 2D/3D) → pestaña **Catálogo** → busca `better_terrain` → botón **Instalar** (o doble clic en la fila). El panel descarga el ZIP del release, lo extrae en `addons/`, recarga el catálogo y notifica a los clientes MCP (`tools/list_changed`).

### Opción B — ZIP del release

Descarga `better_terrain-1.1.0.zip` desde [releases](https://github.com/reaver961025/godot-mcp-extensions/releases) y descomprímelo en la raíz del proyecto: el ZIP contiene `addons/mcp_ext_better_terrain/`.

### Opción C — clonar el repo

```bash
git clone https://github.com/reaver961025/godot-mcp-extensions /tmp/godot-mcp-extensions
cp -r /tmp/godot-mcp-extensions/addons/mcp_ext_better_terrain <tu-proyecto>/addons/
```

Después: habilita el plugin **MCP Extension** en *Proyecto → Ajustes del proyecto → Plugins* (opcional; el core descubre la suite aunque el plugin esté desactivado) y pulsa `refresh_tools`.

## Herramientas (25)

Los nombres viajan con `_` en el cable (`better_terrain.read` → `better_terrain_read`). Tipos según el esquema JSON que recibe el cliente; **negrita** = obligatorio, `= valor` = por defecto. `[lectura]` solo consulta, `[idempotente]` reintentable con los mismos argumentos, `[destructiva]` irreversible. Referencia completa con descripción por parámetro: [docs/better_terrain_tools.md](../../docs/better_terrain_tools.md).

| Herramienta | Qué hace | Parámetros |
| --- | --- | --- |
| `better_terrain_read` `[lectura]` | Lee la configuración de Better Terrain de un TileSet (path) o del TileSet de una capa (node): terrenos con nombre, color, tipo, categorías e icono, las categorías, la decoración y las direcciones de conexión que usa cada tipo de terreno. | path: string<br>node: string |
| `better_terrain_terrain_list` `[lectura]` | Lista los terrenos de un TileSet (índice, nombre, color, tipo, categorías, número de tiles), opcionalmente solo los de un tipo. | path: string<br>node: string<br>type: string |
| `better_terrain_terrain_get` `[lectura]` | Lee un terreno (el índice -1 es la decoración). | path: string<br>node: string<br>**index**: string |
| `better_terrain_categories` `[lectura]` | Lista las categorías de un TileSet: los terrenos de tipo "category" con los que otros terrenos pueden emparejar. | path: string<br>node: string |
| `better_terrain_terrain_add` | Añade un terreno a un TileSet y devuelve su índice. type: match_tiles (por defecto), match_vertices o category; categories nombra las categorías con las que el terreno empareja. Un icono es una ruta de recurso o {source_id, coord}. | path: string<br>node: string<br>**name**: string<br>color: string<br>type: string<br>categories: array de string\|integer<br>icon: cualquier valor<br>move_to: integer<br>save: boolean = true |
| `better_terrain_terrain_update` `[idempotente]` | Cambia un terreno: renombrarlo, cambiar su color o tipo, fijar las categorías con las que empareja, darle un icono (null lo quita) o moverlo a otro índice. Lo que no se pasa queda como está. | path: string<br>node: string<br>**index**: string<br>name: string<br>color: string<br>type: string<br>categories: array de string\|integer<br>icon: cualquier valor<br>move_to: integer<br>save: boolean = true |
| `better_terrain_terrain_swap` | Intercambia las posiciones de dos terrenos; los tiles y reglas que los usan los siguen. | path: string<br>node: string<br>**index**: string<br>**other**: string<br>save: boolean = true |
| `better_terrain_terrain_remove` `[destructiva]` | Elimina un terreno. Los tiles que lo representan pasan a ser tiles normales y los demás terrenos se renumeran. | path: string<br>node: string<br>**index**: string<br>save: boolean = true |
| `better_terrain_decoration_update` `[idempotente]` | Cambia la decoración integrada (el nombre, color e icono que muestran los tiles que rellenan celdas vacías junto a un terreno). Los tiles se convierten en decoración con better_terrain_tile_type_set. | path: string<br>node: string<br>name: string<br>color: string<br>icon: cualquier valor<br>save: boolean = true |
| `better_terrain_tiles_list` `[lectura]` | Lista los tiles de un TileSet que representan un terreno (opcionalmente de un terreno, incluida "decoration") con su conexión y simetría. | path: string<br>index: string |
| `better_terrain_tile_get` `[lectura]` | Lee los datos de Better Terrain de un tile: el terreno que representa, sus direcciones de conexión y su simetría. | **path**: string<br>**source_id**: integer<br>**x**: integer<br>**y**: integer<br>alt_id: integer = 0 |
| `better_terrain_tile_type_set` `[idempotente]` | Convierte tiles en representantes de un terreno ("decoration" para los que rellenan celdas vacías, "none" para sacarlos de todos los terrenos). Pasa x, y para un tile o rect = {x, y, w, h} para un bloque. | **path**: string<br>**source_id**: integer<br>alt_id: integer = 0<br>x: integer<br>y: integer<br>rect: object{x, y, w, h}<br>**index**: string<br>save: boolean = true |
| `better_terrain_tile_peering_add` `[idempotente]` | Añade reglas de emparejamiento a un tile: en cada dirección indicada, la celda vecina debe contener uno de los terrenos dados. Los tiles sin reglas encajan en cualquier sitio. | **path**: string<br>**source_id**: integer<br>**x**: integer<br>**y**: integer<br>alt_id: integer = 0<br>**peering**: array de string<br>**types**: array de string\|integer<br>save: boolean = true |
| `better_terrain_tile_peering_remove` `[idempotente]` | Elimina reglas de emparejamiento de un tile: las direcciones indicadas, bien todos sus terrenos, bien solo los dados. | **path**: string<br>**source_id**: integer<br>**x**: integer<br>**y**: integer<br>alt_id: integer = 0<br>**peering**: array de string<br>types: array<br>save: boolean = true |
| `better_terrain_tile_peering_set` `[idempotente]` | Reemplaza todas las reglas de emparejamiento de un tile: peering = {"right_side": ["Grass"], "bottom_side": ["Grass"]} (las direcciones que se omiten no tienen regla). | **path**: string<br>**source_id**: integer<br>**x**: integer<br>**y**: integer<br>alt_id: integer = 0<br>**peering**: object<br>save: boolean = true |
| `better_terrain_tile_symmetry_set` `[idempotente]` | Fija cómo puede espejarse o rotarse un tile al colocarse: none, mirror, flip, reflect, rotate_clockwise, rotate_counter_clockwise, rotate_180, rotate_all o all. | **path**: string<br>**source_id**: integer<br>**x**: integer<br>**y**: integer<br>alt_id: integer = 0<br>**symmetry**: string<br>save: boolean = true |
| `better_terrain_assign_blob` `[idempotente]` | Convierte un bloque de tiles (rect = {x, y, w, h}, 2x2 o 3x3) en el autotile de un terreno: cada tile recibe las reglas de emparejamiento de su lugar en el bloque (centro, borde, esquina), para que el solver elija el tile correcto. Funciona con terrenos match_tiles y match_vertices. | **path**: string<br>**source_id**: integer<br>alt_id: integer = 0<br>**rect**: object{x, y, w, h}<br>**index**: string<br>save: boolean = true |
| `better_terrain_cell_get` `[lectura]` | Lee el terreno de una celda de una capa: el índice de terreno o empty / non_terrain, y el tile que contiene. | **node**: string<br>x: integer<br>y: integer<br>coords: array de integer |
| `better_terrain_cells_read` `[lectura]` | Lista las celdas usadas de una capa con el terreno que contiene cada una (opcionalmente dentro de un rect). | **node**: string<br>rect: object{x, y, w, h}<br>limit: integer = 5000 |
| `better_terrain_cell_set` `[idempotente]` | Pinta una celda con un terreno ("decoration" o una celda vacía con -1 / "empty"); el solver de autotile corre sobre la celda y sus vecinas salvo que update sea false. | **node**: string<br>x: integer<br>y: integer<br>coords: array de integer<br>**index**: string<br>update: boolean = true |
| `better_terrain_cells_set` `[idempotente]` | Pinta celdas con un terreno (cells = [[x, y], ...] o rect = {x, y, w, h}); el solver corre sobre ellas y sus vecinas salvo que update sea false. | **node**: string<br>cells: array<br>rect: object{x, y, w, h}<br>**index**: string<br>update: boolean = true |
| `better_terrain_cells_replace` `[idempotente]` | Cambia las celdas que ya muestran un tile de otro terreno a la misma forma del terreno dado (un borde de hierba pasa a borde de piedra), sin correr el solver. | **node**: string<br>cells: array<br>rect: object{x, y, w, h}<br>**index**: string |
| `better_terrain_fill` `[idempotente]` | Relleno por propagación desde una celda: cada celda conectada a ella que contenga el mismo terreno pasa al terreno nuevo, y luego el solver corre sobre la zona rellenada. | **node**: string<br>**x**: integer<br>**y**: integer<br>**index**: string<br>max_cells: integer = 20000<br>update: boolean = true |
| `better_terrain_update` `[idempotente]` | Ejecuta el solver de Better Terrain sobre celdas (cells = [[x, y], ...] o rect), o sobre toda la capa si no se da ninguna. | **node**: string<br>cells: array<br>rect: object{x, y, w, h} |
| `better_terrain_save` `[idempotente]` | Escribe un recurso TileSet a disco tras ediciones hechas con save = false. | **path**: string |
