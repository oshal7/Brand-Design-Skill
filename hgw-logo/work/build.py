import sys,os; sys.path.insert(0,'.')
from mk import *
os.makedirs('../final',exist_ok=True)
V,L,I,Wt=C['violet'],C['lime'],C['ink'],C['white']
variants={
 'default':      dict(sym=mark(Wt,I,V),       word=V,  note='Misty White, Lime, light photos'),
 'on-violet':    dict(sym=mark(Wt,I,L),       word=Wt, note='Electric Violet grounds'),
 'on-dark':      dict(sym=mark(Wt,I,V,V),     word=Wt, note='Charcoal, black, dark photos'),
 'mono-charcoal':dict(sym=mono(I),            word=I,  note='one-colour, light grounds'),
 'mono-white':   dict(sym=mono(Wt),           word=Wt, note='one-colour, dark grounds'),
}
for k,v in variants.items():
    open(f'../final/hgw-symbol-{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{SVB}">{v["sym"]}</svg>')
    open(f'../final/hgw-lockup-{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{LVB}">{sym_in_lockup(v["sym"])}{word(v["word"])}</svg>')
# lime-ground lockup: charcoal text reads better than violet on lime
open('../final/hgw-lockup-on-lime.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{LVB}">{sym_in_lockup(mark(Wt,I,V))}{word(I)}</svg>')
print(os.listdir('../final'))
