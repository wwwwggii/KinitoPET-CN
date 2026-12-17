extends Spatial
func _ready():
	look_at(get_parent().get_parent().get_parent().get_node("Camera/LookPoint").translation, Vector3.UP)
