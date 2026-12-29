"""Checks every page. Needs: python -m http.server 8822 running in the site folder."""
import os,re,json,html,asyncio,sys
from playwright.async_api import async_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); U='http://localhost:8822'; S=sys.argv[1] if len(sys.argv)>1 else '.'
P=[os.path.relpath(os.path.join(d,'index.html'),R).replace('\\','/') for d,_,f in os.walk(R) if 'index.html' in f]+['404.html']
bad=[];T=set();D=set()
for p in P:
    s=open(f'{R}/{p}',encoding='utf8').read(); t=html.unescape(re.search('<title>(.*?)</title>',s)[1]); d=html.unescape(re.search('name="description" content="(.*?)"',s)[1])
    if len(t)>62: bad.append((p,'title',len(t)))
    if not 18<=len(d)<=165: bad.append((p,'desc',len(d)))
    if t in T or d in D: bad.append((p,'duplicate meta'))
    T.add(t);D.add(d)
    if len(re.findall('<h1',s))!=1: bad.append((p,'h1'))
    for j in re.findall(r'ld\+json">(.*?)</script>',s): json.loads(j)
    if 'alt=""' in s: bad.append((p,'empty alt'))
    ids=re.findall(r'\sid="([^"]+)"',s)
    if len(ids)!=len(set(ids)): bad.append((p,'dup id'))
    for h in set(re.findall(r'(?:href|src)="(/[^"]*)"',s))|{x.split()[0] for y in re.findall('srcset="(.*?)"',s) for x in y.split(', ')}:
        f=h.split('?')[0].split('#')[0]; f=R+f+('index.html' if f.endswith('/') else '')
        if not os.path.exists(f): bad.append((p,'missing',h))
print(len(P),'pages, static problems:',bad)
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(channel='chrome')
        lim=asyncio.Semaphore(6)
        async def pg(p,w):
          async with lim:
            c=await b.new_context(viewport={'width':w,'height':800}); g=await c.new_page(); er=[]
            g.on('console',lambda m: er.append(m.text) if m.type=='error' else None); g.on('pageerror',lambda e: er.append(str(e))); g.on('response',lambda r: er.append((r.status,r.url)) if r.status>=400 else None)
            await g.goto(U+'/'+p.replace('index.html',''),wait_until='load')
            r=await g.evaluate("()=>({o:document.documentElement.scrollWidth-innerWidth,small:[...document.querySelectorAll('a,button,input,select,summary')].filter(e=>{const r=e.getBoundingClientRect(),i=getComputedStyle(e).display==='inline';return r.width&&!i&&(r.height<34)&&!e.closest('.foot')&&!e.closest('.hp')}).map(e=>e.textContent.trim().slice(0,30)+Math.round(e.getBoundingClientRect().height))})")
            if r['o']>0 or er or r['small']: print(p,w,r,er)
            await c.close()
        await asyncio.gather(*[pg(p,w) for p in P for w in (320,390,820,1366)])
        c=await b.new_context(viewport={'width':1280,'height':800}); g=await c.new_page(); await g.goto(U+'/')
        top=await g.evaluate("document.querySelector('.clear').offsetTop"); f=[]
        for i,y in enumerate((top-250,top+250,top+650,top-250)):
            await g.evaluate(f"scrollTo({{top:{y},behavior:'instant'}})"); await g.wait_for_timeout(250); f.append(await g.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--fog')"))
            if i<3: await g.screenshot(path=f'{S}/fog{i}.png')
        print('fog in, mid, out, back up:',f)
        c=await b.new_context(viewport={'width':390,'height':800}); m=await c.new_page(); await m.goto(U+'/'); await m.screenshot(path=f'{S}/m0.png'); await m.click('.burger'); await m.wait_for_timeout(400); await m.screenshot(path=f'{S}/m1.png'); await m.keyboard.press('Escape'); print('menu closes:',await m.evaluate("document.getElementById('menu').hidden"))
        for ok in (True,False):   # nothing is really sent: the form service is faked here
            await m.unroute_all(); 
            async def h(r): await r.fulfill(status=200 if ok else 500,headers={'access-control-allow-origin':'*'},content_type='application/json',body='{"success":"%s"}'%str(ok).lower())
            await m.route('**/formsubmit.co/**',h)
            for n,v in (('name','Test'),('phone','4065550100'),('town','Test')): await m.fill(f'#quote [name={n}]',v)
            await m.click('#quote button'); await m.wait_for_timeout(500); print('form',ok,'->',await m.inner_text('.form-msg'))
        await m.locator('#quote').screenshot(path=f'{S}/m2.png')
        c=await b.new_context(reduced_motion='reduce'); r=await c.new_page(); await r.goto(U+'/'); print('reduced motion fog:',await r.evaluate("getComputedStyle(document.querySelector('.fog')).opacity"))
        await b.close()
asyncio.run(main())
