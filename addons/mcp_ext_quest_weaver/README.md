# MCP Extension: Nexus Quest Weaver

Herramientas para **Nexus Quest Weaver** (`res://addons/quest_weaver`): blueprints de misión (.quest), objetivos, recompensas y estado en runtime. Los blueprints son recursos binarios, así que todo pasa por las clases de recurso del propio addon dentro del editor. Responde `UNSUPPORTED` si el addon no está instalado.

| | |
| --- | --- |
| Addon | `addons/mcp_ext_quest_weaver/` |
| Versión | `1.1.0` |
| Herramientas MCP | 11 (grupo a demanda `quest_weaver`) |
| Requiere | [quest_weaver](https://github.com/undomick/godot_nexus_quest_weaver) instalado en el proyecto (`res://addons/quest_weaver`) |
| Core | [godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended) 2.0.0+ |

## Instalación

### Opción A — marketplace del panel (recomendado)

Abre el panel **Godot MCP** (pestaña principal junto a 2D/3D) → pestaña **Catálogo** → busca `quest_weaver` → botón **Instalar** (o doble clic en la fila). El panel descarga el ZIP del release, lo extrae en `addons/`, recarga el catálogo y notifica a los clientes MCP (`tools/list_changed`).

### Opción B — ZIP del release

Descarga `quest_weaver-1.1.0.zip` desde [releases](https://github.com/reaver961025/godot-mcp-extensions/releases) y descomprímelo en la raíz del proyecto: el ZIP contiene `addons/mcp_ext_quest_weaver/`.

### Opción C — clonar el repo

```bash
git clone https://github.com/reaver961025/godot-mcp-extensions /tmp/godot-mcp-extensions
cp -r /tmp/godot-mcp-extensions/addons/mcp_ext_quest_weaver <tu-proyecto>/addons/
```

Después: habilita el plugin **MCP Extension** en *Proyecto → Ajustes del proyecto → Plugins* (opcional; el core descubre la suite aunque el plugin esté desactivado) y pulsa `refresh_tools`.

## Herramientas (11)

Los nombres viajan con `_` en el cable (`quest.list` → `quest_list`). Tipos según el esquema JSON que recibe el cliente; **negrita** = obligatorio, `= valor` = por defecto. `[lectura]` solo consulta, `[idempotente]` reintentable con los mismos argumentos, `[destructiva]` irreversible. Referencia completa con descripción por parámetro: [docs/quest_weaver_tools.md](../../docs/quest_weaver_tools.md).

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
