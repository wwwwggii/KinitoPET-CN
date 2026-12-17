extends RigidBody2D

var lev1 = false
var lev2 = false


var ot = false
var ot2 = false
func _process(delta):
	if (Tab.isfocus() == 22 and get_parent().get_parent().get_parent().get_parent().get_parent().InGame == true):
		if Input.is_action_just_pressed("space"):
			if (get_parent().get_parent().released == true):
				mode = MODE_STATIC
				yield(get_tree().create_timer(0.1), "timeout")
				get_parent().get_parent()._end()
		
		if yo:
			if Input.is_action_just_pressed("pinball_L"):
				if (lev1):
					if ot == false:
						ot = true
						yo = false
						get_parent().get_parent().score += 150
						
						
						add_central_force(Vector2(0, - 2000))
						yield(get_tree().create_timer(0.15), "timeout")
						add_central_force(Vector2(0, 2000))
						ot = false
						
			if Input.is_action_just_pressed("pinball_R"):
				if (lev2):
					if ot2 == false:
						ot2 = true
						yo = false
						get_parent().get_parent().score += 150
					
						add_central_force(Vector2(0, - 2000))
						yield(get_tree().create_timer(0.15), "timeout")
						add_central_force(Vector2(0, 2000))
						ot2 = false
				pass

func _on_Ball_body_shape_exited(body_id, body, body_shape, local_shape):
	
	
	
	
	pass

var yo = false
func _on_Ball_body_shape_entered(body_id, body, body_shape, local_shape):
	yo = true
	if (get_parent().get_parent().released == true):
		get_parent().get_parent().score += 25 * clamp(get_parent().get_parent().score / 10000, 1, 1000)
	if ("Lev1" in body.name):
		lev1 = true
		
	else:
		
		lev1 = false
	
	if (body.name == "GAMEOVER"):
		$SFX / GameOver.play()
		mode = MODE_STATIC
		yield(get_tree().create_timer(0.5), "timeout")
		
		get_parent().get_parent()._end()
		
		pass
	
	if ("Lev2" in body.name):
		lev2 = true
		
	else:
		
		lev2 = false
	
	if ("TEST" in body.name):
		$SFX / PowerUp.play()
		get_parent().get_parent().score *= 2.0 * clamp(get_parent().get_parent().score / 10000, 1, 1000)
	if ("Bumper" in body.name):
		$SFX / Bumper.play()
		get_parent().get_parent().score += 1000 * clamp(get_parent().get_parent().score / 10000, 1, 1000)
		body.get_node("Sprite").frame = 1
		yield(get_tree().create_timer(0.1), "timeout")
		body.get_node("Sprite").frame = 0
	
	else:
		$SFX / Hit.play()
	pass


