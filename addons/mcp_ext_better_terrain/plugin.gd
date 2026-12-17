@tool
extends EditorPlugin
## Container plugin for the mcp_ext_better_terrain extension addon.
##
## The MCP tool suite in mcp_extensions/ is a plain MCPExtension script: the
## godot-mcp-extended core discovers it by scanning
## res://addons/*/mcp_extensions/**, so this plugin does not need to spawn
## anything. Enabling it makes the extension visible and manageable in
## Project Settings and reports the installed version on boot.


func _enter_tree() -> void:
	var manifest := _read_manifest()
	print("[Godot MCP Extensions] %s %s loaded" % [
		String(manifest.get("name", "mcp_ext_better_terrain")),
		String(manifest.get("version", "?")),
	])


func _exit_tree() -> void:
	pass


func _read_manifest() -> Dictionary:
	var f := FileAccess.open("res://addons/mcp_ext_better_terrain/mcp_extension.json", FileAccess.READ)
	if f == null:
		return {}
	var parsed = JSON.parse_string(f.get_as_text())
	return parsed if typeof(parsed) == TYPE_DICTIONARY else {}
