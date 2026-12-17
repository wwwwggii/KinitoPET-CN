extends Node2D
export var on = true
var selected = false
var grab = true
var inside = false
var offset = Vector2(0, 0)
var windowClampX = Vector2(153, 520)
var windowClampY = Vector2(225, 480)

var windowClampOUTX = Vector2(153, 520 + 200)
var windowClampOUTY = Vector2(225 - 50, 480 + 50)
var m_pos = Vector2.ZERO
func _process(delta):
	if (on):
		if (grab):
			Vars.set("WebWRLD_Mouse_Mode", 3)
			var realPOS = (offset + ((get_global_mouse_position() - Tab.window_position(5)) / 1.3 / Vars.get("nodeScale").x) + Vector2(35, 25 + (8.5 * Vars.get("webWRLD_SCROLL"))))
			if Input.is_action_just_released("click"):
				if (inside):
					get_parent()._deselectAll()
					$Sel.visible = true
					$SpriteH.visible = true
					get_parent().PickedUp = false
					_on_GRAB_button_up()
				else:
					get_parent().PickedUp = false
					queue_free()
			if (inside == false):
				if ((realPOS.x > (windowClampX.x + ($GRAB.rect_size.x / 2 * 0.525)) and realPOS.x < (windowClampX.y - ($GRAB.rect_size.x / 2 * 0.525))) and (realPOS.y > windowClampX.x + ($GRAB.rect_size.x / 2 * 0.525) and realPOS.y < (windowClampY.y - ($GRAB.rect_size.y / 2 * 0.525)))):
					inside = true
				position.x = clamp(realPOS.x, windowClampOUTX.x + ($GRAB.rect_size.x / 2 * 0.525), windowClampOUTX.y - ($GRAB.rect_size.x / 2 * 0.525))
				position.y = clamp(realPOS.y, windowClampOUTY.x + ($GRAB.rect_size.y / 2 * 0.525), windowClampOUTY.y - ($GRAB.rect_size.y / 2 * 0.525))
			else:
		
		
				position.x = clamp(realPOS.x, windowClampX.x + ($GRAB.rect_size.x / 2 * 0.525), windowClampX.y - ($GRAB.rect_size.x / 2 * 0.525))
				position.y = clamp(realPOS.y, windowClampY.x + ($GRAB.rect_size.y / 2 * 0.525), windowClampY.y - ($GRAB.rect_size.y / 2 * 0.525))

func _ready():
	if (on):
		$Sel.visible = false

func _deselect():
	if (on):
		get_parent().PickedUp = false
		selected = false
		$Sel.visible = false
		$SpriteH.visible = false
		

func _on_GRAB_button_down():
	if (on):
		get_parent()._deselectAll()
		selected = true
		$Sel.visible = true
		$SpriteH.visible = true
		offset = (position - ((get_global_mouse_position() - Tab.window_position(5)) / 1.3 / Vars.get("nodeScale").x) + Vector2( - 35, - 25 + (8.5 * Vars.get("webWRLD_SCROLL"))))
		grab = true
		$PickUp.play()
		Vars.set("WebWRLD_Mouse_Mode", 2)
		yield(get_tree().create_timer(0.1, false), "timeout")

func _on_GRAB_button_up():
	if (on):
		inside = true
		grab = false
		$Drop.play()
		Vars.set("WebWRLD_Mouse_Mode", 2)
		yield(get_tree().create_timer(0.1, false), "timeout")
		Vars.set("WebWRLD_Mouse_Mode", 1)



func _on_XB_mouse_entered():
	if (on):
		$Sel / X.frame = 1

func _on_XB_button_up():
	if (on):
		$Sel / X.frame = 0
		get_parent().PickedUp = false
		queue_free()
		
func _on_XB_mouse_exited():
	if (on):
		$Sel / X.frame = 0

func _on_XB_button_down():
	if (on):
		$Sel / X.frame = 2
