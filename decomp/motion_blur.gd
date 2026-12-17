tool
extends MeshInstance

var cam_pos_prev = Vector3()
var cam_rot_prev = Quat()

func _process(_delta):
	
	
	
	var mat = get_surface_material(0)
	var cam = get_parent()
	assert (cam is Camera)
	
	
	var velocity = cam.global_transform.origin - cam_pos_prev
	
	
	
	var cam_rot = Quat(cam.global_transform.basis)
	var cam_rot_diff = cam_rot - cam_rot_prev
	if cam_rot.dot(cam_rot_prev) < 0.0:
		cam_rot_diff = - cam_rot_diff;
		
	var cam_rot_conj = conjugate(cam_rot)
	var ang_vel = (cam_rot_diff * 2.0) * cam_rot_conj;
	ang_vel = Vector3(ang_vel.x, ang_vel.y, ang_vel.z)
	
	mat.set_shader_param("linear_velocity", velocity)
	mat.set_shader_param("angular_velocity", ang_vel)
		
	cam_pos_prev = cam.global_transform.origin
	cam_rot_prev = Quat(cam.global_transform.basis)
	

func conjugate(quat):
	return Quat( - quat.x, - quat.y, - quat.z, quat.w)
