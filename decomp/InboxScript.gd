extends VBoxContainer
var emailLoad = load("res://-Scenes/Application004/Main/Email.tscn")
onready var oldSpace = $OLD
onready var newSpace = $SPACE_
var currentmail = - 1
onready var emailTitle = get_parent().get_parent().get_parent().get_node("EmailTitle/1")
onready var eTitle = emailTitle.get_node("HEAD")
onready var eEmail = emailTitle.get_node("T1")
onready var eText = get_parent().get_parent().get_parent().get_node("EmailBody/HBoxContainer/Email/EmailBody")
func _ready():
	_load()


func _load():
	for i in range(Data.data["emailBox"].size()):
		var mail = emailLoad.instance()
		var mailNum = Data.data["emailBox"][i][0]
		
		mail.mailNum = mailNum
		mail.title = Tab.email[mailNum][0]
		mail.email = Tab.email[mailNum][1]
		mail.body = Tab.email[mailNum][2]
		
		mail.name = str(mailNum)
		
		if (Data.data["emailBox"][i][1] == 0):
			mail.new = true
			oldSpace.visible = true
		else:
			mail.new = false
		
			
		
		
		add_child(mail)
		mail._updateText()
	
	_sort()

func updatething():
	while true:
		_load()
		yield(get_tree(), "idle_frame")
		yield(get_tree().create_timer(1, false), "timeout")

func _sort():
	
	newSpace.raise()
	
	for i in range(Data.data["emailBox"].size()):
		if (Data.data["emailBox"][i][1] == 0):
			get_node(str(Data.data["emailBox"][i][0])).raise()
	
	oldSpace.raise()
	
	for i in range(Data.data["emailBox"].size()):
		if (Data.data["emailBox"][i][1] == 1):
			get_node(str(Data.data["emailBox"][i][0])).raise()





func selected(mailNumber):
	get_node(str(mailNumber)).new = false
	get_node(str(mailNumber)).newNode.visible = false
	Tab._readMail(mailNumber)
	_sort()
	
	currentmail = mailNumber
	
	eTitle.bbcode_text = Tab.email[mailNumber][0]
	eEmail.bbcode_text = Tab.email[mailNumber][1].replace("<", "<from ") + Vars.get("EMAIL_TO").to_lower()
	eText.bbcode_text = Tab.email[mailNumber][2]
	eTitle._animate()
	eEmail._animate()
	eText._animate()
		
		
		
		




func deselectAll():
	for i in range(Data.data["emailBox"].size()):
		get_node(str(Data.data["emailBox"][i][0])).select.visible = false
		get_node(str(Data.data["emailBox"][i][0])).selected = false

