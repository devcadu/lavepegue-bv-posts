"""LPBV-0712-12 — Como Funciona: roupa saiu da secadora, e agora? (tirar logo, sacudir, dobrar morna, guardar só seca) — seg 07/12, 12h. Padrão v3, capa_cor ameixa (pl).
Dicas: Xataka Brasil ("Tirar a roupa da secadora sem amassados"), Catraca Livre ("Como dobrar roupas para ocupar menos espaço")."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7
sl = [
    # 1 — capa (segunda: capa_cor ameixa, imagem de IA nova)
    capa_cor(N, "ia:ia-roupa-dobrada-cama-01", "pl", "Como funciona", "Saiu da secadora. <em>E agora?</em>",
             "Do tambor pra gaveta sem amassar a roupa", pos="center 55%"),
    # 2 — por que amassa
    s(2, N, "ia:ia-roupa-dobrada-cama-01", "veil",
      '<div class="area" style="bottom:150px"><span class="eyebrow">Por que amassa</span>'
      '<h2 class="h md" style="margin-top:14px">O amassado nasce <em>no cesto</em></h2>'
      '<p class="lead" style="margin-top:40px">Roupa <b>quente e parada</b>, uma em cima da outra, '
      'esfria com as dobras marcadas. Por isso o segredo é <b>agir logo</b> que a secadora para.</p></div>',
      pos="center 40%"),
    # 3 — passo a passo na hora
    s(3, N, "maquinas-tabela-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Assim que parar</span>'
      '<h2 class="h md" style="margin-top:14px">Roupa morna, <em>mão na massa</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist(["<b>Tire tudo</b> da secadora logo que o ciclo acabar",
               "<b>Sacuda</b> cada peça e estique com as mãos",
               "<b>Dobre ainda morna</b>, numa superfície lisa",
               "Camisa e vestido: <b>direto no cabide</b>"], numerada=True)
      + "</div></div>"),
    # 4 — como dobrar cada peça
    s(4, N, "ia:ia-gaveta-camisetas-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Peça por peça</span>'
      '<h2 class="h md" style="margin-top:14px">Dobra que <em>cabe na gaveta</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("fold", "<b>Camiseta</b>: dobre em três e depois ao meio; guarde em pé"),
               ("spark", "<b>Toalha</b>: em três no comprimento, depois enrole ou dobre"),
               ("closet", "<b>Lençol de elástico</b>: encaixe um canto no outro antes de dobrar"),
               ("nose", "<b>Meia</b>: par junto, sem virar bolinha (estica o elástico)")])
      + "</div></div>"),
    # 5 — guardar só seca
    s(5, N, "ia:ia-toalhas-01", "veil",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Antes de guardar"), ("pl big", "Só guarda"), ("pl big", "bem seca."))
      + '<p class="lead" style="margin-top:40px">Peça com <b>umidade</b> no armário vira <b>cheiro de guardado</b> '
        'e mofo. Na dúvida, deixe mais um pouco na secadora ou arejando antes de fechar a gaveta.</p></div>'),
    # 6 — na loja
    s(6, N, "salao-interno-01", "veil",
      '<div class="area" style="top:330px"><span class="script">na Lave &amp; Pegue</span>'
      '<h2 class="h md" style="margin-top:14px">Sai da máquina <em>pronta pra dobrar</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "Lava em cerca de <b>30 min</b>, com OMO e COMFORT <b>inclusos</b>"),
               ("dryer", "Seca em até <b>45 min</b>: roupa sequinha de verdade"),
               ("person", "Ambiente <b>climatizado</b> pra esperar com calma"),
               ("clock", "<b>Aberta 24h</b>, com serviço de atendente")])
      + "</div></div>", wave=True),
    # 7 — CTA
    cta(N, "entrada-vitrine-01", '<h2 class="h xl">Roupa sequinha, <em>do jeito certo</em>.</h2>'),
]
print(salvar("LPBV-0712-12", sl))
