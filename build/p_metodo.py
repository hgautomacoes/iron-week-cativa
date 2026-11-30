from lib import *
S = "/assets/img/site/"
M = {  # slug: (num, título curto, imagem)
 "": ("5.1","O Método Iron",S+"octogono.webp"),
 "eudaimonia": ("5.2","Eudaimonia",S+"horizon.webp"),
 "corpo-mente-espirito": ("5.3","Corpo, mente e espírito",S+"rangel.webp"),
 "estimulo-e-resposta": ("5.4","Entre estímulo e resposta",S+"ian.webp"),
 "chronos-e-kairos": ("5.5","Chronos e Kairos",S+"temazcal-4.webp"),
 "jornada-do-heroi": ("5.6","A jornada do herói",S+"jump.webp"),
}
def url(k): return "/metodo/" + (k + "/" if k else "")
def nx(*ks): return nexts([(M[k][0], M[k][1], url(k), M[k][2]) for k in ks], "Siga pelo Método")

def build():
    P = {}
    # 5.1 visão geral
    b = hero("5.1 · Método Iron", "Coerência entre o que você <em>declara</em> e como você vive.", "O Método Iron parte de uma pergunta central: existe coerência entre os princípios que uma pessoa declara e a maneira como realmente vive? Saúde, família, presença, integridade e propósito tornam-se concretos quando aparecem na agenda, nos hábitos, nas relações e nas decisões.", S+"octogono.webp", ["Experiência","Linguagem","Ferramentas","Escolha"])
    b += section(head("A tese do método", "Quatro movimentos, uma <em>escolha</em>.", "As atividades não são fins isolados. O Método não entrega uma resposta universal sobre como viver: cria condições para perceber melhor e escolher com mais consciência.") + steps([
        ("O corpo produz experiência concreta","Treino, gelo, temazcal, natureza: o corpo vive algo real, que não pode ser apenas pensado."),
        ("A filosofia oferece perguntas e linguagem","Eudaimonia, virtudes, estoicismo e clássicos ajudam a interpretar o que foi vivido."),
        ("As ferramentas transformam percepção em escolha","Instrumentos práticos para levar o que foi percebido para a agenda, os hábitos e as relações."),
        ("Cada pessoa decide o que leva consigo","A responsabilidade continua sendo de quem vive. O método não escolhe por ninguém.")]))
    b += section(split("Por que existimos", "Distância da rotina para tornar os padrões <em>visíveis</em>.", "<p class='lead'>O Iron cria distância da rotina para que cada participante possa observar, experimentar, refletir e escolher conscientemente como deseja continuar vivendo.</p><p class='muted' style='margin-top:14px'>O objetivo não é perfeição nem prazer permanente, mas mais clareza, intenção e coerência.</p>", S+"respiracao-1.webp"), "paper")
    b += section(head("Princípios", "Os valores que o Iron <em>cultiva</em>.") + '<div class="chips stagger">' + "".join(f'<span class="chip">{x}</span>' for x in ["Presença","Autoconhecimento","Autodomínio","Responsabilidade","Coragem","Justiça","Sabedoria","Equilíbrio","Integridade","Propósito","Relações de qualidade","Consciência do tempo"]) + '</div>')
    b += section(quote("O Iron Week não ensina algo novo. Ele faz lembrar o que sempre esteve em você.", "Andrea De Socio · criador do Método Iron"), "forest")
    b += bridge("6.1 · Ferramentas Iron", "O método se torna prática com oito ferramentas para a vida cotidiana.", "Abrir a caixa de ferramentas", "/ferramentas/", S+"vetrine-3.webp")
    b += nx("eudaimonia","corpo-mente-espirito","estimulo-e-resposta")
    b += cta("Viva o método no <em>corpo</em>, não só na teoria.", "O Método Iron se vive em três dias no Oceanomare. Fale com a equipe e escolha sua edição de 2027.", "5.1 Método Iron", S+"octogono-3.webp", ("Ferramentas Iron", sc("ferramentas")))
    P["metodo"] = page("metodo","O Método Iron","A tese do Método Iron: coerência entre os princípios declarados e a forma como se vive.",b,"metodo","5.1 Método Iron",S+"octogono.webp")

    # 5.2 Eudaimonia
    b = hero("5.2 · Método Iron", "Eudaimonia: a felicidade alcançada pela <em>excelência</em>.", "Do grego eu (bom) e daimon (espírito), Eudaimonia é o florescimento humano por meio da excelência, do caráter e da coerência na aplicação dos próprios princípios.", S+"horizon.webp", ["Aristóteles","Areté","Caminho do meio","Ikigai"])
    b += section(split("O que é", "Não é uma emoção. É uma <em>forma de viver</em>.", "<p class='lead'>Para Aristóteles, a verdadeira felicidade não é prazer passageiro nem conquista externa, mas o florescimento integral do ser humano, quando pensamento, emoção e ação se alinham à virtude.</p><p class='muted' style='margin-top:14px'>Enquanto a felicidade comum depende do acaso, a Eudaimonia é construída com disciplina, coragem e propósito.</p>", S+"temazcal-3.webp"))
    b += section(head("As quatro virtudes", "Os pilares <em>silenciosos</em> do caminho.") + cards([
        {"k":"Andreia","h":"Coragem","p":"Enfrentar o medo e agir apesar dele."},
        {"k":"Sophrosyne","h":"Temperança","p":"Dominar os impulsos e buscar o equilíbrio."},
        {"k":"Dikaiosyne","h":"Justiça","p":"Agir com retidão e respeitar o outro como parte de si."},
        {"k":"Phronesis","h":"Sabedoria","p":"Discernir o momento certo para agir e para calar."}], 2), "ink2")
    b += section(split("O caminho do meio", "A virtude vive entre dois <em>extremos</em>.", checks(["Coragem: entre a covardia e a imprudência","Generosidade: entre a avareza e o desperdício","Moderação: entre a apatia e o excesso"]) + "<p class='muted' style='margin-top:16px'>No Iron Week, o equilíbrio entre corpo, mente e espírito é esse ponto: a força que não vira rigidez e a serenidade que não vira fraqueza.</p>", S+"octogono-1.webp", rev=True), "paper")
    b += section(split("Ocidente e Oriente", "Eudaimonia e <em>Ikigai</em>.", "<p class='lead'>Se Eudaimonia é o estado de harmonia interior, o Ikigai é o caminho que leva até lá: a interseção entre o que você ama fazer, aquilo em que é bom, o que o mundo precisa e aquilo pelo qual seria pago.</p>", S+"jump.webp", extra=f'<div class="btns rv d3">{btn("Ferramenta: Ikigai","/ferramentas/ikigai/","ghost")}</div>'))
    b += section(quote("Somos o que repetidamente fazemos. A excelência, portanto, não é um ato, mas um hábito.", "Aristóteles"), "forest")
    b += nx("corpo-mente-espirito","estimulo-e-resposta","")
    b += cta("Uma experiência para viver a <em>Eudaimonia</em>.", "Três dias para alinhar o que você pensa, diz e faz.", "5.2 Eudaimonia", S+"horizon.webp")
    P["metodo/eudaimonia"] = page("metodo/eudaimonia","Eudaimonia","Eudaimonia, a felicidade alcançada pela excelência: a principal referência filosófica do Método Iron.",b,"metodo","5.2 Eudaimonia",S+"horizon.webp")

    # 5.3 Corpo, mente e espírito
    b = hero("5.3 · Método Iron", "Três linguagens trabalhando sobre a <em>mesma pessoa</em>.", "Movimento, filosofia, respiração, meditação, natureza, relações, alimentação e recovery não são atividades soltas. São formas diferentes de chegar ao mesmo lugar.", S+"rangel.webp", ["Ações do corpo","Ações da mente","Ações do espírito"])
    b += section(split("Ações do corpo", "O corpo é a ponte para a <em>alma</em>.", "<p class='lead'>Cultivar saúde, força e equilíbrio. Cada treino é um ato de autodomínio: conhecer limites, desenvolver coragem e reconhecer a energia necessária para ir além com responsabilidade.</p>" + checks(["Muay Thai e defesa pessoal","Funcional, CrossFit e Flow","Canoa havaiana","Experiência do gelo"]), S+"muaythai-4.webp"))
    b += section(split("Ações da mente", "Conhecimento e reflexão para <em>escolher melhor</em>.", "<p class='lead'>As conversas filosóficas, a leitura e o silêncio consciente expandem o pensamento e a clareza. A filosofia oferece perguntas e linguagem para interpretar o que o corpo viveu.</p>" + checks(["Filosofia prática e o Oráculo de Delfos","Ikigai","Ferramentas para a vida cotidiana"]), S+"varie-3.webp", rev=True), "paper")
    b += section(split("Ações do espírito", "Virtude, gratidão e <em>presença</em>.", "<p class='lead'>A verdadeira força está na gentileza, na gratidão e no serviço aos outros. Respiração, temazcal, natureza e convivência abrem espaço para escutar o que a rotina abafa.</p>" + checks(["Temazcal","Respiração e meditação","Educação biocêntrica","Cerimônia de encerramento"]), S+"temazcal-2.webp"))
    b += nx("estimulo-e-resposta","chronos-e-kairos","eudaimonia")
    b += cta("Corpo, mente e espírito, em <em>três dias</em>.", "Conheça o cronograma completo e escolha sua edição.", "5.3 Corpo, mente e espírito", S+"movement.webp", ("Ver o cronograma","/cronograma/"))
    P["metodo/corpo-mente-espirito"] = page("metodo/corpo-mente-espirito","Corpo, mente e espírito","As três linguagens do Método Iron: ações do corpo, da mente e do espírito.",b,"metodo","5.3 Corpo, mente e espírito",S+"rangel.webp")

    # 5.4 Estímulo e resposta
    b = hero("5.4 · Método Iron", "Entre o estímulo e a resposta existe um <em>espaço</em>.", "É nesse espaço que reside uma das maiores forças do ser humano: a liberdade de escolher como agir. A ideia, inspirada em Viktor Frankl, atravessa todo o Iron Week.", S+"ian.webp", ["Viktor Frankl","Logoterapia","Vontade de sentido"])
    b += section(split("A liberdade interior", "Ninguém escolhe tudo o que acontece. Todos escolhem <em>como responder</em>.", "<p class='lead'>Mesmo diante da dor, da pressão, da perda ou do medo, continua existindo uma dimensão interior: a possibilidade de atribuir sentido à experiência e decidir a atitude com que se vai enfrentá-la.</p><p class='muted' style='margin-top:14px'>Muitas pessoas vivem sem notar esse espaço, respondendo de modo impulsivo, dominadas pelo hábito ou pela pressão externa.</p>", S+"defesa.webp"))
    b += section(head("Na prática do Iron", "Onde esse espaço é <em>treinado</em>.") + cards([
        {"icon":"body","k":"Defesa pessoal","h":"Quando a pressão vem","p":"Como você sustenta sua escolha quando o estímulo chega forte? Com Ian Toro, na sexta-feira."},
        {"icon":"ice","k":"Experiência do gelo","h":"Respirar antes de reagir","p":"O frio provoca uma reação imediata. Presença é escolher a resposta."},
        {"icon":"mind","k":"Filosofia prática","h":"Dar sentido ao que se vive","p":"Quem tem um porquê suporta quase qualquer como. O sentido não elimina a dor, mas dá direção a ela."}]), "ink2")
    b += section(steps([("Pausar","Notar o estímulo antes de responder no automático."),("Respirar","Ocupar conscientemente o espaço interior."),("Perguntar","Qual é a resposta mais digna, consciente e alinhada com o propósito da minha vida?"),("Escolher","Cada resposta constrói caráter e fortalece a liberdade interior.")]), "paper")
    b += nx("chronos-e-kairos","jornada-do-heroi","corpo-mente-espirito")
    b += cta("Treine o espaço entre o estímulo e a <em>resposta</em>.", "Uma experiência real para praticar presença sob pressão.", "5.4 Estímulo e resposta", S+"ian.webp")
    P["metodo/estimulo-e-resposta"] = page("metodo/estimulo-e-resposta","Entre estímulo e resposta","Viktor Frankl e o espaço entre estímulo e resposta: a liberdade de escolher como agir.",b,"metodo","5.4 Estímulo e resposta",S+"ian.webp")

    # 5.5 Chronos e Kairos
    b = hero("5.5 · Método Iron", "Chronos é o tempo que passa. Kairos é o tempo que <em>permanece</em>.", "Há dois tempos que governam a vida: o do relógio, que mede metas e minutos, e o da alma, que não se mede, mas se vive. No Iron Week, atravessamos de um para o outro.", S+"temazcal-4.webp", ["Chronos","Kairos","Consciência do tempo"])
    b += section('<div class="grid g2 stagger"><div class="card oct"><span class="k">Chronos</span><h3>O tempo do controle</h3><p>Rotinas, obrigações, produção e eficiência. Sem Chronos, a vida perde estrutura. Mas quando vivemos apenas nele, ela perde alma.</p></div><div class="card oct" style="background:var(--forest)"><span class="k">Kairos</span><h3>O tempo da presença</h3><p>O tempo de um abraço, de uma respiração profunda, de um olhar silencioso. O instante em que corpo e mente se alinham ao espírito.</p></div></div>')
    b += section(split("No Iron Week", "Quando o relógio deixa de ser <em>referência</em>.", "<p class='lead'>No início, ainda trazemos a pressa e a necessidade de medir. Pouco a pouco, o corpo cansa e silencia a mente; o silêncio amadurece e ensina a ouvir.</p>" + checks(["Quando o sol nasce e ninguém fala","Quando a água fria desperta e o fogo do temazcal purifica","Quando o grupo respira junto e o silêncio se torna comunhão"]), S+"respiracao-1.webp", rev=True), "paper")
    b += section(quote("Chronos para agir, Kairos para ser. Quando os dois se encontram, o tempo se torna sagrado.", "Apostila Iron Week"), "forest")
    b += section(split("Para levar consigo", "Gerir o tempo é <em>gerir a si mesmo</em>.", "<p class='lead'>A consciência sobre o uso do tempo é um dos princípios do Iron. A Matriz de Eisenhower ajuda a levar essa percepção para a agenda real.</p>", S+"vetrine-3.webp", extra=f'<div class="btns rv d3">{btn("Ferramenta: Matriz de Eisenhower","/ferramentas/matriz-de-eisenhower/","ghost")}</div>'))
    b += nx("jornada-do-heroi","eudaimonia","")
    b += cta("Dê a si mesmo três dias de <em>Kairos</em>.", "Escolha sua edição de 2027.", "5.5 Chronos e Kairos", S+"temazcal-4.webp")
    P["metodo/chronos-e-kairos"] = page("metodo/chronos-e-kairos","Chronos e Kairos","O tempo do relógio e o tempo da alma: a consciência sobre o tempo no Método Iron.",b,"metodo","5.5 Chronos e Kairos",S+"temazcal-4.webp")

    # 5.6 Jornada do herói
    b = hero("5.6 · Método Iron", "O desafio não é escalar a montanha. É <em>voltar</em> com o que se aprendeu.", "Partida, provação e retorno: o ciclo descrito por Joseph Campbell acontece, de forma silenciosa, com cada participante do Iron Week.", S+"jump.webp", ["Partida","Provação","Retorno","Legado"])
    b += section(steps([("Partida","Sair do mundo comum: deixar a rotina, chegar ao Oceanomare, encontrar o grupo."),("Provação","O gelo, o suor, o silêncio, o desafio. Atravessar o desconhecido e encarar o que se evita."),("Retorno","Voltar para casa com algo novo no olhar: respirar antes de reagir, agir com propósito."),("Legado","Transformar experiência em hábito e inspirar pelo exemplo, não pelo discurso.")]))
    b += section(split("A prática contínua", "O Iron Week não termina quando você deixa o Oceanomare. <em>Começa ali.</em>", checks(["Acordar cedo e agradecer","Cuidar do corpo","Respirar e observar antes de reagir","Nutrir-se bem","Cumprir a palavra"]) + "<p class='muted' style='margin-top:14px'>Não se trata de ser perfeito, mas de ser consciente.</p>", S+"escalada2-4.webp", extra=f'<div class="btns rv d3">{btn("Conhecer o Iron 365", sc("iron365"), "ghost")}</div>'), "paper")
    b += section(quote("O Iron Week não termina. Ele muda de forma dentro de cada um de nós.", "Andrea De Socio"), "forest")
    b += bridge("8 · Edições", "Quem já fez a travessia: a memória de todas as edições do Iron Week.", "Ver as edições", "/edicoes/", S+"grupo-feminino.webp")
    b += nexts([("Iron 365","A prática nos outros dias do ano",sc("iron365"),S+"flavio-3.webp"),("Comunidade","O movimento continua junto",sc("comunidade"),S+"grupo-feminino.webp"),("5.1","O Método Iron","/metodo/",S+"octogono.webp")], "Siga pelo Método")
    b += cta("Comece a sua <em>travessia</em>.", "Três edições em 2027. Fale com a equipe e escolha a sua.", "5.6 Jornada do herói", S+"escalada.webp")
    P["metodo/jornada-do-heroi"] = page("metodo/jornada-do-heroi","A jornada do herói","Partida, provação e retorno: a vida depois do Iron Week e a prática contínua.",b,"metodo","5.6 Jornada do herói",S+"jump.webp")
    return P
