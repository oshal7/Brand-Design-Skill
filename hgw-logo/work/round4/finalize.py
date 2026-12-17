"""Swap @@name@@ tokens for uploaded /_blob urls. Maps: round-1 map.json + round-2 map*.json."""
import json, re, os, glob, shutil
S = '/tmp/claude-0/s/658874784539/scratchpad'
M = json.load(open(f'{S}/cv/map.json'))
for f in sorted(glob.glob(f'{S}/r2/map*.json')) + sorted(glob.glob(f'{S}/r3/map*.json')) + sorted(glob.glob(f'{S}/r4/map*.json')): M.update(json.load(open(f)))
M['r2_r2_field.svg'] = M.get('r2_r2_field.png', M.get('r2_r2_field.svg'))  # >2 MB SVG, served as PNG
src, out = f'{S}/r4/build/project', f'{S}/r4/final/project'
shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
miss = set()
for fn in os.listdir(src):
    t = open(f'{src}/{fn}').read()
    def r(m):
        if m.group(1) not in M: miss.add(m.group(1)); return m.group(0)
        return '/_blob/' + M[m.group(1)]
    open(f'{out}/{fn}', 'w').write(re.sub(r'@@([^@]+)@@', r, t))
print('missing', miss, len(os.listdir(out)))
