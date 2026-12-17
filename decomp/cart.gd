extends Spatial
onready var point = get_parent().get_parent().get_parent().get_node("PointTo")
var doordeg = 0
func _physics_process(delta):
	
	$Door.rotation_degrees.y = $Door.rotation_degrees.y * (1 - delta) + doordeg * delta
	
	if point.global_transform.origin.distance_to(global_transform.origin) < 3:
		_openDoor()
	else:
		_closeDoor()
	
	pass
func _openDoor():
	doordeg = - 150
func _closeDoor():
	doordeg = 0
