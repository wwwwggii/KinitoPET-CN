extends Control
var selected = false
var pos = Vector2(0, 0)
func _process(delta):
	if (selected == true):
		OS.set_window_position(OS.window_position + (get_viewport().get_mouse_position() / ($APPMANAGER.get("ApplicationSizeMultiplier"))) - pos)

func button_down():
	selected = true
	pos = (get_viewport().get_mouse_position() / ($APPMANAGER.get("ApplicationSizeMultiplier")))

func button_up():
	selected = false
