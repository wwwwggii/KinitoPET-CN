"""Build a minimal standalone pack that proves DynamicFont fallback renders CJK
in this exact Godot 3.3.3 build, then run it and save a screenshot."""
import os
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, 'tools')
import pack  # noqa: E402

ROOT = 'build/probe'
if os.path.isdir(ROOT):
    shutil.rmtree(ROOT)
os.makedirs(ROOT + '/CN')

shutil.copyfile('tools/fusion12.ttf', ROOT + '/CN/fusion12.ttf')

# a Latin-only font to act as the primary, mimicking the game's fonts
shutil.copyfile('raw/-Asset/Theme/FontB.otf', ROOT + '/FontB.otf')

open(ROOT + '/project.godot', 'w', encoding='utf-8', newline='').write(
    'config_version=3\n\n'
    '[application]\n\n'
    'config/name="FontProbe"\n'
    'run/main_scene="res://Probe.tscn"\n'
    'config/use_custom_user_dir=true\n'
    'config/custom_user_dir_name="FontProbe"\n'
    '\n[display]\n\n'
    'window/size/width=1100\n'
    'window/size/height=620\n'
)

SCRIPT = r'''extends Node2D

var frames = 0

func _ready():
	var bg = ColorRect.new()
	bg.rect_size = Vector2(1100, 620)
	bg.color = Color(0.12, 0.12, 0.14, 1)
	add_child(bg)

	var t1 = Label.new()
	t1.rect_position = Vector2(40, 40)
	t1.rect_size = Vector2(1020, 120)
	var d1 = DynamicFont.new()
	d1.font_data = load("res://FontB.otf")
	d1.size = 40
	d1.add_fallback(load("res://CN/fusion12.ttf"))
	t1.add_font_override("font", d1)
	t1.text = "有回退：你好呀！我是 Kinito。"
	add_child(t1)

	var t2 = Label.new()
	t2.rect_position = Vector2(40, 160)
	t2.rect_size = Vector2(1020, 120)
	var d2 = DynamicFont.new()
	d2.font_data = load("res://FontB.otf")
	d2.size = 40
	t2.add_font_override("font", d2)
	t2.text = "无回退：你好呀！我是 Kinito。"
	add_child(t2)

	var t3 = Label.new()
	t3.rect_position = Vector2(40, 280)
	t3.rect_size = Vector2(1020, 120)
	var d3 = DynamicFont.new()
	d3.font_data = load("res://CN/fusion12.ttf")
	d3.size = 40
	t3.add_font_override("font", d3)
	t3.text = "像素字体：欢迎来到网络世界！友谊俱乐部 · 水母 Jade"
	add_child(t3)

	var t4 = RichTextLabel.new()
	t4.rect_position = Vector2(40, 400)
	t4.rect_size = Vector2(1020, 180)
	t4.bbcode_enabled = true
	var d4 = DynamicFont.new()
	d4.font_data = load("res://FontB.otf")
	d4.size = 30
	d4.add_fallback(load("res://CN/fusion12.ttf"))
	t4.add_font_override("normal_font", d4)
	t4.bbcode_text = "[b]粗体[/b] [wave]波动[/wave] [shake]抖动[/shake] [center]居中[/center]"
	add_child(t4)

func _process(_d):
	frames += 1
	if frames == 15:
		var img = get_viewport().get_texture().get_data()
		img.flip_y()
		img.save_png("user://probe.png")
		print("PROBE_SAVED")
		get_tree().quit()
'''

scene = '''[gd_scene load_steps=2 format=2]

[sub_resource type="GDScript" id=1]
script/source = "%s"

[node name="Probe" type="Node2D"]
script = SubResource( 1 )
''' % SCRIPT.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')

open(ROOT + '/Probe.tscn', 'w', encoding='utf-8', newline='').write(scene)

n, idx = pack.build(ROOT, 'build/probe.pck')
print('packed', n, 'files')

exe = r'D:/Games/KinitoPET/KinitoPET/KinitoPET.exe'
r = subprocess.run([exe, '--main-pack', os.path.abspath('build/probe.pck'),
                    '--windowed', '--resolution', '1100x620'],
                   capture_output=True, text=True, timeout=60)
print('exit', r.returncode)
print(r.stdout[-1500:])
print(r.stderr[-800:])
