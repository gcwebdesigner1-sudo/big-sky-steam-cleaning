import asyncio,os
from playwright.async_api import async_playwright
from PIL import Image
OG='''<base href="http://localhost:8822/"><style>@font-face{font-family:G;src:url(/fonts/geist.woff2);font-weight:100 900}body{margin:0;width:1200px;height:630px;font-family:G;color:#fff;background:linear-gradient(90deg,#061730 48%,rgba(6,23,48,.1) 80%),url(/img/kitchen-1200.webp) right center/auto 100%;display:grid;align-content:center;padding:0 70px;box-sizing:border-box}img{width:84px;margin-bottom:26px}h1{font-size:84px;line-height:1;letter-spacing:-.045em;margin:0 0 22px;width:640px}p{font-size:32px;margin:0;color:#c9dff0;width:560px;line-height:1.3}b{color:#2bb0f5;font-size:38px;margin-top:30px}</style><img src=/icon.svg><h1>Big Sky Steam Cleaning</h1><p>House and commercial cleaning in Montana, done with steam.</p><b>(406) 677-8967</b>'''
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome'); g=await b.new_page(viewport={'width':1200,'height':630})
        await g.goto('http://localhost:8822/thanks/'); await g.set_content(OG,wait_until='load'); await g.evaluate('document.fonts.ready'); await g.wait_for_timeout(300); await g.screenshot(path='og.png')
        await g.set_viewport_size({'width':512,'height':512}); await g.set_content('<base href="http://localhost:8822/"><style>body{margin:0;background:#061730}img{width:512px;display:block}</style><img src=/icon.svg>',wait_until='load'); await g.screenshot(path='icon-512.png'); await b.close()
asyncio.run(m())
Image.open('og.png').convert('RGB').save('og-image.jpg',quality=84); os.remove('og.png')
i=Image.open('icon-512.png').convert('RGB'); i.resize((180,180),Image.LANCZOS).save('apple-touch-icon.png'); i.save('favicon.ico',sizes=[(16,16),(32,32),(48,48)])
