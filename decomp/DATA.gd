





extends Node
var ready = false
var save_path = "user://Kinitopet_DATA/SAVE.data"
var data = {}
var lastData = {}



func _ready():
	var dir = Directory.new()
	dir.open("user://")
	if (dir.file_exists("Kinitopet_DATA") == false):
		dir.make_dir("Kinitopet_DATA")
	dir.open("user://Kinitopet_DATA/")
	if (dir.file_exists("Wallpaper_DATA") == false):
		dir.make_dir("Wallpaper_DATA")
	_load()
	
	if data.has("win") == false:
		data["win"] = false
	if data["win"]:
		Tab.NEW_GAME = true
	
	if data["Endings"].size() >= 1:
		Tab.NEW_GAME = true
	if data["sp"] == 13:
		Tab.NEW_GAME = true
		_save("sp", 0)
	print(data)


func _save(pth, ds):
	if (App.resetAll == false):
		if (pth != "ALL"):
			data[pth] = ds
			if (pth == "sp"):
				Tab.sp = ds
		ready = false
		var file = File.new()
		if data.has("sp"):
			if lastData.has("sp") == false:
				lastData = data
			if data["sp"] != lastData["sp"]:
				lastData = data
				Vars.set("checkSave", true)
				var time = OS.get_datetime()
				var months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
				data["lastSave"] = (("%02d:%02d" % [time.hour, time.minute]) + "  - " + str(time.day) + " " + str(months[time.month - 1]))
		
		
		if data["dataSP"] < data["sp"]:
			data["dataSP"] = data["sp"]
		file.open_encrypted_with_pass(save_path, File.WRITE, OS.get_unique_id())
		file.store_var(data)
		file.close()
		
		_load()

func save():
	var file = File.new()
	file.open_encrypted_with_pass(save_path, File.WRITE, OS.get_unique_id())
	file.store_var(data)
	file.close()

func _load():
	if (App.resetAll == false):
		var file = File.new()
		if (file.file_exists(save_path)):
			file.open_encrypted_with_pass(save_path, File.READ, OS.get_unique_id())
			data = file.get_var()
			if data["Endings"] == null: data["Endings"] = []
			file.close()
			ready = true
		else:
			data = {"win": false, "PostRunAnimation": false, "WP": "", "name": "", "namefound": 0, "tts_sn": 0, "sp": 0, "dataSP": 0, "dfs": 0, "ContAcc": 0, "RESET": false, "KCount": 0, "Colour": "", "name_valid": false, "colour_valid": false, "emailBox": [], "lastSave": "never", "Endings": [], "Memory": [], "postgame": false, "PLAYER_FavWord": "", "PLAYER_Super": "", "PLAYER_redyrepair": {}, "PP_Painting": false, "Act1_hang": false, "BDAY": 0, "BMONTH": 0, "LastName": "", "ACT3_Weather": "", "ACT3_Place": "", "F_Food": "", "F_Game": "", "PET_Name": "", "PET_Type": ""}
			lastData = data
			_save("ALL", data)

