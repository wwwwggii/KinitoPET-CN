extends Spatial
export var on = false

func _process(delta):
	$Pivot / HorsePoint5 / FakeCam / A / B / Camera.current = on
	
	if on:
		$"[horse]/CollisionShape".translation = Vector3(0, - 20, 0)
	else:
		$"[horse]/CollisionShape".translation = Vector3(0, 1.118, 0)
