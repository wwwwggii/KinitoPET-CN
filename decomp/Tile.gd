extends Node2D
var is_bomb = false
var is_flag = false
var is_clear = false

var num = 0

onready var _Back = $Back
onready var _Num = $Back / Num

func _reset():
	is_bomb = false
	is_flag = false
	is_clear = false
	num = 0
	_Back.frame = 0
	_Num.frame = 0

func _revealBomb():
	_Back.frame = 1
	pass



func _uncover():
	if (is_flag):
		_Back.frame = 0
		is_flag = false
		get_parent().flagsPlaced -= 1
		get_parent().flagUp()
	get_parent().startit()
	if (is_bomb):
		_Back.frame = 1
		get_parent().lose()
	else:
		is_clear = true
		_Back.frame = 2
	
	_update()

func _flag():
	if (is_clear == false):
		if (is_flag):
			_Back.frame = 0
			is_flag = false
			get_parent().flagsPlaced -= 1
			get_parent().flagUp()
			if (is_bomb):
				get_parent().correctFlags -= 1
		else:
			_Back.frame = 3
			is_flag = true
			get_parent().flagsPlaced += 1
			get_parent().flagUp()
			if (is_bomb):
				get_parent().correctFlags += 1
				get_parent().winCon()
			
		pass

func _update():
	if (is_bomb == false and is_clear == true):
		_Num.frame = num

func _on_Control_gui_input(event):
	
	if event is InputEventMouseButton:
		if event.is_action_pressed("click"):
			_uncover()
			get_parent().clear(name.split(",")[0], name.split(",")[1])
		if event.is_action_pressed("click2"):
			_flag()
			


