







extends Control
export var play = false
export var _Text = ""
export var bb_code_text = ""
export var spaceWait = 10
export var speed = 0

onready var _SpeachBubbleBoarder = $SpeachBubble / MarginContainer / SpeachBubbleBoarder
onready var _Label3 = $SpeachBubble / MarginContainer / CenterContainer / Label3
onready var _text = $SpeachBubble / Text
onready var audioPlayer1 = get_node("Node/1")
onready var audioPlayer2 = get_node("Node/1")

var finnished = true
var pitch = 0.875
var first = false
var vol = - 1000.0
var amt = 0.5
var rae = true

var w1 = 0; var w2 = 0
var sentence = ""; var finSentace = ""; var indWord = ""; var finial = ""; var setence2 = ""; var find = ""; var result = ""; var word = ""; var c = 0; var content; var sound = "WAITA";


func _ready():
	var file = File.new()
	file.open("res://tts/cmudict-0.7b.txt", File.READ)
	content = file.get_as_text()
	file.close()
	if (_Text != ""):
		play = true
	pass
	

func _process(delta):
	if (audioPlayer1.pitch_scale != pitch or audioPlayer2.pitch_scale != pitch):
			audioPlayer2.pitch_scale = clamp(pitch, 0.0, 1)
	if ((AudioServer.get_bus_peak_volume_left_db(0, 0) + AudioServer.get_bus_peak_volume_right_db(0, 0) / 2) > vol):
		amt = clamp(amt + 0.1, 0.0, 1.0)
	elif ((AudioServer.get_bus_peak_volume_left_db(0, 0) + AudioServer.get_bus_peak_volume_right_db(0, 0) / 2) == vol):
		amt = amt
	else:
		amt = clamp(amt - 0.1, 0.0, 1.0)
	vol = (AudioServer.get_bus_peak_volume_left_db(0, 0) + AudioServer.get_bus_peak_volume_right_db(0, 0) / 2)
	if (vol == - 300):
		if (amt > 0.5):
			amt = clamp(amt - 0.1, 0.0, 1.0)
		elif (amt < 0.5):
			amt = clamp(amt + 0.1, 0.0, 1.0)
	$SpeachBubble.rect_position = Vector2(( - (_SpeachBubbleBoarder.rect_size.x / 2)), ( - (_SpeachBubbleBoarder.rect_size.y)))
	if (play == true):
		finnished = false
		sentence = ""
		$SpeachBubble / Text.bbcode_text = ""
		$SpeachBubble / MarginContainer / CenterContainer / Label3.text = ""
		sentence = _Text
		finSentace = ""
		indWord = ""
		finial = ""
		setence2 = ""
		
		find = ""
		result = ""
		sound = "WAITA"
		word = ""
		pitch = 0.9
		
		c = 0
		play = false
		_play()
	pass
	
func _play():
	if (rae == false):
		pass
	else:
		$SpeachBubble / MarginContainer.rect_size = Vector2(36, 21)
		_SpeachBubbleBoarder.rect_size = Vector2(36, 21)
		var n = 0; var y = 0; var w = 0; var t = 1
		sentence += " !END"
		while (word != "!END"):
			word = sentence.split(" ")[n]
			if (c == 1):
				if (_text.text.length() > 17 * t):
					_text.bbcode_text += " \n"
					t += 1
				if (n == 0):
					_text.bbcode_text += str(bb_code_text) + " " + word.replace("!END", "")
				else:
					_text.bbcode_text += " " + word.replace("!END", "")
			else:
				if (_Label3.text.length() > 17 * t):
					_Label3.text += " \n"
					t += 1
				_Label3.text += " " + word.replace("!END", "")
			word = word.to_upper()
			find = ("\n" + word + " ")
			if (word != "!END"):
				if (find in content):
					result = "\n" + word
					_StringToResult()
				else:
					y = 0
					while (y < word.length()):
						result = "\n" + word[y]
						_StringToResult()
						if (first == true):
							indWord += "_" + result
						else:
							indWord = result
							first = true
						y += 1
						result = indWord
					first = false
				w = 0
				result += "_!END"
				sound = result.split("_")[w]
				var z = 1
				while (sound != "!END"):
					sound = result.split("_")[w]
					if (sound != "!END"):
						if (c == 1):
							if (z == 0):
								PlaySound_Node(sound)
								yield(get_tree().create_timer((w1 - 0.075)), "timeout")
								z = 1
							else:
								PlaySound_Node(sound)
								yield(get_tree().create_timer((w1 - 0.075)), "timeout")
								z = 0
						w += 1
			n += 1
			if (c == 1):
				pitch = pitch + 0.05
				yield(get_tree().create_timer(spaceWait / 100), "timeout")
		if (word == "!END" and c == 1):
			get_node("_").play("1")
		if (c == 0):
			get_node("_").play("0")
			c = 1
			find = ""
			result = ""
			sound = "WAITA"
			word = ""
			_SpeachBubbleBoarder.visible = false
			_SpeachBubbleBoarder.visible = true
			_play()
		else:
			c = 0
			finnished = true

func _StringToResult():
	result = content.split(result, 1)[1].split("\n")[0].replace("  ", "").replace("1", "").replace("2", "").replace("0", "").replace(" ", "_")
	print(result)

func PlaySound_Node( var _sound):
	assert ($SoundTree != null)
	var aplayer = AudioStreamPlayer.new()
	$SoundTree.add_child(aplayer)
	aplayer.stream = load("res://tts/sounds/" + (str(_sound)) + ".ogg")
	if (aplayer.stream == null):
		aplayer.stream = load("res://tts/sounds/WAITA.ogg")
	aplayer.connect("finished", aplayer, "queue_free")
	aplayer.play()
	w1 = aplayer.stream.get_length()
	return w1
