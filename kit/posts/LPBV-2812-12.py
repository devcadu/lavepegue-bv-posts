"""LPBV-2812-12 — Como Funciona: quanto de roupa cabe na máquina (regra da mão) — seg 28/12, 12h.
Padrão v3, capa_cor ameixa (pl). Dicas: TudoGostoso ("O truque genial mais simples do mundo que uso toda vez
que encho a máquina de lavar roupa") e Catraca Livre ("Nem mais sabão, nem ciclo mais longo: respeitar a carga
da máquina..." e "O termo 'quilograma' na máquina de lavar refere-se ao peso da roupa seca, não molhada")."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7
def fonte(txt):
    return f'<p class="lead" style="margin-top:26px;font-size:22px;opacity:.85">Fonte: {txt}</p>'

sl = [
    # 1 — capa (segunda: capa_cor ameixa, imagem de IA nova)
    capa_cor(N, "ia:ia-roupa-pilhas-cama-01", "pl", "Como funciona", "Quanto de roupa <em>cabe</em> na máquina?",
             "A regra da mão pra lavar melhor", pos="center 45%"),
    # 2 — por que não lotar
    s(2, N, "ia:ia-cesto-roupas-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Por que não lotar</span>'
      '<h2 class="h md" style="margin-top:14px">Máquina apertada <em>lava pior</em></h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("rain", "<b>Água e sabão circulam mal</b> e pode sobrar resíduo na roupa"),
               ("spark", "Mais <b>atrito</b>: a roupa desbota e cria bolinhas"),
               ("washer", "Às vezes precisa <b>lavar de novo</b>, gastando mais água e tempo")])
      + "</div>" + fonte("TudoGostoso e Catraca Livre") + "</div>"),
    # 3 — a regra da mão
    s(3, N, "ia:ia-roupa-pilhas-cama-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">A regra da mão</span>'
      '<h2 class="h md" style="margin-top:14px">Sobrou espaço? <em>Tá certo</em></h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist(["Coloque as peças <b>soltas</b>, sem apertar",
               "Ponha a <b>mão dentro do cesto</b>, por cima da roupa",
               "Dá pra <b>mexer a mão</b> com folga? Pode lavar",
               "Não coube a mão? <b>Tire algumas peças</b>"], numerada=True)
      + "</div>" + fonte("TudoGostoso") + "</div>"),
    # 4 — kg é roupa seca
    s(4, N, "ia:ia-malhas-toalhas-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">E os quilos?</span>'
      '<h2 class="h md" style="margin-top:14px">O peso é da roupa <em>seca</em></h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("fold", "<b>1 kg</b> é mais ou menos <b>5 camisetas</b> leves"),
               ("closet", "Ou <b>1 camisa e 1 calça jeans</b>"),
               ("spark", "Ou cerca de <b>2 toalhas</b> de banho"),
               ("washer", "Toalha, moletom e cobertor <b>ocupam mais espaço</b>")])
      + "</div>" + fonte("Catraca Livre") + "</div>"),
    # 5 — ficou apertado, divida
    s(5, N, "maquinas-tabela-01", "fade-bot",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Ficou apertado?"), ("pl big", "divida em"), ("pl big", "duas cargas."))
      + '<div class="glass" style="margin-top:40px">'
      + ilist([("washer", "<b>Toalhas e cobertor</b> numa, <b>roupa do dia a dia</b> na outra"),
               ("fold", "<b>Brancas</b> separadas das <b>escuras</b>"),
               ("spark", "Nada de empurrar peça até <b>não caber mais</b>")])
      + "</div>" + fonte("Catraca Livre") + "</div>"),
    # 6 — virada Lave & Pegue
    s(6, N, "salao-interno-01", "fade-bot",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Na Lave & Pegue"), ("pl big", "uma pilha"), ("pl big", "por máquina."))
      + '<p class="lead" style="margin-top:40px">Tem várias máquinas lado a lado: separe a roupa e use quantas precisar, '
        'tudo ao mesmo tempo. Lava em cerca de <b>30&nbsp;min</b>, com <b>OMO</b> e <b>COMFORT</b> inclusos, e seca em até '
        '<b>45&nbsp;min</b>. Com atendente. <b>Aberta 24h</b>.</p></div>', wave=True),
    # 7 — CTA
    cta(N, "entrada-vitrine-01", '<h2 class="h xl">Roupa solta, <em>roupa limpa</em>.</h2>'),
]
print(salvar("LPBV-2812-12", sl))
