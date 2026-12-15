"""LPBV-1512-12 — Dica de Lavagem: tênis vai na máquina? Como lavar sem estragar — ter 15/12, 12h. Padrão v3, capa_topo.
Dicas: Catraca Livre ("5 cuidados essenciais ao lavar tênis na máquina de lavar", 10/01/2026),
Correio Braziliense / CB Radar ("O jeito certo de lavar tênis na máquina sem estragar", 18/06/2025) e
Electrolux Homepedia ("Pode lavar tênis na lavadora?")."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7
def fonte(txt):
    return f'<p class="lead" style="margin-top:26px;font-size:22px;opacity:.85">Fonte: {txt}</p>'

sl = [
    # 1 — capa (terça: capa_topo, imagem de IA nova)
    capa_topo(N, "ia:ia-tenis-lavar-01", "Dica de Lavagem", "Tênis vai na <em>máquina?</em>",
              "Depende do material. Veja como lavar sem estragar", pos="center 70%"),
    # 2 — primeiro o material
    s(2, N, "ia:ia-camisa-etiqueta-01", "fade-bot",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Antes de tudo,"), ("pl big", "olhe o"), ("pl big", "material."))
      + '<div class="glass" style="margin-top:40px">'
      + ilist([("washer", "<b>Lona, tecido e malha</b>: costumam ir bem no ciclo suave"),
               ("spark", "<b>Couro, camurça</b> e peça com detalhe <b>colado</b>: só à mão"),
               ("closet", "Na dúvida, confira a <b>etiqueta</b> de dentro do tênis")])
      + "</div>" + fonte("Catraca Livre e Correio Braziliense") + "</div>", pos="center 45%"),
    # 3 — antes de lavar
    s(3, N, "ia:ia-bacia-molho-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Antes de lavar</span>'
      '<h2 class="h md" style="margin-top:14px">Prepare o <em>par</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist(["Tire o <b>cadarço</b> e a <b>palmilha</b>",
               "Escove a <b>terra e as pedrinhas</b> da sola",
               "Cadarço vai <b>à parte</b>, com sabão neutro",
               "Palmilha: <b>escova macia</b> e sabão suave"], numerada=True)
      + "</div>" + fonte("Catraca Livre e Correio Braziliense") + "</div>"),
    # 4 — na máquina de casa
    s(4, N, "ia:ia-toalhas-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Na máquina de casa</span>'
      '<h2 class="h md" style="margin-top:14px">Ciclo <em>suave</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("fold", "Dentro de um <b>saco de lavagem</b> ou fronha amarrada"),
               ("washer", "Junto de <b>toalhas velhas</b> pra amortecer as batidas"),
               ("spark", "<b>Água fria</b>, sabão líquido <b>neutro</b> e nada de cloro"),
               ("coin", "No máximo <b>2 pares</b> de adulto por vez")])
      + "</div>" + fonte("Catraca Livre e Electrolux") + "</div>"),
    # 5 — secar
    s(5, N, "ia:ia-tenis-sombra-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Na secagem</span>'
      '<h2 class="h md" style="margin-top:14px">Na <em>sombra</em>, sem pressa</h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("rain", "Lugar <b>ventilado</b>, longe do sol forte"),
               ("fold", "<b>Jornal ou papel-toalha</b> dentro, pra secar e manter a forma"),
               ("dryer", "<b>Secadora não</b>: o calor deforma o solado e solta a cola"),
               ("nose", "Guarde só <b>bem seco</b>, senão vem mofo e cheiro")])
      + "</div>" + fonte("Catraca Livre, Electrolux e Correio Braziliense") + "</div>", pos="center 55%"),
    # 6 — na loja
    s(6, N, "maquinas-tabela-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Enquanto o tênis seca</span>'
      '<h2 class="h md" style="margin-top:14px">A roupa da semana <em>fica pronta</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("clock", "Lava em cerca de <b>30 min</b>, seca em até <b>45</b>"),
               ("spark", "<b>OMO e COMFORT</b> inclusos"),
               ("person", "Ambiente <b>climatizado</b> com espaço kids"),
               ("washer", "<b>Atendente</b> pra ajudar · aberta <b>24h</b>")])
      + "</div></div>", wave=True),
    # 7 — CTA
    cta(N, "fachada-01", '<h2 class="h xl">Tênis limpo, roupa <em>em dia.</em></h2>'),
]
print(salvar("LPBV-1512-12", sl))
