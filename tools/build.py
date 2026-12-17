"""Full CN build: apply scene translations, font fallback, Tab patch, pack."""
import os
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(script):
    print('>>', script)
    r = subprocess.run([sys.executable, '-I', script], cwd=HERE)
    if r.returncode:
        raise SystemExit(r.returncode)


run('tools/apply.py')
run('tools/font_inject.py')
os.makedirs('build/cn/CN', exist_ok=True)
shutil.copyfile('tools/fusion12.ttf', 'build/cn/CN/fusion12.ttf')
run('tools/tab_patch.py')
run('tools/trkeys.py')
run('tools/pack_final.py')

