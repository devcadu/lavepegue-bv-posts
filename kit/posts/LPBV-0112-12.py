"""LPBV-0112-12 — Dica de Lavagem: mancha de café, gordura e molho — o que fazer na hora — ter 01/12, 12h. Padrão v3, capa_topo."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7
sl = [
    # 1 — capa (modelo da terça: capa_topo, imagem de IA nova)
    capa_topo(N, "ia:ia-camiseta-mancha-01", "Dica de lavagem", "Caiu café? <em>Não esfregue!</em>",
              "O que fazer na hora pra mancha não grudar", pos="center 75%"),
    # 2 — na hora
    s(2, N, "ia:ia-camiseta-mancha-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Na hora do acidente</span>'
      '<h2 class="h md" style="margin-top:14px">Quanto antes, <em>melhor</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist(["<b>Tire o excesso</b>: sujeira sólida sai com uma colher",
               "<b>Pressione</b> com pano ou papel-toalha. Esfregar espalha a mancha",
               "<b>Enxágue com água fria</b>, pelo avesso do tecido"], numerada=True)
      + "</div></div>", pos="center 70%"),
    # 3 — cada mancha, um truque
    s(3, N, "ia:ia-bacia-molho-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Antes de lavar</span>'
      '<h2 class="h md" style="margin-top:14px">Cada mancha, <em>um truque</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("spark", "<b>Café e chá:</b> sabão líquido de roupa na mancha, deixa agir uns minutos"),
               ("spark", "<b>Gordura e óleo:</b> um pouco de detergente neutro, espalha com os dedos e espera"),
               ("spark", "<b>Molho de tomate:</b> tira o excesso e deixa um pouco de vinagre agir")])
      + "</div></div>"),
    # 4 — calor fixa
    s(4, N, "ia:ia-varal-sol-01", "veil",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Antes de secar,"), ("pl big", "confira"), ("pl big", "a mancha."))
      + '<p class="lead" style="margin-top:40px">Secadora, ferro de passar e até o sol forte de Boa Vista '
        'podem deixar a mancha <b>pra sempre</b>. Não saiu? Trate de novo antes de secar.</p></div>'),
    # 5 — o que não fazer
    s(5, N, "ia:ia-cesto-roupas-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Cuidado</span>'
      '<h2 class="h md" style="margin-top:14px">O que <em>não fazer</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("nose", "<b>Não misture produtos</b>: água sanitária com vinagre solta gás tóxico"),
               ("closet", "Seda e lã são delicadas: <b>siga a etiqueta</b>"),
               ("spark", "Produto novo? <b>Teste numa parte escondida</b> da roupa")])
      + "</div></div>"),
    # 6 — na loja
    s(6, N, "maquinas-tabela-01", "veil",
      '<div class="area" style="top:330px"><span class="script">mancha tratada?</span>'
      '<h2 class="h md" style="margin-top:14px">Agora é só <em>lavar</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "Sabão OMO e amaciante COMFORT <b>já inclusos</b>"),
               ("clock", "Lava em cerca de <b>30 min</b>"),
               ("dryer", "Seca em até <b>45 min</b>"),
               ("calendar", "<b>Aberta 24h</b>, no seu horário")])
      + "</div></div>", wave=True),
    # 7 — CTA
    cta(N, "entrada-vitrine-01", '<h2 class="h xl">Sujou? <em>A gente lava.</em></h2>'),
]
print(salvar("LPBV-0112-12", sl))
