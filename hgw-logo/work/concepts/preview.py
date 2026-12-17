import re, json, sys
S='/tmp/claude-0/s/658874784539/scratchpad/cv'
cv=json.load(open(f'{S}/build/project/canvas.json'))
files=sys.argv[1].split(',') if len(sys.argv)>1 else cv['order']
out=''
for f in files:
    t=open(f'{S}/build/project/{f}').read()
    st=re.search(r'<style>(.*?)</style>',t,re.S).group(1)
    body=t[t.index('</helmet>')+9:t.index('</x-dc>')]
    out+=f'<style>{st}</style><div class="b">{body}</div>'
out=re.sub(r'@@([^@]+)@@',lambda m:f'file://{S}/assets/{m.group(1)}',out)
open(f'{S}/prev.html','w').write('<html><body style="margin:0;background:#888">'+out+'</body></html>')
