extends Node2D


onready var tileLOAD = load("res://-Scenes/Application021/Main/Tile.tscn")
var gridSize = 16
var bombList = []
var search = [Vector2( - 1, 1), Vector2(0, 1), Vector2(1, 1), Vector2(1, 0), Vector2(1, - 1), Vector2(0, - 1), Vector2( - 1, - 1), Vector2( - 1, 0)]
var clearSearch = [Vector2( - 1, 0), Vector2(0, - 1), Vector2(1, 0), Vector2(0, 1)]
var rand_generate = RandomNumberGenerator.new()
var correctFlags = 0
onready var flagcount = get_parent().get_node("Flag")
onready var timecount = get_parent().get_node("Count")
onready var smile = get_parent().get_node("Smile/Smile")
onready var mouseBlocker = get_parent().get_node("BlockMouse")
onready var win = get_parent().get_node("Win")
var flagsPlaced = 0
var time = 0
var lose = false
func _ready():
	_genGrid()
var timing = false

func _genBomb():
	mouseBlocker.visible = false
	bombList.clear()
	rand_generate.randomize()
	correctFlags = 0
	flagsPlaced = 0
	flagcount.value = 0
	for i in range(30):
		var _x = rand_generate.randi_range(0, gridSize - 1)
		var _y = rand_generate.randi_range(0, gridSize - 1)
		if (bombList.has(Vector2(_x, _y))):
			pass
		else:
			bombList.append(Vector2(_x, _y))
			print(str(_x) + "," + str(_y))
			get_node(str(_x) + "," + str(_y)).is_bomb = true
	_setNum()
	flagcount.value = bombList.size() - flagsPlaced

func _setNum():
	
	for i in range(bombList.size()):
		for s in range(search.size()):
			var quard = bombList[i] + search[s]
			if (is_instance_valid(get_node(str(quard.x) + "," + str(quard.y)))):
				get_node(str(quard.x) + "," + str(quard.y)).num += 1
		pass
	

func lose():
	lose = true
	$Timer.stop()
	timing = false
	smile.frame = 2
	mouseBlocker.visible = true
	for i in range(bombList.size()):
		get_node(str(bombList[i].x) + "," + str(bombList[i].y))._revealBomb()

func clear(x, y):
	
	for s in range(clearSearch.size()):
		var quard = Vector2(x, y) + clearSearch[s]
		if (is_instance_valid(get_node(str(quard.x) + "," + str(quard.y)))):
			var node = get_node(str(quard.x) + "," + str(quard.y))
			if (node.is_clear == false and node.is_bomb == false):
				if (node.num == 0):
					node._uncover()
					clear(quard.x, quard.y)
				else:
					node._uncover()


func startit():
	if (timing == false):
		flagUp()
		$Timer.start()
		timing = true
	pass

func flagUp():
	flagcount.value = bombList.size() - flagsPlaced

func winCon():
	if (correctFlags >= bombList.size() and correctFlags >= flagsPlaced):
		Steam.setAchievement("MineSweeper")
		Steam.storeStats()
		
		win.visible = true
		$Timer.stop()
		timing = false
		mouseBlocker.visible = true
		print("WIN WIN WIN WIN")

func _genGrid():
	correctFlags = 0
	flagsPlaced = 0
	flagcount.value = 0
	for x in range(gridSize):
		for y in range(gridSize):
			var tile = tileLOAD.instance()
			tile.name = str(x) + "," + str(y)
			add_child(tile)
			tile.position = Vector2(x * 16, y * 16)
	_genBomb()


func _on_Reset_button_down():
	time = 0
	smile.frame = 1
	for x in range(gridSize):
		for y in range(gridSize):
			get_node(str(x) + "," + str(y))._reset()
	_genBomb()

func _on_Reset_button_up():
	lose = false
	flagcount.value = 0
	win.visible = false
	smile.frame = 0

func _on_Timer_timeout():
	if (lose == false):
		time += 1
	timecount.value = time
