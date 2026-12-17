extends Node
var mouse_data = []
var button_data = []

func _process(delta):
	if get_parent().rec:
		var cursPos = $cMousepos.cursourPos()
		cursPos -= OS.window_position + Vector2(420, 150)
		mouse_data.append([[cursPos.x], [cursPos.y]])
		button_data.append(get_parent().LMB_down)
	else:
		button_data = []
		mouse_data = []
