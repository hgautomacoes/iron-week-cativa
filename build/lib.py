# Componentes compartilhados das páginas Iron Week (Cativa)
import html, os, json, urllib.parse

BASE = "https://iron-week-cativa.hg-automacoes.workers.dev"
CATIVA = "https://ironweek.app.cativa.digital"
WHATS = "554884900048"
SC = {  # vitrines da Cativa
    "home": "66367527-376d-46b7-d786-08de995abc34",
    "como": "c05b42c0-41fc-4b44-a050-08de9e3ce98e",
    "oceano": "4c1f29c7-8e76-4c8b-88bb-08de9b16ac5b",
    "pessoas": "48d41736-9b24-4676-88b8-08de9b16ac5b",
    "comunidade": "712cbf66-be86-420e-e21a-08deef245edb",
    "metodo": "f2323ab2-c092-4235-7faf-08df2546ebee",
    "ferramentas": "3f095a61-dc7a-4e3b-ae11-08dedd19caec",
    "iron365": "24bb8758-c519-48d6-e219-08deef245edb",
    "edicoes": "c2023374-40a7-41a0-ae10-08dedd19caec",
    "patrocinadores": "6429b001-eb0b-48ed-a04f-08de9e3ce98e",
}
GROUP_GERAL = "e7f5034c-7c7b-4da2-d1be-08deb4603513"  # Interação Geral | Feed
GROUPS = {"abra":"2336682b-0146-4c97-2286-08df2ea263cd","novidades":"bb6771c0-5a93-4a3d-a6ef-08deaecaa070","comece":"e8a3802f-3f08-42e9-6404-08de625d5c00","apresente":"e6950432-6fbb-4f59-83f2-08de61cfd1ff","regras":"4963b5a9-55af-4597-d95b-08de6252d6e1","chat":"d97ca59c-e299-4312-5c4f-08df2ea230d6","feed":"e7f5034c-7c7b-4da2-d1be-08deb4603513"}
def grp(k): return f"{CATIVA}/group/{GROUPS[k]}"
SC_NAMES = {"home": "Início", "como": "Como funciona", "oceano": "Oceanomare", "pessoas": "Pessoas",
            "comunidade": "Comunidade", "metodo": "Método Iron", "ferramentas": "Ferramentas Iron",
            "iron365": "Iron 365", "edicoes": "Edições", "patrocinadores": "Patrocinadores"}

def sc(key):
    return f"{CATIVA}/showcase/{SC[key]}"

def wa(origem, extra=""):
    msg = f"Olá! Vim pela Comunidade Iron Week, na página {origem}, e quero garantir minha vaga no Iron Week 2027."
    if extra: msg = extra
    return f"https://wa.me/{WHATS}?text=" + urllib.parse.quote(msg)

E = html.escape
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
BACK = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 12H5M11 18l-6-6 6-6"/></svg>'
WA_ICON = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>'

ICONS = {
 "sun": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
 "body": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="4.5" r="2.2"/><path d="M5 9l7 1.5L19 9M12 10.5V15M12 15l-3.5 6M12 15l3.5 6"/></svg>',
 "mind": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M9 3a4 4 0 0 0-4 4v1a3 3 0 0 0 0 6 4 4 0 0 0 4 4h1V3zM15 3a4 4 0 0 1 4 4v1a3 3 0 0 1 0 6 4 4 0 0 1-4 4h-1V3z"/></svg>',
 "spirit": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3c2 3 5 4.5 5 9a5 5 0 0 1-10 0c0-4.5 3-6 5-9z"/><path d="M12 21v-5"/></svg>',
 "leaf": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M5 19c0-8 5-14 15-14 0 10-6 15-14 15"/><path d="M5 19l8-8"/></svg>',
 "water": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M2 15c2.5 0 2.5 2 5 2s2.5-2 5-2 2.5 2 5 2 2.5-2 5-2M2 10c2.5 0 2.5 2 5 2s2.5-2 5-2 2.5 2 5 2 2.5-2 5-2"/></svg>',
 "bed": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 18V7M3 13h18v5M21 13a3 3 0 0 0-3-3h-7v3"/><circle cx="7" cy="10.5" r="1.5"/></svg>',
 "food": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 3v8a3 3 0 0 0 3 3v7M7 3v5M10 3v8a3 3 0 0 1-3 3M17 21V3c-2 1-3 4-3 8h3"/></svg>',
 "people": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.4"/><path d="M3 20c0-3.5 2.7-6 6-6s6 2.5 6 6M15 14.5c3 0 6 1.8 6 5"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "spark": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v6M12 15v6M3 12h6M15 12h6M6 6l3 3M15 15l3 3M18 6l-3 3M9 15l-3 3"/></svg>',
 "fire": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 22c4 0 7-2.7 7-7 0-4-3-6-4-9-1 2-2 3-3 3 0-2-1-4-3-6 0 4-4 6-4 12 0 4.3 3 7 7 7z"/></svg>',
 "ice": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 2v20M4 7l16 10M20 7L4 17M9 3l3 3 3-3M9 21l3-3 3 3"/></svg>',
 "camera": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 7h3l2-3h6l2 3h3v12H4z"/><circle cx="12" cy="13" r="3.5"/></svg>',
 "shirt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M8 3l-5 3 2 5 3-1v11h8V10l3 1 2-5-5-3a4 4 0 0 1-8 0z"/></svg>',
 "car": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M5 16V11l2-5h10l2 5v5M3 16h18v3H3zM7 16v3M17 16v3"/></svg>',
 "card": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M2.5 10h19"/></svg>',
 "pix": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 2l4 4-4 4-4-4zM12 14l4 4-4 4-4-4zM2 12l4-4 4 4-4 4zM14 12l4-4 4 4-4 4z"/></svg>',
 "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6M9 13h8M9 17h8"/></svg>',
 "chat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 5h16v11H9l-5 4z"/></svg>',
 "calendar": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
 "compass": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/></svg>',
 "book": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 4h6a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H4zM20 4h-6a3 3 0 0 0-1 .2"/><path d="M20 4v14h-7"/></svg>',
 "heart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>',
}
def icon(k): return f'<div class="icon oct">{ICONS.get(k, ICONS["spark"])}</div>'

def img(path):  # caminho relativo ao /assets/img
    return f"/assets/img/{path}"

# ---------- blocos ----------
def btn(label, href, kind="primary", icon_svg=ARROW, newtab=False):
    t = ' target="_blank" rel="noopener"' if newtab else ""
    return f'<a class="btn {kind}" href="{E(href)}"{t}>{E(label)} {icon_svg}</a>'

def hero(num, title, lead, image, chips=(), buttons="", short=False):
    ch = "".join(f'<span class="chip">{E(c)}</span>' for c in chips)
    return f'''<header class="hero{' short' if short else ''}"><div class="bg"><img src="{image}" alt="" fetchpriority="high"></div>
<div class="wrap"><div class="num rv">{E(num)}</div><h1 class="words">{title}</h1><p class="lead rv d2">{lead}</p>{f'<div class="chips rv d3">{ch}</div>' if ch else ''}{f'<div class="btns rv d4">{buttons}</div>' if buttons else ''}</div></header>'''

def section(inner, cls="", sid=""):
    i = f' id="{sid}"' if sid else ""
    return f'<section class="section {cls}"{i}><div class="wrap">{inner}</div></section>'

def head(tag, title, side=""):
    return f'<div class="head"><div><p class="tag rv"><i></i>{E(tag)}</p><h2 class="words">{title}</h2></div>{f"<p class=\"rv d2\">{side}</p>" if side else ""}</div>'

def split(tag, title, body, image, rev=False, extra="", wide=False):
    return f'''<div class="split{' rev' if rev else ''}"><div><p class="tag rv"><i></i>{E(tag)}</p><h2 class="words" style="margin-bottom:20px">{title}</h2><div class="rv d2">{body}</div>{extra}</div>
<div class="media oct{' wide' if wide else ''} rv-img"><img src="{image}" alt="" loading="lazy"></div></div>'''

def cards(items, cols=3):
    out = []
    for it in items:
        ic = icon(it["icon"]) if it.get("icon") else ""
        k = f'<span class="k">{E(it["k"])}</span>' if it.get("k") else ""
        if it.get("img"):
            body = f'<div class="ph"><img src="{it["img"]}" alt="" loading="lazy"></div><div class="tx">{k}<h3>{it["h"]}</h3><p>{it["p"]}</p></div>'
            cls = "card img oct"
        else:
            body = f'{ic}{k}<h3>{it["h"]}</h3><p>{it["p"]}</p>'
            cls = "card oct"
        if it.get("href"):
            out.append(f'<a class="{cls}" href="{E(it["href"])}">{body}<span class="go">↗</span></a>')
        else:
            out.append(f'<div class="{cls}">{body}</div>')
    return f'<div class="grid g{cols} stagger">{"".join(out)}</div>'

def steps(items):
    return '<div class="steps stagger">' + "".join(f'<div class="step"><div><h4>{h}</h4><p>{p}</p></div></div>' for h, p in items) + '</div>'

def checks(items):
    return '<ul class="checks">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"

def quote(q, who):
    return f'<blockquote class="quote words">{q}</blockquote><cite class="rv d2">{E(who)}</cite>'

def stats(items):
    return '<div class="stats rv">' + "".join(f'<div class="stat"><b data-count="{n}" data-suf="{E(s)}">{n}{E(s)}</b><span>{E(l)}</span></div>' for n, s, l in items) + '</div>'

def marquee(words):
    s = "".join(f"<span>{E(w)}</span>" for w in words)
    return f'<div class="marq" aria-hidden="true"><div>{s}{s}</div></div>'

def video(drive_id, label="Assistir", poster=None, vertical=False):
    poster = poster or f"/assets/img/videos/{drive_id}.webp"
    return f'''<div class="video oct{' v916' if vertical else ''} rv" data-src="https://drive.google.com/file/d/{drive_id}/preview"><img src="{poster}" alt="" loading="lazy" onerror="this.style.display='none'"><div class="play"><i><svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg></i>{E(label)}</div></div>'''

def gallery(paths):
    return '<div class="gal stagger">' + "".join(f'<a class="oct" href="{p}"><img src="{p}" alt="" loading="lazy"></a>' for p in paths) + '</div>'

def faq(items):
    return '<div class="faq stagger">' + "".join(f'<details class="oct"><summary>{E(q)}</summary><div class="ans">{a}</div></details>' for q, a in items) + '</div>'

def bridge(kicker, text, label, href, image):
    return f'''<section class="section ink2" style="padding:56px 0"><div class="wrap"><a class="nx oct" href="{E(href)}" style="aspect-ratio:auto;min-height:220px;padding:34px"><img src="{image}" alt="" loading="lazy"><div><small>{E(kicker)}</small><b style="font-size:clamp(22px,3vw,34px);display:block;max-width:26ch">{text}</b><span class="btn ghost" style="margin-top:18px">{E(label)} {ARROW}</span></div></a></div></section>'''

def nexts(items, title="Continue explorando"):
    cards_ = "".join(f'<a class="nx oct" href="{E(h)}"><img src="{im}" alt="" loading="lazy"><div><small>{E(k)}</small><b>{E(t)}</b></div></a>' for k, t, h, im in items)
    return section(head("Próximos passos", title) + f'<div class="next stagger">{cards_}</div>', "ink2")

def cta(title, text, origem, image, secondary=None):
    sec = btn(secondary[0], secondary[1], "ghost") if secondary else ""
    return f'''<section class="cta"><div class="bg"><img src="{image}" alt="" loading="lazy"></div><div class="wrap"><p class="tag rv"><i></i>Iron Week 2027</p><h2 class="words">{title}</h2><p class="lead rv d2">{text}</p><div class="btns rv d3">{btn("Quero garantir minha vaga 2027", wa(origem), "primary", WA_ICON+ARROW, True)}{sec}</div></div></section>'''

def page(slug, title, desc, body, back_key, origem, og_image="/assets/img/site/horizon.webp", sticky=True):
    back = sc(back_key)
    bname = SC_NAMES[back_key]
    st = f'<div class="sticky">{btn("Garantir minha vaga 2027", wa(origem), "primary", WA_ICON, True)}</div>' if sticky else ""
    return f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)} · Iron Week</title><meta name="description" content="{E(desc)}"><meta name="theme-color" content="#131a16">
<meta property="og:title" content="{E(title)} · Iron Week"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="{BASE}{og_image}">
<link rel="icon" href="/assets/img/brand/symbol-white.png"><link rel="preload" href="/assets/fonts/TT_Octosquares_Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/iw.css?v=4"></head>
<body><div class="curtain"><img src="/assets/img/brand/symbol-white.png" alt=""></div><div class="progress"></div>
<nav class="bar"><a href="{back}"><img src="/assets/img/brand/logo-h-white-r.png" alt="Iron Week®"></a><a class="back" href="{back}">{BACK}<span>{E(bname)}</span></a></nav>
<main>{body}</main>
<footer class="foot"><div class="wrap"><img src="/assets/img/brand/logo-h-white-r.png" alt="Iron Week®"><span>Eco Hotel Oceanomare · Rio Vermelho · Florianópolis · SC<br>Iron Week® é marca registrada.</span><a href="{sc('home')}">Voltar para a Comunidade Iron Week ↗</a></div></footer>
{st}<script src="/assets/iw.js?v=4" defer></script></body></html>'''

def write(slug, html_):
    path = os.path.join(os.path.dirname(__file__), "..", "public", slug.strip("/"), "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(html_)
    return path
