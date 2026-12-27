"""LPBV-2712-12 — Dica de Lavagem (domingo sem avaliação real com texto copiado no kit): mancha de protetor solar
na roupa — dom 27/12, 12h. Padrão v3, capa_topo (sábado saiu capa_cartao).
Dicas: TudoGostoso ("TudoGostoso explica como remover manchas de protetor solar de roupas brancas antes que elas
amarelem", 01/08/2026), Estado de Minas ("Como tirar mancha de protetor solar das roupas", 02/06/2025) e
DECO PROteste ("Como tirar mancha de protetor solar da roupa")."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7
def fonte(txt):
    return f'<p class="lead" style="margin-top:26px;font-size:22px;opacity:.85">Fonte: {txt}</p>'

sl = [
    # 1 — capa (domingo: capa_topo, imagem de IA nova)
    capa_topo(N, "ia:ia-protetor-solar-camiseta-01", "Dica de Lavagem", "Mancha de <em>protetor solar</em> na roupa?",
              "Como tirar antes que fique amarela de vez", pos="center 60%"),
    # 2 — por que acontece
    s(2, N, "ia:ia-toalhas-praia-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Por que acontece</span>'
      '<h2 class="h md" style="margin-top:14px">O protetor <em>gruda</em> no tecido</h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("spark", "<b>Óleos, ceras e filtros</b> do protetor se prendem às fibras"),
               ("rain", "Em contato com <b>minerais da água</b>, como o ferro, a mancha amarela"),
               ("dryer", "O <b>calor</b> fixa o resíduo e a cor no tecido")])
      + "</div>" + fonte("TudoGostoso e Estado de Minas") + "</div>"),
    # 3 — na hora
    s(3, N, "ia:ia-protetor-solar-camiseta-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Na hora</span>'
      '<h2 class="h md" style="margin-top:14px">Quanto antes, <em>melhor</em></h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist(["Tire o excesso com <b>papel-toalha</b> ou pano seco",
               "<b>Pressione, sem esfregar</b>: esfregar espalha o óleo",
               "Não deixe pra depois: <b>trate no mesmo dia</b>",
               "Da próxima vez, espere o protetor <b>secar na pele</b> antes de vestir"], numerada=True)
      + "</div>" + fonte("TudoGostoso e Estado de Minas") + "</div>"),
    # 4 — antes de lavar
    s(4, N, "ia:ia-camiseta-mancha-01", "fade-bot",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Antes de lavar"), ("pl big", "detergente"), ("pl big", "na mancha."))
      + '<div class="glass" style="margin-top:40px">'
      + ilist([("spark", "Detergente de louça ou sabão líquido <b>direto na mancha</b>, por 15 a 20 min"),
               ("washer", "Enxágue em <b>água morna</b>, se a etiqueta deixar. Quente não"),
               ("fold", "Teste antes numa <b>parte escondida</b> da peça")])
      + "</div>" + fonte("TudoGostoso, Estado de Minas e DECO PROteste") + "</div>"),
    # 5 — o que evitar
    s(5, N, "ia:ia-cesto-roupas-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">O que evitar</span>'
      '<h2 class="h md" style="margin-top:14px">Calor e cloro <em>pioram</em> a mancha</h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("dryer", "<b>Secadora e ferro só depois</b> que a mancha sair. Confira antes"),
               ("rain", "<b>Água sanitária</b> pode deixar a mancha mais amarela"),
               ("calendar", "Não saiu de primeira? <b>Repita</b>: às vezes leva 2 lavagens")])
      + "</div>" + fonte("TudoGostoso e Estado de Minas") + "</div>"),
    # 6 — virada Lave & Pegue
    s(6, N, "maquinas-tabela-02", "fade-bot",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Na Lave & Pegue"), ("pl big", "a roupa do verão"), ("pl big", "sai pronta."))
      + '<p class="lead" style="margin-top:40px">Tratou a mancha em casa? Traga a roupa do passeio, as toalhas e as cangas. '
        'Lava em cerca de <b>30&nbsp;min</b>, com <b>OMO</b> e <b>COMFORT</b> inclusos, e seca em até <b>45&nbsp;min</b>. '
        'Com atendente. <b>Aberta 24h</b>.</p></div>', wave=True),
    # 7 — CTA
    cta(N, "fachada-01", '<h2 class="h xl">Verão sem <em>mancha</em> na roupa.</h2>'),
]
print(salvar("LPBV-2712-12", sl))
