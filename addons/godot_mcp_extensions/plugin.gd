@tool
extends EditorPlugin
## Container plugin for the godot-mcp-extensions pack.
##
## The MCP tool suites in mcp_extensions/ are plain MCPExtension scripts:
## the godot-mcp-extended core discovers them by scanning
## res://addons/*/mcp_extensions/**, so this plugin does not need to spawn
## anything. Enabling it here just makes the pack visible and manageable in
## Project Settings (and reports version changes on boot).


func _enter_tree() -> void:
	print("[Godot MCP Extensions] pack %s loaded (%s)" % ["1.0.0", "better_terrain, dialogic, quest_weaver"])


func _exit_tree() -> void:
	pass
