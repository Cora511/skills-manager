#!/usr/bin/env python3
from pathlib import Path
import subprocess, time, urllib.request

PROJECT = Path('/Users/gusu/Desktop/代码集合/skills管理系统')
URL = 'http://127.0.0.1:4173'

def running():
    try:
        urllib.request.urlopen(URL + '/api/skills', timeout=1)
        return True
    except Exception:
        return False

if not running():
    subprocess.Popen(['python3', 'server.py'], cwd=PROJECT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    for _ in range(20):
        time.sleep(.2)
        if running(): break
subprocess.run(['open', URL], check=False)
print('Skills Hub:', URL)
