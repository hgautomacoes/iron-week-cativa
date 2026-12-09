# Card 1.10 Iron Corporate no mesmo padrão do card 1.9 Patrocinadores (1024x1536)
import subprocess,os
from PIL import Image
PUB='/home/claude/iron-week-cativa/public'
ICO={'clock':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
'ig':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
'lead':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 20h16M7 16V9m5 7V5m5 11v-4"/></svg>',
'team':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 19c0-3 3-5 6-5s6 2 6 5M15 14c3 0 6 1.5 6 4.5"/></svg>'}
chips=[('clock','EM BREVE'),('lead','LIDERANÇA'),('team','EQUIPES'),('ig','INSTAGRAM')]
ch=''.join(f'<div class="chip"><i>{ICO[a]}</i><span>{b}</span></div>' for a,b in chips)
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700&family=Saira:wght@800;900&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1024px;height:1536px;overflow:hidden;background:#0d110f;font-family:Manrope,sans-serif;color:#fff;position:relative}}
.bg{{position:absolute;left:0;top:0;width:100%;height:1140px;object-fit:cover;object-position:50% 12%}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(13,17,15,.55) 0%,rgba(13,17,15,0) 16%,rgba(13,17,15,0) 40%,rgba(13,17,15,.75) 62%,#0d110f 74%)}}
.logo{{position:absolute;left:70px;top:82px;height:46px}}
.box{{position:absolute;left:70px;right:70px;bottom:84px}}
.num{{display:flex;align-items:center;gap:26px;font-weight:500;font-size:40px;color:#d9d6cf}}
.num::after{{content:"";width:250px;height:2px;background:#d9d6cf;opacity:.8}}
h1{{font-family:Saira;font-weight:900;font-size:100px;line-height:.92;white-space:nowrap;letter-spacing:-.005em;margin:34px 0 26px;text-transform:uppercase}}
h2{{font-weight:500;font-size:47px;line-height:1.22;color:#f2f0ec}}
.chips{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:62px}}
.chip{{border:2px solid rgba(214,196,160,.7);border-radius:22px;height:96px;display:flex;align-items:center;gap:14px;padding:0 16px}}
.chip i{{flex:none;width:54px;height:54px;border-radius:50%;border:1.6px solid rgba(214,196,160,.7);display:grid;place-items:center;color:#e4d3b0}}
.chip i svg{{width:28px;height:28px}}
.chip span{{font-weight:600;font-size:18px;letter-spacing:.02em;white-space:nowrap}}
</style></head><body><img class="bg" src="file://{PUB}/assets/img/site/andrea-palestra.jpg"><div class="sh"></div>
<img class="logo" src="file://{PUB}/assets/img/brand/logo-h-white-r.png">
<div class="box"><div class="num">1.10</div><h1>Iron Corporate</h1><h2>Algo novo está chegando.<br>Acompanhe no Instagram.</h2><div class="chips">{ch}</div></div></body></html>'''
open('/tmp/cc.html','w').write(html)
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--window-size=1024,1536','--virtual-time-budget=5000','--screenshot=/tmp/cc.png','file:///tmp/cc.html'],capture_output=True)
Image.open('/tmp/cc.png').convert('RGB').save(PUB+'/capas/c1-10-iron-corporate.jpg',quality=90)
Image.open('/tmp/cc.png').convert('RGB').resize((512,768)).save('/tmp/cc.jpg',quality=80)
