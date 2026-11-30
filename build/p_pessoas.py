from lib import *
S = "/assets/img/site/"; PE = "/assets/img/pessoas/"

PROFS = [
 # slug, num, nome, papel, retrato, foto ação, instagram, lead, credenciais, no Iron (atividade, quando, o que faz), vídeos [(id,label,vertical)], citação
 ("andrea","3.1","Andrea De Socio","Idealizador do Iron Week · Filosofia prática",PE+"andrea.webp",S+"varie-3.webp","https://www.instagram.com/desocioandrea/",
  "Idealizador do Iron Week e criador do Método Iron. É quem traduz a filosofia clássica em ferramentas práticas para a vida cotidiana.",
  ["Idealizador do Iron Week e criador do Método Iron","Administrador do Eco Hotel Oceanomare","Foi juiz de basquete na 1ª divisão profissional da Itália","Apaixonado por filosofia e literatura clássica"],
  ("Filosofia prática","Sábado, 14h","Conduz a conversa sobre as ferramentas do Método e o Oráculo de Delfos: conhece-te a ti mesmo. Também está presente na abertura e no encerramento de cada edição."),
  [("1TSfBlV4LO9i1aiWFEy5EfJTYkokuBiBf","Andrea apresenta o Iron Week",True),("1v-4sYAkNBBW-QL-FhnO0gp-F31E-prdC","Uma pausa para seguir melhor",True)],
  ("Eu entendo o Iron Week como uma pausa necessária para sairmos do automático e voltarmos mais equilibrados, com uma visão mais clara do nosso caminho.","Andrea De Socio")),
 ("rangel","3.3","Rangel Farias","Muay Thai · presença e retorno",S+"muaythai-5.webp",S+"rangel.webp","https://www.instagram.com/rangelfarias_muaythai/",
  "Atleta profissional de luta, Rangel leva para o Octógono a força, o equilíbrio e a presença do Muay Thai.",
  ["Atleta profissional de Muay Thai, MMA e Kickboxing","Faixa preta em Jiu-Jitsu","Treina no Brasil e no mundo com grandes nomes da luta"],
  ("Muay Thai","Sexta, 10h30","Força, equilíbrio, presença e direcionamento da energia. Uma aula para todos os níveis, onde a técnica serve à atenção e ao autodomínio."),
  [("1N_TPOLIxKP9ipfpIvXtQ6qx3TIQfGnUs","Rangel no Iron Week",True),("17Rp675V361hXK8hneAI1KtqCKi2DPzwn","Treino de Muay Thai",True)],
  ("Aquele que vence a si mesmo é o mais poderoso de todos os guerreiros.","Confúcio")),
 ("flavio","3.2","Flávio Andrade","Funcional · CrossFit · Flow",S+"flavio-6.webp",S+"flavio-3.webp","https://www.instagram.com/coachflavioandrade/",
  "Movimento com propósito para um corpo mais forte, consciente e presente. Flávio conduz o treino que fecha a tarde de sábado.",
  ["Bacharel em Educação Física, pós-graduado em treinamento esportivo","Especialista em natação e duas vezes Ironman","3º colocado no Campeonato Brasileiro de CrossFit"],
  ("Funcional, CrossFit e Flow","Sábado, 15h30","Sentir o corpo em movimento, com intensidade adaptada a cada participante. Um treino para reconhecer limites e ir além com responsabilidade."),
  [("1yXLYXvWiuMDsPqSRc3WYuICGGZKiHD1F","Flávio no Iron Week",True),("13Kbu81KbNUn16eP4UWl9IE_MtE59gE-z","Treino com Flávio",True)],
  ("Treinar não é apenas exigir do corpo: é conhecer seus limites e desenvolver coragem.","Método Iron")),
 ("ian","3.6","Ian Toro","Defesa pessoal · Educação biocêntrica",S+"defesa.webp",S+"ian.webp","https://www.instagram.com/pulodotoro/",
  "Ian trabalha presença e decisão sob pressão. Na defesa pessoal, a pergunta é uma só: quando a pressão vem, como você sustenta sua escolha?",
  ["Treinador de forças especiais no combate ao terrorismo no Oriente Médio","Treinou membros da família real dos Emirados Árabes Unidos","Formou equipes de proteção presidencial de países em conflito"],
  ("Defesa pessoal e educação biocêntrica","Sexta, 14h · Domingo, 10h15","Na sexta, a defesa pessoal treina o espaço entre estímulo e resposta. No domingo, a educação biocêntrica promove encontro e conexão para concluir a experiência."),
  [("193FCTAspUDCDhitwiitUP7TFEqifPy9m","Os professores do Iron Week",True)],
  ("Entre o estímulo e a resposta existe um espaço. É nele que está a nossa liberdade.","Inspirado em Viktor Frankl")),
 ("sergio","3.4","Sérgio Machado","Aventura · Natureza · Ikigai",PE+"sergio.webp",S+"usate-1.webp",None,
  "Mais de 30 anos em atividades de aventura. Sérgio e a equipe Adrenailha conduzem a canoa havaiana e a conversa sobre Ikigai diante do mar.",
  ["Mais de 30 anos em atividades de aventura","Trilha, sandboard e escalada","Recebe grupos do mundo inteiro na natureza de Florianópolis"],
  ("Canoa havaiana e Ikigai","Sábado, 6h45 e 9h30","Com a equipe Adrenailha, a canoa havaiana na Lagoa da Conceição. Em seguida, na Praia do Saquinho, uma conversa sobre sentido e direção."),
  [("1SyCb7YRk7Z7KOPc89GD8KwI99zt1fqvl","Sérgio no Iron Week",True)],
  ("O Ikigai é a razão pela qual você acorda todas as manhãs.","Tradição japonesa")),
 ("felipe-marx","3.5","Felipe Marx","Respiração · Profissional convidado",PE+"felipe.webp",S+"respiracao-1.webp","https://www.instagram.com/felipemarx/",
  "Profissional convidado em edições do Iron Week para conduzir a respiração: perceber ritmo, tensão, presença e resposta.",
  ["Técnicas que ativam o sistema nervoso parassimpático","Relaxamento, com menos estresse e ansiedade","Mais conexão com o presente e controle nas reações e decisões"],
  ("Respiração","Sexta, 16h (conforme a edição)","A respiração como linguagem para a dicotomia do controle. A condução da prática pode variar conforme a edição: a equipe confirma o profissional de cada data."),
  [("1xQTFIVPwskeUmhvcSEwyu70NwSOj0TbF","Respiração no Iron Week",True)],
  ("Antes de reagir, respire. Antes de julgar, observe.","Apostila Iron Week")),
]

def build():
    P = {}
    for i,(slug,num,nome,papel,ret,acao,ig,lead,cred,(ativ,quando,oque),vids,(q,who)) in enumerate(PROFS):
        b = hero(f"{num} · Pessoas", f"{nome.split()[0]} <em>{' '.join(nome.split()[1:])}</em>", lead, acao, [papel], short=True)
        b += section(split("Quem é", f"{E(nome)}", checks(cred) + (f'<div class="btns">{btn("Instagram", ig, "ghost", ARROW, True)}</div>' if ig else ""), ret))
        b += section(f'<div class="split rev"><div><p class="tag rv"><i></i>No Iron Week</p><h2 class="words" style="margin-bottom:16px">{E(ativ)}</h2><p class="chip rv d1" style="display:inline-block;margin-bottom:18px">{E(quando)}</p><p class="lead rv d2">{E(oque)}</p></div><div class="media oct rv-img"><img src="{acao}" alt="" loading="lazy"></div></div>', "paper")
        vv = "".join(video(v, lbl, vertical=vert) for v, lbl, vert in vids)
        cols = "repeat(2,minmax(0,340px))" if len(vids) > 1 else "minmax(0,360px)"
        b += section(head("Em vídeo", f"{E(nome.split()[0])} no <em>Iron Week</em>.", "Trechos reais das edições. Toque para assistir.") + f'<div style="display:grid;grid-template-columns:{cols};gap:16px;justify-content:start">{vv}</div>')
        b += section(quote(q, who), "forest")
        others = [PROFS[(i+1)%len(PROFS)], PROFS[(i+2)%len(PROFS)]]
        b += nexts([(o[1], o[2], f"/pessoas/{o[0]}/", o[4]) for o in others] + [("Temazcal","Michelly e Lionel","/pessoas/temazcal/",S+"temazcal-1.webp")], "Conheça a equipe")
        b += cta(f"Viva o Iron Week com {E(nome.split()[0])} e a <em>equipe</em>.", "A composição da equipe pode variar por edição; a presença dos profissionais é confirmada para cada data.", f"{num} Pessoas · {nome}", acao, ("Ver o cronograma","/cronograma/"))
        P[f"pessoas/{slug}"] = page(f"pessoas/{slug}", nome, f"{nome} · {papel}. Conheça quem conduz a experiência Iron Week.", b, "pessoas", f"{num} Pessoas · {nome}", ret)

    # Temazcal: Michelly e Lionel
    b = hero("3.7 · Pessoas", "Temazcal: <em>Michelly</em> e <em>Lionel</em>.", "O temazcal abre a sexta-feira do Iron Week. Com Michelly nas edições feminina e mista; com Lionel na masculina.", S+"temazcal-4.webp", ["Sexta, 6h","Espaço Eucaliptos"], short=True)
    b += section(split("A prática", "Calor, escuro e <em>respiração</em>.", "<p class='lead'>Uma tradição ancestral de purificação, vivida como preparação mental: controle, tomada de decisão e presença antes do primeiro treino do dia.</p>" + checks(["Respeita os limites de cada participante","Conduzida por profissionais experientes","Integra corpo, mente e espírito em uma mesma vivência"]), S+"temazcal-2.webp"))
    b += section(gallery([S+"temazcal-1.webp",S+"temazcal-3.webp",S+"temazcal-4.webp",S+"temazcal-2.webp",S+"recovery.webp",S+"respiracao-1.webp"]), "ink2")
    b += nexts([("3.1","Andrea De Socio","/pessoas/andrea/",PE+"andrea.webp"),("3.3","Rangel Farias","/pessoas/rangel/",S+"rangel.webp"),("5.5","Chronos e Kairos","/metodo/chronos-e-kairos/",S+"temazcal-4.webp")], "Conheça a equipe")
    b += cta("Comece a sexta-feira no <em>temazcal</em>.", "Escolha sua edição de 2027.", "3.7 Pessoas · Temazcal", S+"temazcal-1.webp")
    P["pessoas/temazcal"] = page("pessoas/temazcal","Temazcal · Michelly e Lionel","O temazcal no Iron Week, com Michelly (edições feminina e mista) e Lionel (edição masculina).",b,"pessoas","3.7 Pessoas · Temazcal",S+"temazcal-1.webp")
    return P
