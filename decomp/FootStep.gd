extends AudioStreamPlayer3D
var i = 0
export var play = false
var allowStep = true
export var type = "Defualt"
func _process(_delta):
	if (allowStep):
		if (play == true):
			play()
			get_parent().get_node("Cloth").play()
			get_parent().get_node("CameraHits").stream_paused = false
			play = false
			allowStep = false
func _on_FootStep_finished():
	stream = load("res://-Asset/3D_HideAndSeek/Player/FootstepSFX/" + str(type) + "/" + str(i) + ".ogg")
	get_parent().get_node("Cloth").stream = load("res://-Asset/3D_HideAndSeek/Player/ClothSFX/" + str(type) + "/" + str(i) + ".wav")
	i += 1
	if (i > 9):
		i = 0
		
	yield(get_tree().create_timer(0.35), "timeout")
	allowStep = true
	get_parent().get_node("CameraHits").stream_paused = true
