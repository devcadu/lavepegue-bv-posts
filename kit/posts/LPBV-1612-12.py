"""LPBV-1612-12 — Mito x Verdade: jeans — qua 16/12, 12h. Padrão v3, capa_cor mg.
Fontes: Catraca Livre ("Com que frequência você deve lavar suas calças jeans?"),
Xataka Brasil ("Um estudante usou uma calça jeans sem lavar durante 15 meses..."),
TudoGostoso ("Antes de jogar o jeans na máquina, leia isso aqui")."""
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
    capa_cor(N, "ia:ia-jeans-dobrados-01", "mg", "Mito x Verdade", "Jeans: lavar ou <em>não lavar?</em>",
             "4 crenças sobre lavar o jeans", pos="center 55%"),
    # 2 — a cada uso
    s(2, N, "ia:ia-jeans-dobrados-01", "veil",
      '<div class="area" style="top:290px">' + selo("MITO", "mg big")
      + '<h2 class="h md" style="margin-top:30px">Jeans vai pra máquina <em>a cada uso</em></h2>'
      '<div class="glass" style="margin-top:40px"><p class="lead">Dá pra usar <b>algumas vezes</b> antes. '
      'Lave quando tiver <b>sujeira visível</b> ou <b>cheiro que não sai</b> arejando. '
      'Lavar menos ajuda a cor e o tecido a durarem.</p></div>'
      + fonte("Catraca Livre") + '</div>', pos="center 70%"),
    # 3 — congelar
    s(3, N, "ia:ia-cesto-roupas-01", "veil",
      '<div class="area" style="top:290px">' + selo("MITO", "mg big")
      + '<h2 class="h md" style="margin-top:30px">Congelar a calça <em>substitui a lavagem</em></h2>'
      '<div class="glass" style="margin-top:40px"><p class="lead">O frio <b>não mata todas as bactérias</b>: '
      'parte sobrevive e volta quando a peça esquenta. Cheiro de suor e oleosidade só sai com '
      '<b>água e sabão</b>.</p></div>'
      + fonte("Xataka") + '</div>'),
    # 4 — avesso e água fria
    s(4, N, "ia:ia-gaveta-camisetas-01", "veil",
      '<div class="area" style="top:290px">' + selo("VERDADE", "cy big")
      + '<h2 class="h md" style="margin-top:30px">Do avesso e em água fria, a cor <em>dura mais</em></h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("fold", "Vire <b>do avesso</b>: o atrito fica do lado de dentro"),
               ("washer", "Água <b>fria</b>: a quente desbota mais rápido"),
               ("spark", "Sabão <b>na medida</b>, sem exagero")])
      + "</div>" + fonte("TudoGostoso") + "</div>"),
    # 5 — calor encolhe
    s(5, N, "ia:ia-jeans-sombra-01", "veil",
      '<div class="area" style="top:290px">' + selo("VERDADE", "cy big")
      + '<h2 class="h md" style="margin-top:30px">Calor demais <em>encolhe</em> o jeans</h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("rain", "Água quente <b>encolhe o algodão</b>; com elastano, pior"),
               ("closet", "No varal: <b>na sombra</b>, pendurado pelo cós"),
               ("dryer", "Vai pra secadora? <b>Confira a etiqueta</b>")])
      + "</div>" + fonte("Catraca Livre e TudoGostoso") + "</div>", pos="center 35%"),
    # 6 — virada Lave & Pegue
    s(6, N, "salao-interno-01", "fade-bot",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Na Lave & Pegue"), ("pl big", "o jeans da semana"), ("pl big", "sai pronto."))
      + '<p class="lead" style="margin-top:40px">Lava em cerca de <b>30&nbsp;min</b>, com <b>OMO</b> e <b>COMFORT</b> '
        'inclusos, e seca em até <b>45&nbsp;min</b>. Ambiente climatizado, com atendente. <b>Aberta 24h</b>.</p></div>', wave=True),
    # 7 — CTA
    cta(N, "entrada-vitrine-01", '<h2 class="h xl">Jeans limpo e <em>com a cor de sempre.</em></h2>'),
]
print(salvar("LPBV-1612-12", sl))
