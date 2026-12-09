"""LPBV-0912-12 — Mito x Verdade: secar roupa no sol — qua 09/12, 12h. Padrão v3, capa_cor mg.
Fontes: Correio Braziliense ("Esse hábito comum pode destruir suas roupas pretas sem você notar"),
Catraca Livre ("Por que a roupa preta não deve ser seca no sol forte" e
"Por que roupas secas dentro de casa podem ficar com cheiro de tecido úmido")."""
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
    capa_cor(N, "ia:ia-varal-cores-01", "mg", "Mito x Verdade", "Sol forte seca <em>melhor?</em>",
             "4 crenças sobre secar a roupa no varal", pos="center 30%"),
    # 2 — sol forte pra tudo
    s(2, N, "ia:ia-varal-cores-01", "veil",
      '<div class="area" style="top:290px">' + selo("MITO", "mg big")
      + '<h2 class="h md" style="margin-top:30px">Sol forte é bom pra <em>qualquer roupa</em></h2>'
      '<div class="glass" style="margin-top:40px"><p class="lead">A radiação do sol <b>quebra o corante</b> do tecido. '
      'Roupa <b>preta e colorida</b> esquenta mais e vai ficando <b>desbotada e acinzentada</b>.</p></div>'
      + fonte("Correio Braziliense") + '</div>', pos="center 20%"),
    # 3 — avesso e sombra
    s(3, N, "ia:ia-varal-sol-01", "veil",
      '<div class="area" style="top:290px">' + selo("VERDADE", "cy big")
      + '<h2 class="h md" style="margin-top:30px">Roupa escura seca do <em>avesso e na sombra</em></h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("fold", "Vire a peça <b>do avesso</b> antes de pendurar"),
               ("closet", "Prefira <b>sombra e lugar ventilado</b>"),
               ("clock", "Secou? <b>Tire logo do varal</b>")])
      + "</div></div>"),
    # 4 — sol amacia
    s(4, N, "ia:ia-toalhas-01", "veil",
      '<div class="area" style="top:290px">' + selo("MITO", "mg big")
      + '<h2 class="h md" style="margin-top:30px">No sol a roupa fica <em>mais macia</em></h2>'
      '<div class="glass" style="margin-top:40px"><p class="lead">É o contrário: o calor demais <b>resseca as fibras</b> '
      'e <b>endurece a trama</b>, principalmente de algodão e malha. A peça fica áspera.</p></div>'
      + fonte("Catraca Livre") + '</div>'),
    # 5 — dentro de casa
    s(5, N, "ia:ia-toalha-varal-casa-01", "veil",
      '<div class="area" style="top:290px">' + selo("VERDADE", "cy big")
      + '<h2 class="h md" style="margin-top:30px">Secar em casa fechada dá <em>cheiro</em></h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("rain", "Sem ar circulando, a água <b>demora a sair</b> do tecido"),
               ("nose", "Roupa úmida por horas pega <b>cheiro de pano molhado</b>"),
               ("spark", "Abra a janela e <b>não lote o varal</b>")])
      + "</div>" + fonte("Catraca Livre") + "</div>", pos="center 40%"),
    # 6 — virada Lave & Pegue
    s(6, N, "salao-interno-01", "fade-bot",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Na Lave & Pegue"), ("pl big", "seca por inteiro"), ("pl big", "em até 45 min."))
      + '<p class="lead" style="margin-top:40px">Sem depender do sol nem da chuva. Lava em cerca de <b>30&nbsp;min</b>, '
        'com <b>OMO</b> e <b>COMFORT</b> inclusos, no ambiente climatizado. <b>Aberta 24h</b>.</p></div>', wave=True),
    # 7 — CTA
    cta(N, "entrada-vitrine-01", '<h2 class="h xl">Roupa seca de verdade, <em>sem desbotar no varal.</em></h2>'),
]
print(salvar("LPBV-0912-12", sl))
