extends AnimationPlayer








func _ready():
	
	pass



var switch = false
func _process(delta):
	if (Vars.get("KinitoWebWorld") == "Start"):
		if (switch == false):
			switch = true
			self.play("A")
	pass


func _on_Button_button_up():
	Vars.set("KinitoWebWorld", "StartPressed")
	self.play("B")
	get_parent().get_parent().get_node("SceneChange/AnimationPlayer").play("transition")
