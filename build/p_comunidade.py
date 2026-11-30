from lib import *
S = "/assets/img/site/"

def build():
    P = {}
    G = f"{CATIVA}/group/{GROUP_GERAL}"
    b = hero("4.1 · Comunidade", "A força que continua depois da <em>experiência</em>.", "A Comunidade Iron reúne quem já viveu o Iron Week e quem está se preparando para viver. Vínculos, linguagem comum, perguntas, aprendizados e ferramentas que permanecem depois de cada edição.", S+"grupo-feminino.webp", ["Comunidade geral","Uma comunidade por edição","Iron 365"], btn("Abra aqui: ativar meus acessos", grp("abra")))
    b += section(split("Por que existe", "Sozinhos vamos rápido. Juntos vamos <em>longe</em>.", "<p class='lead'>O que foi despertado no Oceanomare precisa ser mantido vivo, e a melhor forma de fazer isso é junto. Aquilo que explicamos aos outros se torna parte de nós: ensinar é praticar.</p><p class='muted' style='margin-top:14px'>A comunidade promove conexão, pertencimento e continuidade, mas não substitui a responsabilidade individual.</p>", S+"temazcal-4.webp"))
    b += section(head("Como está organizada", "Uma casa comum e um espaço para <em>cada edição</em>.") + cards([
        {"icon":"spark","k":"Iniciação","h":"Abra aqui","p":"O primeiro passo: identificar a edição que você viveu e ativar seus acessos.","href":grp("abra")},
        {"icon":"book","k":"Base","h":"Comece por aqui","p":"Apresente-se, conheça as regras e a cultura da comunidade e as redes oficiais.","href":grp("comece")},
        {"icon":"people","k":"Interações","h":"A comunidade geral","p":"Feed e chat que reúnem todas as pessoas que viveram o Iron Week, de todas as edições.","href":G},
        {"icon":"calendar","k":"Veteranos","h":"A sua turma","p":"Um espaço para cada edição: Embaixadores (Imersão Inaugural), Veteranos 2025 e Veteranos 2026.","href":"/comunidade/como-entrar/"},
        {"icon":"leaf","k":"Oceanomare","h":"O habitat do método","p":"Conteúdos sobre o espaço, a natureza, o recovery e a gastronomia.","href":sc("oceano")},
        {"icon":"compass","k":"Iron 365","h":"A prática contínua","p":"Tema do mês, ritual semanal e práticas diárias para manter o método vivo.","href":sc("iron365")}]), "ink2")
    b += section(head("Próximos passos", "Três caminhos para <em>participar</em>.") + cards([
        {"img":S+"varie-2.webp","k":"4.2","h":"Como entrar","p":"Apresente-se e entre na comunidade da sua edição.","href":"/comunidade/como-entrar/"},
        {"img":S+"octogono.webp","k":"4.3","h":"Ativações","p":"Os rituais que mantêm a comunidade viva o ano todo.","href":"/comunidade/ativacoes/"},
        {"img":S+"varie-3.webp","k":"4.4","h":"Convivência","p":"As diretrizes que cuidam do espaço de todos.","href":"/comunidade/convivencia/"}]))
    b += bridge("8 · Edições", "Reviva a sua edição: same days, aftermovies e fotos de cada turma.", "Abrir o arquivo das edições", "/edicoes/", S+"horizon.webp")
    b += section(quote("O verdadeiro legado não é o que deixamos, mas o que acendemos nos outros.", "Apostila Iron Week · A Comunidade e o Legado"), "forest")
    b += cta("Ainda não viveu o Iron Week? <em>Comece em 2027</em>.", "Viva a imersão e entre para a comunidade da sua edição.", "4.1 Comunidade", S+"horizon.webp", ("Próximas datas","/proximas-datas/"))
    P["comunidade"] = page("comunidade","Comunidade Iron","A Comunidade Iron: comunidade geral e uma comunidade para cada edição do Iron Week.",b,"comunidade","4.1 Comunidade",S+"grupo-feminino.webp")

    b = hero("4.2 · Comunidade", "Apresente-se e encontre a sua <em>turma</em>.", "Em poucos passos, você entra na comunidade geral e na comunidade da edição que viveu.", S+"varie-2.webp", short=True)
    b += section(steps([("Abra aqui: identifique a sua edição","No espaço Iniciação pendente, informe o mês, o ano e o tipo da edição que você viveu (por exemplo: Março 2026 · Feminina) e ative seus acessos."),
        ("Complete o seu perfil","Foto, nome e cidade ajudam a reconhecer quem esteve com você no Oceanomare."),
        ("Apresente-se","Use o modelo abaixo no grupo Apresente-se. A apresentação é o primeiro depósito na conta corrente emocional da comunidade."),
        ("Entre na comunidade da sua edição","A equipe Iron Week confirma a sua participação e libera o espaço da sua turma em Veteranos 2025, Veteranos 2026 ou Embaixadores."),
        ("Participe da comunidade geral e do Iron 365","Interaja no feed e no chat gerais e acompanhe o tema do mês.")]))
    b += section('<div class="split"><div><p class="tag rv"><i></i>Modelo de apresentação</p><h2 class="words">Copie, complete e <em>publique</em>.</h2><p class="lead rv d2">Cinco linhas são suficientes. O importante é a verdade, não o tamanho.</p></div><div class="card oct rv" style="font-size:16px;line-height:1.9"><p><b>Nome e cidade:</b> …</p><p><b>Minha edição:</b> mês, ano e tipo</p><p><b>Uma palavra que define o que vivi:</b> …</p><p><b>O que levei para a minha rotina:</b> …</p><p><b>O que busco na comunidade:</b> …</p></div></div>', "paper")
    b += section(f'<div class="btns rv">{btn("Abra aqui: ativar meus acessos", grp("abra"))}{btn("Apresente-se", grp("apresente"), "ghost")}{btn("Falar com a equipe", wa("4.2 Comunidade","Olá! Vim pela Comunidade Iron Week e quero entrar na comunidade da minha edição."), "ghost", WA_ICON, True)}</div>')
    b += nexts([("4.3","Ativações","/comunidade/ativacoes/",S+"octogono.webp"),("4.4","Convivência","/comunidade/convivencia/",S+"varie-3.webp"),("Edições","O arquivo das edições",sc("edicoes"),S+"grupo-feminino.webp")])
    P["comunidade/como-entrar"] = page("comunidade/como-entrar","Como entrar na comunidade","Passo a passo para se apresentar e entrar na comunidade da sua edição do Iron Week.",b,"comunidade","4.2 Comunidade · Como entrar",S+"varie-2.webp", sticky=False)

    b = hero("4.3 · Comunidade", "Rituais que mantêm a comunidade <em>viva</em>.", "Ativações simples, recorrentes e conectadas ao Método Iron. Cada uma é um convite, nunca uma obrigação.", S+"octogono.webp", short=True)
    b += section(cards([
        {"icon":"compass","k":"Todo mês","h":"Tema do mês","p":"Um tema do Método Iron e uma ferramenta, com reflexão prática para a comunidade. Calendário no Iron 365."},
        {"icon":"calendar","k":"Toda segunda","h":"Compromisso da semana","p":"Cada pessoa compartilha um único compromisso concreto para a semana. Na sexta, conta como foi."},
        {"icon":"sun","k":"Todo domingo","h":"Ritual semanal","p":"As quatro perguntas do ritual semanal para fechar a semana com intenção."},
        {"icon":"chat","k":"Relatos","h":"O retorno do herói","p":"Histórias da volta para casa: o que mudou, o que foi difícil, o que permaneceu."},
        {"icon":"spark","k":"Aniversário da edição","h":"Um ano depois","p":"No mês da sua edição, a turma revisita o que viveu e o que construiu desde então."},
        {"icon":"people","k":"Encontros","h":"Presenciais ou online","p":"Encontros periódicos para revisitar os conceitos e fortalecer o movimento. Datas divulgadas na comunidade."}], 3))
    b += section(split("Ensinar para consolidar", "Quem compartilha o que viveu <em>pratica duas vezes</em>.", "<p class='lead'>Quando verbalizamos um conceito, reorganizamos nossos pensamentos. Quando transmitimos o que vivemos, solidificamos o aprendizado.</p>", S+"horizon.webp", extra=f'<div class="btns rv d3">{btn("Ver o calendário do Iron 365","/iron-365/ciclo-anual/","ghost")}</div>'), "paper")
    b += nexts([("4.2","Como entrar","/comunidade/como-entrar/",S+"varie-2.webp"),("4.4","Convivência","/comunidade/convivencia/",S+"varie-3.webp"),("7.1","Iron 365",sc("iron365"),S+"flavio-3.webp")])
    P["comunidade/ativacoes"] = page("comunidade/ativacoes","Ativações da comunidade","Os rituais da Comunidade Iron: tema do mês, compromisso da semana, relatos e encontros.",b,"comunidade","4.3 Comunidade · Ativações",S+"octogono.webp", sticky=False)

    b = hero("4.4 · Comunidade", "Um espaço cuidado por <em>todos</em>.", "As diretrizes de convivência da Comunidade Iron nascem das Palavras Íntegras: antes de publicar, a mensagem passa pelos seis filtros.", S+"varie-3.webp", short=True)
    b += section(cards([
        {"k":"01","h":"Honestidade","p":"Compartilhe a sua experiência real, sem máscaras e sem teatralidade."},
        {"k":"02","h":"Lealdade","p":"Proteja quem não está presente. O que é partilhado na turma fica na turma."},
        {"k":"03","h":"Verdade","p":"Fale a partir do que viveu, não para vencer discussões."},
        {"k":"04","h":"Utilidade","p":"Publique o que ajuda alguém a crescer. Evite propaganda e correntes."},
        {"k":"05","h":"Gentileza","p":"Discorde sem ferir. Corrija sem humilhar."},
        {"k":"06","h":"Paz","p":"Política, religião e temas polêmicos ficam fora do espaço comum. O foco é o desenvolvimento pessoal."}], 3))
    b += section(split("Cuidado e responsabilidade", "A comunidade não substitui a <em>responsabilidade individual</em>.", checks(["Conteúdos de terceiros só com autorização","Fotos de participantes só com consentimento","Nenhuma promessa de resultado ou orientação médica","A equipe Iron Week modera o espaço para manter o propósito"]), S+"temazcal-2.webp", rev=True), "paper")
    b += section(f'<div class="btns rv">{btn("Regras e Cultura da comunidade", grp("regras"))}</div>')
    b += nexts([("4.2","Como entrar","/comunidade/como-entrar/",S+"varie-2.webp"),("4.3","Ativações","/comunidade/ativacoes/",S+"octogono.webp"),("6.5","Palavras Íntegras","/ferramentas/palavras-integras/",S+"varie-3.webp")])
    P["comunidade/convivencia"] = page("comunidade/convivencia","Convivência","As diretrizes de convivência da Comunidade Iron, inspiradas nas Palavras Íntegras.",b,"comunidade","4.4 Comunidade · Convivência",S+"varie-3.webp", sticky=False)
    return P
