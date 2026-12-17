extends Spatial




func _ready():
	$Jade / Jade / hand / Armature / Skeleton / SkeletonIK.start(false)
	$Sam / Sam / heigh / Legs / Left_Leg / Armature / Skeleton / SkeletonIK.start(false)
	$Sam / Sam / heigh / Legs / Right_Leg / Armature / Skeleton / SkeletonIK.start(false)
	pass

