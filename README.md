# godot-mcp-extensions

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
curl -L -o /tmp/better_terrain.zip \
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

**25 herramientas** — grupo a demanda `better_terrain`. `[lectura]` solo consulta, `[idempotente]` reintentable con los mismos argumentos, `[destructiva]` irreversible. Tipos según el esquema JSON del catálogo; **negrita** = obligatorio, `= valor` = por defecto.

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

**11 herramientas** — grupo a demanda `dialogic`. `[lectura]` solo consulta, `[idempotente]` reintentable con los mismos argumentos, `[destructiva]` irreversible. Tipos según el esquema JSON del catálogo; **negrita** = obligatorio, `= valor` = por defecto.

| Herramienta | Qué hace | Parámetros |
| --- | --- | --- |
| `dialogic_list_timelines` `[lectura]` | Lista los timelines de Dialogic (archivos .dtl). | dir: string = "res://" |
| `dialogic_read_timeline` `[lectura]` | Lee el texto de un timeline (.dtl) con números de línea. | **path**: string |
| `dialogic_write_timeline` `[idempotente]` | Escribe un timeline (.dtl): un evento por línea; eventos join/leave/text, opciones indentadas con tabs. Reemplaza el archivo entero y crea las carpetas padre que falten. | **path**: string<br>**content**: string |
| `dialogic_list_characters` `[lectura]` | Lista los personajes de Dialogic (archivos .dch). | dir: string = "res://" |
| `dialogic_read_character` `[lectura]` | Lee un personaje (.dch): nombre visible, color, retratos, descripción. | **path**: string |
| `dialogic_create_character` `[idempotente]` | Crea un personaje (.dch) con nombre visible, color y opcionalmente una imagen de retrato (se añade como retrato Default); sobrescribe un archivo existente en la misma ruta. | **path**: string<br>**display_name**: string<br>color: string<br>portrait_image: string |
| `dialogic_get_variables` `[lectura]` | Lee el diccionario de variables de Dialogic definido en los ajustes del proyecto. | — sin parámetros |
| `dialogic_set_variable` `[idempotente]` | Fija una variable por defecto de Dialogic (una ruta con puntos crea diccionarios anidados). | **name**: string<br>**value**: cualquier valor |
| `dialogic_list_styles` `[lectura]` | Lista los estilos de Dialogic (archivos .tres con un script dialogic_style). | — sin parámetros |
| `dialogic_list_glossary` `[lectura]` | Lista los archivos de glosario y sus entradas (clave, nombre, título, texto); las claves alternativas que solo redirigen a una entrada se omiten. | — sin parámetros |
| `dialogic_add_glossary_entry` | Añade una entrada a un glosario (.tres): key es la palabra que dispara la entrada, name su título visible y text el cuerpo que se muestra; falla con ALREADY_EXISTS si la clave ya existe. | **path**: string<br>**key**: string<br>**name**: string<br>**text**: string |

**Receta: un personaje y su primera conversación** — crea el personaje, escribe su timeline (un evento por línea) y fija una variable que el diálogo puede leer:

```json
discover_tools                      {"request": ["dialogic"]}
dialogic_create_character           {"path": "res://dialogic/characters/mira.dch", "display_name": "Mira",
                                     "color": "#7ec8e3", "portrait_image": "res://art/mira.png"}
dialogic_write_timeline             {"path": "res://dialogic/timelines/intro.dtl",
                                     "content": "join Mira left\nMira: ¡Me escribió el agente!\nMira: Un evento por línea.\nleave Mira"}
dialogic_set_variable               {"name": "player.met_mira", "value": true}
dialogic_read_timeline              {"path": "res://dialogic/timelines/intro.dtl"}
```

Referencia parámetro a parámetro: [docs/dialogic_tools.md](docs/dialogic_tools.md) · [README del addon](addons/mcp_ext_dialogic/README.md).

## Nexus Quest Weaver

Herramientas para **Nexus Quest Weaver** (`res://addons/quest_weaver`): blueprints de misión (`.quest`), objetivos, recompensas y estado en runtime. Los blueprints son recursos binarios, así que todo pasa por las clases de recurso del propio addon dentro del editor: las herramientas de edición cambian el recurso en memoria y `quest_save` lo escribe a disco.

**11 herramientas** — grupo a demanda `quest_weaver`. `[lectura]` solo consulta, `[idempotente]` reintentable con los mismos argumentos, `[destructiva]` irreversible. Tipos según el esquema JSON del catálogo; **negrita** = obligatorio, `= valor` = por defecto.

| Herramienta | Qué hace | Parámetros |
| --- | --- | --- |
| `quest_list` `[lectura]` | Lista los blueprints de misiones (archivos .quest) con sus ids y títulos. | dir: string = "res://quests" |
| `quest_read` `[lectura]` | Lee un blueprint: nodo de contexto (id, título, descripción, recompensas, tipo), nodos del grafo y conexiones. | **path**: string |
| `quest_create` `[idempotente]` | Crea un blueprint de misión nuevo con un nodo de contexto (tipo de misión MAIN o SIDE) y un nodo Start; escribe el archivo .quest a disco. Llamarla otra vez con los mismos argumentos reescribe el mismo blueprint. | **path**: string<br>**quest_id**: string<br>**title**: string<br>description: string<br>main: boolean = false |
| `quest_set_info` `[idempotente]` | Actualiza el id, título o descripción de una misión; lo que no se pasa queda como está. Guárdalo después con `quest_save`. | **path**: string<br>title: string<br>description: string<br>quest_id: string |
| `quest_add_task` `[idempotente]` | Añade un nodo Task (una lista de objetivos) al grafo de la misión; un task_id existente reemplaza el nodo. Cada objetivo: `{id, description, trigger_type, requirements, trigger_params}`; disparador: MANUAL=0, ITEM_COLLECT=1, LOCATION_ENTER=2, INTERACT=3, KILL=4; requirements = {id de objeto o enemigo: cantidad} para ITEM_COLLECT y KILL, trigger_params = {location_id} para LOCATION_ENTER y {target_path} para INTERACT. Guárdalo después con `quest_save`. | **path**: string<br>**task_id**: string<br>objectives: array |
| `quest_add_node` `[idempotente]` | Añade un nodo de flujo: branch, random, parallel, synchronize, event_listener, set_variable, jump, anchor, comment. Un node_id existente reemplaza el nodo; solo se aplican las propiedades que ese tipo de nodo realmente tiene. Guárdalo después con `quest_save`. | **path**: string<br>**node_type**: string<br>**node_id**: string<br>properties: object |
| `quest_connect` `[idempotente]` | Conecta dos nodos (del puerto de salida al puerto de entrada); conectar los mismos puertos dos veces no cambia nada. Guárdalo después con `quest_save`. | **path**: string<br>**from**: string<br>from_port: integer = 0<br>**to**: string<br>to_port: integer = 0 |
| `quest_remove_node` `[destructiva]` | Elimina un nodo (y sus conexiones) del grafo. Guárdalo después con `quest_save`. | **path**: string<br>**node_id**: string |
| `quest_set_rewards` `[idempotente]` | Fija el array de recompensas de la misión (lista de {label, amount} o diccionarios libres); cada elemento debe ser un diccionario. Guárdalo después con `quest_save`. | **path**: string<br>**rewards**: array |
| `quest_save` `[idempotente]` | Guarda un blueprint tras editarlo (también reescanea para que el grafo del editor se actualice). Las herramientas que editan el grafo cambian el recurso en memoria: sin esta llamada los cambios se pierden al cerrar el editor. | **path**: string |
| `quest_get_state` `[lectura]` | Lee el estado en vivo de las misiones (requiere el juego en ejecución con un QuestController): disponibles/activas/completadas/fallidas. | — sin parámetros |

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
curl -L -o /tmp/pack.zip \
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
