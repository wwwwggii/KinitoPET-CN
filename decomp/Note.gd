extends Node2D
export var value = 0
var setval = 0
func _process(delta):
	setval = int(clamp(value, 0, 999))
	$"2".frame = int((str(setval).pad_zeros(3))[2])
	$"1".frame = int((str(setval).pad_zeros(3))[1])
	$"0".frame = int((str(setval).pad_zeros(3))[0])
