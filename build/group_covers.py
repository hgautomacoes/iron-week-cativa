# Capas dos grupos da Cativa (2016x672): tons claros, fotos reais, logo com ®
import subprocess, os, sys, html
from PIL import Image
PUB = "/home/claude/iron-week-cativa/public"
OUT = PUB + "/capas/grupos"
os.makedirs(OUT, exist_ok=True)
E = html.escape
S, ED = "/assets/img/site/", "/assets/img/edicoes/"

# chave, espaço (kicker), título, subtítulo, foto, posição da foto
G = [
 ("abra-aqui","Iniciação","Sua jornada\ncomeça aqui","Identifique sua edição e libere seus acessos.",ED+"3Mai2025F-6.webp","50% 40%"),
 ("novidades","Comunicados oficiais","Novidades","Avisos, anúncios e o que vem por aí no Iron Week®.",ED+"10Abr2026M-4.webp","50% 45%"),
 ("comece","Base","Comece\npor aqui","O mapa para aproveitar a comunidade desde o primeiro dia.",ED+"5Ago2025M-6.webp","50% 50%"),
 ("apresente","Base","Apresente-se","Conte quem você é e de qual edição você chegou.",ED+"7Out2025M-3.webp","50% 45%"),
 ("regras","Base","Regras\ne cultura","Os acordos que mantêm este espaço humano e seguro.",S+"octogono-1.webp","50% 40%"),
 ("redes","Base","Nossas redes","Onde o Iron Week® continua: conteúdos, bastidores e novidades.",S+"varie-1.webp","50% 40%"),
 ("chat","Interações","Interação geral\nChat","Conversas em tempo real entre quem vive o Iron.",ED+"9Mar2026F-7.webp","50% 40%"),
 ("feed","Interações","Interação geral\nFeed","Reflexões, conquistas e partilhas da comunidade.",ED+"5Ago2025M-7.webp","50% 55%"),
 ("v26-mar","Veteranos 2026","Março\nFeminina","9ª edição · 25 a 29 de março de 2026.",ED+"9Mar2026F-6.webp","50% 60%"),
 ("v26-abr","Veteranos 2026","Abril\nMasculina","10ª edição · 15 a 19 de abril de 2026.",ED+"10Abr2026M-5.webp","50% 45%"),
 ("v26-mai","Veteranos 2026","Maio\nFeminina","11ª edição · 6 a 10 de maio de 2026.",ED+"11Mai2026F-3.webp","50% 50%"),
 ("v26-jun","Veteranos 2026","Junho\nMista","12ª edição · 3 a 7 de junho de 2026.",S+"octogono-4.webp","50% 50%"),
 ("v26-ago","Veteranos 2026","Agosto\nMasculina","13ª edição · Agosto de 2026.",S+"flavio-6.webp","50% 35%"),
 ("v26-out","Veteranos 2026","Outubro\n2026","14ª edição · Outubro de 2026.",S+"octogono-2.webp","50% 40%"),
 ("v26-dez","Veteranos 2026","Dezembro\n2026","15ª edição · Dezembro de 2026.",S+"vetrine-6.webp","50% 50%"),
 ("v25-mar","Veteranos 2025","Março\nFeminina","Março de 2025 · a primeira imersão feminina.",S+"grupo-feminino.webp","50% 45%"),
 ("v25-maif","Veteranos 2025","Maio\nFeminina","3ª edição · Maio de 2025.",ED+"3Mai2025F-2.webp","50% 45%"),
 ("v25-maim","Veteranos 2025","Maio\nMasculina","4ª edição · Maio de 2025.",ED+"4Mai2025M-6.webp","50% 45%"),
 ("v25-ago","Veteranos 2025","Agosto\nMasculina","5ª edição · Agosto de 2025.",ED+"5Ago2025M-8.webp","50% 45%"),
 ("v25-set","Veteranos 2025","Setembro\nFeminina","6ª edição · Setembro de 2025.",ED+"6Set2025F-6.webp","50% 40%"),
 ("v25-outm","Veteranos 2025","Outubro\nMasculina","7ª edição · Outubro de 2025.",S+"escalada2-1.webp","50% 30%"),
 ("v25-outf","Veteranos 2025","Outubro\nFeminina","8ª edição · Outubro de 2025.",S+"muaythai-1.webp","50% 40%"),
 ("inaugural","Embaixadores","Imersão\ninaugural","Dezembro de 2024 · onde tudo começou.",ED+"1Dez2024M-7.webp","50% 55%"),
 ("oceano","Oceanomare","Conheça o\nOceanomare","O habitat do Método Iron, na Mata Atlântica de Florianópolis.",S+"oceanomare.webp","50% 50%"),
 ("ambientes","Oceanomare","Ambientes\ne natureza","Lago, mata, trilhas e espaços de movimento.",S+"quadra.webp","50% 50%"),
 ("gastronomia","Oceanomare","Gastronomia\ne cuidado","Comida de verdade, preparada para o corpo que treina.",S+"alimentacao-2.webp","50% 50%"),
 ("recovery","Oceanomare","Recovery e\nbem-estar","Pausa, massagem, gelo e calor: o método também descansa.",S+"massagem.webp","50% 40%"),
 ("networking","Veteranos","Networking","Conexões entre quem já viveu o Iron Week®.",S+"varie-3.webp","50% 50%"),
 ("fundador","Veteranos","Visão do\nfundador","Reflexões de Andrea De Socio sobre o Método Iron.","/assets/img/site/andrea-palestra.jpg","50% 30%"),
 ("antecipado","Núcleo Elite","Acesso\nantecipado","Novidades e vagas antes de todo mundo.",S+"jump.webp","50% 45%"),
 ("chave","Iron Black","Chave mestra","Conexões e conteúdos de maior profundidade.",S+"temazcal-4.webp","50% 45%"),
 ("t27-fev","Travessia 2027","Fevereiro\nMista","25 a 28 de fevereiro de 2027 · Oceanomare.",S+"defesa.webp","50% 40%"),
 ("t27-mar","Travessia 2027","Março\nFeminina","18 a 21 de março de 2027 · Oceanomare.",ED+"9Mar2026F-3.webp","50% 45%"),
 ("t27-mai","Travessia 2027","Maio\nMasculina","13 a 16 de maio de 2027 · Oceanomare.",ED+"10Abr2026M-7.webp","50% 40%"),
]

CSS = """*{margin:0;padding:0;box-sizing:border-box}
@font-face{font-family:Oct;src:url(file://%(p)s/assets/fonts/TT_Octosquares_Regular.woff2)}
@font-face{font-family:Oct;font-weight:700;src:url(file://%(p)s/assets/fonts/TT_Octosquares_Bold.woff2)}
body{width:2016px;height:672px;overflow:hidden;background:#f4f1eb;font-family:Manrope,sans-serif;position:relative}
.ph{position:absolute;top:0;right:0;width:1240px;height:672px;overflow:hidden;clip-path:polygon(150px 0,100%% 0,100%% 100%%,0 100%%)}
.ph img{width:100%%;height:100%%;object-fit:cover;object-position:%(pos)s;filter:brightness(1.07) saturate(1.04)}
.ph::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(244,241,235,.35) 0%%,rgba(244,241,235,0) 30%%)}
.edge{position:absolute;top:0;left:776px;width:150px;height:672px;background:#e7ff00;clip-path:polygon(150px 0,160px 0,10px 672px,0 672px)}
.logo{position:absolute;left:110px;top:78px;height:40px}
.col{position:absolute;left:110px;top:150px;bottom:64px;width:680px;display:flex;flex-direction:column;justify-content:center}
.kick{display:flex;align-items:center;gap:16px;font-weight:800;font-size:22px;letter-spacing:.2em;text-transform:uppercase;color:#325243;margin-bottom:22px}
.kick i{width:16px;height:16px;background:#e7ff00;outline:2px solid #325243;clip-path:polygon(30%% 0,70%% 0,100%% 30%%,100%% 70%%,70%% 100%%,30%% 100%%,0 70%%,0 30%%)}
h1{font-family:Oct;font-weight:400;font-size:%(tp)dpx;line-height:1.02;color:#24392f;text-transform:uppercase;letter-spacing:-.01em;white-space:nowrap;margin-left:-4px}
.bar{width:90px;height:4px;background:#325243;margin:30px 0 24px}
p{font-size:26px;line-height:1.4;color:#4b564e;font-weight:600;max-width:600px}
"""

def render(k, kick, title, sub, img, pos):
    lines = title.split("\n"); ml = max(len(x) for x in lines)
    tp = int(min(92, 660 / (ml * 0.74)))
    t = "<br>".join(E(x) for x in lines)
    doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Manrope:wght@600;800&display=swap" rel="stylesheet">
<style>{CSS % dict(p=PUB, pos=pos, tp=tp)}</style></head><body>
<div class="ph"><img src="file://{PUB}{img}"></div><div class="edge"></div>
<img class="logo" src="file://{PUB}/assets/img/brand/logo-dark-r.png">
<div class="col"><div class="kick"><i></i>{E(kick)}</div><h1>{t}</h1><div class="bar"></div><p>{E(sub)}</p></div></body></html>"""
    src = f"/tmp/gc_{k}.html"; png = f"/tmp/gc_{k}.png"
    open(src, "w").write(doc)
    subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--allow-file-access-from-files",
                    "--window-size=2016,672","--virtual-time-budget=5000",f"--screenshot={png}","file://"+src], capture_output=True)
    Image.open(png).convert("RGB").save(f"{OUT}/{k}.jpg", quality=88)
    os.remove(png); os.remove(src)

only = sys.argv[1:]
for g in G:
    if not only or g[0] in only: render(*g)
print("ok", len(G))
