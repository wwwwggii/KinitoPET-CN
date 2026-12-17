extends Control




onready var objectPool = get_parent().get_node("ObjectHolder")



export var paintMode = true
export var spongMode = false
export var placeMode = false



var pickedUp_PAINT = false
onready var brush = get_parent().get_node("Paint")
onready var brushAnime = brush.get_node("Paint")
onready var initiPosPickUp = brush.position
onready var splatter = get_node("PLAY/Room/Wall/Viewport/Splatter")


onready var dirtTimer = $DirtTimer
var dirtTimerOn = false

var pickedUp_SPONG = false
onready var spong = get_parent().get_node("Spong")
onready var sponghAnime = spong.get_node("Spong")
onready var initiPosPickUpSPONG = spong.position

var pickedUp_DUSTER = false
onready var duster = get_parent().get_node("Duster")
onready var initidusterPosPdusteriduster = duster.position
onready var dusterAnime = duster.get_node("Dust")


onready var flor = get_node("PLAY/Room/Ground/Viewport/Splatter")
var timerDoneTiming = false
var inpaintMode = false
var ingroundMode = false
var clicking = false

onready var anim = get_node("Container/Sel")

func _input(event):
	if (event.is_action_pressed("click")):
		clicking = true
	elif (event.is_action_released("click")):
		splatter.position = Vector2( - 100, - 100)
		clicking = false

var mode = ""
var alphaSpong = 0.5
var lmaoIcantNameVariablesForShit = false




var Bounds_X = Vector2(150, 715)
var Bounds_Y = Vector2(200, 525)
var ot_paint_mode = false
var m_pos = Vector2.ZERO

func _paintMode():
	yield(get_tree().create_timer(30, false), "timeout")
	newmode = true
	get_parent().get_node("Master").play("Next")

func _process(delta):
	m_pos = ((get_global_mouse_position() - Tab.window_position(5)) / 1.3 / Vars.get("nodeScale").x) + Vector2(35, 25 + (8.5 * Vars.get("webWRLD_SCROLL")))
	
	if (paintMode == true):
		if (ot_paint_mode == false):
			ot_paint_mode = true
			_paintMode()
	
	if (int($PLAY / Room / Dust / C / Anim.current_animation) >= 3 and dunks > 15):
		if (lmaoIcantNameVariablesForShit == false):
			lmaoIcantNameVariablesForShit = true
			get_parent().get_node("Master").play("CleanComplete")
		
		pass
	
	
	if (pickedUp_DUSTER or pickedUp_PAINT or pickedUp_SPONG):
		Vars.set("WebWRLD_Mouse_On", false)
	else:
		Vars.set("WebWRLD_Mouse_On", true)
	
	if (paintMode and mode != "Paint"):
		mode = "Paint"
		anim.play("A")
	
	if (spongMode and mode != "Clean"):
		mode = "Clean"
		anim.play("B")
		
	if (placeMode and mode != "Place"):
		mode = "Place"
		anim.play("C")
	
	
	if (pickedUp_DUSTER):
		duster.position = m_pos
		if ((m_pos.x < Bounds_X.x or m_pos.x > Bounds_X.y) or (m_pos.y < Bounds_Y.x or m_pos.y > Bounds_Y.y)):
			duster.modulate.a = 0.0
		else:
			duster.modulate.a = 1.0
			
		
		if (inpaintMode or websin.has(true)):
			if (duster.position.x < 320):
				dusterAnime.play("Ready")
			else:
				dusterAnime.play("ReadyR")
		else:
			dusterAnime.play("Rest")
		
	if (pickedUp_SPONG):
		spong.position = m_pos
		if ((m_pos.x < Bounds_X.x or m_pos.x > Bounds_X.y) or (m_pos.y < Bounds_Y.x or m_pos.y > Bounds_Y.y)):
			spong.modulate.a = 0.0
		else:
			spong.modulate.a = 1.0
		
		if (ingroundMode):
			if (clicking == true):
				if ($SFX / Scrub.playing == false):
					$SFX / Scrub.playing = true
				flor.position = spong.position / 0.525 - (Vector2(300, 790))
				if (dirtTimerOn == false):
					timerDoneTiming = false
					sponghAnime.play("Dirt")
					dirtTimerOn = true
					dirtTimer.start()
					alphaSpong = 0.7
				else:
					if (alphaSpong > 0):
						alphaSpong -= 0.5 * delta
					else:
						alphaSpong = 0
					flor.material.set_shader_param("alpha", alphaSpong)
			else:
				$SFX / Scrub.playing = false
	
		else:
			$SFX / Scrub.playing = false
			flor.position = Vector2( - 100, - 100)
	else:
		
		spong.position = initiPosPickUpSPONG
	
	
	if (pickedUp_PAINT):
		brush.scale = Vector2(0.7, 0.7)
		brush.position = m_pos
		if ((m_pos.x < Bounds_X.x or m_pos.x > Bounds_X.y) or (m_pos.y < Bounds_Y.x or m_pos.y > Bounds_Y.y)):
			brush.modulate.a = 0.0
		else:
			brush.modulate.a = 1.0
		if (inpaintMode):
			brush.frame = 0
			if (clicking == true):
				if ($SFX / Roll.playing == false):
					$SFX / Roll.playing = true
				splatter.position = brush.position / 0.525 - (Vector2(300, 490))
				if (splatter.frame == 0):
					splatter.frame = 1
				else:
					splatter.frame = 0
			else:
				$SFX / Roll.playing = false
				splatter.position = Vector2( - 100, - 100)
		else:
			$SFX / Roll.playing = false
			brush.frame = 1
	else:
		brush.scale = Vector2(0.525, 0.525)
		brush.position = initiPosPickUp


func _on_Button_button_down():
	if (pickedUp_PAINT):
		$SFX / Drop.play()
		pickedUp_PAINT = false
	else:
		$SFX / PickUp.play()
		pickedUp_PAINT = true


func red_paint():
	brushAnime.play("Red")


func White_Paint():
	brushAnime.play("White")



func _on_ViewportContainer_mouse_entered():
	inpaintMode = true

func _on_ViewportContainer_mouse_exited():
	inpaintMode = false


func orange_paint():
	brushAnime.play("Orange")

func yellow_paint():
	brushAnime.play("Yellow")

func green_paint():
	brushAnime.play("Green")

func teal_paint():
	brushAnime.play("Teal")

func black_paint():
	brushAnime.play("Black")

func pink_paint():
	brushAnime.play("Pink")

func purple_paint():
	brushAnime.play("Purple")

func blue_paint():
	brushAnime.play("Blue")

func _on_Ground_mouse_entered():
	ingroundMode = true


func _on_Ground_mouse_exited():
	ingroundMode = false


func spongdown():
	if (pickedUp_DUSTER == false):
		if (pickedUp_SPONG):
			$SFX / Drop.play()
			pickedUp_SPONG = false
		else:
			$SFX / PickUp.play()
			pickedUp_SPONG = true


func _on_DirtTimer_timeout():
	timerDoneTiming = true


var dunks = 0

func waterDunk():
	if (pickedUp_SPONG):
		dunks += 1
		dirtTimerOn = false
		sponghAnime.play("revert")

func _on_Enter_mouse_exited_WATERDUNK():
	if (pickedUp_SPONG):
		waterDunk()


func _on_Dust_button_down():
	if (pickedUp_SPONG == false):
		if (pickedUp_DUSTER):
			$SFX / Drop.play()
			pickedUp_DUSTER = false
			dusterAnime.play("Rest")
			duster.position = initidusterPosPdusteriduster
		else:
			$SFX / PickUp.play()
			pickedUp_DUSTER = true

var websin = [false, false, false, false, false]
var web0 = false
var web2 = false
var web3 = false
var web4 = false
var web5 = false
var modulateRem = 0.5

func _on_Web_mouse_entered():
	if (pickedUp_DUSTER):
		websin[0] = true
		if (web0 == true):
			dusterAnime.play("Dust")
			if ($PLAY / Room / Dust / Web.visible == true):
				$PLAY / Room / Dust / Web / X.play("A")
				yield(get_tree().create_timer(1.0, false), "timeout")
				websin.erase(0)
			web0 = false
func _on_Web_mouse_exited():
	websin[0] = false
	web0 = true


func _on_Web2_mouse_entered():
	if (pickedUp_DUSTER):
		if (web2 == true):
			dusterAnime.play("Dust")
			if ($PLAY / Room / Dust / Web2.visible == true):
				$PLAY / Room / Dust / Web2 / X.play("A")
				yield(get_tree().create_timer(1.0, false), "timeout")
				websin.erase(1)
		websin[1] = true
func _on_Web2_mouse_exited():
	websin[1] = false
	web2 = true

func _on_Web3_mouse_entered():
	if (pickedUp_DUSTER):
		if (web3 == true):
			dusterAnime.play("Dust")
			if ($PLAY / Room / Dust / Web3.visible == true):
				$PLAY / Room / Dust / Web3 / X.play("A")
				yield(get_tree().create_timer(1.0, false), "timeout")
				websin.erase(2)
		websin[2] = true
func _on_Web3_mouse_exited():
	websin[2] = false
	web3 = true

func _on_Web4_mouse_entered():
	if (pickedUp_DUSTER):
		if (web4 == true):
			dusterAnime.play("Dust")
			if ($PLAY / Room / Dust / Web4.visible == true):
				$PLAY / Room / Dust / Web4 / X.play("A")
				yield(get_tree().create_timer(1.0, false), "timeout")
				websin.erase(3)
		websin[3] = true
func _on_Web4_mouse_exited():
	websin[3] = false
	web4 = true


func _on_Web5_mouse_entered():
	if (pickedUp_DUSTER):
		if (web5 == true):
			dusterAnime.play("Dust")
			if ($PLAY / Room / Dust / Web5.visible == true):
				$PLAY / Room / Dust / Web5 / X.play("A")
				yield(get_tree().create_timer(1.0, false), "timeout")
				websin.erase(4)
		websin[4] = true
func _on_Web5_mouse_exited():
	websin[4] = false
	web5 = true


func wallcoloradd():
	$PLAY / Room / Dust / C / Anim.play(str(clamp(int($PLAY / Room / Dust / C / Anim.current_animation) + 1, 0, 4)))
	$SFX / Dust.play()

export var newmode = false
func nextTER():
	if (pickedUp_SPONG == false and pickedUp_DUSTER == false):
		if (newmode == false):
			anim.play("A")
			get_parent().get_node("Master").play("NextPaint")
			pickedUp_DUSTER = false
			pickedUp_PAINT = false
			pickedUp_SPONG = false
		else:
			anim.play("C")
			get_parent().get_node("Master").play("PostPaint")
			pickedUp_DUSTER = false
			pickedUp_PAINT = false
			pickedUp_SPONG = false
			pass
	pass

















onready var object_Window = load("res://-Scenes/Application005/Main/Web/WebWorld/Scene/Room_Object/Window.tscn")
func _on_window_button_down():
	createFunnyObject(object_Window, "window")


onready var object_unkown = load("res://-Scenes/Application005/Main/Web/WebWorld/Scene/Room_Object/Unkown.tscn")
var unkown_in = false
func _on_UNKOWN_button_down():

	if (objectPool.PickedUp == false):
		objectPool.PickedUp = true
		var node = object_unkown.duplicate().instance()
		node.position = (get_global_mouse_position() - Tab.window_position(5)) / 1.0 / Vars.get("nodeScale").x
		get_parent().get_node("SS")._SS()
		
		$PLAY / BodyBag / AnimationPlayer.play("BB")
		
		
		
		unkown_in = true
	
onready var object_bed = load("res://-Scenes/Application005/Main/Web/WebWorld/Scene/Room_Object/Bed.tscn")
func _on_bed_button_down():
	createFunnyObject(object_bed, "bed")

onready var object_rug = load("res://-Scenes/Application005/Main/Web/WebWorld/Scene/Room_Object/Rug.tscn")
func _on_Rug_button_down():
	createFunnyObject(object_rug, "rug")

onready var object_sofa = load("res://-Scenes/Application005/Main/Web/WebWorld/Scene/Room_Object/Sofa.tscn")
func _on_Sofa_button_down():
	createFunnyObject(object_sofa, "sofa")

onready var object_shelf = load("res://-Scenes/Application005/Main/Web/WebWorld/Scene/Room_Object/Shelf.tscn")
func _on_Shelf_button_down():
	createFunnyObject(object_shelf, "shelf")

onready var object_vase = load("res://-Scenes/Application005/Main/Web/WebWorld/Scene/Room_Object/Vase.tscn")
func _on_Vase_button_down():
	createFunnyObject(object_vase, "vase")

onready var object_posterA = load("res://-Scenes/Application005/Main/Web/WebWorld/Scene/Room_Object/Poster_A.tscn")
func _on_Poster_A_button_down():
	createFunnyObject(object_posterA, "posterA")

onready var object_rockchair = load("res://-Scenes/Application005/Main/Web/WebWorld/Scene/Room_Object/RockingChair.tscn")
func _on_RockingChair_button_down():
	createFunnyObject(object_rockchair, "rockchair")

onready var object_poster2 = load("res://-Scenes/Application005/Main/Web/WebWorld/Scene/Room_Object/Poster_2.tscn")
func _on_Poster_2_button_down():
	createFunnyObject(object_poster2, "poster2")

onready var object_Alarm = load("res://-Scenes/Application005/Main/Web/WebWorld/Scene/Room_Object/Alarm.tscn")
func _on_Alarm_button_down():
	createFunnyObject(object_Alarm, "alarm")

onready var object_disco = load("res://-Scenes/Application005/Main/Web/WebWorld/Scene/Room_Object/Disco.tscn")
func _on_Disco_button_down():
	createFunnyObject(object_disco, "disco")

onready var object_globe = load("res://-Scenes/Application005/Main/Web/WebWorld/Scene/Room_Object/Globe.tscn")
func _on_Globe_button_down():
	createFunnyObject(object_globe, "globe")

onready var object_chair = load("res://-Scenes/Application005/Main/Web/WebWorld/Scene/Room_Object/Chair.tscn")
func _on_Chair_button_down():
	createFunnyObject(object_chair, "chair")

onready var object_clock = load("res://-Scenes/Application005/Main/Web/WebWorld/Scene/Room_Object/Clock.tscn")
func _on_Clock_button_down():
	createFunnyObject(object_clock, "clock")

onready var object_sette = load("res://-Scenes/Application005/Main/Web/WebWorld/Scene/Room_Object/Sette.tscn")
func _on_Sette_button_down():
	createFunnyObject(object_sette, "sette")


var count = 0
func createFunnyObject(objectfunny, objectname):
	if (objectPool.PickedUp == false):
		$SFX / PickUp.play()
		objectPool.PickedUp = true
		var node = objectfunny.duplicate().instance()
		node.name = str(objectname) + "_" + str(count)
		node.scale = Vector2(0.525, 0.525)
		node.position = (get_global_mouse_position() - Tab.window_position(5)) / 1.0 / Vars.get("nodeScale").x
		objectPool.add_child(node)
		count += 1
