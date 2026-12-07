# Gera capas (cards 9:16 e banners 3:2) no padrão visual das capas já existentes na Cativa
import os, subprocess, html, json, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "covers")
PUB = os.path.join(ROOT, "public")
os.makedirs(OUT, exist_ok=True)
E = html.escape
FONTS = f'''<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;800;900&family=Manrope:wght@500;600;700&display=swap" rel="stylesheet">'''
CSS = '''*{margin:0;padding:0;box-sizing:border-box}body{width:%dpx;height:%dpx;overflow:hidden;background:#000;font-family:Manrope,sans-serif;color:#fff}
.c{position:absolute;inset:0;overflow:hidden;border-radius:38px}
.c img.bg{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;object-position:%s}
.c::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,11,10,.35) 0%%,rgba(8,11,10,0) 22%%,rgba(8,11,10,.15) 42%%,rgba(8,11,10,.88) 62%%,rgba(8,11,10,.97) 100%%)}
.logo{position:absolute;z-index:2;top:64px;left:60px;height:44px}
.box{position:absolute;z-index:2;left:60px;right:60px;bottom:70px}
.num{display:flex;align-items:center;gap:22px;color:#e6c39a;font-family:Montserrat;font-weight:600;font-size:38px;margin-bottom:18px}
.num::after{content:"";width:120px;height:3px;background:#e6c39a}
h1{font-family:Montserrat;font-weight:900;text-transform:uppercase;font-size:%dpx;line-height:.95;letter-spacing:-.01em;margin-bottom:16px}
h2{font-family:Montserrat;font-weight:600;font-size:40px;line-height:1.15;margin-bottom:20px;color:#fff}
p{font-size:29px;line-height:1.38;color:#e8e6e1;margin-bottom:28px}
.chips{display:flex;flex-wrap:wrap;gap:14px;margin-bottom:34px}
.chip{border:2px solid #e6c39a;border-radius:16px;padding:12px 22px;font-family:Montserrat;font-weight:600;font-size:23px;text-transform:uppercase;letter-spacing:.02em;color:#f5ede2}
.cta{display:inline-flex;align-items:center;gap:22px;background:#e6c39a;color:#1a1714;border-radius:999px;padding:24px 46px;font-family:Montserrat;font-weight:900;font-size:32px;letter-spacing:.04em;text-transform:uppercase}
.cta svg{width:34px;height:34px}
.frame{position:absolute;inset:0;z-index:3;border:2px solid rgba(255,255,255,.22);border-radius:38px;pointer-events:none}
/* banner */
.ban .c::after{background:linear-gradient(90deg,rgba(8,11,10,.92) 0%%,rgba(8,11,10,.7) 38%%,rgba(8,11,10,.1) 70%%),linear-gradient(0deg,rgba(8,11,10,.85) 0%%,rgba(8,11,10,0) 40%%)}
.ban .c{border-radius:0}.ban .box{left:80px;right:auto;width:62%%;bottom:auto;top:80px}
.ban .num{font-size:44px;margin-bottom:22px}
.ban h1{font-size:%dpx;margin-bottom:22px}
.ban h2{font-size:42px;max-width:22ch}
.feats{position:absolute;z-index:2;left:80px;right:80px;bottom:64px;display:grid;grid-template-columns:repeat(%d,1fr)}
.feat{padding:0 18px;border-left:2px solid rgba(230,195,154,.45);text-align:center}
.feat:first-child{border-left:0}
.feat svg{width:58px;height:58px;color:#e6c39a;margin-bottom:12px}
.feat b{display:block;font-family:Montserrat;font-weight:800;font-size:25px;line-height:1.15}
.feat span{display:block;font-size:21px;color:#d9d5cd;margin-top:6px;line-height:1.25}
.ban .logo{left:auto;right:70px;top:60px;height:40px}
'''
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

def icon_svg(k):
    sys.path.insert(0, os.path.dirname(__file__))
    from lib import ICONS
    return ICONS.get(k, ICONS["spark"])

def card(name, num, title, sub, body, chips, cta, image, pos="center", size=(900,1600), title_px=None):
    w, h = size
    ml = max(len(x) for x in title.split("\n")); tp = title_px or int(min(128, 770/(ml*0.76)))
    ch = "".join(f'<span class="chip">{E(c)}</span>' for c in chips)
    t = "<br>".join(E(x) for x in title.split("\n"))
    doc = f'''<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{CSS % (w,h,pos,tp,120,4)}</style></head><body>
<div class="c"><img class="bg" src="file://{PUB}{image}"></div><img class="logo" src="file://{PUB}/assets/img/brand/logo-h-white-r.png">
<div class="box"><div class="num">{E(num)}</div><h1>{t}</h1><h2>{E(sub)}</h2>{f"<p>{E(body)}</p>" if body else ""}{f'<div class="chips">{ch}</div>' if ch else ""}{f'<span class="cta">{E(cta)} {ARROW}</span>' if cta else ""}</div><div class="frame"></div></body></html>'''
    return render(name, doc, w, h)

def banner(name, num, title, sub, feats, image, pos="center", size=(1500,1000)):
    w, h = size
    t = "<br>".join(E(x) for x in title.split("\n"))
    fs = "".join(f'<div class="feat">{icon_svg(ic)}<b>{E(a)}</b><span>{E(b)}</span></div>' for ic,a,b in feats)
    ml = max(len(x) for x in title.split("\n")); tp = int(min(150, 860/(ml*0.76)))
    doc = f'''<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{CSS % (w,h,pos,100,tp,len(feats))}</style></head><body class="ban">
<div class="c"><img class="bg" src="file://{PUB}{image}"></div><img class="logo" src="file://{PUB}/assets/img/brand/logo-h-white-r.png">
<div class="box"><div class="num">{E(num)}</div><h1>{t}</h1><h2>{E(sub)}</h2></div><div class="feats">{fs}</div></body></html>'''
    return render(name, doc, w, h)

def render(name, doc, w, h):
    src = os.path.join(OUT, name + ".html"); png = os.path.join(OUT, name + ".png")
    open(src, "w").write(doc)
    subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--allow-file-access-from-files",
                    f"--window-size={w},{h}","--virtual-time-budget=4000",f"--screenshot={png}","file://"+src], capture_output=True)
    from PIL import Image
    im = Image.open(png).convert("RGB"); jpg = os.path.join(OUT, name + ".jpg"); im.save(jpg, quality=88); os.remove(png); os.remove(src)
    return jpg
