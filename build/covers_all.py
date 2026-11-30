import json, sys
from covers import card, banner
from lib import BASE, sc
from p_edicoes import EDS, slug as edslug, cover as edcover
from p_ferramentas import T as TOOLS
S = "/assets/img/site/"
M = {}  # vitrine -> {"banner":..., "cards":[{"name","url","cover","tags"}]}
def add(v, name, url, cov, tags):
    M.setdefault(v, {"cards": []})["cards"].append({"name": name, "url": url, "cover": cov, "tags": tags})
U = lambda p: BASE + p
only = sys.argv[1:]  # opcional: renderizar só algumas vitrines
def go(v): return not only or v in only

# 01 Como funciona — recriadas (2º lote e edição masculina)
if go("como"):
    add("como","1.2 Próximas datas",U("/proximas-datas/"),card("c1-2","1.2","Próximas\ndatas","Escolha sua edição de 2027.","Três oportunidades para viver o Iron Week em Florianópolis.",["Mista · 25–28 fev","Feminina · 18–21 mar","Masculina · 13–16 mai"],"Escolher data",S+"grupo-feminino.webp"),["datas","2027","edições","agenda"])
    add("como","1.3 Valores e pagamentos",U("/valores/"),card("c1-3","1.3","Valores e\npagamentos","Quanto antes você entra, menos investe.","2º lote vigente para as três edições de 2027, com tudo incluso e condições facilitadas.",["2º lote · R$ 4.800","Pix · 5% off","Até 6x sem juros"],"Ver condições",S+"apartamento.webp"),["valores","preço","pagamento","lote"])

# 02 Oceanomare — novo card no lugar do link comercial do hotel
if go("oceano"):
    add("oceano","2.6 O habitat do Método",U("/oceanomare/habitat/"),card("c2-6","2.6","O habitat\ndo Método","Não é hospedagem. É onde o método vive.","Mata Atlântica, silêncio, movimento, água e recovery no mesmo lugar.",["Rio Vermelho","Florianópolis"],"Conhecer",S+"oceanomare.webp"),["oceanomare","hotel","habitat","florianópolis"])

# 03 Pessoas — novo card do temazcal
if go("pessoas"):
    add("pessoas","3.7 Temazcal",U("/pessoas/temazcal/"),card("c3-7","3.7","Michelly\ne Lionel","Temazcal · sexta, 6h","Calor, escuro e respiração como preparação mental.",["Feminina e mista · Michelly","Masculina · Lionel"],"Conhecer",S+"temazcal-1.webp","center 40%"),["temazcal","professores","pessoas"])

# 04 Comunidade
if go("comunidade"):
    M.setdefault("comunidade",{"cards":[]})["banner"] = banner("b04","04","Comunidade","A força que continua depois da experiência.",[("people","Comunidade geral","Todos os participantes"),("calendar","Por edição","Sua turma"),("compass","Iron 365","Prática contínua"),("chat","Ativações","Rituais do ano todo")],S+"grupo-feminino.webp")
    add("comunidade","4.1 Comunidade Iron",U("/comunidade/"),card("c4-1","4.1","Comunidade\nIron","A força que continua.","Uma comunidade geral e um espaço para cada edição.",["Geral","Por edição"],"Entrar",S+"grupo-feminino.webp"),["comunidade","participantes"])
    add("comunidade","4.2 Como entrar",U("/comunidade/como-entrar/"),card("c4-2","4.2","Como\nentrar","Apresente-se e encontre sua turma.","Cinco passos para entrar na comunidade da sua edição.",["Perfil","Apresentação","Edição"],"Começar",S+"varie-2.webp"),["cadastro","apresentação","edição"])
    add("comunidade","4.3 Ativações",U("/comunidade/ativacoes/"),card("c4-3","4.3","Ativações","Rituais que mantêm a comunidade viva.","Tema do mês, compromisso da semana, relatos e encontros.",["Mensal","Semanal","Encontros"],"Ver rituais",S+"octogono.webp"),["ativações","encontros","desafios"])
    add("comunidade","4.4 Convivência",U("/comunidade/convivencia/"),card("c4-4","4.4","Convivência","Um espaço cuidado por todos.","As diretrizes inspiradas nas Palavras Íntegras.",["Honestidade","Gentileza","Paz"],"Ler diretrizes",S+"temazcal-2.webp"),["regras","convivência","diretrizes"])

# 05 Método Iron
if go("metodo"):
    M.setdefault("metodo",{"cards":[]})["banner"] = banner("b05","05","Método\nIron","Corpo, mente e espírito em ação: coerência entre o que se declara e o que se vive.",[("body","Corpo","Experiência concreta"),("mind","Mente","Perguntas e linguagem"),("spirit","Espírito","Presença e sentido"),("compass","Escolha","Responsabilidade individual")],S+"octogono.webp")
    for slug,num,t,sub,body,chips,im,pos,tags in [
        ("","5.1","O Método\nIron","Coerência entre o que se declara e o que se vive.","Experiência, linguagem, ferramentas e escolha.",["Tese","Princípios"],S+"octogono.webp","center",["método","filosofia"]),
        ("eudaimonia","5.2","Eudaimonia","A felicidade alcançada pela excelência.","Aristóteles, as quatro virtudes e o caminho do meio.",["Virtudes","Ikigai"],S+"horizon.webp","center",["eudaimonia","virtudes","aristóteles"]),
        ("corpo-mente-espirito","5.3","Corpo, mente\ne espírito","Três linguagens, uma pessoa.","As ações do corpo, da mente e do espírito no Iron Week.",["Corpo","Mente","Espírito"],S+"rangel.webp","center",["corpo","mente","espírito"]),
        ("estimulo-e-resposta","5.4","Estímulo e\nresposta","O espaço onde está a sua liberdade.","Viktor Frankl e a escolha de como responder.",["Frankl","Presença"],S+"ian.webp","center",["frankl","resposta","presença"]),
        ("chronos-e-kairos","5.5","Chronos e\nKairos","O tempo que passa e o que permanece.","A consciência sobre o tempo no Método Iron.",["Tempo","Presença"],S+"temazcal-4.webp","center",["tempo","kairos","chronos"]),
        ("jornada-do-heroi","5.6","Jornada\ndo herói","Partida, provação e retorno.","A vida depois do Iron Week começa na volta para casa.",["Retorno","Legado"],S+"jump.webp","center",["herói","retorno","legado"])]:
        add("metodo",f"{num} {t.replace(chr(10),' ')}",U("/metodo/"+(slug+"/" if slug else "")),card("c"+num.replace(".","-"),num,t,sub,body,chips,"Explorar",im,pos),tags)

# 06 Ferramentas
if go("ferramentas"):
    M.setdefault("ferramentas",{"cards":[]})["banner"] = banner("b06","06","Ferramentas\nIron","Instrumentos práticos para transformar percepção em escolha.",[("chat","Relações","Conta corrente emocional"),("clock","Tempo","Matriz de Eisenhower"),("mind","Autoconhecimento","Oráculo de Delfos"),("compass","Propósito","Ikigai")],S+"varie-3.webp")
    add("ferramentas","6.1 Caixa de ferramentas",U("/ferramentas/"),card("c6-1","6.1","Caixa de\nferramentas","Oito instrumentos do Método Iron.","Reflexões práticas e a apostila completa em PDF.",["8 ferramentas","Apostila"],"Abrir",S+"vetrine-3.webp"),["ferramentas","apostila","pdf"])
    titles = {"conta-corrente-emocional":"Conta\ncorrente\nemocional","matriz-de-eisenhower":"Matriz de\nEisenhower","efeito-michelangelo":"Efeito\nMichelangelo","palavras-integras":"Palavras\níntegras","oraculo-de-delfos":"Oráculo\nde Delfos","sete-dependencias":"As 7\ndependências","divide-et-impera":"Divide et\nImpera","ikigai":"Ikigai"}
    for slug,num,nome,sub,im,*_ in TOOLS:
        add("ferramentas",f"{num} {nome}",U(f"/ferramentas/{slug}/"),card("c"+num.replace(".","-"),num,titles[slug],sub,"",["Reflexão prática"],"Praticar",im),[nome.lower(),"ferramenta"])

# 07 Iron 365
if go("iron365"):
    M.setdefault("iron365",{"cards":[]})["banner"] = banner("b07","07","Iron 365","O Iron Week dura três dias. O método, 365.",[("sun","Todo dia","Cinco práticas"),("calendar","Toda semana","Ritual semanal"),("compass","Todo mês","Um tema, uma ferramenta"),("people","Sempre","Comunidade Iron")],S+"flavio-3.webp")
    for slug,num,t,sub,body,chips,im,tags in [
        ("","7.1","Iron 365","O método nos outros 362 dias.","Práticas diárias, tema do mês e ritual semanal.",["Diário","Semanal","Mensal"],S+"flavio-3.webp",["iron 365","continuidade"]),
        ("praticas-diarias","7.2","Cinco\npráticas","Para manter o guerreiro desperto.","Gratidão, corpo, respiração, nutrição e palavra.",["Todo dia"],S+"gelo-3.webp",["hábitos","rotina","práticas"]),
        ("ciclo-anual","7.3","Um ano,\ndoze temas","O calendário do Iron 365.","Um tema do Método Iron a cada mês.",["12 meses"],S+"usate-1.webp",["calendário","tema do mês"]),
        ("ritual-semanal","7.4","Ritual\nsemanal","Quatro perguntas para fechar a semana.","Quinze minutos no domingo para escolher a próxima.",["Todo domingo"],S+"escalada2-4.webp",["ritual","revisão","semana"])]:
        add("iron365",f"{num} {t.replace(chr(10),' ')}",U("/iron-365/"+(slug+"/" if slug else "")),card("c"+num.replace(".","-"),num,t,sub,body,chips,"Praticar",im),tags)

# 08 Edições
if go("edicoes"):
    M.setdefault("edicoes",{"cards":[]})["banner"] = banner("b08","08","Edições","Histórias que continuam: a memória de cada edição do Iron Week.",[("calendar","2024","Edição piloto"),("people","2025","Nove edições"),("spark","2026","Seis edições, a primeira mista"),("compass","2027","Três novas datas")],S+"grupo-feminino.webp")
    for k,ano,lbl,tit,quando,tipo,folder,vids,extra in EDS:
        im = edcover(k, extra)
        add("edicoes",f"{ano} · {tit}",U("/"+edslug(k)+"/"),card("ce-"+k,ano,tit.replace(" ","\n",1),lbl,quando,[tipo.split(" ·")[0]] + (["Vídeos"] if vids else []),"Reviver",im),["edições",ano,tipo.split(" ·")[0].lower()])
    add("edicoes","2027 · Próximas datas",U("/proximas-datas/"),card("ce-2027","2027","Próximas\ndatas","A próxima história pode ser a sua.","Mista, feminina e masculina em Florianópolis.",["Fev","Mar","Mai"],"Escolher data",S+"movement.webp"),["2027","datas"])

json.dump(M, open("/home/claude/iron-week-cativa/covers/manifest.json","w"), ensure_ascii=False, indent=1)
print({k: len(v["cards"]) for k, v in M.items()})
