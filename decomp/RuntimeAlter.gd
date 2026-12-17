extends Node


var TRANSLATE = false





var font_TITLE_REGULAR = null
var font_dskTITLE_REGULAR = null
var font_sub_TEXT_REGULAR = null
var font_box_TEXT_REGULAR = null
var font_TEXT_REGULAR = null
var font_btn_TITLE_REGULAR = null

func _ready():
	if TRANSLATE:
		TranslationServer.set_locale("ja")
		font_TITLE_REGULAR = load("res://Translation/Font/Title.tres")
		font_dskTITLE_REGULAR = load("res://Translation/Font/dsk_Title.tres")
		font_sub_TEXT_REGULAR = load("res://Translation/Font/Sub_Text_Title.tres")
		font_box_TEXT_REGULAR = load("res://Translation/Font/Box_Text.tres")
		font_TEXT_REGULAR = load("res://Translation/Font/Text.tres")
		font_btn_TITLE_REGULAR = load("res://Translation/Font/btn_Title.tres")
	start(0)

func start(tab):
	
	scene_load(get_tree().root)
	if (get_tree().is_connected("node_added", self, "_on_SceneTree_node_added") == false):
		get_tree().connect("node_added", self, "_on_SceneTree_node_added")


func _on_SceneTree_node_added(node):
	
	
	if node is Button:
		if is_instance_valid(node.theme):
			if node.theme.resource_path.get_basename().get_file() == "Retro":
				connect_to_button(node)
	
	
	
	if node is RichTextLabel:
		richlabel_update_font(node)
		
				




func scene_load(root):
	for child in root.get_children():
		if child is BaseButton:
			if is_instance_valid(child.theme):
				if child.theme.resource_path.get_basename().get_file() == "Retro":
					connect_to_button(child)
		scene_load(child)

func richlabel_update_font(label):
	if label.bbcode_enabled == true:
		label.bbcode_text = tr(label.bbcode_text)
	else:
		label.text = tr(label.text)

	if TRANSLATE:
		if "TITLE" in label.get_name().to_upper():
			label.add_font_override("normal_font", font_TITLE_REGULAR)
		elif "BOX_TEXT" in label.get_name().to_upper():
			label.add_font_override("normal_font", font_box_TEXT_REGULAR)
		elif label.get_name().to_upper() == "DKS_TITLE":
			label.add_font_override("normal_font", font_dskTITLE_REGULAR)
		elif "SUB_TEXT" in label.get_name().to_upper():
			label.add_font_override("normal_font", font_sub_TEXT_REGULAR)
		elif "TEXT" in label.get_name().to_upper():
			label.add_font_override("normal_font", font_TEXT_REGULAR)


func connect_to_button(button):
	if TRANSLATE:
		button.set("custom_fonts/font", font_btn_TITLE_REGULAR)
	
	
	if (button.is_connected("button_up", self, "_on_button_up") == false):
		button.connect("button_up", self, "_on_button_up")
		button.connect("button_down", self, "_on_button_down")
		button.connect("mouse_entered", self, "_on_hover")

func _on_button_up():
	$Press.play()
func _on_hover():
	$Select.play()
