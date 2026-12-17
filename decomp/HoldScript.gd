extends Spatial
export (NodePath)onready var Player = get_node(Player) as Node
export var Dir = ""
export var Lerp = 0.0

func _process(delta):
	global_transform = global_transform.interpolate_with(Player.get_node(Dir).global_transform, delta * Lerp)

