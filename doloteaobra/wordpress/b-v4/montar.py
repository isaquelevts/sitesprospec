"""Monta a página B do Kit Financeiro DOBRA em elementos atômicos (V4), página 2818 (/planilhas-b-v4).

Uso: python3 doloteaobra/wordpress/b-v4/montar.py -> partes/parte-N.json (chamadas do elementor/build-composition)
Conteúdo: o da /planilhas-b de 11/12/2026 (frase do anúncio no título, R$ 67 junto ao botão).
Velocidade (mesma receita da /dobra1):
- sem regras só de celular (o Elementor aplica o CSS de celular tarde e o layout pula): medidas fluidas (clamp, auto-fit)
- fonte com nome próprio no CSS da página (pagina.css), primeira dobra com font-display: optional
- sem imagem grande no topo (o maior elemento é o título)
- demonstração animada só com CSS; calculadora, barra fixa e repasse de UTMs num widget HTML pequeno (calculadora.html)
Links do checkout: os mesmos da página B (D108468549S?checkoutMode=10 com xcod b-topo, b-oferta, b-final, b-barra).
"""
import json
import pathlib

AQUI = pathlib.Path(__file__).resolve().parent
CHECKOUT = "https://pay.hotmart.com/D108468549S?checkoutMode=10&xcod=b-"

ESCURO, ESCURO2, CREME, BRANCO = "#1F140C", "#2B1D12", "#F7F0E4", "#FFFFFF"
TINTA, SUAVE, CLARO, CLARO_SUAVE = "#24170D", "#6A5A49", "#EFE6D8", "#BFB09C"
AMARELO, VERDE, VERDE_ESC, VERMELHO = "#FFE27A", "#1E8A4A", "#166F3A", "#B9472F"
LINHA_ESC, LINHA_CLARA = "rgba(255,255,255,0.12)", "rgba(36,23,13,0.14)"


def secao(fundo):
    return f"display: block; padding: clamp(3.5rem, 2.5rem + 4vw, 6rem) clamp(1.1rem, 0.9rem + 1vw, 1.5rem); background-color: {fundo};"

MIOLO = "display: flex; flex-direction: column; align-items: center; gap: 1.1rem; max-width: 980px; margin: 0 auto; padding: 0; text-align: center;"
H2 = "font-size: clamp(1.6rem, 1.1rem + 2.2vw, 2.25rem); line-height: 1.2; font-weight: 800; letter-spacing: -0.02em;"
TEXTO = "font-size: clamp(1rem, 0.95rem + 0.25vw, 1.0625rem); line-height: 1.6;"
BOTAO = (f"display: block; width: min(100%, 32rem); padding: 1.1rem 1.25rem; border-radius: 10px; background-color: {VERDE}; color: #FFFFFF; "
         "font-size: clamp(1rem, 0.95rem + 0.3vw, 1.125rem); font-weight: 800; line-height: 1.2; letter-spacing: 0.01em; text-align: center; "
         f"transition: background-color 0.15s; &:hover {{ background-color: {VERDE_ESC}; }}")
# grid-template-rows: auto — o e-grid vem com "2 linhas de mesma altura" por padrão, o que cria buracos
GRADE = lambda minimo: f"display: grid; grid-template-columns: repeat(auto-fit, minmax({minimo}, 1fr)); grid-template-rows: auto; gap: 1rem; width: 100%; padding: 0;"
CARTAO_ESC = f"display: flex; flex-direction: column; gap: 0.5rem; padding: 1.25rem; border: 1px solid {LINHA_ESC}; border-radius: 12px; text-align: left;"
CARTAO_CLARO = f"display: flex; flex-direction: column; gap: 0.5rem; padding: 1.5rem; background-color: {BRANCO}; border: 1px solid {LINHA_CLARA}; border-radius: 12px; text-align: left;"


class Parte:
    def __init__(self):
        self.xml, self.cfg, self.sty, self.n = [], {}, {}, 0

    def _id(self, nome):
        self.n += 1
        return f"{nome} {self.n:03d}"

    def abre(self, tipo, nome, estilo=None, cfg=None):
        cid = self._id(nome)
        self.xml.append(f'<{tipo} configuration-id="{cid}">')
        if estilo: self.sty[cid] = estilo
        if cfg: self.cfg[cid] = cfg
        return cid

    def fecha(self, tipo):
        self.xml.append(f"</{tipo}>")

    def folha(self, tipo, nome, cfg=None, estilo=None):
        cid = self._id(nome)
        self.xml.append(f'<{tipo} configuration-id="{cid}"/>')
        if cfg: self.cfg[cid] = cfg
        if estilo: self.sty[cid] = estilo
        return cid

    def p(self, t, estilo, nome="Texto"):
        return self.folha("e-paragraph", nome, {"tag": "p", "paragraph": t}, estilo)

    def h(self, tag, t, estilo, nome="Título"):
        return self.folha("e-heading", nome, {"tag": tag, "title": t}, estilo)

    def botao(self, texto, pos, extra=""):
        return self.folha("e-button", f"Botão {pos}", {"text": texto, "link": {"destination": CHECKOUT + pos, "isTargetBlank": False, "tag": "a"}}, BOTAO + extra)

    def json(self):
        return {"xml_structure": "".join(self.xml), "element_config": self.cfg, "style": self.sty}


# ===================== PARTE 1: primeira dobra =====================
p1 = Parte()
p1.abre("e-div-block", "Topo", (f"display: block; padding: clamp(1.75rem, 1rem + 3vw, 4rem) clamp(1rem, 0.8rem + 1vw, 1.5rem) clamp(2.75rem, 2rem + 3vw, 5rem); "
         f"background-color: {ESCURO}; background-image: radial-gradient(120% 60% at 50% 0%, #33241A 0%, {ESCURO} 70%);"), {"tag": "header"})
p1.abre("e-flexbox", "Topo miolo", MIOLO.replace("gap: 1.1rem", "gap: 0.9rem").replace("max-width: 980px", "max-width: 720px"))
p1.p("Para quem vai construir a primeira casa com financiamento", f"color: {AMARELO}; font-size: 0.8125rem; font-weight: 700; line-height: 1.4;", "Apoio")
p1.h("h1", "Os <em>custos ocultos que o banco não mostra</em> podem somar R$&nbsp;20 mil a R$&nbsp;50 mil na sua obra.",
     f"color: #FFFFFF; font-size: clamp(1.65rem, 1rem + 3vw, 2.9rem); line-height: 1.15; font-weight: 800; letter-spacing: -0.02em;", "Título principal")
p1.p("Juros de obra, ITBI, registro e taxas do banco: simule tudo antes de financiar, em menos de 10 minutos, mesmo sem saber Excel.",
     f"color: {CLARO}; font-size: clamp(0.98rem, 0.9rem + 0.4vw, 1.15rem); line-height: 1.5; max-width: 640px;", "Subtítulo")

# Demonstração (aside): linhas na ordem topo, renda (campo amarelo), 5 resultados, nota. A animação está no pagina.css.
p1.abre("e-div-block", "Demonstração", ("display: flex; flex-direction: column; width: 100%; max-width: 520px; padding: 0; margin-top: 0.4rem; "
         "border-radius: 12px; overflow: hidden; background-color: #FFFFFF; box-shadow: 0 18px 40px rgba(0,0,0,0.35); text-align: left;"), {"tag": "aside"})
LINHA = "display: flex; flex-direction: row; justify-content: space-between; align-items: center; gap: 0.75rem; padding: 0.45rem 0.85rem; border-top: 1px solid #ECECEC;"
ROT = "color: #1D1D1D; font-size: 0.9rem; line-height: 1.4;"
VAL = "color: #1D1D1D; font-size: 0.9rem; line-height: 1.4; font-weight: 700; white-space: nowrap;"
p1.abre("e-flexbox", "Demo topo", "display: flex; flex-direction: row; justify-content: space-between; gap: 0.75rem; padding: 0.5rem 0.85rem; background-color: #1E6B3F;")
p1.p("Planejamento Financeiro", "color: #FFFFFF; font-size: 0.8rem; font-weight: 700;", "Demo nome")
p1.p("Exemplo", "color: #FFFFFF; font-size: 0.8rem; opacity: 0.85;", "Demo exemplo")
p1.fecha("e-flexbox")
for i, (rot, val) in enumerate((("Renda mensal", "R$&nbsp;8.000"), ("Parcela máxima (MCMV)", "R$&nbsp;2.320"), ("Financiamento", "R$&nbsp;311.823"),
                                ("Entrada necessária", "R$&nbsp;77.956"), ("Sobra para a obra", "R$&nbsp;272.845"), ("Casa que cabe", "109&nbsp;m²")), 1):
    fundo = " background-color: #F1F8F3;" if i == 6 else ""
    p1.abre("e-flexbox", f"Demo linha {i}", LINHA + fundo)
    p1.p(rot, ROT, f"Demo rótulo {i}")
    if i == 1:
        p1.p(val, VAL + f" min-width: 6.2rem; padding: 0.05rem 0.5rem; background-color: {AMARELO}; border: 1.5px solid #E5C34A; border-radius: 4px; text-align: right;", "Demo campo amarelo")
    elif i == 6:
        p1.p(val, VAL + f" color: {VERDE_ESC}; font-size: 1.05rem;", f"Demo valor {i}")
    else:
        p1.p(val, VAL, f"Demo valor {i}")
    p1.fecha("e-flexbox")
p1.p("Você preenche o campo amarelo. A planilha faz o resto.", "color: #6F6F6F; font-size: 0.75rem; padding: 0.4rem 0.85rem; border-top: 1px solid #ECECEC;", "Demo nota")
p1.fecha("e-div-block")

p1.botao("QUERO MINHAS 3 PLANILHAS", "topo", " margin-top: 0.6rem;")
p1.p("<strong>R$&nbsp;67</strong> · acesso imediato · garantia de 7 dias", f"color: {CLARO}; font-size: 0.95rem; line-height: 1.5;", "Preço curto")

p1.abre("e-flexbox", "Autoridade", (f"display: flex; flex-direction: column; gap: 0.6rem; width: 100%; max-width: 560px; margin-top: 1rem; padding: 1rem 1.1rem; "
         f"border: 1px solid {LINHA_ESC}; border-radius: 12px; text-align: left;"))
p1.abre("e-flexbox", "Autoridade quem", "display: flex; flex-direction: row; align-items: center; gap: 0.75rem; padding: 0;")
p1.folha("e-image", "Avatar", {"image": {"src": {"id": 2545}, "size": "thumbnail"}},
         "display: block; flex: 0 0 auto; width: 44px; height: 44px; border-radius: 50%; object-fit: cover; object-position: 50% 25%;")
p1.p("<strong>Criado por Richard e Tamires</strong><br>+100 obras acompanhadas do lote à entrega", f"color: {CLARO_SUAVE}; font-size: 0.85rem; line-height: 1.4;", "Autoridade texto")
p1.fecha("e-flexbox")
p1.p("<em>\"Hoje temos o lote e estamos prestes a iniciar nossa obra, tudo com planejamento e previsibilidade.\"</em>", f"color: {CLARO}; font-size: 0.9rem; line-height: 1.55;", "Autoridade citação")
p1.p("Wagner S., cliente de obra", f"color: {CLARO_SUAVE}; font-size: 0.8rem;", "Autoridade nome")
p1.fecha("e-flexbox")
p1.fecha("e-flexbox"); p1.fecha("e-div-block")

# ===================== PARTE 2: calculadora, campos amarelos, oferta =====================
p2 = Parte()
p2.abre("e-div-block", "Calculadora", secao(CREME), {"tag": "section"})
p2.abre("e-grid", "Calculadora grade", GRADE("18rem") + " align-items: center; max-width: 980px; margin: 0 auto; gap: clamp(1.5rem, 3vw, 3rem);")
p2.abre("e-flexbox", "Calculadora texto", "display: flex; flex-direction: column; gap: 0.75rem; padding: 0; text-align: left;")
p2.h("h2", "Em quanto tempo você junta a entrada?", f"color: {TINTA}; " + H2)
p2.p("Mexa nos valores e veja o prazo mudar. A planilha de Controle Pessoal faz essa conta com os seus números de verdade, somando entrada, ITBI e escritura.", f"color: {SUAVE}; " + TEXTO)
p2.fecha("e-flexbox")
# O widget HTML da calculadora entra aqui (depois do build, pelo inserir_calculadora.py)
p2.abre("e-div-block", "Lugar da calculadora", "display: block; padding: 0;", {"tag": "article"})
p2.fecha("e-div-block")
p2.fecha("e-grid"); p2.fecha("e-div-block")

p2.abre("e-div-block", "Campos amarelos", secao(ESCURO), {"tag": "section"})
p2.abre("e-flexbox", "Campos miolo", MIOLO)
p2.h("h2", "Basta preencher os <em>campos amarelos</em>. Em 5 minutos, a conta está pronta.", "color: #FFFFFF; " + H2 + " max-width: 760px;")
p2.abre("e-grid", "Facilidades", GRADE("15rem") + " margin-top: 0.75rem;")
for t, d in (("Sem saber Excel", "Você só digita nos campos amarelos. O resto está travado e calcula sozinho."),
             ("Regras da Caixa", "O cálculo segue as regras do Minha Casa Minha Vida e do SBPE."),
             ("Vídeo em cada planilha", "Um tutorial mostra o que vai em cada campo.")):
    p2.abre("e-flexbox", t, CARTAO_ESC)
    p2.p(f"<strong>{t}</strong>", "color: #FFFFFF; font-size: 1.05rem; line-height: 1.4;", "Facilidade título")
    p2.p(d, f"color: {CLARO}; font-size: 0.95rem; line-height: 1.5;", "Facilidade texto")
    p2.fecha("e-flexbox")
p2.fecha("e-grid")
p2.abre("e-grid", "Comparação", GRADE("17rem") + " margin-top: 1.25rem;")
p2.abre("e-flexbox", "O que o banco mostra", CARTAO_ESC + " padding: 1.4rem;")
p2.p("O que o banco te mostra", f"align-self: flex-start; padding: 0.15rem 0.65rem; border-radius: 100px; background-color: {VERMELHO}; color: #FFFFFF; font-size: 0.75rem; font-weight: 700;", "Selo banco")
p2.p("Parcela de <strong>R$&nbsp;4.000 por mês</strong>, a partir das chaves.", f"color: {CLARO}; font-size: 1.05rem; line-height: 1.5;", "Banco texto")
p2.fecha("e-flexbox")
p2.abre("e-flexbox", "O que o kit mostra", CARTAO_CLARO + " padding: 1.4rem;")
p2.p("O que o kit te mostra", f"align-self: flex-start; padding: 0.15rem 0.65rem; border-radius: 100px; background-color: {VERDE}; color: #FFFFFF; font-size: 0.75rem; font-weight: 700;", "Selo kit")
p2.p("<strong>R$&nbsp;150.000 saindo do seu bolso</strong> antes da primeira parcela, mais juros de obra de <strong>R$&nbsp;400 a R$&nbsp;1.600 por mês</strong> durante a construção.",
     f"color: {TINTA}; font-size: 1.05rem; line-height: 1.5;", "Kit texto")
p2.fecha("e-flexbox")
p2.fecha("e-grid")
p2.p("Valores de exemplo de uma simulação feita no kit. Os seus números mudam conforme a sua renda e o seu imóvel.", f"color: {CLARO_SUAVE}; font-size: 0.8rem; line-height: 1.5;", "Legenda")
p2.fecha("e-flexbox"); p2.fecha("e-div-block")

p2.abre("e-div-block", "Oferta", secao(CREME), {"tag": "section", "_cssid": "oferta"})
p2.abre("e-flexbox", "Cartão da oferta", (f"display: flex; flex-direction: column; gap: 0; width: 100%; max-width: 680px; margin: 0 auto; padding: clamp(1.5rem, 4vw, 2.25rem) clamp(1.1rem, 4vw, 2rem); "
         "background-color: #FFFFFF; border-radius: 16px; box-shadow: 0 24px 60px rgba(36,23,13,0.12);"))
p2.p("Kit Financeiro DOBRA", f"color: {SUAVE}; font-size: 0.9rem; font-weight: 700; text-align: center;", "Nome do kit")
p2.h("h2", "Sistema de Blindagem Financeira da Obra", f"color: {TINTA}; " + H2 + " text-align: center; margin-top: 0.3rem;")
ITEM = f"display: flex; flex-direction: row; justify-content: space-between; align-items: flex-start; gap: 1rem; padding: 0.85rem 0; border-bottom: 1px solid {LINHA_CLARA};"
for tit, preco, desc in (
    ("Planilha 1: Controle Pessoal &amp; Meta de Entrada", "<s>R$&nbsp;47</s>", "Quanto guardar por mês e em quantos meses você junta entrada, ITBI e escritura."),
    ("Planilha 2: Simulador de Financiamento MCMV/SBPE &amp; Capacidade de m²", "<s>R$&nbsp;67</s>", "Parcela máxima pela sua renda, quanto financia, quanto vai para o lote e quantos m² cabem."),
    ("Planilha 3: Fluxo de Caixa, Juros de Obra e Taxas Ocultas", "<s>R$&nbsp;97</s>", "Mês a mês até as chaves: liberação por etapa, juros de obra, ITBI, registro, habite-se e INSS."),
    ("Bônus: Mini-guia/Checklist de Taxas Cartorárias e Bancárias", "<s>R$&nbsp;37</s>", "ITBI, escritura, INSS da obra e habite-se: o que pagar, quando e para quem."),
    ("Tutoriais em vídeo de cada planilha", "incluso", "")):
    p2.abre("e-flexbox", "Item", ITEM + (" margin-top: 0.9rem;" if tit.startswith("Planilha 1") else ""))
    p2.abre("e-flexbox", "Item textos", "display: flex; flex-direction: column; gap: 0.2rem; padding: 0;")
    p2.p(f"<strong>{tit}</strong>", f"color: {TINTA}; font-size: 0.95rem; line-height: 1.4;", "Item título")
    if desc: p2.p(desc, f"color: {SUAVE}; font-size: 0.85rem; line-height: 1.5;", "Item descrição")
    p2.fecha("e-flexbox")
    p2.p(preco, f"color: {VERDE_ESC if preco == 'incluso' else SUAVE}; font-size: 0.95rem; font-weight: 700; white-space: nowrap;", "Item valor")
    p2.fecha("e-flexbox")
p2.p("De <s>R$&nbsp;248,00</s> por", f"color: {SUAVE}; font-size: 1rem; text-align: center; margin-top: 1.25rem;", "Preço de")
p2.p("R$&nbsp;67,00", f"color: {TINTA}; font-size: clamp(2.8rem, 2rem + 3vw, 3.9rem); line-height: 1.05; font-weight: 800; letter-spacing: -0.03em; text-align: center;", "Preço por")
p2.p("à vista no Pix ou 12x de R$&nbsp;6,93", f"color: {TINTA}; font-size: 1rem; font-weight: 600; text-align: center; margin-top: 0.2rem;", "Preço forma")
p2.botao("QUERO MINHAS 3 PLANILHAS", "oferta", " width: 100%; margin: 1.25rem auto 0;")
p2.p("Pagamento seguro pela Hotmart • Pagamento único, sem mensalidade", f"color: {SUAVE}; font-size: 0.8rem; text-align: center; margin-top: 0.6rem;", "Sob o botão")
p2.abre("e-flexbox", "Garantia", f"display: flex; flex-direction: row; align-items: flex-start; gap: 0.9rem; margin-top: 1.25rem; padding: 1rem; border-radius: 12px; background-color: {CREME};")
p2.p("<strong>7</strong><br>DIAS", f"flex: 0 0 auto; width: 3.2rem; height: 3.2rem; padding-top: 0.45rem; border-radius: 50%; background-color: {VERDE}; color: #FFFFFF; font-size: 0.6rem; line-height: 1.1; text-align: center;", "Selo garantia")
p2.p("<strong>Garantia prática.</strong> Teste com os números do seu lote e da sua renda. Se em 10 minutos você não descobrir quanto vai gastar de verdade até pegar as chaves, devolvemos 100% do seu dinheiro em até 7 dias, pela própria Hotmart.",
     f"color: {TINTA}; font-size: 0.9rem; line-height: 1.55;", "Garantia texto")
p2.fecha("e-flexbox")
p2.fecha("e-flexbox"); p2.fecha("e-div-block")

# ===================== PARTE 3: depoimentos, para quem, quem fez, FAQ, fecho, rodapé, barra =====================
p3 = Parte()
p3.abre("e-div-block", "Depoimentos", secao(ESCURO), {"tag": "section"})
p3.abre("e-flexbox", "Depoimentos miolo", MIOLO)
p3.h("h2", "Quem colocou tudo na conta antes, construiu sem susto.", "color: #FFFFFF; " + H2)
p3.abre("e-grid", "Depoimentos grade", GRADE("17rem") + " margin-top: 0.75rem;")
for q, n in (("\"Hoje temos o lote e estamos prestes a iniciar nossa obra, tudo com planejamento e previsibilidade, evitando dores de cabeça.\"", "Wagner S."),
             ("\"Richard e Tamires nos auxiliaram desde a escolha e compra do lote até toda a assessoria para a construção. Recomendo fortemente para quem busca segurança e tranquilidade.\"", "Cesar Augusto")):
    p3.abre("e-flexbox", f"Depoimento {n}", CARTAO_ESC + " padding: 1.4rem;")
    p3.p(q, f"color: {CLARO}; font-size: 1rem; line-height: 1.6;", "Depoimento texto")
    p3.p(f"<strong>{n}</strong>", f"color: {AMARELO}; font-size: 0.875rem;", "Depoimento nome")
    p3.fecha("e-flexbox")
p3.fecha("e-grid")
p3.p("Depoimentos de clientes que planejaram e construíram com Richard e Tamires.", f"color: {CLARO_SUAVE}; font-size: 0.8rem;", "Depoimentos nota")
p3.fecha("e-flexbox"); p3.fecha("e-div-block")

p3.abre("e-div-block", "Para quem é", secao(CREME), {"tag": "section"})
p3.abre("e-flexbox", "Para quem miolo", MIOLO)
p3.h("h2", "Este kit é para você se:", f"color: {TINTA}; " + H2)
p3.abre("e-grid", "Para quem grade", GRADE("17rem") + " margin-top: 0.75rem;")
for titulo, itens, cor, marca in (
    ("", ("Vai construir a primeira casa.", "Já tem o terreno ou o projeto e está montando os valores da obra.", "Vai financiar pela Caixa ou por outro banco.",
          "Precisa juntar a entrada e quer saber em quanto tempo consegue.", "É autônomo ou empresário e quer saber quanto pode financiar."), VERDE, "✓"),
    ("Não é para você se:", ("Procura a proposta oficial do banco. As planilhas são planejamento, não aprovação de crédito.", "Já está com a obra pronta.",
                             "Não quer preencher os seus próprios números."), SUAVE, "—")):
    p3.abre("e-flexbox", titulo or "É para você", CARTAO_CLARO + " gap: 0.6rem;")
    if titulo: p3.p(f"<strong>{titulo}</strong>", f"color: {TINTA}; font-size: 1rem;", "Lista título")
    for it in itens:
        p3.abre("e-flexbox", "Item da lista", "display: flex; flex-direction: row; gap: 0.6rem; padding: 0; align-items: flex-start;")
        p3.p(f"<strong>{marca}</strong>", f"flex: 0 0 auto; color: {cor}; font-size: 1rem; line-height: 1.5;", "Marca")
        p3.p(it, f"color: {TINTA if marca == '✓' else SUAVE}; font-size: 0.95rem; line-height: 1.5;", "Item texto")
        p3.fecha("e-flexbox")
    p3.fecha("e-flexbox")
p3.fecha("e-grid")
p3.fecha("e-flexbox"); p3.fecha("e-div-block")

p3.abre("e-div-block", "Quem fez", secao(ESCURO), {"tag": "section"})
p3.abre("e-grid", "Quem fez grade", GRADE("16rem") + " align-items: center; max-width: 920px; margin: 0 auto; gap: clamp(1.5rem, 4vw, 2.75rem);")
p3.folha("e-image", "Foto Richard e Tamires", {"image": {"src": {"id": 2544}, "size": "large"}}, "display: block; width: 100%; max-width: 320px; height: auto; margin: 0 auto; border-radius: 14px;")
p3.abre("e-flexbox", "Quem fez texto", "display: flex; flex-direction: column; gap: 0.85rem; padding: 0; text-align: left;")
p3.h("h2", "Richard e Tamires criaram este kit depois de passar por isso na própria casa.", "color: #FFFFFF; " + H2)
p3.p("Depois disso, acompanharam mais de 100 obras do lote à casa pronta, em mais de 10 anos no mercado imobiliário. E viram o mesmo erro se repetir: gente assinando o financiamento sem conhecer todos os custos.", f"color: {CLARO}; " + TEXTO)
p3.p("Nestas 3 planilhas estão as contas que eles aprenderam a fazer nessas obras.", f"color: {CLARO}; " + TEXTO)
p3.fecha("e-flexbox"); p3.fecha("e-grid"); p3.fecha("e-div-block")

p3.abre("e-div-block", "Perguntas", secao(CREME), {"tag": "section"})
p3.abre("e-flexbox", "Perguntas miolo", MIOLO.replace("max-width: 980px", "max-width: 720px"))
p3.h("h2", "Perguntas frequentes", f"color: {TINTA}; " + H2)
p3.abre("e-accordion", "FAQ", "width: 100%; gap: 0.6rem; margin-top: 0.75rem; text-align: left;",
        {"default_state": "first_expanded", "max_expanded": "one", "show_icon": True, "faq_schema": True})
FAQ = [
    ("Preciso saber Excel?", "Não. Você só preenche os campos amarelos. Todo o resto está travado e calcula sozinho. Cada planilha vem com um vídeo explicando."),
    ("Funciona para a minha renda e a minha cidade?", "Sim. Você coloca a sua renda, o valor do m² da sua região e as taxas do seu banco. A planilha calcula com os seus números."),
    ("Serve se eu já tenho o terreno? E se eu for comprar casa pronta?", "Sim para os dois. Com terreno, você usa as três. Para casa pronta, use o Controle e o Planejamento."),
    ("Consigo descobrir quanto o banco pode me emprestar?", "Você descobre a parcela máxima e o valor estimado de financiamento pela sua renda. A aprovação oficial depende da análise do banco."),
    ("As planilhas calculam os juros durante a construção?", "Sim, mês a mês, inclusive os juros do terreno."),
    ("Abre no celular?", "Abre no Excel e no Google Planilhas, no computador ou no celular. No computador fica mais confortável de preencher."),
    ("Como recebo?", "Logo depois do pagamento, por e-mail, com as 3 planilhas, os vídeos e o checklist."),
    ("Quais as formas de pagamento? É seguro?", "Pix ou cartão (à vista ou em até 12x), pela Hotmart, uma das maiores plataformas de produtos digitais do Brasil. Pagamento único, sem mensalidade."),
    ("E se eu não gostar?", "Você tem 7 dias para pedir o dinheiro de volta pela Hotmart, sem precisar explicar o motivo."),
]
for i, (q, a) in enumerate(FAQ, 1):
    p3.abre("e-accordion-item", f"Pergunta {i}", f"background-color: #FFFFFF; border: 1px solid {LINHA_CLARA}; border-radius: 10px;")
    p3.abre("e-accordion-item-header", f"Pergunta {i} cabeçalho", "padding: 1rem 1.1rem; gap: 1rem;")
    p3.abre("e-accordion-item-title", f"Pergunta {i} título")
    p3.p(f"<strong>{q}</strong>", f"color: {TINTA}; font-size: 0.95rem; line-height: 1.4; cursor: pointer;", f"Pergunta {i} texto")
    p3.fecha("e-accordion-item-title")
    p3.abre("e-accordion-item-icon", f"Pergunta {i} seta", f"width: 1rem; height: 1rem; color: {VERDE};")
    p3.folha("e-svg", f"Pergunta {i} seta ícone", {"svg": {"value": "fa-solid fa-chevron-down", "library": "fa-solid"}}, f"width: 0.85rem; height: 0.85rem; color: {VERDE};")
    p3.fecha("e-accordion-item-icon")
    p3.fecha("e-accordion-item-header")
    p3.abre("e-accordion-item-content", f"Pergunta {i} resposta", "padding: 0 1.1rem 1.1rem;")
    p3.p(a, f"color: {SUAVE}; font-size: 0.95rem; line-height: 1.6;", f"Resposta {i}")
    p3.fecha("e-accordion-item-content")
    p3.fecha("e-accordion-item")
p3.fecha("e-accordion")
p3.p("Os cálculos e simulações são estimativas de planejamento e não substituem propostas oficiais de financiamento, avaliações técnicas ou orientações tributárias.",
     f"color: {SUAVE}; font-size: 0.8rem; line-height: 1.6; text-align: left; margin-top: 0.5rem;", "Aviso")
p3.fecha("e-flexbox"); p3.fecha("e-div-block")

p3.abre("e-div-block", "Fecho", secao(ESCURO), {"tag": "section", "_cssid": "fecho"})
p3.abre("e-flexbox", "Fecho miolo", MIOLO.replace("max-width: 980px", "max-width: 640px"))
p3.h("h2", "Uma pergunta honesta.", "color: #FFFFFF; " + H2)
for t in ("Você sabe quanto vai sair do seu bolso até pegar as chaves?", "Sabe quanto vai pagar de juros de obra antes da primeira parcela?",
          "Descobrir o número errado no meio da obra custa muito mais que R$&nbsp;67."):
    p3.p(t, f"color: {CLARO}; font-size: 1.05rem; line-height: 1.5;", "Pergunta honesta")
p3.botao("QUERO FAZER A CONTA DA MINHA CASA", "final", " margin-top: 0.75rem;")
p3.p("R$&nbsp;67 à vista no Pix ou 12x de R$&nbsp;6,93 • Garantia de 7 dias", f"color: {CLARO_SUAVE}; font-size: 0.85rem;", "Sob o botão final")
p3.fecha("e-flexbox"); p3.fecha("e-div-block")

p3.abre("e-div-block", "Rodapé", f"display: block; padding: 1.75rem 1.25rem 2.5rem; background-color: {ESCURO2}; text-align: center;", {"tag": "footer"})
p3.p("© 2026 Do Lote à Obra. Todos os direitos reservados.", f"color: {CLARO_SUAVE}; font-size: 0.8rem;", "Copyright")
p3.fecha("e-div-block")

# Barra fixa do celular (nav): posição e aparecer/sumir ficam no pagina.css e no script da calculadora
p3.abre("e-flexbox", "Barra fixa", (f"display: flex; flex-direction: row; justify-content: space-between; align-items: center; gap: 0.75rem; "
         f"padding: 0.6rem 0.9rem; background-color: {ESCURO};"), {"tag": "nav"})
p3.p("Kit Financeiro DOBRA<br><strong>R$&nbsp;67,00</strong>", "color: #FFFFFF; font-size: 0.8rem; line-height: 1.3;", "Barra preço")
p3.botao("QUERO AGORA", "barra", " width: auto; padding: 0.75rem 1.1rem; font-size: 0.95rem;")
p3.fecha("e-flexbox")

if __name__ == "__main__":
    pasta = AQUI / "partes"
    pasta.mkdir(exist_ok=True)
    for i, parte in enumerate((p1, p2, p3), 1):
        (pasta / f"parte-{i}.json").write_text(json.dumps(parte.json(), ensure_ascii=False, indent=1))
        print(f"parte {i}: {len(parte.xml)} tags, {len(json.dumps(parte.json()))} bytes")
