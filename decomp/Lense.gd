extends Node2D
export (NodePath)onready var Player = get_node(Player) as Node
export var Dir = ""
onready var object = Player.get_node(Dir)

var positive = false
func _process(_delta):
	$Control_Shake.rect_position.y = object.translation.y * 100
	if (object.translation.y <= 0): if positive == true: positive = shake(positive)
	else: if positive == false: positive = shake(positive)

var shake = 25
func shake(_positive):
	$Tween.interpolate_property(self, "position", null, Vector2(rand_range( - shake, shake), rand_range( - shake, shake)), 0.2)
	$Tween.start()
	return not _positive
