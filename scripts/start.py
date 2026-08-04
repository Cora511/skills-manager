#!/usr/bin/env python3
from pathlib import Path
import os
import subprocess
import time
import urllib.request

PROJECT = Path(__file__).resolve().parents[1]
HOST = os.environ.get('SKILLS_HUB_HOST', '127.0.0.1')
PORT = os.environ.get('SKILLS_HUB_PORT', '4173')
URL = f'http://{HOST}:{PORT}'

def running():
    try:
        urllib.request.urlopen(URL + '/api/skills', timeout=1)
        return True
    except Exception:
        return False

if not running():
    env = os.environ.copy()
    env['SKILLS_HUB_HOST'] = HOST
    env['SKILLS_HUB_PORT'] = PORT
    subprocess.Popen(['python3', 'server.py'], cwd=PROJECT, env=env,
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                     start_new_session=True)
    for _ in range(20):
        time.sleep(.2)
        if running(): break
subprocess.run(['open', URL], check=False)
print('Skills Hub:', URL)
