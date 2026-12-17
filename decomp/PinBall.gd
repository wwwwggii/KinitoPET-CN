extends Node2D
var released = false
var score = 0
var scoreSFX = 0
var lastscore = 0
var ballInit = load("res://-Scenes/Application022/Main/ball.tscn")
onready var balltoinstat = ballInit.instance()
func _end():
	released = false
	balltoinstat.queue_free()
	yield(get_tree(), "idle_frame")
	score -= 1500
	_newBall()

func _ready():
	_newBall()

func _newBall():
	
	balltoinstat = ballInit.instance()
	balltoinstat.name = "Ball"
	$BallPos.add_child(balltoinstat)
	pass

func _process(delta):
	if (score < 0):
		score = 0
	if (score - lastscore > 1500 * clamp(score / 10000, 1, 1000)):
		lastscore = score
		balltoinstat.get_node("SFX/1000").play()
	if (Tab.isfocus() == 22 and get_parent().get_parent().get_parent().InGame == true):
		if Input.is_action_just_released("space"):
			if (released == false):
				_Fire()
			
func _physics_process(delta):
	$BallPos / BallSprite.position = balltoinstat.position

func _Fire():
	released = true
	balltoinstat.get_node("SFX/Plunger").play()
	balltoinstat.add_central_force(Vector2(0, - 2500))
	yield(get_tree().create_timer(0.24), "timeout")
	balltoinstat.add_central_force(Vector2(0, 2500))

