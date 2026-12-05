"""LPBV-0512-12 — Dica de Lavagem (peças grandes): rede de dormir, como lavar sem estragar — sáb 05/12, 12h. Padrão v3, capa_cartao.
Dicas: Correio Braziliense ("O segredo para lavar sua rede em casa sem estragar o tecido")."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7
FONTE = '<p class="lead" style="margin-top:26px;font-size:22px;opacity:.85">Fonte: Correio Braziliense</p>'
sl = [
    # 1 — capa (modelo do sábado: capa_cartao, imagem de IA nova)
    capa_cartao(N, "ia:ia-rede-varanda-01", "Peças grandes", "Rede de dormir: <em>dá pra lavar?</em>",
                "Dá, sim. Veja como cuidar do tecido e das cordas", pos="center 45%"),
    # 2 — por que lavar
    s(2, N, "ia:ia-rede-varanda-01", "veil",
      '<div class="area" style="bottom:150px"><span class="eyebrow">Ela trabalha todo dia</span>'
      '<h2 class="h md" style="margin-top:14px">Suor, poeira e <em>calor</em> de Boa Vista</h2>'
      '<p class="lead" style="margin-top:40px">Rede usada no dia a dia junta suor e poeira. '
      'Lavar com regularidade evita <b>cheiro, fungo e ácaro</b>. No meio-tempo, <b>sacuda</b> sempre.</p>' + FONTE + '</div>',
      pos="center 40%"),
    # 3 — antes de lavar
    s(3, N, "ia:ia-cesto-roupas-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Antes de lavar</span>'
      '<h2 class="h md" style="margin-top:14px">Prepare <em>a rede</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("fold", "<b>Tire almofada</b> e enfeite preso nela"),
               ("spark", "<b>Confira nós e pontas</b> das cordas pra não soltar"),
               ("nose", "<b>Trate a mancha antes</b>, com sabão neutro"),
               ("closet", "Algodão e sintético vão bem. <b>Seda e linho</b>: à mão")])
      + "</div></div>"),
    # 4 — na máquina
    s(4, N, "maquinas-tabela-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Na máquina</span>'
      '<h2 class="h md" style="margin-top:14px">Sem <em>embolar</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist(["<b>Dobrada</b> com cuidado ou num <b>saco de lavar</b>",
               "Água <b>fria</b> e sabão <b>na medida</b>",
               "<b>Enxágue bem</b>: sabão que fica deixa o tecido duro"], numerada=True)
      + "</div></div>"),
    # 5 — secar
    s(5, N, "ia:ia-rede-sombra-01", "veil",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "E pra secar?"), ("pl big", "Na sombra,"), ("pl big", "bem aberta."))
      + '<p class="lead" style="margin-top:40px">Sol forte e calor demais podem <b>desbotar e encolher</b>. '
        'Pendure em lugar <b>ventilado</b> e só guarde <b>bem seca</b>, dobrada, pra não mofar.</p></div>',
      pos="center 40%"),
    # 6 — na loja
    s(6, N, "salao-interno-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Na loja</span>'
      '<h2 class="h md" style="margin-top:14px">A rede e a roupa de cama, <em>de uma vez</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "Várias máquinas <b>ao mesmo tempo</b>"),
               ("clock", "Lava em cerca de <b>30 min</b>"),
               ("spark", "<b>OMO e COMFORT</b> inclusos"),
               ("person", "<b>Atendente</b> pra ajudar")])
      + "</div></div>", wave=True),
    # 7 — CTA
    cta(N, "entrada-vitrine-01", '<h2 class="h xl">Rede limpinha, <em>soneca garantida.</em></h2>'),
]
print(salvar("LPBV-0512-12", sl))
