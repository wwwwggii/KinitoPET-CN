extends Node
export var pre_chance = 50
export var post_chance = 50
var visi = false
func _ready():
	OS.set_window_title("KinitoPET.exe")
	randomize()
	
	if Tab.NEW_GAME:
		if post_chance == 0:
			visi = false
		else:
			if int(rand_range(0, 100 / post_chance)) == 1:
				visi = true
	else:
		if pre_chance == 0:
			visi = false
		else:
			if int(rand_range(0, 100 / pre_chance)) == 1:
				visi = true
	
	if Tab.sp == 0:
		visi = false
	
	if visi:
		get_node("Chance").play("play")
