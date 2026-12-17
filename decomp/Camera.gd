extends Spatial

var mouse_sensitivity: = 0.06
export var windowscare = false
onready var _camera: = $Camera
export var anti_lerp = false
onready var precamPos: = $CameraTracker
onready var camPos: = $CameraTracker / CamPos
export var fovDif = 0.0
var multipler = 0.37

func _ready() -> void :
	Input.set_mouse_mode(Input.MOUSE_MODE_CAPTURED)

func _input(event: InputEvent) -> void :
	if event is InputEventMouseMotion:
		camPos.rotate_x(deg2rad( - event.relative.y * mouse_sensitivity))
		precamPos.rotate_y(deg2rad( - event.relative.x * mouse_sensitivity))
		camPos.rotation_degrees.x = clamp(camPos.rotation_degrees.x, - 40, 60)
		precamPos.rotation_degrees.y = clamp(precamPos.rotation_degrees.y, - 70, 70)


var ot_window_scare = true
var readyajust = false
var window_ready = false

func _process(delta):
	_camera.global_transform.basis[0] = Vector3_Lerp(_camera.global_transform.basis[0], camPos.global_transform.basis[0], delta * 9 * multipler)
	_camera.global_transform.basis[1] = Vector3_Lerp(_camera.global_transform.basis[1], camPos.global_transform.basis[1], delta * 3 * multipler)
	_camera.global_transform.basis[2] = Vector3_Lerp(_camera.global_transform.basis[2], camPos.global_transform.basis[2], delta * 15 * multipler)
	var expVal = camPos.get_node("A").global_transform.basis[0].distance_to(_camera.global_transform.basis[0]) * 8
	
	$CameraTracker / CamPos / Wind.pitch_scale = clamp(expVal / 7, 0.0, 2.0)
	
	var fovA = clamp((expVal / 10) + 0.5, 0.9, 1.1) * 70 + fovDif
	var fovB = $Camera / Camera.fov
	if anti_lerp: $Camera / Camera.fov = 70 + fovDif
	else: $Camera / Camera.fov = fovB + (fovA - fovB) * (delta * 2.0)
	
	if windowscare:
		if ($Camera.rotation_degrees.y > 10):
			if window_ready:
				if ot_window_scare:
					ot_window_scare = false
					$Scare.play("SC")
		elif ($Camera.rotation_degrees.y < - 25):
			window_ready = true










	
	if (expVal < 1.0):
		$CameraTracker / CamPos / Wind.unit_db = - 20.0
		$CameraTracker / CamPos / Bed.unit_db = - 60.0
	else:
		$CameraTracker / CamPos / Wind.unit_db = clamp(expVal / 10, 0, 10.0)
		$CameraTracker / CamPos / Bed.unit_db = clamp(expVal / 5, 0, 10.0)

func Vector3_Lerp(vector1, vector2, by):
	var retX = vector1.x + (vector2.x - vector1.x) * by
	var retY = vector1.y + (vector2.y - vector1.y) * by
	var retZ = vector1.z + (vector2.z - vector1.z) * by
	return (Vector3(retX, retY, retZ))
