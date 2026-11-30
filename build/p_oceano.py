from lib import *
S = "/assets/img/site/"

def build():
    P = {}
    rel = lambda a, b, c: nexts([a, b, c])
    O = {
     "espaco": ("2.1","Seu espaço"), "agora": ("2.2","A Ágora e o Octógono"), "gastronomia": ("2.3","Gastronomia"),
     "natureza": ("2.4","Natureza"), "recovery": ("2.5","Recovery"), "habitat": ("2.6","O habitat do Método"),
    }
    def nx(*keys):
        ims = {"espaco":S+"apartamento.webp","agora":S+"octogono-4.webp","gastronomia":S+"food.webp","natureza":S+"horizon.webp","recovery":S+"massagem.webp","habitat":S+"oceanomare.webp"}
        return nexts([(O[k][0], O[k][1], f"/oceanomare/{k}/", ims[k]) for k in keys])

    # 2.1 Seu espaço
    b = hero("2.1 · Oceanomare", "Um espaço só seu, no meio da <em>Mata Atlântica</em>.", "No Iron Week, cada participante fica em chalé individual. Privacidade para descansar, silêncio para integrar o que foi vivido no dia.", S+"espaco.webp", ["Chalé individual","Café da manhã","Noite extra de cortesia"])
    b += section(split("Hospedagem", "Descanso também é <em>parte do método</em>.", "<p class='lead'>Intensidade e pausa pertencem ao mesmo método. Depois de um dia de movimento, desafio e reflexão, o chalé é o lugar de recuperar energia e organizar o que foi percebido.</p>" + checks(["Chalé individual de quinta a domingo","Noite de domingo para segunda como cortesia, com café da manhã","Natureza, privacidade e silêncio ao redor"]), S+"apartamento.webp"))
    b += section(quote("Sair da rotina não significa fugir da vida, mas observá-la de outro ponto para retornar a ela com mais consciência.", "Método Iron"), "forest")
    b += nx("agora","natureza","habitat")
    b += cta("Seu chalé está <em>esperando</em>.", "Escolha uma das três edições de 2027 e fale com a equipe.", "2.1 Oceanomare · Seu espaço", S+"oceanomare.webp", ("Como funciona", sc("como")))
    P["oceanomare/espaco"] = page("oceanomare/espaco","Oceanomare · Seu espaço","Chalé individual em meio à Mata Atlântica: privacidade e silêncio para integrar a experiência Iron Week.",b,"oceano","2.1 Oceanomare · Seu espaço",S+"espaco.webp")

    # 2.2 Ágora e Octógono
    b = hero("2.2 · Oceanomare", "Onde o grupo se <em>encontra</em>.", "O Octógono, o Centro de Eventos e as salas do Oceanomare são o palco do treino, da conversa e da filosofia prática. A tipografia do Iron Week nasce da ágora: o lugar onde as atividades acontecem.", S+"octogono-3.webp", ["Octógono","Centro de Eventos","Sala Autunno","Sala Primavera"])
    b += section(head("Os espaços", "Cada lugar tem uma <em>função</em>.") + cards([
        {"img":S+"octogono-4.webp","k":"Octógono","h":"Treino e presença","p":"Muay Thai, defesa pessoal, respiração e CrossFit sob as árvores. O corte octogonal da identidade Iron vem daqui."},
        {"img":S+"vetrine-4.webp","k":"Centro de Eventos","h":"Encontro e partilha","p":"Jantar de boas-vindas, refeições e conversas que transformam experiência em percepção."},
        {"img":S+"varie-3.webp","k":"Salas Autunno e Primavera","h":"Reflexão e encerramento","p":"Café da manhã, filosofia prática e a cerimônia de encerramento do domingo."}]))
    b += section(split("A ágora", "Um espaço público para uma <em>conversa interior</em>.", "<p class='lead'>Na Grécia antiga, a ágora era o lugar onde as pessoas se reuniam para pensar juntas. No Iron Week, a mesma ideia ganha forma: um grupo pequeno, de 24 pessoas, que se move, conversa e reflete lado a lado.</p>", S+"octogono-1.webp", rev=True), "paper")
    b += nx("espaco","gastronomia","habitat")
    b += cta("Venha ocupar o <em>seu lugar</em> no grupo.", "24 participantes por edição. Fale com a equipe.", "2.2 Oceanomare · Ágora", S+"octogono.webp", ("Ver o cronograma","/cronograma/"))
    P["oceanomare/agora"] = page("oceanomare/agora","Oceanomare · Ágora e Octógono","Octógono, Centro de Eventos e salas: os espaços onde o grupo Iron Week treina, conversa e reflete.",b,"oceano","2.2 Oceanomare · Ágora",S+"octogono-3.webp")

    # 2.3 Gastronomia
    b = hero("2.3 · Oceanomare", "O cuidado também se serve à <em>mesa</em>.", "Todas as refeições e bebidas não alcoólicas estão incluídas, pensadas para acompanhar a intensidade e a recuperação de cada dia.", S+"food.webp", ["Todas as refeições","Bebidas não alcoólicas","Convivência"])
    b += section(split("Alimentação", "Comer bem é parte da <em>recuperação</em>.", "<p class='lead'>Refeições equilibradas, ingredientes frescos e tempo para comer com calma. A mesa também é lugar de convivência: muitas das conversas mais importantes do Iron Week acontecem ali.</p>", S+"alimentacao-1.webp"))
    b += section(gallery([S+"massagem-1.webp",S+"alimentacao-2.webp",S+"massagem-2.webp",S+"food.webp",S+"alimentacao-1.webp",S+"vetrine-4.webp"]), "ink2")
    b += section(quote("O que entra no corpo se transforma em energia; o que entra na mente se transforma em destino.", "Apostila Iron Week · A prática contínua"), "forest")
    b += nx("recovery","natureza","habitat")
    b += cta("Chegue com fome de <em>experiência</em>.", "Alimentação completa incluída em todas as edições de 2027.", "2.3 Oceanomare · Gastronomia", S+"alimentacao-2.webp", ("All inclusive","/all-inclusive/"))
    P["oceanomare/gastronomia"] = page("oceanomare/gastronomia","Oceanomare · Gastronomia","Todas as refeições e bebidas não alcoólicas incluídas: alimentação que acompanha a jornada Iron Week.",b,"oceano","2.3 Oceanomare · Gastronomia",S+"food.webp")

    # 2.4 Natureza
    b = hero("2.4 · Oceanomare", "A natureza como <em>professora</em>.", "Mata Atlântica, lagoa e mar. A natureza reduz o ruído cotidiano e cria condições para a observação, o desafio e o silêncio.", S+"horizon.webp", ["Mata Atlântica","Lagoa da Conceição","Praia do Saquinho"])
    b += section(head("Ao ar livre", "Movimento, sentido e <em>silêncio</em>.") + cards([
        {"img":S+"usate-1.webp","k":"Lagoa da Conceição","h":"Canoa havaiana","p":"Movimento sincronizado e conexão com a água, com a equipe Adrenailha, no sábado de manhã."},
        {"img":S+"jump.webp","k":"Praia do Saquinho","h":"Ikigai","p":"Uma conversa sobre sentido e direção com Sérgio Machado, diante do mar."},
        {"img":S+"temazcal-4.webp","k":"Espaço Eucaliptos","h":"Temazcal","p":"O calor, o escuro e a respiração como preparação mental no início da sexta-feira."}]))
    b += section(split("Respeito à natureza", "Um dos <em>valores</em> do Iron Week.", "<p class='lead'>O estilo do Iron Week é feito de luz natural e ambiente aberto. Estar em meio à natureza não é cenário: é linguagem do método. Ela desacelera, desafia e lembra a escala certa das coisas.</p>", S+"vetrine-6.webp", rev=True), "paper")
    b += nx("recovery","espaco","habitat")
    b += cta("Respire outro <em>ritmo</em>.", "Três edições em Florianópolis em 2027.", "2.4 Oceanomare · Natureza", S+"horizon.webp", ("Próximas datas","/proximas-datas/"))
    P["oceanomare/natureza"] = page("oceanomare/natureza","Oceanomare · Natureza","Mata Atlântica, lagoa e mar: a natureza como linguagem do Método Iron.",b,"oceano","2.4 Oceanomare · Natureza",S+"horizon.webp")

    # 2.5 Recovery
    b = hero("2.5 · Oceanomare", "Intensidade e pausa no <em>mesmo método</em>.", "Massagem, sauna e jacuzzi fazem parte de todos os dias do Iron Week. A recuperação física fecha o ciclo e prepara para o próximo.", S+"massagem.webp", ["Massagem","Sauna","Jacuzzi","Experiência do gelo"])
    b += section(head("Recuperar para integrar", "O corpo também precisa de <em>tempo</em>.") + cards([
        {"icon":"heart","h":"Massagem","p":"Cuidado manual para soltar o que o treino acumulou e devolver presença ao corpo."},
        {"icon":"fire","h":"Sauna","p":"Calor que relaxa, ativa a circulação e convida ao silêncio."},
        {"icon":"water","h":"Jacuzzi","p":"Água morna e convivência no fim do dia, depois da intensidade."},
        {"icon":"ice","h":"Experiência do gelo","p":"Presença diante do desafio: a banheira de gelo ensina a respirar antes de reagir."}], 2))
    b += section(gallery([S+"gelo-2.webp",S+"massagem.webp",S+"gelo-3.webp",S+"gelo-1.webp",S+"gelo.webp",S+"recovery.webp"]), "ink2")
    b += nx("gastronomia","natureza","habitat")
    b += cta("O cuidado já está <em>incluído</em>.", "Recovery durante toda a imersão, em todas as edições.", "2.5 Oceanomare · Recovery", S+"gelo-2.webp", ("All inclusive","/all-inclusive/"))
    P["oceanomare/recovery"] = page("oceanomare/recovery","Oceanomare · Recovery","Massagem, sauna, jacuzzi e a experiência do gelo: recuperação física como parte do Método Iron.",b,"oceano","2.5 Oceanomare · Recovery",S+"massagem.webp")

    # 2.6 Habitat do Método (substitui o link comercial do hotel)
    b = hero("2.6 · Oceanomare", "Não é hospedagem. É o <em>habitat</em> do Método Iron.", "Mata Atlântica, privacidade, silêncio, espaços de movimento, água, alimentação, convivência, descanso e recovery: tudo reduz o ruído cotidiano e cria condições para observar e integrar.", S+"oceanomare.webp", ["Rio Vermelho · Florianópolis","Desde a primeira edição"])
    b += section(head("Por que o Oceanomare", "O ambiente também <em>conduz</em> a experiência.") + steps([
        ("Distância da rotina","Sair do automático exige distância. A natureza ao redor e a privacidade do espaço tornam os padrões mais visíveis."),
        ("Tudo no mesmo lugar","Treino, recovery, refeições, descanso e reflexão a poucos passos. Menos logística, mais presença."),
        ("Um grupo pequeno","24 participantes por edição: o espaço comporta a intimidade necessária para relações genuínas."),
        ("Retorno com consciência","A pausa não é fuga: é observar a vida de outro ponto para voltar a ela com mais clareza.")]))
    b += section(split("Endereço", "Eco Hotel <em>Oceanomare</em>.", "<p class='lead'>Rodovia João Gualberto Soares, 5158 · Rio Vermelho · Florianópolis · SC.</p><p class='muted' style='margin-top:12px'>O Oceanomare é administrado por Andrea De Socio, idealizador do Iron Week e criador do Método Iron.</p>", S+"vetrine-6.webp", extra=f'<div class="btns rv d3">{btn("Como funciona o Iron Week", sc("como"), "ghost")}</div>'), "paper")
    b += bridge("1.1 · A experiência", "O habitat é o cenário. A experiência é o que acontece nele em três dias.", "Conhecer a experiência", "/experiencia/", S+"octogono-3.webp")
    b += nx("espaco","agora","natureza")
    b += cta("Viva o Método Iron no seu <em>habitat</em>.", "Escolha sua edição de 2027 e fale com a equipe.", "2.6 Oceanomare · Habitat", S+"quadra.webp", ("Próximas datas","/proximas-datas/"))
    P["oceanomare/habitat"] = page("oceanomare/habitat","Oceanomare · O habitat do Método","O Eco Hotel Oceanomare não é apenas hospedagem: é o habitat do Método Iron, em Florianópolis.",b,"oceano","2.6 Oceanomare · Habitat",S+"oceanomare.webp")
    return P
