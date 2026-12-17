extends Spatial
export var enable = false
onready var raycast_node = $HandRay
onready var hand = $Hand
onready var anim = $A

var on_switch = true
var off_switch = false

func _physics_process(delta):
	if (enable):
		if raycast_node.is_colliding():
			hand.global_transform.origin = raycast_node.get_collision_point()
			if (on_switch):
				on_switch = false
				off_switch = true
				
				anim.play("true")
		else:
			if (off_switch):
				off_switch = false
				on_switch = true
				
				anim.play("false")
