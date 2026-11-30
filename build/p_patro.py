from lib import *
S = "/assets/img/site/"; PT = "/assets/img/patrocinadores/"

SP = [  # slug, num, nome, logo, site, quem é, no Iron Week, vídeos, imagem
 ("jump-over","9.1","Jump Over",PT+"jump.png","https://www.jumpover.com.br/",
  "Marca de roupas, suplementos e acessórios fitness e de CrossFit para atletas de todos os níveis, com foco em treinos intensos e qualidade.",
  "Presente nas edições do Iron Week, a Jump Over acompanha os treinos funcionais e de CrossFit no Octógono, onde o movimento é tratado como linguagem de autodomínio.",
  [("1TzUqy6I4bgj9IyFk0ELkU6mhh8yLVLFv","Jump Over no Iron Week",True),("16hqEoyau6CQkBPijtTl6grQzkqWHe0f2","Ativação na edição",True)], S+"flavio-5.webp"),
 ("essential-nutrition","9.2","Essential Nutrition",PT+"essential.png","https://www.essentialnutrition.com.br/",
  "Marca de nutrição, saúde e bem-estar, com produtos para potencializar a performance e o cuidado com o corpo.",
  "No Iron Week, a nutrição faz parte da recuperação. A Essential Nutrition está presente nas edições, acompanhando a intensidade dos treinos e o cuidado com o corpo.",
  [("1SXLqqHHvCmtNk_SPd2Fj4Ic6VEv4_GJz","Essential Nutrition no Iron Week",True)], S+"alimentacao-1.webp"),
 ("zoho","9.3","Zoho",None,"https://www.zoho.com/pt-br/",
  "Plataforma de tecnologia com softwares de gestão para empresas, usada por mais de 150 milhões de pessoas no mundo.",
  "Parceira do Iron Week, a Zoho apoia a organização por trás da experiência: tecnologia a serviço de quem precisa de tempo e foco para o que é importante.",
  [], S+"vetrine-4.webp"),
 ("webev","9.4","WeBev · Puro Verde",PT+"webev.png","https://webev.com.br/",
  "Empresa de bebidas funcionais por trás das marcas Puro Verde, Amaz e High Hard Kombucha, com kombuchas e energético natural.",
  "A Puro Verde está presente no Iron Week com bebidas funcionais que acompanham a hidratação e a recuperação ao longo dos dias.",
  [("1szYfj5w9fWx21ZnMum-ObuUPEevhK6h3","Puro Verde no Iron Week",True)], S+"food.webp"),
 ("decathlon","9.5","Decathlon",PT+"decathlon.png","https://www.decathlon.com.br/",
  "Uma das maiores redes de artigos esportivos do mundo, com produtos para fitness, corrida, trilha, natação, camping e muitas outras modalidades.",
  "A Decathlon acompanha o Iron Week nas atividades ao ar livre e nos treinos, conectando esporte, natureza e movimento.",
  [("1BuCo6RAEftI-VPQ9WtjDz8qQ1MlrWbzC","Decathlon no Iron Week",True)], S+"horizon.webp"),
]

def logo_html(logo, nome):
    if logo: return f'<img src="{logo}" alt="{E(nome)}" style="max-height:110px;width:auto;max-width:80%" loading="lazy">'
    return f'<span class="oct-font" style="font-size:64px;letter-spacing:.06em">{E(nome.upper())}</span>'

def build():
    P = {}
    for i,(slug,num,nome,logo,site,quem,noiron,vids,im) in enumerate(SP):
        b = hero(f"{num} · Patrocinadores", f"{E(nome)}", quem, im, ["Parceria Iron Week"], short=True)
        b += section(f'<div class="split"><div class="card oct" style="display:grid;place-items:center;min-height:320px;background:var(--forest)">{logo_html(logo,nome)}</div><div><p class="tag rv"><i></i>No Iron Week</p><h2 class="words" style="margin-bottom:18px">Uma parceria com <em>propósito</em>.</h2><p class="lead rv d2">{E(noiron)}</p><div class="btns rv d3">{btn("Conhecer a marca", site, "ghost", ARROW, True)}</div></div></div>')
        if vids:
            b += section(head("Em vídeo", f"{E(nome)} na <em>experiência</em>.") + f'<div style="display:grid;grid-template-columns:repeat({len(vids)},minmax(0,340px));gap:16px">' + "".join(video(v,l,vertical=vt) for v,l,vt in vids) + '</div>', "ink2")
        others = [SP[(i+1)%len(SP)], SP[(i+2)%len(SP)]]
        b += nexts([(o[1], o[2], f"/patrocinadores/{o[0]}/", o[8]) for o in others] + [("Comunidade","Voltar à Comunidade Iron",sc("home"),S+"grupo-feminino.webp")], "Outros parceiros")
        b += cta("Viva a experiência que essas marcas <em>apoiam</em>.", "Escolha sua edição do Iron Week 2027.", f"{num} Patrocinadores · {nome}", im)
        P[f"patrocinadores/{slug}"] = page(f"patrocinadores/{slug}", nome, f"{nome}, parceira do Iron Week.", b, "patrocinadores", f"{num} Patrocinadores · {nome}", im)
    return P
