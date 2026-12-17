extends Node

var output_label: Label
var input_line_edit: LineEdit

func _ready():
	
	input_line_edit.connect("text_changed", self, "_on_input_text_changed")

	
	output_label = $Label
	input_line_edit = $LineEdit

func _on_input_text_changed(new_text):
	
	output_label.text = "Player input: " + new_text

	
	var output = execute_command(new_text)
	output_label.text += "\nCommand output: " + output

func execute_command(command: String) -> String:
	
	
	return "hello world"
