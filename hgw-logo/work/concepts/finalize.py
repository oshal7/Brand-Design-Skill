"""Swap @@asset@@ tokens in the built boards for uploaded /_blob urls (map.json: name -> opaque id).
Rule diagrams carry SVG <text>, which the asset server strips fonts from, so they ship as PNGs."""
import json, re, glob, os
S = '/tmp/claude-0/s/658874784539/scratchpad/cv'
m = json.load(open(f'{S}/map.json'))
for k, v in {'c2_rule.svg': '20b841ab67ac5ea7d9e71f464bcb6423', 'c3_rule.svg': 'd2905ef137d0cc3f450121b90ae69246',
             'c4_rule.svg': '4c43a338f190d79fc3315b6d918866bf', 'c6_rule.svg': 'da1a713a15ff6cecd8fcafd7f2232eac',
             'c7_rule.svg': '70bd4b90f105d10450dff8549c279b0c'}.items():
    m[k] = v
out = f'{S}/final/project'; os.makedirs(out, exist_ok=True)
missing = set()
for f in glob.glob(f'{S}/build/project/*'):
    t = open(f).read()
    def sub(x):
        n = x.group(1)
        if n not in m: missing.add(n); return x.group(0)
        return f'/_blob/{m[n]}'
    t = re.sub(r'@@([^@]+)@@', sub, t)
    open(f'{out}/{os.path.basename(f)}', 'w').write(t)
print('missing', missing); print(len(glob.glob(out + '/*')), 'files')
