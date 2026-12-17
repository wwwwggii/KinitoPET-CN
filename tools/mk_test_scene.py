"""Minimal verification scene: render CJK through DynamicFont + fallback."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

OUT = 'build/cn/ZZ_verify.tscn'

SCRIPT = r'''extends Node2D

var frames = 0

func _ready():
	OS.window_size = Vector2(1100, 620)
	var bg = ColorRect.new()
	bg.rect_size = Vector2(1100, 620)
	bg.color = Color(1, 1, 1, 1)
	add_child(bg)

	var t1 = Label.new()
	t1.rect_position = Vector2(40, 30)
	t1.rect_size = Vector2(1000, 200)
	t1.autowrap = true
	var d1 = DynamicFont.new()
	d1.font_data = load("res://-Asset/Theme/FontB.otf")
	d1.size = 34
	d1.add_fallback(load("res://CN/fusion12.ttf"))
	t1.add_font_override("font", d1)
	t1.text = "有回退：你好呀！我是 Kinito。我们能成为最好的朋友吗？\n网络世界 · 友谊俱乐部 · 水母 Jade"
	add_child(t1)

	var t2 = Label.new()
	t2.rect_position = Vector2(40, 220)
	t2.rect_size = Vector2(1000, 200)
	t2.autowrap = true
	var d2 = DynamicFont.new()
	d2.font_data = load("res://-Asset/Theme/FontB.otf")
	d2.size = 34
	t2.add_font_override("font", d2)
	t2.text = "无回退对照：你好呀！我是 Kinito。"
	add_child(t2)

	var t3 = RichTextLabel.new()
	t3.rect_position = Vector2(40, 400)
	t3.rect_size = Vector2(1000, 200)
	t3.bbcode_enabled = true
	var d3 = DynamicFont.new()
	d3.font_data = load("res://-Asset/App001/tts/SourceCodePro-Italic.ttf")
	d3.size = 26
	d3.add_fallback(load("res://CN/fusion12.ttf"))
	t3.add_font_override("normal_font", d3)
	t3.bbcode_text = "[b]粗体[/b] 与 [wave]波动[/wave] 与 [shake]抖动[/shake] 中文标签测试"
	add_child(t3)

func _process(_d):
	frames += 1
	if frames == 20:
		var img = get_viewport().get_texture().get_data()
		img.flip_y()
		img.save_png("user://verify_cn.png")
		print("SAVED ", OS.get_user_data_dir(), "/verify_cn.png")
		get_tree().quit()
'''

scene = '''[gd_scene load_steps=2 format=2]

[sub_resource type="GDScript" id=1]
script/source = "%s"

[node name="Verify" type="Node2D"]
pause_mode = 2
script = SubResource( 1 )
''' % SCRIPT.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')

open(OUT, 'w', encoding='utf-8', newline='').write(scene)
print('wrote', OUT, os.path.getsize(OUT), 'bytes')
