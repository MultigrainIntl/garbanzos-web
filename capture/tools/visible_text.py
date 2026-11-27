"""Pull readable text out of a saved GoDaddy page (skips scripts, drops repeated lines)."""
import sys, re
from html.parser import HTMLParser
BLOCK = {'h1','h2','h3','h4','h5','h6','p','li','div','br','a','span','button','label','td','th'}
class P(HTMLParser):
    def __init__(s): super().__init__(); s.out=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in ('script','style','noscript','svg','template'): s.skip+=1
        if t in BLOCK: s.out.append('\n')
        if t in ('h1','h2','h3','h4','h5','h6'): s.out.append('#'*int(t[1])+' ')
    def handle_endtag(s,t):
        if t in ('script','style','noscript','svg','template'): s.skip-=1
    def handle_data(s,d):
        if not s.skip and d.strip(): s.out.append(re.sub(r'\s+',' ',d))
def text(path):
    p=P(); p.feed(open(path,encoding='utf-8').read())
    seen=set(); lines=[]
    for ln in ''.join(p.out).split('\n'):
        ln=ln.strip()
        key=ln.lstrip('# ').strip()
        if not key or key in seen: continue
        seen.add(key); lines.append(ln)
    return '\n'.join(lines)
if __name__=='__main__':
    print(text(sys.argv[1]))
