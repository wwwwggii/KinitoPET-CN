extends Control
export var current = 0
var pos = Vector2()
var mousePos = Vector2()
var selected = false
func _process(delta):
	if (selected == true): OS.set_window_position(OS.window_position + get_global_mouse_position() - pos)

func button_down():
	
	selected = true
	pos = get_global_mouse_position()

func button_up():
	selected = false
