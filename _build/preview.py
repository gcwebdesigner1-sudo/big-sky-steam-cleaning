"""Makes a copy that works at gcwebdesigner1-sudo.github.io/big-sky-steam-cleaning/. Usage: python _build/preview.py OUTDIR"""
import os,re,shutil,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O=sys.argv[1]; B='/big-sky-steam-cleaning'
shutil.copytree(R,O,ignore=shutil.ignore_patterns('.git','_build','README.md','CNAME*','.gitignore','sitemap.xml','robots.txt'))
for d,_,fs in os.walk(O):
    for f in fs:
        if not f.endswith(('.html','.css','.js')): continue
        p=os.path.join(d,f); s=open(p,encoding='utf8').read()
        if f.endswith('.html'):
            assert 'noindex' in s, p
            s=re.sub(r'(href|src|srcset)="/(?!/)',rf'\1="{B}/',s); s=re.sub(r', /img/',f', {B}/img/',s)
        elif f.endswith('.css'): s=s.replace('url(/',f'url({B}/')
        else: s=s.replace('"/contact/"',f'"{B}/contact/"')
        open(p,'w',encoding='utf8',newline='\n').write(s)
