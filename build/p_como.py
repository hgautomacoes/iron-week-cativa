from lib import *

S = "/assets/img/site/"
ED = [  # edições 2027 — lote 2 vale até 50 dias antes de cada edição (regra do site oficial)
    ("Edição mista", "25–28", "fevereiro", "Mulheres e homens. Casais são bem-vindos.", "2º lote até 06/01/2027", S+"horizon.webp"),
    ("Edição feminina", "18–21", "março", "Grupo formado exclusivamente por mulheres.", "2º lote até 27/01/2027", S+"grupo-feminino.webp"),
    ("Edição masculina", "13–16", "maio", "Grupo formado exclusivamente por homens.", "2º lote até 24/03/2027", S+"recovery.webp"),
]
PRICE = "R$ 4.800"
PIX = "R$ 4.560"
PARC = "6x de R$ 800"

def eds_html():
    out = []
    for lbl, dias, mes, desc, lote, im in ED:
        out.append(f'<div class="ed oct"><img src="{im}" alt="" loading="lazy"><span class="lbl">{lbl}</span><h3>{dias} {mes}</h3><p>{desc}<br><b style="color:var(--acid)">{lote}</b></p></div>')
    return '<div class="eds stagger">' + "".join(out) + '</div>'

PROGRAM = [
 ("Quinta", "Chegar e se sentir acolhido", [("Durante o dia","Chegada ao Oceanomare","No horário mais conveniente. A hospedagem de quinta-feira já está incluída."),("19h00","Jantar de boas-vindas","Encontro com o grupo no Centro de Eventos. O acolhimento já faz parte da experiência.")]),
 ("Sexta", "Corpo presente. Novas escolhas", [("06h00","Temazcal","Controle, tomada de decisão e preparação mental. Com Michelly nas edições feminina e mista; com Lionel na masculina. Espaço Eucaliptos."),("09h00","Café da manhã","Sala Autunno."),("10h30","Muay Thai · Rangel Farias","Força, equilíbrio, presença e direcionamento da energia. Octógono."),("12h30","Almoço","Centro de Eventos."),("14h00","Defesa pessoal · Ian Toro","Para todos. Entre estímulo e resposta: quando a pressão vem, como você sustenta sua escolha? Octógono."),("16h00","Respiração","Dicotomia do controle, conduzida por profissional convidado conforme a edição. Octógono."),("17h45","Experiência do gelo","Presença diante do desafio. Área da piscina."),("18h00","Recuperação física","Área de recovery."),("20h30","Jantar","Centro de Eventos.")]),
 ("Sábado", "Viver. Observar. Aprofundar", [("06h00","Café da manhã","Sala Autunno."),("06h45","Canoa havaiana · Equipe Adrenailha","Movimento e conexão com a natureza. Lagoa da Conceição."),("09h30","Ikigai · Sérgio Machado","Uma conversa sobre sentido e direção. Praia do Saquinho."),("12h00","Almoço","Centro de Eventos."),("14h00","Filosofia prática · Andrea De Socio","As ferramentas e o Oráculo de Delfos."),("15h30","Funcional, CrossFit e Flow · Flávio Andrade","Sentir o corpo em movimento. Octógono."),("17h00","Recuperação física","Área de recovery."),("19h30","Jantar","Sala Autunno.")]),
 ("Domingo", "Integrar e levar consigo", [("07h00","Café da manhã","Sala Autunno."),("08h15","Cerimônia de encerramento","Sala Primavera."),("10h15","Educação biocêntrica · Ian Toro","Encontro e conexão para concluir a experiência."),("12h45","Fim das atividades","Levar a percepção e as ferramentas para a vida cotidiana. A noite de domingo para segunda é cortesia.")]),
]

def cronograma_html():
    btns = "".join(f'<button class="{"on" if i==0 else ""}"><b>{d}</b><span>{t}</span></button>' for i,(d,t,_) in enumerate(PROGRAM))
    days = ""
    for i,(d,t,its) in enumerate(PROGRAM):
        rows = "".join(f'<div class="it"><time>{a}</time><div><h4>{E(b)}</h4><p>{E(c)}</p></div></div>' for a,b,c in its)
        days += f'<div class="day tl{" on" if i==0 else ""}">{rows}</div>'
    return f'<div data-tabs class="rv"><div class="days">{btns}</div>{days}</div>'

def build():
    pages = {}
    # 1.1 A experiência
    body = hero("1.1 · A experiência", "Três dias fora do <em>automático</em>.",
        "O Iron Week é uma pausa consciente e intencional no percurso da sua vida. Uma oportunidade de sair do automático, reconectar-se consigo e com a natureza e restabelecer o equilíbrio entre corpo, mente e espírito.",
        S+"octogono-3.webp", ["24 participantes","Quinta a domingo","Chalé individual","All inclusive","+15 atividades"],
        btn("Ver as datas de 2027","/proximas-datas/"))
    body += marquee(["Movimento","Respiração","Meditação","Filosofia prática","Natureza","Relações","Recovery"])
    body += section(split("A essência", "Uma pausa para <em>seguir melhor</em>.",
        "<p class='lead'>De quinta a domingo, no Eco Hotel Oceanomare, em Florianópolis, você desafia o corpo com temazcal, banheira de gelo e treinos de diferentes disciplinas, pratica respiração e meditação e aprende ferramentas de filosofia prática para reafirmar princípios e reorganizar prioridades.</p><p class='muted' style='margin-top:16px'>A experiência é compartilhada com pessoas que também buscam a excelência na vida. Todas as atividades respeitam sua individualidade e seus limites.</p>",
        S+"desafio.webp"))
    body += section(head("Três linguagens, uma pessoa", "Corpo, mente e <em>espírito</em> trabalham juntos.", "As atividades não são fins isolados. Cada uma é uma linguagem diferente trabalhando sobre a mesma pessoa.") +
        cards([{"icon":"body","k":"01 · Corpo","h":"Coragem para mover-se","p":"Muay Thai, defesa pessoal, CrossFit, canoa havaiana e a experiência do gelo. Intensidade adaptada, nunca competição."},
               {"icon":"mind","k":"02 · Mente","h":"Clareza para escolher","p":"Filosofia prática, Ikigai e ferramentas concretas para perceber padrões e decidir com mais consciência."},
               {"icon":"spirit","k":"03 · Espírito","h":"Presença para sentir","p":"Respiração, temazcal, silêncio, natureza e convivência. Espaço para escutar o que a rotina abafa."}]), "ink2")
    body += section(stats([(3,"","dias de imersão"),(24,"","participantes por edição"),(15,"+","atividades"),(3,"","edições em 2027")]))
    body += section(head("O ritmo", "Desconectar, experimentar, <em>integrar</em>.") + steps([
        ("Desconectar","Chegar na quinta, encontrar o grupo no jantar de boas-vindas e deixar o ritmo cotidiano para trás."),
        ("Experimentar","Sexta e sábado: movimento, desafio, reflexão e natureza caminhando juntos, com pausas para recuperação."),
        ("Integrar","Domingo: cerimônia de encerramento e educação biocêntrica para reconhecer o que merece permanecer.")]), "paper")
    body += section(split("O que o Iron Week não é", "Não é competição. Não é <em>fórmula pronta</em>.",
        "<p class='lead'>O Iron Week não promete mudar ninguém por meio de um método universal. Oferece experiências, perguntas, ferramentas e ambiente. A escolha e a responsabilidade continuam pertencendo a você.</p>" + checks(["Não é competição física entre participantes","Não são férias passivas nem palestra motivacional","Não é uma coleção aleatória de atividades","É uma experiência real, com reflexão e aplicação prática"]),
        S+"respiracao-1.webp", rev=True))
    body += bridge("5.1 · Método Iron", "Por trás de cada atividade existe uma pergunta: há coerência entre o que você declara e como vive?", "Entender o Método Iron", "/metodo/", S+"octogono.webp")
    body += nexts([("1.2","Próximas datas","/proximas-datas/",S+"horizon.webp"),("1.5","Cronograma","/cronograma/",S+"gelo.webp"),("Método","O Método Iron","/metodo/",S+"octogono.webp")])
    body += cta("Viva o Iron Week em <em>2027</em>.", "Três edições em Florianópolis. Escolha a data que faz sentido para você e fale com a equipe.", "1.1 A experiência", S+"jump.webp", ("Ver valores e pagamentos","/valores/"))
    pages["experiencia"] = page("experiencia","A experiência","Três dias fora do automático: movimento, filosofia, natureza e recovery conectados pelo Método Iron.",body,"como","1.1 A experiência", S+"octogono-3.webp")

    # 1.2 Próximas datas
    body = hero("1.2 · Próximas datas", "Escolha a sua edição de <em>2027</em>.",
        "Três oportunidades para viver o Iron Week em Florianópolis. O Método Iron, o cronograma, as atividades e a profundidade da experiência são os mesmos. Muda apenas a composição do grupo.",
        S+"grupo-feminino.webp", ["Mista · 25–28 fev","Feminina · 18–21 mar","Masculina · 13–16 mai"], btn("Ver valores do 2º lote","/valores/"))
    body += section(head("Datas e edições · 2027", "Três edições. <em>O mesmo método.</em>", "Nenhuma edição é superior à outra. A diferença está apenas em quem compartilha a experiência com você.") + eds_html())
    body += section(split("Logística", "Mais tempo para chegar. <em>Mais calma</em> para partir.",
        "<p class='lead'>Você pode chegar ao Oceanomare durante a quinta-feira, no horário que for mais conveniente. A hospedagem de quinta-feira já está incluída, e o jantar de boas-vindas acontece às 19h.</p><p class='muted' style='margin-top:16px'>As atividades terminam no domingo às 12h45. Se desejar partir com mais calma, a noite de domingo para segunda-feira é uma cortesia, sem custo adicional, com café da manhã incluído.</p>" +
        checks(["Chegada: quinta-feira, durante o dia","Jantar de boas-vindas: quinta, 19h","Encerramento das atividades: domingo, 12h45","Cortesia: noite de domingo para segunda, com café da manhã"]),
        S+"espaco.webp"), "paper")
    body += section(split("Onde acontece", "Eco Hotel <em>Oceanomare</em>.",
        "<p class='lead'>Rodovia João Gualberto Soares, 5158 · Rio Vermelho · Florianópolis · SC. Mata Atlântica, privacidade e silêncio: o habitat do Método Iron.</p>",
        S+"oceanomare.webp", rev=True, extra=f'<div class="btns rv d3">{btn("Conhecer o Oceanomare", sc("oceano"), "ghost")}</div>'))
    body += nexts([("1.3","Valores e pagamentos","/valores/",S+"apartamento.webp"),("1.5","Cronograma","/cronograma/",S+"gelo.webp"),("1.6","Perguntas frequentes","/faq/",S+"varie-3.webp")])
    body += cta("Qual data se encaixa na sua <em>agenda</em>?", "Fale com a equipe, escolha a edição e faça sua pré-reserva.", "1.2 Próximas datas", S+"horizon.webp", ("Ver valores e pagamentos","/valores/"))
    pages["proximas-datas"] = page("proximas-datas","Próximas datas 2027","Iron Week 2027: edição mista (25–28/02), feminina (18–21/03) e masculina (13–16/05) no Eco Hotel Oceanomare.",body,"como","1.2 Próximas datas",S+"grupo-feminino.webp")

    # 1.3 Valores e pagamentos
    lots = f'''<div class="lots stagger"><div class="lot oct on"><small>2º lote · vigente</small><b>{PRICE}</b><p>Por pessoa, com tudo incluso. Válido até 50 dias antes de cada edição, ou enquanto houver vagas neste valor.</p></div>
<div class="lot oct"><small>Pix à vista</small><b>{PIX}</b><p>Desconto adicional de 5% sobre o valor do lote vigente.</p></div>
<div class="lot oct"><small>Boleto ou cartão</small><b>{PARC}</b><p>Até 6 vezes sem juros. No cartão, mais parcelas são possíveis, mediante juros.</p></div></div>'''
    prazos = "".join(f'<div class="card oct"><span class="k">{lbl}</span><h3>{d} {m}</h3><p>{lote}. Depois, o valor passa para o 3º lote (R$ 5.200).</p></div>' for lbl,d,m,_,lote,_ in ED)
    body = hero("1.3 · Valores e pagamentos", "Quanto antes você entra, <em>menos investe</em>.",
        "O 2º lote está vigente para as três edições de 2027: R$ 4.800 por pessoa, com tudo incluso e condições facilitadas de pagamento.",
        S+"apartamento.webp", ["2º lote · R$ 4.800","Pix · 5% de desconto","Até 6x sem juros"], btn("Quero garantir minha vaga", wa("1.3 Valores e pagamentos"), "primary", WA_ICON+ARROW, True))
    body += section(head("Investimento", "O lote vigente e as <em>condições facilitadas</em>.", "O valor aplicável é o do lote vigente na confirmação da participação. A equipe confirma a disponibilidade da edição.") + lots)
    body += section(head("Prazo do 2º lote por edição", "Cada edição tem o seu <em>calendário</em>.") + f'<div class="grid g3 stagger">{prazos}</div>', "ink2")
    body += section(split("O que o investimento inclui", "A experiência é <em>inteira</em>.",
        checks(["Hospedagem em chalé individual (a noite de domingo para segunda é cortesia, com café da manhã)","Todas as refeições e bebidas não alcoólicas","Programação completa conduzida por profissionais especializados","Deslocamentos previstos nas atividades","Kit de uniformes","Kit de fotos e vídeos profissionais para todos","Acesso à área de recovery, com massagem, sauna e jacuzzi"]),
        S+"massagem.webp", extra=f'<div class="btns rv d3">{btn("Ver tudo o que está incluso","/all-inclusive/","ghost")}</div>'), "paper")
    body += section(head("Formas de pagamento", "Flexibilidade para <em>confirmar</em> sua vaga.") + cards([
        {"icon":"pix","k":"Pix","h":"5% de desconto à vista","p":"Pagamento integral via Pix com desconto adicional de 5% sobre o valor do lote vigente."},
        {"icon":"doc","k":"Boleto","h":"Até 6x sem juros","p":"Parcelamento no boleto, sem acréscimo, com quitação até a data da edição."},
        {"icon":"card","k":"Cartão de crédito","h":"Até 6x sem juros","p":"Parcelamento em até 6 vezes sem juros. Mais parcelas são possíveis, com juros, mediante simulação com a equipe."}]))
    body += section(split("Grupos, casais e empresas", "Viver junto também é <em>possível</em>.",
        "<p class='lead'>Existem condições especiais para grupos de amigos e grupos empresariais. Casais podem viver a experiência juntos na edição mista. Fale com a equipe para conhecer as possibilidades.</p><p class='muted' style='margin-top:14px'>Para empresas, existe também o Iron Corporate: uma experiência desenvolvida para o desenvolvimento das pessoas, a qualidade das relações e o fortalecimento da cultura organizacional.</p>",
        S+"horizon.webp", rev=True, extra=f'<div class="btns rv d3">{btn("Falar sobre grupos", wa("1.3 Valores", "Olá! Vim pela Comunidade Iron Week e quero conhecer as condições para participar em grupo."), "ghost", WA_ICON, True)}</div>'), "ink2")
    body += nexts([("1.2","Próximas datas","/proximas-datas/",S+"grupo-feminino.webp"),("1.4","All inclusive","/all-inclusive/",S+"food.webp"),("1.6","Perguntas frequentes","/faq/",S+"varie-3.webp")])
    body += cta("Garanta sua vaga no <em>2º lote</em>.", "R$ 4.800 com tudo incluso, Pix com 5% de desconto ou até 6x sem juros. A equipe confirma a edição e conduz a sua pré-reserva.", "1.3 Valores e pagamentos", S+"gelo.webp", ("Ver próximas datas","/proximas-datas/"))
    pages["valores"] = page("valores","Valores e pagamentos","Iron Week 2027 · 2º lote R$ 4.800 por pessoa, tudo incluso. Pix com 5% de desconto, boleto ou cartão em até 6x sem juros.",body,"como","1.3 Valores e pagamentos",S+"apartamento.webp")

    # 1.4 All inclusive
    inc = [("bed","Hospedagem","Chalé individual em meio à Mata Atlântica, de quinta a domingo. A noite de domingo para segunda é cortesia, com café da manhã.",S+"apartamento.webp"),
           ("food","Alimentação e bebidas","Todas as refeições e bebidas não alcoólicas, pensadas para acompanhar a jornada.",S+"food.webp"),
           ("body","Atividades e palestras","Toda a programação, conduzida por profissionais especializados.",S+"rangel.webp"),
           ("car","Deslocamentos","Os transportes previstos nas atividades, como a canoa havaiana na Lagoa da Conceição.",S+"horizon.webp"),
           ("shirt","Kit de uniformes","Para as atividades físicas em grupo.",S+"capoeira-1.webp"),
           ("camera","Fotos e vídeos profissionais","Um kit de registros para todos os participantes guardarem os momentos vividos.",S+"varie-1.webp"),
           ("water","Recovery","Massagem, sauna e jacuzzi durante toda a imersão.",S+"massagem.webp")]
    body = hero("1.4 · All inclusive", "Chegue e viva a <em>experiência inteira</em>.",
        "Hospedagem, alimentação, programação e cuidado já fazem parte do Iron Week. Menos decisões logísticas. Mais espaço para estar presente.",
        S+"food.webp", ["Chalé individual","Todas as refeições","Recovery","Fotos e vídeos"], btn("Ver valores","/valores/"))
    body += section(head("O que está incluso", "Tudo se <em>conecta</em>.", "Hospedagem, alimentação, atividades, estrutura e pessoas não são benefícios isolados. São partes de uma experiência integrada.") +
        cards([{"img":im,"k":f"0{i+1}","h":h,"p":p} for i,(ic,h,p,im) in enumerate(inc)], 3))
    body += section(split("O cuidado está na composição", "Quando tudo é cuidado, você pode estar <em>presente</em>.",
        "<p class='lead'>A intensidade é acompanhada por orientação. A reflexão ganha espaço nas conversas. A recuperação física fecha o ciclo de cada dia.</p><p class='muted' style='margin-top:14px'>Itens e modalidades estão sujeitos às condições oficiais de cada edição e à confirmação da equipe Iron Week.</p>",
        S+"gelo-3.webp"), "paper")
    body += nexts([("1.3","Valores e pagamentos","/valores/",S+"apartamento.webp"),("1.5","Cronograma","/cronograma/",S+"gelo.webp"),("Oceanomare","Recovery","/oceanomare/recovery/",S+"massagem.webp")])
    body += cta("Você chega. O resto já está <em>preparado</em>.", "Fale com a equipe e escolha a sua edição de 2027.", "1.4 All inclusive", S+"espaco.webp", ("Ver próximas datas","/proximas-datas/"))
    pages["all-inclusive"] = page("all-inclusive","All inclusive","Hospedagem em chalé individual, refeições, programação, deslocamentos, kits e recovery: tudo incluso no Iron Week.",body,"como","1.4 All inclusive",S+"food.webp")

    # 1.5 Cronograma
    body = hero("1.5 · Cronograma", "Três dias em ritmo, presença e <em>direção</em>.",
        "O cronograma é o mesmo nas edições feminina, masculina e mista. A estrutura, as atividades e os horários seguem a referência de 2027.",
        S+"gelo.webp", ["Quinta · chegada","Sexta · corpo","Sábado · natureza e filosofia","Domingo · integração"])
    body += section(head("Programação de referência · 2027", "Cada dia, uma nova forma de se <em>perceber</em>.", "Atividades, horários e profissionais podem variar conforme a edição e o grupo.") + cronograma_html())
    body += section(split("Sobre a intensidade", "Intensidade e pausa pertencem ao <em>mesmo método</em>.",
        "<p class='lead'>O desafio não é competição entre participantes, mas oportunidade de presença, percepção e superação pessoal. As práticas têm intensidade adaptada e respeitam os limites de cada pessoa.</p>",
        S+"temazcal-4.webp", rev=True), "paper")
    body += bridge("3.7 · Temazcal", "A sexta-feira começa às 6h, no calor e no escuro do temazcal.", "Conhecer o temazcal", "/pessoas/temazcal/", S+"temazcal-4.webp")
    body += nexts([("Pessoas","Quem conduz a experiência",sc("pessoas"),S+"rangel.webp"),("1.2","Próximas datas","/proximas-datas/",S+"horizon.webp"),("Método","O Método Iron","/metodo/",S+"octogono.webp")])
    body += cta("Viva cada um desses <em>momentos</em>.", "Fale com a equipe e garanta seu lugar em uma das edições de 2027.", "1.5 Cronograma", S+"movement.webp", ("Ver valores","/valores/"))
    pages["cronograma"] = page("cronograma","Cronograma","A programação de referência do Iron Week 2027, de quinta a domingo, no Eco Hotel Oceanomare.",body,"como","1.5 Cronograma",S+"gelo.webp")

    # 1.6 FAQ
    qs = [
     ("Qual é a diferença entre as edições?","<p>As edições mista, feminina e masculina seguem o mesmo Método Iron e a mesma proposta de atividades. A diferença está na composição do grupo: a mista reúne homens e mulheres, a feminina é destinada a mulheres e a masculina, a homens.</p><p>Em 2027: mista de 25 a 28 de fevereiro, feminina de 18 a 21 de março e masculina de 13 a 16 de maio.</p>"),
     ("Preciso estar em boa forma física?","<p>Não. Todas as atividades respeitam a individualidade e os limites de cada participante. O desafio é pessoal, nunca uma competição.</p>"),
     ("O que está incluso no valor?","<p>Hospedagem em chalé individual, todas as refeições e bebidas não alcoólicas, programação completa, deslocamentos previstos nas atividades, kit de uniformes, kit de fotos e vídeos e acesso à área de recovery, com massagem, sauna e jacuzzi. A noite de domingo para segunda é cortesia, com café da manhã.</p>"),
     ("Qual é o investimento e as formas de pagamento?","<p>O 2º lote é de R$ 4.800 por pessoa, com tudo incluso. Pix à vista com 5% de desconto, boleto em até 6x sem juros ou cartão em até 6x sem juros (mais parcelas, mediante juros).</p>"),
     ("Tem condição para casais?","<p>Casais podem viver a experiência juntos na edição mista. A equipe verifica as condições de pagamento para os dois e avalia a possibilidade de uma condição diferenciada.</p>"),
     ("Tem condição para grupos e empresas?","<p>Existem condições diferenciadas para grupos de amigos e grupos empresariais, avaliadas pela equipe conforme o número de participantes e a edição. Para empresas, existe também o Iron Corporate.</p>"),
     ("Que horas começa e termina?","<p>A chegada é durante a quinta-feira, com hospedagem incluída e jantar de boas-vindas às 19h. As atividades terminam no domingo às 12h45.</p>"),
     ("Onde fica o Eco Hotel Oceanomare?","<p>Rodovia João Gualberto Soares, 5158, Rio Vermelho, Florianópolis, SC, em meio à Mata Atlântica.</p>"),
     ("Como faço minha inscrição?","<p>Fale com a equipe pelo WhatsApp. Ela confirma a disponibilidade da edição escolhida e envia os próximos passos da pré-reserva e da inscrição.</p>"),
    ]
    body = hero("1.6 · FAQ", "Respostas rápidas para chegar com <em>clareza</em>.", "As dúvidas mais frequentes sobre edições, valores, logística e participação.", S+"varie-3.webp", short=True)
    body += section(faq(qs))
    body += section(f'<div class="split"><div><p class="tag rv"><i></i>Ainda com dúvidas?</p><h2 class="words">A equipe responde no <em>WhatsApp</em>.</h2><div class="btns rv d2">{btn("Falar com a equipe", wa("1.6 FAQ","Olá! Vim pela Comunidade Iron Week e tenho uma dúvida sobre a imersão."), "primary", WA_ICON+ARROW, True)}{btn("Site oficial", "https://ironweek.com.br/", "ghost", ARROW, True)}</div></div><div class="media oct wide rv-img"><img src="{S}horizon.webp" alt="" loading="lazy"></div></div>', "paper")
    body += nexts([("1.1","A experiência","/experiencia/",S+"octogono-3.webp"),("1.2","Próximas datas","/proximas-datas/",S+"grupo-feminino.webp"),("1.3","Valores","/valores/",S+"apartamento.webp")])
    pages["faq"] = page("faq","Perguntas frequentes","Respostas rápidas sobre edições, valores, logística e participação no Iron Week 2027.",body,"como","1.6 FAQ",S+"varie-3.webp")
    return pages
