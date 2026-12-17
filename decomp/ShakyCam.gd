extends Spatial
export (NodePath)onready var Player = get_node(Player) as Node
export var Dir = ""
onready var object = Player.get_node(Dir)
export var multipler = 1.0

func Vector3_Lerp(vector1, vector2, by):
	var retX = vector1.x + (vector2.x - vector1.x) * by
	var retY = vector1.y + (vector2.y - vector1.y) * by
	var retZ = vector1.z + (vector2.z - vector1.z) * by
	return (Vector3(retX, retY, retZ))
var expVal = 0.0
func _process(delta):
	global_transform.basis[0] = Vector3_Lerp(global_transform.basis[0], object.global_transform.basis[0], delta * 9 * multipler)
	global_transform.basis[1] = Vector3_Lerp(global_transform.basis[1], object.global_transform.basis[1], delta * 3 * multipler)
	global_transform.basis[2] = Vector3_Lerp(global_transform.basis[2], object.global_transform.basis[2], delta * 15 * multipler)
	
	global_transform.origin = object.global_transform.origin
	
	expVal = $A.global_transform.origin.distance_squared_to(Player.get_node("Head/B").global_transform.origin)
	
	
	$Wind.pitch_scale = clamp(expVal / 80, 1.0, 3.0)
	if (expVal < 1.0):
		$Wind.unit_db = - 10.0
	else:
		$Wind.unit_db = clamp(expVal / 10, 0, 10.0)







