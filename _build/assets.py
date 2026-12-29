import re,urllib.request,os,sys
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1]; O='img'
for n,src in dict(kitchen='kitchen',floor='floor-brush',shower='shower',machine='atlantis-x-rug',hob='hob',sofa='sofa',mattress='mattress',car='car-nozzle').items():
    im=Image.open(f'{S}/new/{src}.png').convert('RGB')
    for w in (640,1200):
        c=im.copy()
        if c.width>w: c=c.resize((w,round(c.height*w/c.width)),Image.LANCZOS)
        c.save(f'{O}/{n}-{w}.webp',quality=76,method=6)
css=urllib.request.urlopen(urllib.request.Request('https://fonts.googleapis.com/css2?family=Geist:wght@100..900&display=swap',headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36'})).read().decode()
u=re.findall(r'/\* latin \*/.*?url\((.*?)\)',css,re.S)[0]; open('fonts/geist.woff2','wb').write(urllib.request.urlopen(u).read())
# mark: two ridges and a line of steam
svg='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="15" fill="#061730"/><path d="M8 48 25 26l8 10 7-8 16 20z" fill="#2bb0f5"/><path d="M8 48c12-6 32-6 48 0v2H8z" fill="#fff"/><path d="M40 21c-3-3 3-5 0-9M48 23c-3-3 3-5 0-9" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>'''
open('icon.svg','w').write(svg)
