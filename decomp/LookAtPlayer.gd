extends Spatial
export (NodePath)onready var Player = get_node(Player) as Node
export var Dir = ""
export var Lerp = 0.0
onready var looktransform = Player.get_node(Dir).global_transform
func _process(delta):
	looktransform = looktransform.interpolate_with(Player.get_node(Dir).global_transform, delta * Lerp)
	look_at(looktransform.origin, Vector3.UP)
	
