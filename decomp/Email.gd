extends Control
var mailNum = - 1
var selected = false
var new = true
export var title = ""
export var email = ""
export var body = ""

onready var select = get_node("Selected")
onready var highlight = get_node("Select")
onready var newNode = get_node("New")
onready var titleNode = get_node("Title")
onready var emailNode = get_node("Email")
onready var bodyNode = get_node("Body")




func _updateText():
	titleNode.text = title.left(25) + "..."
	emailNode.text = email
	bodyNode.text = body.split("\n")[0].left(50) + "..."
	if (new):
		newNode.visible = true
	else:
		newNode.visible = false

func _on_Button_mouse_entered():
	if (selected == false):
		highlight.visible = true
func _on_Button_mouse_exited():
	if (selected == false):
		highlight.visible = false

func _on_Button_button_down():
	get_parent().deselectAll()
	highlight.visible = false
	selected = true
	get_parent().selected(mailNum)
	select.visible = true
