extends RichTextLabel
export var READ_RATE = 0.1
export var audio = false
export var wait = 0.0
export var onReady = true
var audio_complete = false
var lastVisi = - 1
var done = false
func _ready():
	percent_visible = 0

func _process(delta):
	if (onReady == false):
		done = true
	if (done == false and visible == true):
		done = true
		_animate()
	if (audio == true and audio_complete == false):
		if (lastVisi != visible_characters):
			lastVisi = visible_characters
			$AudioStreamPlayer.play()
		if (percent_visible == 1):
			audio_complete = true
			

func _animate():
	audio_complete = false
	$Tween.interpolate_property(self, "percent_visible", 0.0, 2.0, len(self.text) * READ_RATE, Tween.TRANS_LINEAR, Tween.EASE_OUT)
	if (wait > 0):
		yield(get_tree().create_timer(wait, false), "timeout")
	$Tween.start()
	pass


func _on_EmailBody_meta_clicked(meta):
	var open = meta.replace("res://", OS.get_user_data_dir() + "\\").replace("/", "\\")
	print(open)
	OS.shell_open(open)
