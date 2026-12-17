extends Control
var C1 = false
var C2 = false
var C3 = false
var C4 = false
func _ready():
	$Custom.pressed = Settings.settings.CustomDesktop
	$Custom2.pressed = Settings.settings.CustomBackground
	$Custom3.pressed = Settings.settings.Windowed
	$Custom4.pressed = App.recording

func _process(delta):
	pass








func _on_Custom_toggled(button_pressed):
	if (button_pressed == false):
		Wallpaper.call("M0")


	else:
		Wallpaper.call("M1")


	C1 = button_pressed
	Settings.settings.CustomDesktop = button_pressed

func _on_Custom2_toggled(button_pressed):
	C2 = button_pressed
	Settings.settings.CustomBackground = button_pressed


func _on_Custom3_toggled(button_pressed):
	C3 = button_pressed
	Settings.settings.Windowed = button_pressed


func _on_Custom4_toggled(button_pressed):
	Settings.settings.Recording = button_pressed
	App.recording = button_pressed
	Settings.settings.manualREC = true
	pass
