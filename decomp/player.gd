extends KinematicBody
export var limit = 40
export var noMove = false
var direction = Vector3()
var velocity = Vector3()
var gravity = 6
var jump_height = 0
export var walk_speed = 3
var fpv_camera_angle = 0
var fpv_mouse_sensitivity = 0.3
var c_fov = 70
var dis_fov = 0
var horrse = false
onready var head = get_node("head")
onready var camera = head.get_node("Camera")
onready var raycast = camera.get_node("RayCast")
onready var crosshair = $CanvasLayer / crosshair / Cur
var crosshair_state = "Def"
var desc = ""
var door = null
var readspeed = 0.1
var zoom = false
var isfloor = true
var fscare = false
export var loopEnd = true
export var nolook = false
var horsemode = false
var onceFount = false
var onekey = false
func _ready(): Vars.set("HOUSE_key_door", 0)
func _input(event):
	if Input.is_action_just_pressed("esc"):
		Input.set_mouse_mode(Input.MOUSE_MODE_VISIBLE)
	if nolook == false:
		if Input.get_mouse_mode() == Input.MOUSE_MODE_CAPTURED:
			if event is InputEventMouseMotion:
				rotate_y(deg2rad( - event.relative.x * fpv_mouse_sensitivity))
				var change = - event.relative.y * fpv_mouse_sensitivity
				if change + fpv_camera_angle < 90 and change + fpv_camera_angle > - 90:
					head.rotate_x(deg2rad(change))
					fpv_camera_angle += change
	if Input.is_action_just_pressed("click2"):
		c_fov = 40
		zoom = true
		$zoom / in .play()
	elif Input.is_action_just_released("click2"):
		c_fov = 70
		dis_fov = 0
		zoom = false
		$zoom / out.play()
	if zoom:
		if Input.is_action_just_pressed("ScrollUp"):
			dis_fov -= 10
			$zoom / c.pitch_scale = - (float(dis_fov) / 100) / 2 + 3.7
			$zoom / c.play()
		if Input.is_action_just_pressed("ScrollDown"):
			dis_fov += 10
			$zoom / c.pitch_scale = - (float(dis_fov) / 100) / 2 + 3.7
			$zoom / c.play()
		dis_fov = clamp(dis_fov, - 30, 20)
	
	if Input.is_action_just_pressed("click"):
		Input.set_mouse_mode(Input.MOUSE_MODE_CAPTURED)
		
		if onceFount == false:
			if fscare == false:
				if fountain != null:
					
						
						App._worldToKinito("HOUSE_fountain")
						onceFount = true
						fountain.get_parent().get_node("Anim/Horror").play("Field")
						fountain = null
						fscare = true
				
		
		if fincoas:
			fincoas = false
			App._worldToKinito("FUNFAIR_fin_coaster")
		
		if coaster:
			coaster = false
			
			App._worldToKinito("FUNFAIR_NOCRASH_coaster")
			
		
		elif gunMode:
			$head / Camera / Hand / gun / AnimationPlayer.play("Shoot")
		elif malletMode:
			$head / Camera / Hand / mallet / AnimationPlayer.play("Shoot")
		
		elif sound != null:
			sound.play()
			if sound.get_parent().name == "bike":
				App._worldToKinito("HOUSE_toys")
			sound = null
		

		
		
		elif door != null:
			door._open()
			door = null
			
		elif hovLadder:
			hovLadder = false
			$pickupladder.play()
			Vars.set("HOUSE_ladder", true)
		
		elif doorkey:
			doorkey = false
			keykey.get_parent().translation = Vector3(0, - 100, 0)
			keykey = null

			Vars.set("HOUSE_key_door", Vars.get("HOUSE_key_door") + 1)
			$key.play()
			if onekey == false:
				onekey = true
				App._worldToKinito("HOUSE_key")
		elif desc != "":
			_description(desc, readspeed)
		elif tpTo != Vector3.ZERO:
			self.translation = tpTo
			$GetOn.play()
			tpTo = Vector3.ZERO
			
		elif horsemode:
			horseCol.get_node("anim").play("Out")
			horsemode = false
			horseSelect = false
		elif horsemode == false:
			if horseSelect:
				horsemode = true
				horseCol.get_node("anim").play("In")
				App._worldToKinito("FUNFAIR_horse")
				
				
				
		crosshair.get_parent().scale = Vector2.ONE * 0.8
	elif Input.is_action_just_released("click"):
		crosshair.get_parent().scale = Vector2.ONE

export var gunMode = false
export var malletMode = false

onready var __lookPoint = $LookPoint
onready var __hand = $head / Camera / Hand
onready var __point = $head / Camera / Point

var doorkey = false

func _physics_process(delta):
	__lookPoint.global_transform = __lookPoint.global_transform.interpolate_with(__point.global_transform, delta * 5.0)
	__hand.look_at(__lookPoint.global_transform.origin, Vector3.FORWARD)
	__hand.rotation_degrees.z = 0
	
	direction = Vector3()
	var aim = camera.get_global_transform().basis
	if Input.is_key_pressed(KEY_W):
		direction -= aim.z
	if Input.is_key_pressed(KEY_S):
		direction += aim.z
	if Input.is_key_pressed(KEY_A):
		direction -= aim.x
	if Input.is_key_pressed(KEY_D):
		direction += aim.x
	direction = direction.normalized()
	
	if not is_on_floor():
		velocity.y -= gravity * delta
		
	var tv = velocity
	tv = velocity.linear_interpolate(direction * walk_speed, 6 * delta)
	velocity.x = tv.x
	velocity.z = tv.z
	if noMove == false:
		velocity = move_and_slide_with_snap(velocity, Vector3(1, 1, 1), Vector3.UP, true)
	if loopEnd:
		if self.translation.distance_to(Vector3.ZERO) > limit:
			self.translation = self.translation * Vector3( - 1, + 1, - 1)
		
	
	if self.translation.y < - 30:
		self.translation = Vector3(0, 30, 0)


var sound = null
var horseCol = null
var horseSelect = false
var tpTo = Vector3.ZERO
var hovLadder = false
var keykey = null
var coaster = false
var fincoas = false
var fountain = null
func _process(delta):
	camera.fov = camera.fov + ((c_fov + dis_fov) - camera.fov) * delta * 10.0
	camera.fov = clamp(camera.fov, 10, 70)
	crosshair_state = "Def"
	if raycast.is_colliding():
		var collider = raycast.get_collider()
	
		if "[key]" in collider.name:
			doorkey = true
			keykey = collider
			crosshair_state = "Click"
		else:
			doorkey = false
			
		if "[ladder]" in collider.name:
			hovLadder = true
			crosshair_state = "Click"
		else:
			hovLadder = false
		
		if "[hov]" in collider.name:
			if "[hov]" in (collider.name.replace("[hov] ", "")):
				$CanvasLayer / crosshair / Label.text = ""
			else:
				$CanvasLayer / crosshair / Label.text = (collider.name.replace("[hov] ", ""))
		else:
			$CanvasLayer / crosshair / Label.text = ""
		
		
		if "[tp]" in collider.name:
			var xyz = collider.name.replace("[tp] ", "").split("!")
			tpTo = Vector3(float(xyz[0]), float(xyz[1]), float(xyz[2]))
			crosshair_state = "Click"
		else:
			tpTo = Vector3.ZERO
		if "[sound]" in collider.name:
			sound = collider.get_node("sfx")
			crosshair_state = "Click"
		else:
			sound = null
		
		if horsemode == false:
			if "[horse]" in collider.name:
				crosshair_state = "Click"
				horseCol = collider
				horseSelect = true
			else:
				horseSelect = false
		
		if "[fincoaster]" in collider.name:
			crosshair_state = "Click"
			fincoas = true
		else:
			fincoas = false
		
		if "[coaster]" in collider.name:
			crosshair_state = "Click"
			coaster = true
		else:
			coaster = false
		
		if "[disp]" in collider.name:
			collider.get_parent().visible = false
		
		if "[fountain]" in collider.name:
			crosshair_state = "Click"
			fountain = collider
		else:
			fountain = null
		
		if "[desc]" in collider.name:
			crosshair_state = "Click"
			desc = (collider.name.replace("[desc] ", ""))
			if "[r]" in desc:
				readspeed = float(desc.split("[r]")[1].split(" ")[0].replace("!", "."))
				desc = desc.replace("[r]", "").replace(str(readspeed).replace(".", "!"), "")
				desc = desc.right(1)
		else:
			desc = ""
		
		if "[door]" in collider.name:
			crosshair_state = "Click"
			if collider.get_parent().locked:
				desc = "The door is locked."
			door = collider.get_parent()
		else:
			door = null
		
		if "[anim]" in collider.name:
			collider.get_node("AnimationPlayer").play("In")
	else:
		fincoas = false
		coaster = false
		fountain = null
		doorkey = false
		keykey = null
		door = null
		sound = null
		horseSelect = false
		$CanvasLayer / crosshair / Label.text = ""
		crosshair_state = "Def"
		tpTo = Vector3.ZERO
		hovLadder = false
		
	if horsemode:
		crosshair_state = "Click"
	
	if crosshair_state == "Def":
		_desc_complete()
	if crosshair.current_animation != crosshair_state:
		crosshair.play(crosshair_state)

onready var textbox = $CanvasLayer / Textbox
onready var textbox_text = textbox.get_node("Text")
onready var textbox_tween = textbox.get_node("Tween")
onready var textbox_box = textbox.get_node("Box")
func _description(descText, speed):
	textbox_text.visible = true
	textbox_box.visible = true
	textbox_text.bbcode_text = descText
	textbox_tween.interpolate_property(textbox_text, "percent_visible", 0.0, 2.0, len(textbox_text.text) * speed, Tween.TRANS_LINEAR, Tween.EASE_OUT)
	textbox_tween.start()
	if "and their ability to" in descText:
		App._worldToKinito("HOUSE_power")
	elif "a fresh serving of" in descText:
		if Vars.get("FriendsValid") == false and Vars.get("HOUSE_birthday") == false:
			App._worldToKinito("HOUSE_meal")
	elif "A happy painting" in descText:
		App._worldToKinito("HOUSE_paintHAPPY")
	elif "A sad painting" in descText:
		App._worldToKinito("HOUSE_paintSAD")
	elif "My BFF" in descText:
		App._worldToKinito("HOUSE_paintKINITO")
	elif "A familiar painting" in descText:
		App._worldToKinito("HOUSE_paintYOU")
	elif "is out at the moment" in descText:
		App._worldToKinito("HOUSE_pet")
	elif "too high up" in descText:
		App._worldToKinito("HOUSE_ladder")
func _desc_complete():
	textbox_text.visible = false
	textbox_box.visible = false
var Aplay = false
func _on_Timer_timeout():
	if velocity.length() < 1:
		pass
	else:
		if is_on_floor():
			if Aplay:
				Aplay = false
				$Footstep / B.play()
			else:
				Aplay = true
				$Footstep / A.play()
