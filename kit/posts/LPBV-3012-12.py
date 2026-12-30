"""LPBV-3012-12 — Mito x Verdade: água quente x água fria — qua 30/12, 12h. Padrão v3, capa_cor mg.
Fontes (lidas em 30/12/2026): Canaltech ("Lavar roupa com água quente ou fria: qual opção limpa melhor e gasta menos"),
Brastemp ("Mitos e verdades: veja como a água quente age na lavagem de suas roupas"),
Catraca Livre ("Lavar roupa com água fria não é só economia..." — dado da ENERGY STAR; e
"Usar água quente para tirar sangue da roupa... pode fixar a mancha")."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7

def selo(txt, cls):
    return boxes((cls, txt))

def fonte(v):
    return f'<p class="lead" style="margin-top:26px;font-size:22px;opacity:.85">Fonte: {v}</p>'

sl = [
    # 1 — capa (modelo da quarta: capa_cor magenta, imagem de IA nova)
    capa_cor(N, "ia:ia-bacia-agua-quente-01", "mg", "Mito x Verdade", "Água quente <em>lava melhor?</em>",
             "4 crenças sobre a temperatura da água", pos="40% 60%"),
    # 2 — quente sempre limpa mais
    s(2, N, "ia:ia-bacia-agua-quente-01", "veil",
      '<div class="area" style="top:290px">' + selo("MITO", "mg big")
      + '<h2 class="h md" style="margin-top:30px">Água quente sempre <em>limpa mais</em></h2>'
      '<div class="glass" style="margin-top:40px"><p class="lead">No dia a dia, a <b>água fria</b> dá conta '
      'da maioria das lavagens. A quente ajuda mesmo com <b>gordura e óleo</b>, '
      'e só quando a <b>etiqueta</b> deixa.</p></div>'
      + fonte("Canaltech") + '</div>', pos="40% 60%"),
    # 3 — encolhe e desbota
    s(3, N, "ia:ia-varal-cores-01", "veil",
      '<div class="area" style="top:290px">' + selo("VERDADE", "cy big")
      + '<h2 class="h md" style="margin-top:30px">Água quente pode <em>encolher e desbotar</em></h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("spark", "Colorida e escura <b>soltam tinta</b> e desbotam mais rápido"),
               ("closet", "Algumas peças podem <b>encolher</b>"),
               ("fold", "Lã, seda, renda, íntimas e roupa de academia: <b>água fria</b>")])
      + "</div>" + fonte("Canaltech e Brastemp") + "</div>"),
    # 4 — sangue
    s(4, N, "ia:ia-agua-fria-torneira-01", "veil",
      '<div class="area" style="top:290px">' + selo("MITO", "mg big")
      + '<h2 class="h md" style="margin-top:30px">Mancha de sangue sai <em>com água quente</em></h2>'
      '<div class="glass" style="margin-top:40px"><p class="lead">O calor pode <b>fixar</b> a mancha na fibra. '
      'Comece com <b>água fria corrente</b>, pelo avesso, e nada de <b>secadora</b> '
      'antes de a mancha sair.</p></div>'
      + fonte("Catraca Livre") + '</div>'),
    # 5 — energia
    s(5, N, "ia:ia-cesto-roupas-01", "veil",
      '<div class="area" style="top:290px">' + selo("VERDADE", "cy big")
      + '<h2 class="h md" style="margin-top:30px">Esquentar a água é <em>o que mais gasta</em></h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("coin", "O aquecimento responde por cerca de <b>90%</b> da energia da lavadora"),
               ("washer", "Com sabão adequado, a <b>água fria</b> lava bem"),
               ("fold", "Carga cheia <b>não pede</b> água quente")])
      + "</div>" + fonte("ENERGY STAR, via Catraca Livre") + "</div>"),
    # 6 — virada Lave & Pegue
    s(6, N, "maquinas-tabela-01", "fade-bot",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Na Lave & Pegue"), ("pl big", "é só separar"), ("pl big", "e lavar."))
      + '<p class="lead" style="margin-top:40px"><b>OMO</b> e <b>COMFORT</b> já vêm inclusos na medida. '
        'Lava em cerca de <b>30&nbsp;min</b> e seca em até <b>45&nbsp;min</b>, no climatizado, com atendente. <b>Aberta 24h</b>.</p></div>', wave=True),
    # 7 — CTA
    cta(N, "entrada-vitrine-01", '<h2 class="h xl">Roupa limpa <em>sem mito.</em></h2>'),
]
print(salvar("LPBV-3012-12", sl))
