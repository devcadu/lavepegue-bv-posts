"""LPBV-0212-12 — Mito x Verdade: amaciante — qua 02/12, 12h. Padrão v3, capa_cor mg."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7

def selo(txt, cls):
    return boxes((cls, txt))

sl = [
    # 1 — capa (modelo da quarta: capa_cor magenta, imagem de IA nova)
    capa_cor(N, "ia:ia-roupa-macia-01", "mg", "Mito x Verdade", "Amaciante: mais é <em>melhor?</em>",
             "4 crenças sobre o amaciante da sua roupa", pos="center 55%"),
    # 2 — mais = mais cheiro
    s(2, N, "ia:ia-roupa-macia-01", "veil",
      '<div class="area" style="top:290px">' + selo("MITO", "mg big")
      + '<h2 class="h md" style="margin-top:30px">Mais amaciante, roupa mais <em>cheirosa</em></h2>'
      '<div class="glass" style="margin-top:40px"><p class="lead">O excesso <b>não sai no enxágue</b>: '
      'fica no tecido, deixa a roupa <b>pesada</b> e pode até segurar cheiro. Use a <b>medida da embalagem</b>.</p></div></div>',
      pos="center 40%"),
    # 3 — toalha seca menos
    s(3, N, "ia:ia-toalhas-01", "veil",
      '<div class="area" style="top:290px">' + selo("VERDADE", "cy big")
      + '<h2 class="h md" style="margin-top:30px">Toalha com amaciante <em>seca menos</em></h2>'
      '<div class="glass" style="margin-top:40px"><p class="lead">O amaciante cria uma <b>camada fina nas fibras</b> '
      'e a toalha <b>absorve menos água</b>. Vale usar pouco, ou deixar sem em algumas lavagens.</p></div></div>'),
    # 4 — amaciante limpa
    s(4, N, "maquinas-tabela-02", "veil",
      '<div class="area" style="top:290px">' + selo("MITO", "mg big")
      + '<h2 class="h md" style="margin-top:30px">Amaciante também <em>limpa</em></h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("washer", "Quem tira a sujeira é o <b>sabão</b>"),
               ("spark", "O amaciante só <b>amacia e perfuma</b>"),
               ("nose", "Sem sabão, o cheiro de suor <b>continua lá</b>")])
      + "</div></div>"),
    # 5 — direto na roupa mancha
    s(5, N, "ia:ia-cesto-roupas-01", "veil",
      '<div class="area" style="top:290px">' + selo("VERDADE", "cy big")
      + '<h2 class="h md" style="margin-top:30px">Direto na roupa pode <em>manchar</em></h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("closet", "Puro em cima do tecido, ele pode deixar <b>mancha</b>"),
               ("spark", "Coloque no <b>compartimento certo</b> da máquina"),
               ("fold", "Roupa de academia e toalha: <b>bem pouco</b>")])
      + "</div></div>"),
    # 6 — virada Lave & Pegue
    s(6, N, "maquinas-tabela-01", "fade-bot",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Na Lave & Pegue"), ("pl big", "a medida"), ("pl big", "já vem certa."))
      + '<p class="lead" style="margin-top:40px">Sabão <b>OMO</b> e amaciante <b>COMFORT</b> inclusos. '
        'Lava em cerca de <b>30&nbsp;min</b> e seca em até <b>45&nbsp;min</b>. <b>Aberta 24h</b>.</p></div>', wave=True),
    # 7 — CTA
    cta(N, "salao-interno-01", '<h2 class="h xl">Roupa macia, <em>sem exagero.</em></h2>'),
]
print(salvar("LPBV-0212-12", sl))
