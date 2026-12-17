extends RichTextLabel
export var audio = false
export var ready = true
func _ready():
	if (ready):
		_update()

func _update():
	bbcode_text = bbcode_text.replace("[Term]", Vars.get("SearchTerm")).replace("[TERM]", Vars.get("SearchTerm")).replace("[term]", Vars.get("SearchTerm"))

var currentChar = 0
func _process(delta):
	if (audio == true):
		if (visible_characters != currentChar):
			currentChar = visible_characters
			$X.play()
