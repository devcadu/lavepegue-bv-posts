"""LPBV-0612-12 — Dica de Lavagem (domingo sem avaliação real com texto copiado no kit): bolinhas na roupa (pilling) — dom 06/12, 12h. Padrão v3, capa_topo.
Dicas: Brastemp ("Como tirar bolinha de roupa"), Catraca Livre ("Como acabar com as bolinhas nas roupas mudando apenas a forma de separar o cesto")."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

FONTE = '<p class="lead" style="margin-top:26px;font-size:22px;opacity:.85">Fonte: Brastemp e Catraca Livre</p>'

N = 7
sl = [
    # 1 — capa (modelo do domingo: capa_topo, imagem de IA nova)
    capa_topo(N, "ia:ia-sueter-bolinhas-01", "Dica de lavagem", "Roupa cheia de <em>bolinhas?</em>",
              "Por que elas aparecem e como evitar na lavagem", pos="center 75%"),
    # 2 — por que acontece
    s(2, N, "ia:ia-sueter-bolinhas-01", "veil",
      '<div class="area" style="bottom:150px"><span class="eyebrow">Por que acontece</span>'
      '<h2 class="h md" style="margin-top:14px">O vilão é o <em>atrito</em></h2>'
      '<p class="lead" style="margin-top:40px">As bolinhas têm nome: <b>pilling</b>. Com o atrito, as fibras do tecido '
      'se soltam e se embolam. <b>Malha, moletom, lã e poliéster</b> são os que mais sofrem.</p>'
      + FONTE + '</div>', pos="center 40%"),
    # 3 — separar
    s(3, N, "ia:ia-malhas-toalhas-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Antes de lavar</span>'
      '<h2 class="h md" style="margin-top:14px">Malha longe da <em>toalha</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("fold", "Toalha solta fiapo e jeans é áspero: <b>lave separado</b> da malha"),
               ("spark", "<b>Pesadas com pesadas</b>, leves com leves"),
               ("closet", "<b>Feche zíper e velcro</b>: eles raspam nas outras peças")])
      + "</div></div>"),
    # 4 — na lavagem
    s(4, N, "maquinas-tabela-02", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Na lavagem</span>'
      '<h2 class="h md" style="margin-top:14px">Menos atrito, <em>menos bolinha</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist(["<b>Do avesso</b>: protege o lado de fora da peça",
               "<b>Sem lotar</b> a máquina: roupa apertada esfrega mais",
               "Sabão <b>na medida</b>: o excesso resseca as fibras",
               "Secadora <b>só o tempo certo</b>: nada de deixar batendo à toa"], numerada=True)
      + "</div></div>"),
    # 5 — já apareceu
    s(5, N, "ia:ia-roupa-macia-01", "veil",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Já tem bolinha?"), ("pl big", "Dá pra"), ("pl big", "dar um jeito."))
      + '<p class="lead" style="margin-top:40px">Use um <b>aparador de fiapos</b> ou uma <b>escova macia</b> em movimentos '
        'circulares, com o tecido esticado. Lâmina, só em último caso e <b>com muito cuidado</b>.</p></div>'),
    # 6 — na loja
    s(6, N, "salao-interno-01", "veil",
      '<div class="area" style="top:330px"><span class="script">sem misturar tudo</span>'
      '<h2 class="h md" style="margin-top:14px">Uma pilha <em>por máquina</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "Malhas numa, toalhas e jeans na outra, <b>ao mesmo tempo</b>"),
               ("spark", "Sabão OMO e amaciante COMFORT <b>já inclusos</b>"),
               ("clock", "Lava em cerca de <b>30 min</b> e seca em até <b>45 min</b>"),
               ("calendar", "<b>Aberta 24h</b>, com serviço de atendente")])
      + "</div></div>", wave=True),
    # 7 — CTA
    cta(N, "fachada-02", '<h2 class="h xl">Roupa com <em>cara de nova</em> por mais tempo.</h2>'),
]
print(salvar("LPBV-0612-12", sl))
