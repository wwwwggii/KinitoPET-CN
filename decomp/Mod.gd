extends Node

onready var nodeExtra = Tab.NodeCount + 1


func set_window_position(tab, postoset):
	Tab.set_window_position(tab + nodeExtra, postoset)

func window_position(i):
	return Tab.window_position(i + nodeExtra)

func focus(i):
	Tab.focus(i + nodeExtra)

func isfocus():
	return Tab.isfocus()

func open(i):
	Tab.open(i + nodeExtra)

func close(i):
	Tab.close(i + nodeExtra)



func _ready():
	pass
