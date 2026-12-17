extends Spatial
export (NodePath)onready var Player = get_node(Player) as Node
export var Dir = ""
func _process(_delta):
	$A.global_transform = Player.get_node(Dir).global_transform
