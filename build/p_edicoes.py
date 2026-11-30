from lib import *
import json, os
S = "/assets/img/site/"; EDI = "/assets/img/edicoes/"
SEL = json.load(open("/home/claude/ref/edicoes_sel.json"))
DRIVE = "https://drive.google.com/drive/folders/"
SKIP = {"3Mai2025F": [3,4,5,6,7,8,9], "7Out2025M": [1], "8Out2025F": [1,2,3], "12Jun2026Mi": [1]}

# chave, ano, rótulo, título, quando, tipo, pasta drive, vídeos (id, rótulo, vertical), fotos extras
EDS = [
 ("1Dez2024M","2024","Edição piloto","Dezembro masculino","Dezembro de 2024","Masculina","146C5WJsRiAZpooziPzjvoZ4b4yfc1MUH",[("1H3_qz0Xqhn7K0bdOF8cuGnZAefgmLusF","Same day",False),("1BYizHr0Xy9sTXDJ32yjULxekiPSZ4Ner","Iron Week · edição piloto",False)],[]),
 ("P_Mar2025F","2025","Piloto feminino","Março feminino","Março de 2025","Feminina","1QtqjOAVowna-L8NJJadQcG_Z1uiJ1Zcd",[],[S+"grupo-feminino.webp",S+"muaythai-2.webp",S+"temazcal-2.webp"]),
 ("2Mar2025M","2025","2ª edição","Março masculino","Março de 2025","Masculina","1oXDYOYq3-UpbXfNcrYl8u3awu5JeH3e2",[("1ctKTAN9chMzAtmLbjM5znNv_PhHxymIr","Same day",False)],[]),
 ("3Mai2025F","2025","3ª edição","Maio feminino","Maio de 2025","Feminina","135Nx68j9UR82U7D2xCWmkFJPZSKgtrsO",[("1UeDfu2pT1TmdCtEU7lFLEJZnHF82UuYb","Same day",False),("1r7YX9NNJo23SILHeGwu9LBxLFPY8bz5i","Reels · dia 1",True)],[S+"muaythai-3.webp",S+"octogono-2.webp",S+"temazcal-3.webp"]),
 ("4Mai2025M","2025","4ª edição","Maio masculino","Maio de 2025","Masculina","1xaEPLEn9Gic8mhxdgmae7ReG60XVOs0c",[("1i4hLTOHWDcgTUmT6ytvADfOqhNjaQoy7","Reels · dia 1",True),("1jhbnqNYZttx360g9LDu8JiCfY3wwRku4","Reels · dia 3",True)],[]),
 ("5Ago2025M","2025","5ª edição","Agosto masculino","Agosto de 2025","Masculina","1qdOmVSy5MTR6JK7lleM_CFePlINpMN-1",[("1tp78mclLP2ZALDVwJBXV2YmEQk9n1dna","Reels · dia 2",True),("1ZjxnyNfjd6ot68m63-0DJ1fAPP0d6l2w","Reels · dia 3",True)],[]),
 ("6Set2025F","2025","6ª edição","Setembro feminino","Setembro de 2025","Feminina","13YWnEVtis8mG26HHtYBSGJjB4XDr1zYk",[("19H4G0b71o9G829GlIGtTFGrS9YO2DJPl","Same day",False),("1Gyd-TV7ha7gZDtjvvb117rYw7qsbRBkF","Reels · dia 4",True)],[]),
 ("7Out2025M","2025","7ª edição","Outubro masculino","Outubro de 2025","Masculina","18MiXs3uYapi9RagaXqyMYvyllDeaQyuV",[],[S+"escalada2-1.webp",S+"muaythai-5.webp"]),
 ("8Out2025F","2025","8ª edição","Outubro feminino","Outubro de 2025","Feminina","1loEUy-Oy-zmRZ038haOt0D4uvT-lzdRt",[],[S+"desafio.webp",S+"octogono-1.webp",S+"temazcal-1.webp",S+"muaythai-1.webp"]),
 ("9Mar2026F","2026","9ª edição","Março feminino","25 a 29 de março de 2026","Feminina","1wr5F_nnO3yKVBdL4QtqrPITQzi10eJAF",[("1KcYC6Rwy_M_WVlkpwW1ZLrN-0faRDkkk","Reels do dia",True)],[]),
 ("10Abr2026M","2026","10ª edição","Abril masculino","15 a 19 de abril de 2026","Masculina","14s64Nro85Qts3dNp0MxsBYk78Duab7c-",[("1teYMHpf8YoyPB6odDTSBNRhBtXujg-Ee","Aftermovie",False),("1tJ6TCWkelwNgJz4sfcwuUbam8scn8vN9","Reels · dia 2",True)],[]),
 ("11Mai2026F","2026","11ª edição","Maio feminino","6 a 10 de maio de 2026","Feminina","1J3ljZc8N4JwgVNyyxJw4MjXfZNDz5qWh",[("1Qrr5JCaml2CWUq0cU-SJ_bZNCyykvvZR","Clipe Eudaimonia",False),("1gv6C5IpeTzDFiLOKFekcAP1xK1dYh0GP","Reels · dia 1",True)],[]),
 ("12Jun2026Mi","2026","12ª edição","Junho misto","3 a 7 de junho de 2026","Mista · a primeira","1tSmfhCEYRDDlpHnbsMj3hZJGffUhCt1_",[("1GAzWc0_hPkvygG0TlBMayZYDBe2Xkj-2","Aftermovie",False),("1gaG9tBdKAWBEYS1JgHvQphuKquF--Dgh","Clipe Eudaimonia",False)],[S+"horizon.webp",S+"jump.webp",S+"octogono.webp",S+"gelo.webp"]),
 ("13Ago2026M","2026","13ª edição","Agosto masculino","Agosto de 2026","Masculina","102Ao1w_3kkQK6Qm0geOfeJ6gla5SzS6J",[("1rcUIeed8wum23XLAJfD0_JlOjuLX7yNx","Clipe da edição",False),("1PCJO4OXHSrLdr45CPUDWfpTWeFBX4GGv","Reels · dia 1",True)],[S+"rangel.webp",S+"ian.webp",S+"recovery.webp",S+"energia.webp"]),
 ("14Out2026F","2026","14ª edição","Outubro feminino","Outubro de 2026","Feminina","134rywk3c6AZg4zZn7FrunqZnNJyePbjH",[("1zlIMtBnT24mQRQHrUnMhuEd7Yl4FbEEk","Apresentação · dia 1",False)],[]),
]

def photos(k, extra):
    ps = [EDI+p for j,p in enumerate(SEL.get(k,{}).get("photos",[])) if (j+1) not in SKIP.get(k,[])]
    return (ps + extra)[:9]

def slug(k): return "edicoes/" + {"1Dez2024M":"2024-dezembro-masculina","P_Mar2025F":"2025-marco-feminina-piloto","2Mar2025M":"2025-marco-masculina","3Mai2025F":"2025-maio-feminina","4Mai2025M":"2025-maio-masculina","5Ago2025M":"2025-agosto-masculina","6Set2025F":"2025-setembro-feminina","7Out2025M":"2025-outubro-masculina","8Out2025F":"2025-outubro-feminina","9Mar2026F":"2026-marco-feminina","10Abr2026M":"2026-abril-masculina","11Mai2026F":"2026-maio-feminina","12Jun2026Mi":"2026-junho-mista","13Ago2026M":"2026-agosto-masculina","14Out2026F":"2026-outubro-feminina"}[k]

def cover(k, extra):
    p = photos(k, extra); return p[0] if p else S+"horizon.webp"

def build():
    P = {}
    for i,(k,ano,lbl,tit,quando,tipo,folder,vids,extra) in enumerate(EDS):
        ps = photos(k, extra)
        heroimg = ps[1] if len(ps) > 1 else (ps[0] if ps else S+"horizon.webp")
        b = hero(f"Edições · {ano}", f"{tit.split()[0]} <em>{' '.join(tit.split()[1:])}</em>", f"{lbl} do Iron Week · {quando}. Uma memória viva de quem escolheu sair do automático e viver três dias de corpo, mente e espírito no Oceanomare.", heroimg, [lbl, tipo, quando], short=True)
        if vids:
            vv = "".join(video(v, l, vertical=vert) for v,l,vert in vids)
            hor = [x for x in vids if not x[2]]; ver = [x for x in vids if x[2]]
            grid = ""
            if hor: grid += '<div class="vids">' + "".join(video(v,l) for v,l,_ in hor) + '</div>'
            if ver: grid += f'<div style="display:grid;grid-template-columns:repeat({len(ver)},minmax(0,320px));gap:16px;margin-top:16px">' + "".join(video(v,l,vertical=True) for v,l,_ in ver) + '</div>'
            b += section(head("Em movimento", "Reviva a <em>edição</em>.", "Same day, aftermovie e registros dos dias. Toque para assistir.") + grid)
        if ps:
            b += section(head("Em imagens", "Uma seleção de <em>momentos</em>.") + gallery(ps) + f'<div class="btns rv">{btn("Ver todas as fotos da edição", DRIVE+folder, "ghost", ARROW, True)}</div>', "ink2" if vids else "")
        b += section(split("Comunidade da edição", "Quem viveu esta edição continua <em>junto</em>.", "<p class='lead'>Cada edição tem o seu espaço na Comunidade Iron. Um lugar para manter os vínculos, compartilhar a volta para casa e seguir praticando o que foi despertado.</p>", heroimg if not ps else ps[-1], extra=f'<div class="btns rv d3">{btn("Ativar o acesso à minha edição", grp("abra"), "primary")}{btn("Comunidade Iron", sc("comunidade"), "ghost")}</div>'), "paper")
        prev_ = EDS[i-1] if i > 0 else EDS[-1]; next_ = EDS[(i+1)%len(EDS)]
        b += nexts([(prev_[2], prev_[3], "/"+slug(prev_[0])+"/", cover(prev_[0], prev_[8])), (next_[2], next_[3], "/"+slug(next_[0])+"/", cover(next_[0], next_[8])), ("2027","Próximas datas","/proximas-datas/",S+"horizon.webp")], "Outras edições")
        b += cta("A próxima história pode ser a <em>sua</em>.", "Três edições em 2027: mista, feminina e masculina.", f"Edições · {tit} {ano}", heroimg, ("Ver próximas datas","/proximas-datas/"))
        P[slug(k)] = page(slug(k), f"{tit} {ano}", f"{lbl} do Iron Week · {quando}. Same day, aftermovie e fotos da edição.", b, "edicoes", f"Edições · {tit} {ano}", heroimg)

    # página-índice do arquivo (para links internos)
    blocks = ""
    for ano in ["2026","2025","2024"]:
        eds = [e for e in EDS if e[1]==ano]
        cards_ = "".join(f'<a class="ed oct" href="/{slug(e[0])}/"><img src="{cover(e[0],e[8])}" alt="" loading="lazy"><span class="lbl">{e[2]} · {e[5]}</span><h3>{e[3]}</h3><p>{e[4]}</p></a>' for e in eds)
        blocks += section(head(f"Arquivo · {ano}", f"<em>{ano}</em>") + f'<div class="eds stagger">{cards_}</div>', "ink2" if ano=="2025" else "")
    b = hero("8 · Edições", "Histórias que <em>continuam</em>.", "A memória de todas as edições do Iron Week: da edição piloto de 2024 à primeira edição mista, em 2026. Same days, aftermovies e fotos de quem já viveu a experiência.", S+"grupo-feminino.webp", ["15 edições","2024 · 2025 · 2026"], btn("Próximas datas 2027","/proximas-datas/"))
    b += blocks
    b += bridge("4.2 · Comunidade", "Viveu uma dessas edições? Ative o acesso à comunidade da sua turma.", "Como entrar", "/comunidade/como-entrar/", S+"varie-2.webp")
    b += cta("A próxima história começa em <em>2027</em>.", "Mista em fevereiro, feminina em março e masculina em maio.", "8 Edições", S+"horizon.webp", ("Ver próximas datas","/proximas-datas/"))
    P["edicoes"] = page("edicoes","Edições","Arquivo de todas as edições do Iron Week: 2024, 2025 e 2026.",b,"edicoes","8 Edições",S+"grupo-feminino.webp")
    return P
