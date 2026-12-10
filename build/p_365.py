from lib import *
S = "/assets/img/site/"
MESES = [("Janeiro","Matriz de Eisenhower","Planejar o ano pelo que é importante, não pelo que é urgente.","/ferramentas/matriz-de-eisenhower/"),
 ("Fevereiro","Conta Corrente Emocional","Depósitos de confiança nas relações que mais importam.","/ferramentas/conta-corrente-emocional/"),
 ("Março","Efeito Michelangelo","Remover um excesso por semana.","/ferramentas/efeito-michelangelo/"),
 ("Abril","Palavras Íntegras","Os seis filtros antes de falar.","/ferramentas/palavras-integras/"),
 ("Maio","Oráculo de Delfos","Conhece-te a ti mesmo: diário de autoconhecimento.","/ferramentas/oraculo-de-delfos/"),
 ("Junho","Eudaimonia","As quatro virtudes na prática.","/metodo/eudaimonia/"),
 ("Julho","As 7 dependências","Desconexão deliberada e liberdade.","/ferramentas/sete-dependencias/"),
 ("Agosto","Divide et Impera","Presença inteira em cada papel da vida.","/ferramentas/divide-et-impera/"),
 ("Setembro","Ikigai","Revisitar sentido e direção.","/ferramentas/ikigai/"),
 ("Outubro","Chronos e Kairos","Recuperar o tempo da presença.","/metodo/chronos-e-kairos/"),
 ("Novembro","Estímulo e resposta","Respirar antes de reagir.","/metodo/estimulo-e-resposta/"),
 ("Dezembro","A jornada do herói","Balanço do ano e o próximo retorno.","/metodo/jornada-do-heroi/")]

def build():
    P = {}
    N = {"": ("7.1","Iron 365",S+"flavio-3.webp"),"praticas-diarias":("7.2","Cinco práticas diárias",S+"gelo-3.webp"),"ciclo-anual":("7.3","Um ano, doze temas",S+"horizon.webp"),"ritual-semanal":("7.4","O ritual semanal",S+"varie-3.webp")}
    def nx(*ks): return nexts([(N[k][0],N[k][1],"/iron-365/"+(k+"/" if k else ""),N[k][2]) for k in ks], "Continue no Iron 365")

    b = hero("7.1 · Iron 365", "O Iron Week dura três dias. O método, <em>365</em>.", "O Iron 365 é a continuidade do Método Iron depois da imersão: práticas diárias, um tema por mês e uma comunidade para manter vivo o que foi despertado no Oceanomare.", S+"flavio-3.webp", ["Práticas diárias","Tema do mês","Ritual semanal","Comunidade"])
    b += section(split("Por que existe", "A transformação acontece na <em>volta para casa</em>.", "<p class='lead'>A imersão é o despertar. A parte mais importante vem depois: transformar experiência em hábito. Eudaimonia não se mantém com teorias, mas com ações diárias, silenciosas e consistentes.</p><p class='muted' style='margin-top:14px'>O Iron 365 organiza essa continuidade dentro da Comunidade Iron, para quem já viveu o Iron Week e para quem está se preparando para viver.</p>", S+"escalada2-4.webp"))
    b += section(head("Como funciona", "Três ritmos para manter o método <em>vivo</em>.") + cards([
        {"icon":"sun","k":"Todo dia","h":"Cinco práticas diárias","p":"Pequenas ações que sustentam corpo, mente e espírito na rotina real.","href":"/iron-365/praticas-diarias/"},
        {"icon":"calendar","k":"Toda semana","h":"Ritual semanal","p":"Quatro perguntas para revisar a semana e escolher a próxima com intenção.","href":"/iron-365/ritual-semanal/"},
        {"icon":"compass","k":"Todo mês","h":"Um tema, uma ferramenta","p":"Doze temas ao longo do ano, cada um ligado a uma ferramenta do Método.","href":"/iron-365/ciclo-anual/"}]), "ink2")
    b += section(split("A soma dos detalhes", "Gestos consistentes, não <em>discursos grandiosos</em>.", "<p class='lead'>Se queremos que a música mude, precisamos primeiro aprender a tocar de forma diferente o nosso próprio instrumento.</p>" + checks(["Gerir o tempo com intenção","Cercar-se de pessoas que elevam","Trabalhar em projetos significativos","Reduzir distrações inúteis","Recuperar a forma física","Ler mais livros","Regenerar corpo e mente"]), S+"octogono-2.webp", rev=True), "paper")
    b += section(head("Comunidade e legado", "Sozinhos vamos rápido. Juntos vamos <em>longe</em>.", "O que foi despertado no Oceanomare precisa ser mantido vivo, e a melhor forma de fazer isso é junto.") + cards([
        {"icon":"people","k":"Encontros","h":"Laboratórios de crescimento","p":"Não são palestras: cada participante traz experiência, desafios e conquistas, e o grupo transforma tudo em sabedoria coletiva."},
        {"icon":"chat","k":"Ensinar","h":"É praticar","p":"Quando verbalizamos um conceito, reorganizamos os pensamentos. Quando transmitimos o que vivemos, solidificamos o aprendizado."},
        {"icon":"spark","k":"Referência","h":"O exemplo arrasta","p":"A calma nas reações, a clareza nas decisões, o olhar mais firme. A excelência silenciosa se torna magnética."}]))
    b += section(quote("Não se trata de ser perfeito, mas de ser consciente.", "Andrea De Socio"), "forest")
    b += nx("praticas-diarias","ciclo-anual","ritual-semanal")
    b += cta("Comece o seu ano com o <em>Método Iron</em>.", "Viva a imersão em 2027 e continue a prática todos os dias com a Comunidade Iron.", "7.1 Iron 365", S+"horizon.webp", ("Entrar na Comunidade", sc("comunidade")))
    P["iron-365"] = page("iron-365","Iron 365","O Iron Week dura três dias; o método, 365. Práticas diárias, tema do mês e ritual semanal.",b,"iron365","7.1 Iron 365",S+"flavio-3.webp")

    b = hero("7.2 · Iron 365", "Cinco práticas que mantêm o guerreiro <em>desperto</em>.", "Ações simples, repetidas todos os dias. É na soma dos detalhes que uma pessoa se fortalece.", S+"gelo-3.webp", short=True)
    b += section(steps([("Acordar cedo e agradecer","O primeiro pensamento da manhã define o tom do dia. Antes do celular, três motivos de gratidão."),
        ("Cuidar do corpo","O corpo é o templo da consciência. Mover-se todos os dias, mesmo por poucos minutos, é um ato de autodomínio."),
        ("Respirar e observar","Antes de reagir, respire. Antes de julgar, observe. O espaço entre estímulo e resposta é treinado assim."),
        ("Nutrir-se bem","O que entra no corpo se transforma em energia; o que entra na mente se transforma em destino."),
        ("Cumprir a palavra","Cada promessa cumprida fortalece o caráter; cada desculpa o enfraquece. Comece pelas promessas feitas a si mesmo.")]))
    b += section('<div class="split"><div><p class="tag rv"><i></i>Reflexão prática</p><h2 class="words" style="margin-bottom:22px">Quatro perguntas para manter a <em>chama acesa</em>.</h2><p class="lead rv d2">Escreva, reflita e aja.</p></div><div>' + steps([("Pergunta 1","O que vivi no Iron Week que preciso manter vivo na rotina?"),("Pergunta 2","Quais hábitos, pessoas ou ambientes drenam a minha energia?"),("Pergunta 3","Que pequena ação mantém o espírito do Iron aceso hoje?"),("Pergunta 4","Quem na minha vida precisa ver o que aprendi, pelo exemplo?")]) + '</div></div>', "ink2")
    b += section(split("Na Comunidade", "Pratique junto, compartilhe o <em>caminho</em>.", "<p class='lead'>Na Comunidade Iron, as práticas viram conversa: quem compartilha o que viveu consolida o que aprendeu. Ensinar é praticar.</p>", S+"grupo-feminino.webp", extra=f'<div class="btns rv d3">{btn("Ir para a Comunidade", sc("comunidade"), "ghost")}</div>'), "paper")
    b += nx("ritual-semanal","ciclo-anual","")
    b += cta("Viva essas práticas por três dias <em>seguidos</em>.", "O Iron Week é o lugar para começar.", "7.2 Iron 365 · Práticas diárias", S+"gelo-3.webp")
    P["iron-365/praticas-diarias"] = page("iron-365/praticas-diarias","Cinco práticas diárias","Cinco práticas diárias do Iron 365 para manter o Método Iron vivo na rotina.",b,"iron365","7.2 Iron 365",S+"gelo-3.webp")

    meses = "".join(f'<a class="card oct" href="{h}"><span class="k">{m}</span><h3>{t}</h3><p>{p}</p><span class="go">↗</span></a>' for m,t,p,h in MESES)
    b = hero("7.3 · Iron 365", "Um ano, doze temas, uma <em>direção</em>.", "Cada mês, a Comunidade Iron se dedica a um tema do Método. Uma ferramenta, uma reflexão e uma prática para levar para a semana.", S+"horizon.webp", short=True)
    b += section(head("O ciclo anual", "O calendário do <em>Iron 365</em>.", "Os temas acompanham o ano: planejar em janeiro, fazer o balanço em dezembro.") + f'<div class="grid g3 stagger">{meses}</div>')
    b += section(quote("O Iron Week termina no corpo, mas continua no coração de quem vive com verdade.", "Epílogo · O movimento contínuo"), "forest")
    b += bridge("4.1 · Comunidade", "Cada tema do mês ganha vida na conversa com quem já viveu o Iron Week.", "Ir para a Comunidade", "/comunidade/", S+"grupo-feminino.webp")
    b += nexts([("2.6","O habitat do Método","/oceanomare/habitat/",S+"oceanomare.webp"),("4.1","Comunidade Iron","/comunidade/",S+"grupo-feminino.webp"),("7.4","O ritual semanal","/iron-365/ritual-semanal/",S+"varie-3.webp")], "Continue no Iron 365")
    b += cta("Comece pelo tema que mais faz <em>sentido</em> hoje.", "E viva todos eles em três dias de imersão.", "7.3 Iron 365 · Ciclo anual", S+"horizon.webp", ("Ferramentas Iron", sc("ferramentas")))
    P["iron-365/ciclo-anual"] = page("iron-365/ciclo-anual","Um ano, doze temas","O calendário anual do Iron 365: um tema do Método Iron a cada mês.",b,"iron365","7.3 Iron 365",S+"horizon.webp")

    b = hero("7.4 · Iron 365", "Quatro perguntas para fechar a semana com <em>intenção</em>.", "Quinze minutos no domingo para revisar a semana e escolher a próxima. Um hábito simples, inspirado na Matriz de Eisenhower e na Conta Corrente Emocional.", S+"varie-3.webp", short=True)
    b += section(steps([("O que foi importante nesta semana?","Quanto do seu tempo esteve no Quadrante II: treino, estudo, relações, descanso?"),
        ("Onde fiz depósitos e onde fiz saques?","Nas relações e consigo mesmo: promessas cumpridas, escutas, reações."),
        ("Qual dependência me puxou?","Celular, conforto, reclamação, procrastinação. Sem julgamento, só observação."),
        ("Qual é o único compromisso da próxima semana?","Uma escolha concreta, pequena e verificável. Compartilhe na Comunidade se quiser.")]), "paper")
    b += section(split("O princípio da ordem interior", "Um campo de batalha <em>por vez</em>.", "<p class='lead'>O ritual semanal aplica o Divide et Impera: observar o caos, separar as causas, priorizar as ações e resolver uma coisa de cada vez.</p><p class='muted' style='margin-top:14px'>A desordem exterior é o reflexo de uma desordem interior.</p>", S+"flavio-6.webp", extra=f'<div class="btns rv d3">{btn("Ferramenta: Divide et Impera","/ferramentas/divide-et-impera/","ghost")}</div>'))
    b += nx("praticas-diarias","ciclo-anual","")
    b += cta("Uma pausa por semana. Uma imersão por <em>ano</em>.", "Escolha sua edição do Iron Week 2027.", "7.4 Iron 365 · Ritual semanal", S+"varie-3.webp")
    P["iron-365/ritual-semanal"] = page("iron-365/ritual-semanal","O ritual semanal","Quatro perguntas para revisar a semana e escolher a próxima com intenção.",b,"iron365","7.4 Iron 365",S+"varie-3.webp")
    return P
