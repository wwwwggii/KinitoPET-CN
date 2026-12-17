extends RichTextLabel


export var RESET: bool = false
export var on = false

func _ready():
	if (on == true):
		get_node("A").read(text)
	pass



func _process(delta):
	if (on == true):
		visible_characters = $A._visableTEXT
		if RESET == true:
			get_node("A").read(text)
			RESET = false
	pass
