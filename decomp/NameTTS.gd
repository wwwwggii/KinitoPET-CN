
extends Node
var effect;
var GenerateName = false
var word = ""; var content; var w1; var oT = false;
var FINNISHED = false
export (NodePath) var animpath
onready var anim = get_node(animpath)

func _process(delta):
	if (GenerateName == true):
		GenerateName = false
		effect = AudioServer.get_bus_effect(AudioServer.get_bus_index("TTS"), 0)
		effect.set_recording_active(true)
		var file = File.new()
		file.open("res://tts/cmudict-0.7b.txt", File.READ)
		content = file.get_as_text()
		file.close()
		yield(get_tree().create_timer(0.5), "timeout")
		_StringToResult()

func _StringToResult():
	var find = ("\n" + word.to_upper() + " "); var result; var result2; var z = false; var mArry = [];
	if (find in content):
		word = "\n" + word.to_upper()
		result = content.split(word, 1)[1].split("\n")[0].replace("  ", "").replace("1", "").replace("2", "").replace("0", "").replace(" ", "_");
		result2 = result.split("_")
		z = false
	else:
		var nWord = word.to_upper(); var ffind = ""
		while (nWord != ""):
			nWord = word.to_upper()
			ffind = "\n" + nWord
			while not (ffind in content):
				if (nWord == ""):
					break
				nWord = nWord.l(1)
				print(nWord)
				ffind = "\n" + nWord
			if (ffind in content and nWord != ""):
				print("FOUND   ", str(nWord))
				word = word.right(nWord.length())
				result = content.split(("\n" + nWord.to_upper()), 1)[1].split("\n")[0].replace("  ", "").replace("1", "").replace("2", "").replace("0", "").replace(" ", "_");
				result2 = result.split("_")
				mArry.append("waitB")
				mArry.append_array(result2)
			result2 = mArry
			z = false
	var i = 0
	while (i < result2.size()):
		result = result2[i]
		if (z == false):
			PlaySound_Node(result)
			yield(get_tree().create_timer((w1 - 0.155)), "timeout")
			z = true
		else:
			PlaySound_Node(result)
			yield(get_tree().create_timer((w1 - 0.155)), "timeout")
			z = false
		i += 1
	if (i >= result2.size()):
		yield(get_tree().create_timer(1.0), "timeout")
		effect.set_recording_active(false)
		get_parent().stream = effect.get_recording()
		print("Name_Generated")
		FINNISHED = true
		anim.play("1")


func PlaySound_Node( var _sound):
	assert ($SoundTree != null)
	var aplayer = AudioStreamPlayer.new()
	aplayer.bus = "TTS"
	$SoundTree.add_child(aplayer)
	aplayer.stream = load("res://tts/sound2/" + (str(_sound)) + ".ogg")
	if (aplayer.stream == null):
		aplayer.stream = load("res://tts/sounds2/WAITA.ogg")
	aplayer.connect("finished", aplayer, "queue_free")
	aplayer.play()
	if (aplayer.stream.get_length() == OK):
		w1 = aplayer.stream.get_length()
	else:
		print("ERROR")
		get_tree().change_scene("res://-Scenes/Application3/Main/3.tscn")
		
	return w1
