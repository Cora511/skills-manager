from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
import os
import re

ROOT = Path(__file__).parent
HOME = Path.home()

def scan_roots():
    configured = os.environ.get('SKILLS_SCAN_ROOTS', '').strip()
    if configured:
        return [Path(x).expanduser() for x in configured.split(os.pathsep) if x.strip()]
    return [HOME / '.codex' / 'skills', HOME / '.agents' / 'skills', HOME / '.codex' / 'plugins' / 'cache']

SCAN_ROOTS = scan_roots()

def parse_skill(path):
    text = path.read_text(errors='ignore')
    front = {}
    if text.startswith('---'):
        parts = text.split('---', 2)
        if len(parts) > 1:
            for line in parts[1].splitlines():
                if ':' in line:
                    k, v = line.split(':', 1)
                    front[k.strip()] = v.strip().strip('"')
    rel = str(path.parent).replace(str(HOME), '~', 1)
    urls = re.findall(r'https?://[^\s)\]>]+', text)
    source_url = next((u.rstrip('.,') for u in urls if 'github.com' in u or 'gitlab.com' in u), '')
    name = front.get('name') or path.parent.name
    description = front.get('description') or '本地可用的 Codex 技能模块'
    return {
        'id': str(path), 'name': name, 'description': description,
        'path': rel, 'sourceUrl': source_url, 'sourceLabel': 'GitHub / package source' if source_url else '本地技能包',
        'updated': path.stat().st_mtime, 'content': text[:18000],
        'group': 'plugin' if '/plugins/' in str(path) else ('codex' if '/.codex/' in str(path) else 'agents'),
    }

def get_skills():
    roots = scan_roots()
    found = []
    for root in roots:
        if root.exists():
            for path in root.rglob('SKILL.md'):
                try: found.append(parse_skill(path))
                except OSError: pass
    unique = {x['name']: x for x in found}
    return sorted(unique.values(), key=lambda x: x['name'].lower())

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/api/skills':
            roots = scan_roots()
            body = json.dumps({'skills': get_skills(), 'roots': [str(x).replace(str(HOME), '~', 1) for x in roots]}, ensure_ascii=False).encode()
            self.send_response(200); self.send_header('Content-Type', 'application/json; charset=utf-8'); self.send_header('Content-Length', str(len(body))); self.end_headers(); self.wfile.write(body); return
        super().do_GET()
    def log_message(self, *_): pass

if __name__ == '__main__':
    host = os.environ.get('SKILLS_HUB_HOST', '127.0.0.1')
    port = int(os.environ.get('SKILLS_HUB_PORT', '4173'))
    os.chdir(ROOT)
    print(f'Skills Hub → http://{host}:{port}')
    ThreadingHTTPServer((host, port), Handler).serve_forever()
