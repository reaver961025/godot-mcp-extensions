# MCP Extension: Dialogic 2

Herramientas para **Dialogic 2**: timelines (.dtl), personajes (.dch), variables, estilos y glosario. Los recursos de texto se editan directamente sobre los archivos; las variables viven en los ajustes del proyecto. Responde `UNSUPPORTED` si Dialogic no está instalado.

| | |
| --- | --- |
| Addon | `addons/mcp_ext_dialogic/` |
| Versión | `1.1.0` |
| Herramientas MCP | 11 (grupo a demanda `dialogic`) |
| Requiere | [dialogic](https://github.com/dialogic-godot/dialogic) instalado en el proyecto (`res://addons/dialogic`) |
| Core | [godot-mcp-extended](https://github.com/reaver961025/godot-mcp-extended) 2.0.0+ |

## Instalación

### Opción A — marketplace del panel (recomendado)

Abre el panel **Godot MCP** (pestaña principal junto a 2D/3D) → pestaña **Catálogo** → busca `dialogic` → botón **Instalar** (o doble clic en la fila). El panel descarga el ZIP del release, lo extrae en `addons/`, recarga el catálogo y notifica a los clientes MCP (`tools/list_changed`).

### Opción B — ZIP del release

Descarga `dialogic-1.1.0.zip` desde [releases](https://github.com/reaver961025/godot-mcp-extensions/releases) y descomprímelo en la raíz del proyecto: el ZIP contiene `addons/mcp_ext_dialogic/`.

### Opción C — clonar el repo

```bash
git clone https://github.com/reaver961025/godot-mcp-extensions /tmp/godot-mcp-extensions
cp -r /tmp/godot-mcp-extensions/addons/mcp_ext_dialogic <tu-proyecto>/addons/
```

Después: habilita el plugin **MCP Extension** en *Proyecto → Ajustes del proyecto → Plugins* (opcional; el core descubre la suite aunque el plugin esté desactivado) y pulsa `refresh_tools`.

## Herramientas (11)

Los nombres viajan con `_` en el cable (`dialogic.list_timelines` → `dialogic_list_timelines`). Tipos según el esquema JSON que recibe el cliente; **negrita** = obligatorio, `= valor` = por defecto. `[lectura]` solo consulta, `[idempotente]` reintentable con los mismos argumentos, `[destructiva]` irreversible. Referencia completa con descripción por parámetro: [docs/dialogic_tools.md](../../docs/dialogic_tools.md).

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
