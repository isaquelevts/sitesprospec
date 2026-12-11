"""Monta a página /dobra1 em elementos atômicos (V4) do Elementor, pelo elementor/build-composition.

Uso: python3 dobra1/wordpress/v4/montar.py  -> grava partes/parte-N.json (uma chamada build-composition por parte)
O conteúdo é o da /dobra1 de 11/12/2026, já com as correções do briefing de 09/12.
Velocidade: sem carrossel com script (faixa de rolagem lateral com imagens lazy), vídeos do YouTube com lazyload,
foto do casal em WebP (biblioteca de mídia), só a fonte Inter.
"""
import json
import pathlib

AQUI = pathlib.Path(__file__).resolve().parent
CHECKOUT = "https://pay.hotmart.com/H105339363E"   # mesmo link da /dobra1, sem alteração

# ---------- estilos (sem classes globais: o servidor recusou criar) ----------
OURO = "#C9A06A"
FUNDO, FUNDO2, CARTAO = "#0F0F0F", "#141414", "#1A1A1A"
TXT, TXT_MEIO, TXT_MUDO = "#F0EDE7", "#A8A49C", "#7D7974"
FONTE = "font-family: Inter;"

def secao(fundo=FUNDO):
    return f"display: block; padding: 6rem 1.5rem; background-color: {fundo}; @media(--mobile) {{ padding: 4rem 1.25rem; }}"

MIOLO = "display: flex; flex-direction: column; align-items: center; gap: 1.25rem; max-width: 760px; margin: 0 auto; padding: 0; text-align: center;"
MIOLO_LARGO = MIOLO.replace("max-width: 760px", "max-width: 1040px")
ROTULO = f"{FONTE} color: {OURO}; font-size: 0.75rem; line-height: 1.4; font-weight: 700; letter-spacing: 0.2em; text-transform: uppercase;"
H2 = f"{FONTE} color: {TXT}; font-size: 2.5rem; line-height: 1.15; font-weight: 800; letter-spacing: -0.02em; @media(--mobile) {{ font-size: 1.75rem; }}"
H3 = f"{FONTE} color: {TXT}; font-size: 1.25rem; line-height: 1.3; font-weight: 700;"
TEXTO = f"{FONTE} color: {TXT_MEIO}; font-size: 1.0625rem; line-height: 1.7; font-weight: 400; @media(--mobile) {{ font-size: 1rem; }}"
CARTAO_S = f"display: flex; flex-direction: column; gap: 0.75rem; padding: 1.75rem; background-color: {CARTAO}; border: 1px solid rgba(201,160,106,0.18); border-radius: 14px; text-align: left;"
BOTAO = (f"{FONTE} display: inline-block; padding: 1.1rem 2.25rem; border-radius: 10px; "
         f"background: linear-gradient(135deg, #C9A06A 0%, #E2C597 100%); color: #1A120A; font-size: 1rem; font-weight: 700; "
         f"line-height: 1.3; text-align: center; transition: transform 0.2s; &:hover {{ transform: translateY(-2px); }} "
         f"@media(--mobile) {{ display: block; width: 100%; }}")
MICRO = f"{FONTE} color: {TXT_MUDO}; font-size: 0.8125rem; line-height: 1.5;"
GRADE3 = "display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; width: 100%; padding: 0; @media(--mobile) { grid-template-columns: 1fr; }"
GRADE2 = "display: grid; grid-template-columns: repeat(2, 1fr); gap: 1rem; width: 100%; padding: 0; @media(--mobile) { grid-template-columns: 1fr; }"


class Parte:
    def __init__(self):
        self.xml, self.cfg, self.sty, self.ed = [], {}, {}, {}
        self.n = 0

    def _id(self, nome):
        self.n += 1
        return f"{nome} {self.n:03d}"

    def abre(self, tipo, nome, estilo=None, cfg=None, decorativo=False):
        cid = self._id(nome)
        self.xml.append(f'<{tipo} configuration-id="{cid}">')
        if estilo: self.sty[cid] = estilo
        if cfg: self.cfg[cid] = cfg
        if decorativo: self.ed[cid] = {"decorative": True}
        return cid

    def fecha(self, tipo):
        self.xml.append(f"</{tipo}>")

    def folha(self, tipo, nome, cfg=None, estilo=None):
        cid = self._id(nome)
        self.xml.append(f'<{tipo} configuration-id="{cid}"/>')
        if cfg: self.cfg[cid] = cfg
        if estilo: self.sty[cid] = estilo
        return cid

    # atalhos
    def rotulo(self, t): return self.folha("e-paragraph", "Rótulo", {"paragraph": t, "tag": "p"}, ROTULO)
    def h2(self, t, extra=""): return self.folha("e-heading", "Título", {"tag": "h2", "title": t}, H2 + extra)
    def h3(self, t, extra=""): return self.folha("e-heading", "Subtítulo", {"tag": "h3", "title": t}, H3 + extra)
    def p(self, t, extra="", nome="Texto"): return self.folha("e-paragraph", nome, {"paragraph": t, "tag": "p"}, TEXTO + extra)
    def micro(self, t, extra=""): return self.folha("e-paragraph", "Microtexto", {"paragraph": t, "tag": "p"}, MICRO + extra)
    def botao(self, texto, destino="#oferta", extra=""):
        return self.folha("e-button", "Botão", {"text": texto, "link": {"destination": destino, "isTargetBlank": False, "tag": "a"}}, BOTAO + extra)

    def seta(self, nome, cor):
        cid = self.abre("e-accordion-item-icon", nome, f"width: 1rem; height: 1rem; color: {cor};")
        self.folha("e-svg", nome + " ícone", {"svg": {"value": "fa-solid fa-chevron-down", "library": "fa-solid"}}, f"width: 0.85rem; height: 0.85rem; color: {cor};")
        self.fecha("e-accordion-item-icon")

    def json(self, extra_args=None):
        a = {"xml_structure": "".join(self.xml), "element_config": self.cfg, "style": self.sty}
        if self.ed: a["editor_settings"] = self.ed
        if extra_args: a.update(extra_args)
        return a


# ======================= PARTE 1: topo, erro, o que é =======================
p1 = Parte()
s = p1.abre("e-div-block", "Topo", (
    "display: block; padding: 7rem 1.5rem 6rem; background-color: #0F0F0F; "
    "background-image: linear-gradient(180deg, rgba(15,15,15,0.72) 0%, rgba(15,15,15,0.92) 100%), "
    "url(https://doloteaobra.com.br/wp-content/uploads/2026/07/section_dobra_1_retomada.webp); "
    "background-size: cover; background-position: center; @media(--mobile) { padding: 4.5rem 1.25rem 4rem; }"),
    {"tag": "header"})
p1.abre("e-flexbox", "Topo miolo", MIOLO)
p1.rotulo("● Você assistiu à aula")
p1.folha("e-heading", "Título principal", {"tag": "h1", "title": 'Construa sua casa <em>gastando até 50% menos</em> que um imóvel pronto! Sem estourar orçamento, sem obra parada e sem ser enganado.'},
         f"{FONTE} color: {TXT}; font-size: 3rem; line-height: 1.12; font-weight: 800; letter-spacing: -0.02em; @media(--mobile) {{ font-size: 1.9rem; }}")
p1.p("O DOBRA é o processo completo, do terreno à chave na mão: o que fazer, quanto custa e quando agir em cada etapa. Um único erro na obra custa dezenas de milhares de reais — este método existe pra você não cometer nenhum.", f" color: #C9C5BD; max-width: 640px;")
p1.botao("Quero construir com economia e segurança", extra=" margin-top: 0.5rem;")
p1.micro("Acesso imediato • Garantia de 7 dias • Compra 100% segura via Hotmart")
p1.fecha("e-flexbox"); p1.fecha("e-div-block")

p1.abre("e-div-block", "O erro mais comum", secao(FUNDO), {"tag": "section"})
p1.abre("e-flexbox", "Erro miolo", MIOLO.replace("align-items: center", "align-items: flex-start").replace("text-align: center", "text-align: left"))
p1.rotulo("O erro mais comum — e o mais caro")
p1.h2("Quem começa sem processo, inicia sem saber se termina.")
p1.p("Você viu na aula o que acontece quando alguém compra o terreno errado, começa sem planejamento ou decide no escuro. Não é exagero: é o caminho mais comum — e o mais caro.")
p1.abre("e-flexbox", "Cartão na ponta do lápis", CARTAO_S + f" border: 1px solid {OURO}; margin-top: 0.75rem;")
p1.h3("Coloque na ponta do lápis", " font-size: 1.5rem;")
p1.p("Um terreno com problema de documentação, um projeto mal acompanhado ou uma obra sem planejamento financeiro consome facilmente R$&nbsp;30.000 a R$&nbsp;80.000 — mais do que muitas famílias conseguem economizar em anos. O processo completo do DOBRA custa menos do que 1&nbsp;m² de obra.")
p1.p("Saber que o erro existe já é um avanço. Mas saber não é o mesmo que ter o processo nas mãos.")
p1.fecha("e-flexbox"); p1.fecha("e-flexbox"); p1.fecha("e-div-block")

p1.abre("e-div-block", "O que é o DOBRA", secao(FUNDO2), {"tag": "section"})
p1.abre("e-flexbox", "O que é miolo", MIOLO_LARGO)
p1.rotulo("O que é o DOBRA?")
p1.h2("Não é mais um curso. É o Método DOBRA: o processo completo em 3 pilares.", " max-width: 760px;")
p1.p("Dentro do DOBRA você não recebe informação solta. Você recebe o caminho organizado para sair da dúvida e entrar na decisão com segurança. São 7 módulos, 1.000 minutos, 88 aulas e muitos bônus!", " max-width: 700px;")
p1.abre("e-grid", "Pilares", GRADE3 + " margin-top: 1rem;")
for n, t, d in (("01", "Como fazer", "O processo certo para a sua realidade, sem pular etapas e sem atalhos que custam caro depois."),
                ("02", "Quanto custa", "Sem achismo e sem surpresa. Os números reais, do jeito que quase ninguém mostra antes de começar."),
                ("03", "Quando fazer", "Sem pressa errada e sem atraso desnecessário. O momento certo para cada decisão.")):
    p1.abre("e-flexbox", f"Pilar {n}", CARTAO_S)
    p1.rotulo(f"Pilar {n}"); p1.h3(t); p1.p(d, " font-size: 0.95rem;")
    p1.fecha("e-flexbox")
p1.fecha("e-grid")
p1.botao("Quero construir com economia e segurança", extra=" margin-top: 1rem;")
p1.fecha("e-flexbox"); p1.fecha("e-div-block")

# ======================= PARTE 2: módulos e bônus =======================
MODULOS = [
    ("01", "Primeiro você, depois o imóvel", "Viabilidade e clareza — antes de qualquer decisão", None, []),
    ("02", "Planejamento financeiro", "Saber quanto custa de verdade — sem surpresas no meio do caminho", "12 aulas", [
        "Por que começar por aqui?", "Aprenda a analisar sua renda", "Diagnóstico financeiro", "Como funciona o financiamento?",
        "SBPE e MCMV: Entenda a diferença!", "Quanto cada renda financia", "Como funciona o valor da ENTRADA?",
        "Proporção segura: TERRENO x OBRA", "Introdução as proporções na planilha", "Planilha na prática: análise real de cada cenário",
        "Sondagem preliminar: TERRENO", "Sondagem preliminar de mercado: CONSTRUÇÃO"]),
    ("03", "Terreno", "Como escolher, analisar e evitar armadilhas que parecem oportunidades", "19 aulas", [
        "Por onde começar a procurar o terreno?", "Localização e infraestrutura", "Compre terreno pensando no projeto e na obra",
        "Diferença entre lote Rural, Comercial e Urbano", "Lotes Prontos X na Planta", "Atenção a taxa de condomínio",
        "Topografia - qual a importância?", "Dimensões e recuos", "Lote de Esquina e Meio de Quadra", "Lotes Novos vs. Proprietário",
        "Posição Solar - Como escolher?", "Posição Solar - Impactos na sua rotina", "Estudo de Solo", "Lote na prática: Declive",
        "Lote na prática: Pouco desnível e plano", "Riscos de lotes muito baratos", "Financiamento bancário, direto ou à vista",
        "Contrato de compra e venda: ATENÇÃO!", "Impostos e Taxas na compra do terreno"]),
    ("04", "Projeto", "O que exigir e como acompanhar cada etapa com segurança", "18 aulas", [
        "As consequências do PROJETO no processo de terreno e construção", "Impactos do projeto na sua rotina",
        "Principais erros no projeto e como evitar", "Que tipo de casa você deseja?", "Referência de mentragens",
        "Área útil e área total: Quase ninguém sabe!", "Casa térrea ou sobrado: como escolher?", "Como otimizar os espaços de m² no projeto",
        "Tenha clareza antes de buscar o arquiteto", "Como escolher o arquiteto", "O que deve incluir um projeto completo?",
        "Detalhes no projeto que encarecem a obra", "O que analisar antes de fechar com arquiteto?", "Cuidados no CONTRATO de arquitetura",
        "Primeira reunião com Arquiteto (Briefing)", "Projeto de interiores vale a pena?", "Inspirações de estilos arquitetônicos",
        "Projeto para: Moradia X venda"]),
    ("05", "Financiamento e burocracias", "Sem surpresas, sem trâmites que paralisam a obra", "12 aulas", [
        "Por que a Caixa Econômica Federal?", "Taxa de juros e correção", "Efeito da taxa de juros no orçamento NA PRÁTICA",
        "SAC e PRICE: formas de quitar o seu financiamento", "Utilização do FGTS", "Diferença de simulação e aprovação de crédito",
        "Correspondente: como escolher?", "Regras para aprovação de crédito", "Cenários de aprovação do crédito",
        "Custos que não entram no financiamento", "Simulação de crédito na prática", "Amortização - formas de reduzir o financiamento"]),
    ("06", "Construção", "Como acompanhar e proteger seu investimento do início ao fim", "16 aulas", [
        "A obra é a parte prática do projeto", "Métodos construtivos mais utilizados", "Construir: Por conta x Construtora",
        "Modelo de contrato: Empreitada global x Administração", "Itens não incluso nas cotações", "Como escolher a construtora",
        "Visita na obra já pronta na prática: cuidados", "Visita na obra em andamento na prática", "Presença do Arquiteto na obra",
        "O que pode influenciar nos custos da obra", "Trocas para um ótimo custo benefício", "Itens que você não deve economizar na obra",
        "Escolha dos acabamentos", "Formas de pagamento e impacto na execução", "Start da obra", "INSS e Regularização da obra"]),
    ("07", "Bônus", "Materiais e recursos exclusivos para o seu processo", None, []),
]

p2 = Parte()
p2.abre("e-div-block", "O que você recebe", secao(FUNDO), {"tag": "section"})
p2.abre("e-flexbox", "Recebe miolo", MIOLO_LARGO)
p2.rotulo("O que você recebe")
p2.h2("7 módulos. O processo completo.")
p2.p("Ao entrar no DOBRA, você acessa:")
p2.abre("e-accordion", "Módulos", f"width: 100%; max-width: 860px; margin-top: 0.75rem; border-top: 1px solid rgba(201,160,106,0.2); text-align: left;",
        {"default_state": "all_collapsed", "max_expanded": "one", "show_icon": True})
for num, nome, sub, aulas, lista in MODULOS:
    p2.abre("e-accordion-item", f"Módulo {num}", "border-bottom: 1px solid rgba(201,160,106,0.2);")
    p2.abre("e-accordion-item-header", f"Cabeçalho {num}", "padding: 1.25rem 0.25rem; gap: 1rem; cursor: pointer;")
    p2.abre("e-accordion-item-title", f"Título {num}")
    p2.abre("e-flexbox", f"Título {num} linha", "display: flex; flex-direction: row; align-items: flex-start; gap: 1rem; padding: 0;")
    p2.folha("e-paragraph", f"Número {num}", {"tag": "p", "paragraph": num}, f"{FONTE} color: {OURO}; font-size: 0.85rem; font-weight: 700; line-height: 1.6; cursor: pointer;")
    p2.abre("e-flexbox", f"Título {num} textos", "display: flex; flex-direction: column; gap: 0.2rem; padding: 0;")
    p2.folha("e-paragraph", f"Nome {num}", {"tag": "p", "paragraph": nome}, f"{FONTE} color: {TXT}; font-size: 1rem; font-weight: 700; line-height: 1.4; cursor: pointer;")
    p2.folha("e-paragraph", f"Resumo {num}", {"tag": "p", "paragraph": sub}, f"{FONTE} color: {TXT_MUDO}; font-size: 0.875rem; line-height: 1.5; cursor: pointer;")
    if aulas:
        p2.folha("e-paragraph", f"Aulas {num} contagem", {"tag": "p", "paragraph": aulas}, f"{FONTE} color: {OURO}; font-size: 0.75rem; font-weight: 700; line-height: 1.5; cursor: pointer;")
    p2.fecha("e-flexbox"); p2.fecha("e-flexbox")
    p2.fecha("e-accordion-item-title")
    p2.seta(f"Seta {num}", TXT_MUDO)
    p2.fecha("e-accordion-item-header")
    p2.abre("e-accordion-item-content", f"Aulas {num}", "padding: 0 0.25rem 1.25rem 2.4rem;")
    if lista:
        p2.folha("e-paragraph", f"Lista de aulas {num}", {"tag": "p", "paragraph": "<br>".join("• " + a for a in lista)},
                 f"{FONTE} color: {TXT_MEIO}; font-size: 0.9rem; line-height: 1.9;")
    else:
        p2.folha("e-paragraph", f"Sem lista {num}", {"tag": "p", "paragraph": sub}, f"{FONTE} color: {TXT_MEIO}; font-size: 0.9rem; line-height: 1.7;")
    p2.fecha("e-accordion-item-content")
    p2.fecha("e-accordion-item")
p2.fecha("e-accordion")
p2.abre("e-grid", "Formato", GRADE3 + " max-width: 860px; margin-top: 1.5rem;")
for ic, t, d in (("🎬", "100% on demand", "Assista no seu ritmo, quantas vezes quiser, de qualquer dispositivo."),
                 ("📚", "E-book ao final de cada módulo", "Resumo completo de cada etapa para consultar sempre que precisar."),
                 ("⌛", "1 ano de acesso", "A todo o material do curso e às atualizações do período.")):
    p2.abre("e-flexbox", f"Formato {t}", CARTAO_S + " padding: 1.4rem; gap: 0.4rem;")
    p2.folha("e-paragraph", f"Ícone {t}", {"tag": "p", "paragraph": ic}, "font-size: 1.4rem; line-height: 1.2;")
    p2.folha("e-paragraph", f"Formato {t} título", {"tag": "p", "paragraph": t}, f"{FONTE} color: {TXT}; font-size: 0.95rem; font-weight: 700; line-height: 1.4;")
    p2.p(d, " font-size: 0.9rem; line-height: 1.6;")
    p2.fecha("e-flexbox")
p2.fecha("e-grid")
p2.fecha("e-flexbox"); p2.fecha("e-div-block")

p2.abre("e-div-block", "Bônus", secao(FUNDO2), {"tag": "section", "_cssid": "bonus"})
p2.abre("e-flexbox", "Bônus miolo", MIOLO_LARGO)
p2.rotulo("Lançamento semente")
p2.h2("Quem entrar agora ainda leva:")
p2.abre("e-grid", "Cartões de bônus", GRADE2 + " max-width: 860px; margin-top: 1rem;")
for rot, tit, desc, nota in (
    ("🎁 Bônus 1", "Videochamada individual com Richard (30 min)",
     "Ao vivo e personalizada: tire dúvidas reais sobre o seu terreno, o seu orçamento e o seu projeto com quem tem mais de 10 anos de experiência.",
     "⚡ Somente para os 10 primeiros alunos. Valor real: <s>R$ 2000</s>"),
    ("🎁 Bônus 2", "Ebooks + planilhas de todos os módulos",
     "Resumo completo e prático de cada etapa para baixar, guardar e consultar mesmo sem internet — sempre ao alcance quando você precisar.",
     "⚡ Incluso para todos os alunos da Turma 01. Valor real: <s>R$ 347</s>")):
    p2.abre("e-flexbox", tit, CARTAO_S)
    p2.rotulo(rot); p2.h3(tit); p2.p(desc, " font-size: 0.95rem;")
    p2.p(nota, f" color: {OURO}; font-size: 0.85rem; font-weight: 600;", nome="Nota do bônus")
    p2.fecha("e-flexbox")
p2.fecha("e-grid")
p2.p('<strong>Esses bônus são exclusivos desta turma</strong> e não estarão disponíveis nas próximas.',
     " max-width: 860px; width: 100%; padding: 1.1rem 1.4rem; background-color: rgba(201,160,106,0.10); border-radius: 12px; font-size: 0.95rem;")
p2.fecha("e-flexbox"); p2.fecha("e-div-block")

# ======================= PARTE 3: depoimentos, quem ensina =======================
PRINTS = [2225, 1930, 1929, 2006, 2007]   # mesmos prints do carrossel atual (biblioteca de mídia)
p3 = Parte()
p3.abre("e-div-block", "Depoimentos", secao(FUNDO), {"tag": "section"})
p3.abre("e-flexbox", "Depoimentos miolo", MIOLO_LARGO)
p3.rotulo("O que dizem os alunos")
p3.h2("Quem já passou por aqui.")
# Faixa de rolagem lateral, sem script de carrossel: arrasta com o dedo; as imagens só carregam perto da tela.
p3.abre("e-flexbox", "Prints (arraste)", ("display: flex; flex-direction: row; gap: 1rem; width: 100%; padding: 0.5rem 0 1rem; "
         "overflow-x: auto; scroll-snap-type: x mandatory; align-items: flex-start;"))
for i, mid in enumerate(PRINTS, 1):
    p3.folha("e-image", f"Print {i}", {"image": {"src": {"id": mid}, "size": "medium_large"}},
             "display: block; flex: 0 0 auto; width: 260px; height: auto; border-radius: 12px; scroll-snap-align: start; @media(--mobile) { width: 78%; }")
p3.fecha("e-flexbox")
p3.micro("Arraste para o lado para ver mais depoimentos.")
p3.abre("e-grid", "Vídeos", GRADE2 + " max-width: 860px; margin-top: 1rem;")
for i, url in enumerate(("https://youtube.com/shorts/nVb1CLBb-TY", "https://youtu.be/5AiujQf1IwQ"), 1):
    p3.folha("e-youtube", f"Vídeo {i}", {"source": url, "lazyload": True, "privacy_mode": True, "rel": False},
             "width: 100%; border-radius: 12px; overflow: hidden; background-color: #000;")
p3.fecha("e-grid")
p3.fecha("e-flexbox"); p3.fecha("e-div-block")

p3.abre("e-div-block", "Quem ensina", secao(FUNDO) + " padding-top: 0;", {"tag": "section"})
p3.abre("e-grid", "Quem ensina grade", ("display: grid; grid-template-columns: 2fr 3fr; gap: 3rem; align-items: center; max-width: 960px; margin: 0 auto; padding: 0; "
         "@media(--mobile) { grid-template-columns: 1fr; gap: 2rem; }"))
p3.folha("e-image", "Foto Richard e Tamires", {"image": {"src": {"id": 2544}, "size": "full"}},
         "display: block; width: 100%; height: auto; border-radius: 16px;")
p3.abre("e-flexbox", "Quem ensina texto", "display: flex; flex-direction: column; gap: 1rem; padding: 0; text-align: left;")
p3.h2("Com quem você irá aprender?")
p3.h3("Richard e Tamires", f" color: {OURO};")
p3.p("Há mais de 10 anos no mercado imobiliário, já acompanhamos mais de 100 obras na jornada de construir a casa própria do zero. Criamos o DOBRA depois de ver o mesmo padrão se repetir: pessoas perdendo dinheiro não por falta de esforço, mas por falta de processo.")
p3.botao("Quero construir com economia e segurança", extra=" align-self: flex-start;")
p3.fecha("e-flexbox"); p3.fecha("e-grid"); p3.fecha("e-div-block")

# ======================= PARTE 4: oferta, dúvidas, decisão, rodapé =======================
p4 = Parte()
p4.abre("e-div-block", "Oferta", secao(FUNDO2), {"tag": "section", "_cssid": "oferta"})
p4.abre("e-flexbox", "Oferta miolo", MIOLO)
p4.rotulo("Primeira turma — condição de lançamento")
p4.h2("Tudo o que você leva hoje:")
p4.abre("e-flexbox", "Cartão da oferta", ("display: flex; flex-direction: column; gap: 0; width: 100%; max-width: 514px; margin-top: 0.75rem; padding: 2rem 2.25rem; "
         "background-color: #0F0F0F; border: 1px solid #3A2C1C; border-radius: 14px; text-align: left; @media(--mobile) { padding: 1.5rem 1.25rem; }"))
LINHA = "display: flex; flex-direction: row; justify-content: space-between; align-items: flex-start; gap: 1rem; padding: 0.9rem 0; border-bottom: 1px solid rgba(255,255,255,0.08);"
for desc, preco in (("<strong>Curso DOBRA completo</strong> — 7 módulos, 1 ano de acesso", "R$ 1.990"),
                    ("<strong>Bônus 1</strong> — Videochamada individual de 30 min", "R$ 2000"),
                    ("<strong>Bônus 2</strong> — Ebooks de todos os módulos", "R$ 150"),
                    ("<strong>Bônus 3</strong> — Planilha de todo o processo", "R$ 197")):
    p4.abre("e-flexbox", "Item da oferta", LINHA)
    p4.folha("e-paragraph", "Descrição", {"tag": "p", "paragraph": desc}, f"{FONTE} color: #D8D4CC; font-size: 0.9rem; line-height: 1.5;")
    p4.folha("e-paragraph", "Valor", {"tag": "p", "paragraph": preco}, f"{FONTE} color: {TXT}; font-size: 0.9rem; line-height: 1.5; white-space: nowrap;")
    p4.fecha("e-flexbox")
p4.abre("e-flexbox", "Total", LINHA.replace("border-bottom: 1px solid rgba(255,255,255,0.08);", "") + " padding-top: 1.1rem;")
p4.folha("e-paragraph", "Total rótulo", {"tag": "p", "paragraph": "<strong>Valor total</strong>"}, f"{FONTE} color: {TXT}; font-size: 0.95rem;")
p4.folha("e-paragraph", "Total valor", {"tag": "p", "paragraph": "<s>R$ 4.337</s>"}, f"{FONTE} color: {TXT_MUDO}; font-size: 0.95rem;")
p4.fecha("e-flexbox")
p4.folha("e-paragraph", "Resumo", {"tag": "p", "paragraph": "Hoje, na Turma 01, você não paga <s>R$&nbsp;4.337</s>.<br>Nem R$&nbsp;1.990."},
         f"{FONTE} color: {TXT_MEIO}; font-size: 0.95rem; line-height: 1.6; text-align: center; margin-top: 1rem;")
p4.abre("e-flexbox", "Preço", "display: flex; flex-direction: row; justify-content: center; align-items: baseline; gap: 0.4rem; padding: 0; margin-top: 0.75rem;")
p4.folha("e-paragraph", "Parcelas", {"tag": "p", "paragraph": "12x"}, f"{FONTE} color: {OURO}; font-size: 1.6rem; font-weight: 700; line-height: 1.1;")
p4.folha("e-paragraph", "Valor da parcela", {"tag": "p", "paragraph": "77,56"}, f"{FONTE} color: {TXT}; font-size: 3.6rem; line-height: 1.1; font-weight: 800; letter-spacing: -0.02em;")
p4.fecha("e-flexbox")
p4.folha("e-paragraph", "À vista", {"tag": "p", "paragraph": "Ou R$&nbsp;749,90 à vista"}, f"{FONTE} color: {TXT_MEIO}; font-size: 0.95rem; text-align: center; margin-top: 0.4rem;")
p4.folha("e-paragraph", "Gancho", {"tag": "p", "paragraph": "<em>Menos que 1 m² de obra — para proteger a obra inteira.</em>"},
         f"{FONTE} color: {OURO}; font-size: 0.9rem; font-weight: 600; text-align: center; margin-top: 0.9rem;")
p4.folha("e-button", "Botão do checkout", {"text": "Quero construir com economia e segurança →", "link": {"destination": CHECKOUT, "isTargetBlank": False, "tag": "a"}},
         BOTAO + " display: block; width: 100%; margin-top: 1.25rem;")
p4.folha("e-paragraph", "Aviso da videochamada", {"tag": "p", "paragraph": "⚡ <strong>Limitado aos 10 primeiros alunos.</strong> Após encerrado, o bônus sai da oferta."},
         f"{FONTE} color: {TXT_MEIO}; font-size: 0.85rem; line-height: 1.5; margin-top: 1.25rem; padding-top: 1rem; border-top: 1px solid rgba(255,255,255,0.08);")
p4.fecha("e-flexbox"); p4.fecha("e-flexbox"); p4.fecha("e-div-block")

p4.abre("e-div-block", "Dúvidas", secao(FUNDO2) + " padding-top: 2rem;", {"tag": "section", "_cssid": "duvidas"})
p4.abre("e-flexbox", "Dúvidas miolo", MIOLO)
p4.rotulo("Talvez você esteja pensando")
p4.h2("O que passa pela sua cabeça agora.")
p4.abre("e-accordion", "Perguntas", "width: 100%; gap: 0.6rem; margin-top: 0.75rem; text-align: left;",
        {"default_state": "all_collapsed", "max_expanded": "one", "show_icon": True, "faq_schema": True})
for i, (q, a) in enumerate((
    ("Ainda não tenho dinheiro para construir.", "Então você está no melhor momento possível para aprender. O erro mais caro é aprender depois que já começou. O DOBRA prepara você antes de qualquer gasto real."),
    ("Não sei se é pra mim.", "Se você quer construir sua casa, isso é pra você. O Módulo 1 começa exatamente por quem ainda não sabe o que quer — e termina com clareza total sobre o seu processo."),
    ("Vou esperar mais um pouco.", "Esperar sem clareza só aumenta o risco. E o preço do curso só sobe. As condições de lançamento — incluindo os bônus — não estarão disponíveis depois."),
    ("Já assisto muito conteúdo no YouTube.", "Informação solta não é processo. O DOBRA é processo: na ordem certa, com profundidade certa, do começo ao fim. A diferença entre assistir e saber fazer.")), 1):
    p4.abre("e-accordion-item", f"Pergunta {i}", f"background-color: {CARTAO}; border-radius: 10px;")
    p4.abre("e-accordion-item-header", f"Pergunta {i} cabeçalho", "padding: 1.1rem 1.25rem; gap: 1rem;")
    p4.abre("e-accordion-item-title", f"Pergunta {i} título")
    p4.folha("e-paragraph", f"Pergunta {i} texto", {"tag": "p", "paragraph": f"<strong>{q}</strong>"}, f"{FONTE} color: {TXT}; font-size: 0.95rem; line-height: 1.5; cursor: pointer;")
    p4.fecha("e-accordion-item-title")
    p4.seta(f"Pergunta {i} seta", OURO)
    p4.fecha("e-accordion-item-header")
    p4.abre("e-accordion-item-content", f"Pergunta {i} resposta", "padding: 0 1.25rem 1.25rem;")
    p4.folha("e-paragraph", f"Resposta {i}", {"tag": "p", "paragraph": a}, f"{FONTE} color: {TXT_MEIO}; font-size: 0.95rem; line-height: 1.7;")
    p4.fecha("e-accordion-item-content")
    p4.fecha("e-accordion-item")
p4.fecha("e-accordion")
p4.fecha("e-flexbox"); p4.fecha("e-div-block")

p4.abre("e-div-block", "Decisão", secao(FUNDO), {"tag": "section", "_cssid": "decisao"})
p4.abre("e-flexbox", "Decisão miolo", MIOLO)
p4.h2("A oferta da Turma 01 encerra em:")
p4.folha("countdown", "Contador", {"due_date": "2026-07-16 20:00", "show_days": True, "show_hours": True, "show_minutes": True, "show_seconds": True, "show_labels": True},
         f"background: {CARTAO}; border-style: solid; border-width: 1px; border-color: rgba(201,160,106,0.3); border-radius: 10px; padding: 14px 6px; "
         f"digits {{ font-family: Inter; font-size: 2.4rem; font-weight: 800; color: {TXT}; line-height: 1.1; }} "
         f"label {{ font-family: Inter; font-size: 0.75rem; color: {TXT_MUDO}; text-transform: lowercase; }}")
p4.p("Depois disso: o valor sobe, os bônus saem da oferta e as vagas da videochamada se encerram.", " font-size: 0.95rem;")
p4.folha("e-heading", "Decidir", {"tag": "h2", "title": 'Agora não é mais sobre entender. <em>É sobre decidir.</em>'},
         f"{FONTE} color: {TXT}; font-size: 3rem; line-height: 1.1; font-weight: 800; letter-spacing: -0.02em; margin-top: 1rem; @media(--mobile) {{ font-size: 2.2rem; }}")
p4.p("Continuar no escuro… ou construir com clareza.", f" color: #C9C5BD; font-size: 1.15rem;")
p4.botao("Quero construir com economia e segurança", extra=" margin-top: 0.75rem;")
p4.micro("<em>Quem começa sem clareza aprende errando.<br>Quem decide antes constrói certo.</em>")
p4.fecha("e-flexbox"); p4.fecha("e-div-block")

p4.abre("e-div-block", "Rodapé", f"display: block; padding: 2rem 1.5rem; background-color: {FUNDO}; border-top: 1px solid rgba(255,255,255,0.06); text-align: center;", {"tag": "footer"})
p4.micro("© Todos os direitos reservados — DOBRA")
p4.fecha("e-div-block")

if __name__ == "__main__":
    pasta = AQUI / "partes"
    pasta.mkdir(exist_ok=True)
    for i, parte in enumerate((p1, p2, p3, p4), 1):
        (pasta / f"parte-{i}.json").write_text(json.dumps(parte.json(), ensure_ascii=False, indent=1))
        print(f"parte {i}: {len(parte.xml)} tags, {len(json.dumps(parte.json()))} bytes")
