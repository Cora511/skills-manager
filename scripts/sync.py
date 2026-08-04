#!/usr/bin/env python3
import json
import os
import urllib.request

HOST = os.environ.get('SKILLS_HUB_HOST', '127.0.0.1')
PORT = os.environ.get('SKILLS_HUB_PORT', '4173')
URL = f'http://{HOST}:{PORT}/api/skills'
try:
    with urllib.request.urlopen(URL, timeout=3) as response:
        data = json.load(response)
    skills = data.get('skills', [])
    sources = sum(bool(x.get('sourceUrl')) for x in skills)
    print(f'已同步 {len(skills)} 个 Skills，其中 {sources} 个包含项目来源链接。')
except Exception:
    print('本地 Skills Hub 尚未启动，请先运行 scripts/start.py。')
