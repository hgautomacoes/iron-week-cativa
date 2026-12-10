from lib import *
S = "/assets/img/site/"
PDF = "/ferramentas/apostila-iron-week.pdf"

T = [  # slug, num, nome, subtítulo, imagem, lead, blocos(cards), passos/perguntas, citação
 ("conta-corrente-emocional","6.2","Conta Corrente Emocional","Construir confiança e presença nas relações.",S+"temazcal-3.webp",
  "Em todas as relações existe uma conta corrente invisível. Não é feita de dinheiro, mas de confiança. O conceito, de Stephen Covey, ajuda a perceber o valor da credibilidade e da presença verdadeira.",
  [("heart","Depósitos","Cumprir uma promessa, escutar com atenção, agir com empatia, pedir desculpas com sinceridade, elogiar com honestidade."),("chat","Saques","Prometer e não cumprir, reagir com raiva, ironia ou indiferença, fechar-se emocionalmente."),("people","Consigo mesmo","A conta também existe com você: cumprir o que promete a si mesmo é a base do respeito próprio.")],
  ["Com quais três pessoas o seu saldo emocional está positivo?","Com quais três pessoas a conta precisa de um depósito?","Qual compromisso você pode assumir hoje para fortalecer essas relações?"],
  ("A confiança é o maior dividendo de todas as relações.","Stephen Covey")),
 ("matriz-de-eisenhower","6.3","Matriz de Eisenhower","Distinguir o urgente do importante.",S+"vetrine-3.webp",
  "Uma das ferramentas mais poderosas de gestão do tempo e da energia. No Iron Week, é usada como instrumento de consciência: gerir o tempo é, na verdade, gerir a própria vida.",
  [("spark","I · Importante e urgente","Crises e prazos inadiáveis. Ação: agir imediatamente."),("leaf","II · Importante, não urgente","Crescimento, prevenção, treino, estudo, relações. Ação: priorizar com constância."),("chat","III · Urgente, não importante","Interrupções e pressões alheias. Ação: delegar ou reduzir."),("clock","IV · Nem urgente nem importante","Distrações e fuga. Ação: eliminar gradualmente.")],
  ["Quais atividades do seu dia pertencem a cada quadrante?","Quantas horas você dedica, de fato, ao Quadrante II?","Que hábito, mesmo pequeno, pode levar mais energia para o que é importante?"],
  ("O que é importante raramente é urgente. E o que é urgente raramente é importante.","Dwight D. Eisenhower")),
 ("efeito-michelangelo","6.4","Efeito Michelangelo","Revelar a essência removendo o excesso.",S+"escalada2-6.webp",
  "Michelangelo dizia que apenas retirava do mármore o que não era necessário. O trabalho não é inventar quem você será, mas remover o que encobre a sua forma verdadeira.",
  [("spark","Esculpir, não criar","Crenças limitantes, hábitos tóxicos, padrões de medo e distrações são o excesso de pedra."),("people","O papel do outro","Pessoas ao redor funcionam como espelhos e cinzéis: ajudam a ver o que não víamos."),("sun","Prática diária","Um pensamento negativo a menos. Uma desculpa a menos. Um gesto de coragem a mais.")],
  ["O que, dentro de você, precisa ser removido, transformado ou revelado?","Quem, ao seu redor, acredita no seu potencial e ajuda a manifestá-lo?","Que parte da sua escultura interior você ainda tem medo de mostrar?"],
  ("Eu apenas retiro do mármore o que não é necessário.","Michelangelo")),
 ("palavras-integras","6.5","Palavras Íntegras","Os seis filtros da palavra.",S+"varie-3.webp",
  "A palavra cria, inspira e cura, ou fere e afasta. Antes de falar, cada frase pode passar por seis filtros que transformam ruído em presença.",
  [("chat","1 · É honesta?","Autêntica, sem máscaras e sem manipular."),("heart","2 · É leal?","Protege mesmo na ausência do outro."),("compass","3 · É verdadeira?","Nasce da experiência, não do ego."),("spark","4 · É útil?","Constrói e serve à evolução."),("leaf","5 · É gentil?","Firme sem ser rude, forte sem ser cruel."),("water","6 · Traz paz?","Desarma o orgulho e abre espaço para o entendimento.")],
  ["O que você diz e o que evita dizer?","Quantas palavras nascem do ego e quantas nascem da essência?","Que três frases, ditas com verdade e paz, poderiam mudar algo importante hoje?"],
  ("A integridade da palavra é a base da confiança. A confiança é a base das relações.","Apostila Iron Week")),
 ("oraculo-de-delfos","6.6","Oráculo de Delfos","Conhece-te a ti mesmo.",S+"octogono-1.webp",
  "Antes de entrar no templo de Apolo, todo visitante lia: Gnothi Sauton, conhece-te a ti mesmo. Nenhuma verdade viria de fora enquanto não houvesse coragem de olhar para dentro.",
  [("mind","A revolução interior","Não acontece fora. Acontece quando você decide cumprir a própria palavra e escolher a calma em vez da raiva."),("body","O novo guerreiro","Andreia, a coragem, e sophrosyne, a temperança: bravura guiada pela razão e pela virtude."),("heart","O código","Lealdade, coragem, gratidão, disciplina e virtude como prática diária.")],
  ["Qual é a sua maior batalha interior neste momento?","Que virtude, praticada com consistência, mudaria o rumo da sua vida?","O que significa, para você, ser um guerreiro da paz?"],
  ("Conhece-te a ti mesmo.","Inscrição do Templo de Apolo, Delfos")),
 ("sete-dependencias","6.7","As 7 dependências","Ulisses e o canto das sereias.",S+"gelo-1.webp",
  "Ulisses pediu para ser amarrado ao mastro: queria ouvir o canto das sereias sem se tornar escravo dele. As sereias modernas estão nas telas, nas comparações e nos excessos.",
  [("people","1 · Comparar-se","Antídoto: gratidão diária."),("bed","2 · Conforto","Antídoto: buscar o desconforto que expande."),("body","3 · Desistir","Antídoto: constância, mesmo sem vontade."),("chat","4 · Smartphone","Antídoto: desconexão deliberada."),("clock","5 · Condições perfeitas","Antídoto: agir, porque a ação cria clareza."),("mind","6 · Reclamação","Antídoto: responsabilidade radical."),("spark","7 · Procrastinação","Antídoto: fazer. A ação cura o medo.")],
  ["Qual dessas dependências domina mais a sua vida?","O que você está disposto a perder para recuperar a liberdade?","Que pequeno ato de disciplina pode silenciar hoje o canto das suas sereias?"],
  ("A liberdade não é fazer o que se quer, mas não ser escravo do que não se pode deixar.","Apostila Iron Week")),
 ("divide-et-impera","6.8","Divide et Impera","Foco, caráter e harmonia entre os papéis.",S+"flavio-6.webp",
  "Não é dividir para dominar os outros, mas dividir para compreender e agir com equilíbrio: separar o essencial do ruído e estar inteiro em cada papel da vida.",
  [("people","Os múltiplos papéis","Pai ou mãe, filho, parceiro, amigo, profissional, atleta. O erro é tentar viver todos ao mesmo tempo."),("compass","Comece com o fim em mente","O hábito de Covey: quem você deseja ser quando as luzes se apagam?"),("heart","Caráter acima da aparência","A ética do caráter busca integridade e coerência. É o que você é quando ninguém está olhando.")],
  ["Quais são os papéis mais importantes da sua vida neste momento?","Qual deles precisa de mais atenção e presença?","Qual é o fim em mente que orienta suas decisões diárias?"],
  ("A independência nasce quando alinhamos nossos muitos papéis a um único propósito.","Andrea De Socio")),
 ("ikigai","6.9","Ikigai","A razão para acordar todas as manhãs.",S+"jump.webp",
  "O Ikigai nasce na interseção entre quatro perguntas. Quando elas se alinham, a vida ganha sentido. No Iron Week, ele é vivido em uma conversa com Sérgio Machado, diante do mar.",
  [("heart","O que eu amo fazer?","Aquilo que dá energia em vez de tirar."),("spark","No que eu sou bom?","Talentos e habilidades cultivados."),("people","O mundo precisa disso?","A contribuição que vai além de você."),("card","Me pagariam por isso?","O caminho sustentável no mundo real.")],
  ["O que te dá senso de propósito?","Que atividades fazem você sentir-se inteiro e útil?","O que na sua vida está desalinhado com a sua essência?"],
  ("O homem feliz é aquele que vive de acordo com sua natureza.","Aristóteles")),
]


# Aprofundamento de cada ferramenta (Guia de Premissas / Apostila Iron Week)
DEEP = {
 "conta-corrente-emocional": [
  ("O equilíbrio que cria conexão","Viver com inteligência emocional é administrar essa conta com consciência. Cada relação exige investimento constante, e os maiores ganhos da vida vêm do que se constrói em conjunto."),
  ("Quando o saldo chega a zero","A cada saque, a confiança diminui. Quando o saldo zera, não há mais diálogo possível. Por isso pequenos depósitos diários valem mais que grandes gestos raros."),
  ("No Iron Week","Nos treinos, nos silêncios, nas conversas à mesa e nas caminhadas, presença e respeito mútuo são os verdadeiros indicadores de riqueza.")],
 "matriz-de-eisenhower": [
  ("A armadilha da urgência","A maioria das pessoas vive presa entre os quadrantes I e III: apagando incêndios e respondendo às urgências dos outros. Ocupadas, mas não eficazes. Cansadas, mas não realizadas."),
  ("No Iron Week se vive no Quadrante II","Do treino matinal à meditação ao entardecer, nada é emergencial, mas tudo é essencial. O propósito é aprender a escolher onde colocar atenção, energia e tempo."),
  ("Dizer não para dizer sim","Gerir o tempo é gerir a si mesmo. E dizer sim ao que importa exige coragem para dizer não ao que distrai.")],
 "efeito-michelangelo": [
  ("Na psicologia","O termo descreve quando alguém nos vê melhor do que nós mesmos e, por acreditar nisso, nos ajuda a chegar lá. Relações também esculpem."),
  ("No grupo","Quando alguém cai e outro o levanta, quando alguém é desafiado a continuar, quando surge um olhar de respeito mútuo: é ali que a escultura acontece."),
  ("A precisão da intenção","A verdadeira arte não está na força do golpe, mas na precisão da intenção. Não há nada a acrescentar à alma, apenas muito a ser descoberto.")],
 "palavras-integras": [
  ("A força criadora do verbo","As palavras que usamos moldam a química do corpo e a arquitetura da mente. Dizer \"eu consigo\" ativa a ação; repetir \"não dá\" retrai a energia."),
  ("Abracadabra","A antiga palavra vem do aramaico avra kehdabra: \"eu criarei conforme falo\". Cada frase é uma semente; cada diálogo, uma construção."),
  ("Um dia de palavra consciente","Fale menos, escute mais e perceba o impacto do silêncio entre as frases. No Iron Week, cada palavra dita tem peso porque cria o ambiente onde a transformação acontece.")],
 "oraculo-de-delfos": [
  ("A revolução silenciosa","Acontece quando ninguém está vendo: no instante em que você decide cumprir a própria palavra, escolhe a calma em vez da raiva ou continua quando o corpo pede desistência."),
  ("O guerreiro da paz","Dan Millman descreve o guerreiro que age com força sem violência, com poder sem ego, com disciplina e com amor. A dor, a dúvida e o fracasso tornam-se mestres."),
  ("O verdadeiro oráculo","No topo do Monte Parnaso não há profecias, apenas silêncio. E nesse silêncio se descobre que o oráculo sempre esteve dentro de você.")],
 "sete-dependencias": [
  ("Hábitos sutis","Essas dependências não têm cheiro de vício nem rosto de vilão. Sequestram o foco, enfraquecem o caráter e adormecem a presença."),
  ("Agir com 70%","Esperar o momento perfeito é a forma mais elegante de procrastinar. A ação cria clareza: quem espera o vento ideal nunca levanta as velas."),
  ("Ouvir sem naufragar","Ulisses não destruiu as sereias: ouviu o canto sem se perder. É isso que uma pessoa desperta faz, escuta o mundo e permanece dona de si.")],
 "divide-et-impera": [
  ("Um campo de batalha por vez","Quem tenta resolver tudo ao mesmo tempo nada transforma de verdade. A sabedoria está em isolar os desafios e impedir que uma dificuldade contamine o resto da vida."),
  ("O princípio da ordem interior","Levar o estresse do trabalho para casa, o medo para o treino, a culpa do passado para o presente: a desordem exterior é reflexo de uma desordem interior."),
  ("Os papéis mudam, o caráter permanece","Ser integral não é ser perfeito, é estar inteiro em cada papel. A harmonia não nasce da igualdade de tempo, mas da qualidade de presença.")],
 "ikigai": [
  ("Eudaimonia e Ikigai","Se a Eudaimonia é o estado de harmonia interior, o Ikigai é o caminho que leva até lá. Aristóteles falava de areté, o cultivo das virtudes; os japoneses, de kaizen, o aperfeiçoamento constante."),
  ("Quando as quatro forças se alinham","A vida ganha sentido e a felicidade aparece como consequência da integridade, não como meta perseguida."),
  ("No Iron Week","As conversas, a natureza e o silêncio criam o espaço para revisitar essas quatro perguntas com honestidade, longe do ruído da rotina.")],
}

def build():
    P = {}
    # 6.1 visão geral
    tool_cards = [{"img":im,"k":num,"h":nome,"p":sub,"href":f"/ferramentas/{slug}/"} for slug,num,nome,sub,im,*_ in T]
    b = hero("6.1 · Ferramentas Iron", "Ferramentas para transformar percepção em <em>escolha</em>.", "O corpo produz experiência, a filosofia oferece linguagem e as ferramentas ajudam a levar o que foi percebido para a agenda, os hábitos e as relações. Cada uma pode ser aplicada no dia a dia, muito depois da imersão.", S+"varie-3.webp", ["8 ferramentas","Reflexões práticas","Apostila completa"], btn("Baixar a apostila (PDF)", PDF, "ghost", ARROW, True))
    b += section(head("A caixa de ferramentas", "Oito instrumentos do <em>Método Iron</em>.", "Escolha uma ferramenta e experimente a reflexão prática proposta. Não há ordem obrigatória.") + cards(tool_cards, 3))
    b += section(head("A revolução silenciosa", "A excelência pessoal como a forma mais elevada de <em>revolução</em>.", "O mundo começa a melhorar quando pessoas suficientes decidem melhorar a si mesmas. Não com discursos grandiosos, mas com gestos consistentes. As ferramentas existem para isso.") + '<div class="chips stagger">' + "".join(f'<span class="chip">{x}</span>' for x in ["Leais","Saudáveis","Gratos","Gentis","Honestos","Resilientes","Generosos","Preparados","Focados","Disciplinados","Independentes","Determinados","Visionários","Responsáveis"]) + '</div>', "ink2")
    b += section(split("Material complementar", "A apostila Iron Week: um mapa em <em>constante movimento</em>.", "<p class='lead'>Uma coletânea viva de princípios, conceitos e práticas que emergiram das experiências de quem passou pelo Iron Week. Não é um manual fixo: foi elaborada para ser sentida antes de ser lida.</p>", S+"octogono-1.webp", extra=f'<div class="btns rv d3">{btn("Abrir a apostila", PDF, "primary", ARROW, True)}</div>'), "paper")
    b += bridge("7.3 · Iron 365", "Uma ferramenta por mês: o calendário anual para praticar o método o ano inteiro.", "Ver o ciclo anual", "/iron-365/ciclo-anual/", S+"usate-1.webp")
    b += nexts([("Método","O Método Iron",sc("metodo"),S+"octogono.webp"),("Iron 365","A prática contínua",sc("iron365"),S+"flavio-3.webp"),("Comunidade","Pratique junto",sc("comunidade"),S+"grupo-feminino.webp")])
    b += cta("Aprenda as ferramentas <em>vivendo</em>.", "No Iron Week, cada ferramenta ganha corpo em uma experiência real.", "6.1 Ferramentas Iron", S+"rangel.webp")
    P["ferramentas"] = page("ferramentas","Ferramentas Iron","Oito ferramentas práticas do Método Iron para levar a experiência para a vida cotidiana.",b,"ferramentas","6.1 Ferramentas Iron",S+"varie-3.webp")

    for i,(slug,num,nome,sub,im,lead,blocks,qs,(q,who)) in enumerate(T):
        cols = 2 if len(blocks) in (4,) else 3
        b = hero(f"{num} · Ferramentas Iron", f"{nome}: <em>{(sub[0].lower() if not sub.startswith('Ulisses') else sub[0])+sub[1:-1]}</em>.", lead, im, short=True)
        b += section(head("Como funciona", f"{nome}, na <em>prática</em>.") + cards([{"icon":ic,"h":h,"p":p} for ic,h,p in blocks], cols))
        b += section(head("Aprofundamento", f"{nome}, em <em>profundidade</em>.") + cards([{"k":f"0{k+1}","h":h,"p":p} for k,(h,p) in enumerate(DEEP[slug])], 3), "ink2")
        b += section('<div class="split"><div><p class="tag rv"><i></i>Reflexão prática</p><h2 class="words" style="margin-bottom:22px">Reserve alguns minutos e <em>escreva</em>.</h2><p class="lead rv d2">As perguntas não pedem respostas prontas. Pedem presença.</p></div><div>' + steps([(f"Pergunta {k+1}", x) for k,x in enumerate(qs)]) + '</div></div>', "paper")
        b += section(quote(q, who), "forest")
        others = [T[(i+1)%len(T)], T[(i+2)%len(T)]]
        b += nexts([(o[1], o[2], f"/ferramentas/{o[0]}/", o[4]) for o in others] + [("6.1","Todas as ferramentas","/ferramentas/",S+"varie-3.webp")], "Outras ferramentas")
        b += cta(f"Viva o {nome} na <em>prática</em>.", "Três dias para transformar ferramentas em hábitos. Escolha sua edição de 2027.", f"{num} {nome}", im, ("Baixar a apostila", PDF))
        P[f"ferramentas/{slug}"] = page(f"ferramentas/{slug}", nome, f"{nome}: {sub} Ferramenta do Método Iron com reflexão prática.", b, "ferramentas", f"{num} {nome}", im)
    return P
