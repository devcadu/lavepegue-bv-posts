"""LPBV-0812-12 — Dica de Lavagem: roupa de bebê — ter 08/12, 12h. Padrão v3, capa_topo.
Dicas: Correio Braziliense ("Como lavar roupas de bebê corretamente para proteger a pele" e
"Veja os 4 cuidados que deixam a lavagem das roupas de bebê mais segura para a pele")."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

FONTE = '<p class="lead" style="margin-top:26px;font-size:22px;opacity:.85">Fonte: Correio Braziliense</p>'

N = 7
sl = [
    # 1 — capa (modelo da terça: capa_topo, imagem de IA nova)
    capa_topo(N, "ia:ia-roupa-bebe-varal-01", "Dica de lavagem", "Roupa de <em>bebê</em> se lava diferente?",
              "O que muda pra proteger a pele sensível", pos="center 70%"),
    # 2 — por que
    s(2, N, "ia:ia-roupa-bebe-dobrada-01", "veil",
      '<div class="area" style="bottom:150px"><span class="eyebrow">Por que cuidar</span>'
      '<h2 class="h md" style="margin-top:14px">Pele <em>sensível</em> sente tudo</h2>'
      '<p class="lead" style="margin-top:40px">Sobra de sabão ou de amaciante no tecido pode causar '
      '<b>irritação, coceira e alergia</b>. Por isso a roupinha pede alguns cuidados a mais.</p>'
      + FONTE + '</div>', pos="center 55%"),
    # 3 — roupa nova
    s(3, N, "ia:ia-roupa-bebe-varal-01", "veil",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Ganhou roupinha nova?"), ("pl big", "Lava antes"), ("pl big", "de usar."))
      + '<p class="lead" style="margin-top:40px">Peça nova pode vir com <b>resíduo de fabricação, corante ou acabamento</b> '
        'no tecido. Uma lavada antes do primeiro uso tira isso.</p></div>', pos="center 30%"),
    # 4 — na lavagem
    s(4, N, "maquinas-tabela-02", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Na lavagem</span>'
      '<h2 class="h md" style="margin-top:14px">Menos perfume, <em>mais enxágue</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist(["Sabão <b>neutro ou próprio pra bebê</b>, sem perfume forte e sem corante",
               "<b>Na medida</b> da embalagem: sabão a mais não limpa melhor",
               "Amaciante: <b>pouco ou nenhum</b>",
               "<b>Enxágue caprichado</b>, pra não sobrar resíduo"], numerada=True)
      + "</div></div>"),
    # 5 — secar e guardar
    s(5, N, "ia:ia-varal-sol-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Secar e guardar</span>'
      '<h2 class="h md" style="margin-top:14px">Só guarda <em>bem seca</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("spark", "Mancha de leite ou comida: <b>trate logo</b>, sem esfregar com força"),
               ("closet", "Roupa guardada úmida <b>pega cheiro</b>: seque por completo"),
               ("fold", "Precisa passar? <b>Ferro em temperatura baixa</b>"),
               ("person", "Vermelhidão ou coceira que não passa? <b>Fale com o pediatra</b>")])
      + "</div>" + FONTE + "</div>"),
    # 6 — na loja
    s(6, N, "fachada-02", "veil",
      '<div class="area" style="top:330px"><span class="script">sobra tempo pro bebê</span>'
      '<h2 class="h md" style="margin-top:14px">O resto da casa <em>a gente lava</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "Lençol, toalha e a roupa da família <b>numa visita só</b>"),
               ("spark", "Sabão OMO e amaciante COMFORT <b>já inclusos</b>"),
               ("clock", "Lava em cerca de <b>30 min</b> e seca em até <b>45 min</b>"),
               ("calendar", "<b>Aberta 24h</b>, com atendente e delivery")])
      + "</div></div>", wave=True),
    # 7 — CTA
    cta(N, "fachada-01", '<h2 class="h xl">Menos tempo no tanque, <em>mais tempo</em> com o bebê.</h2>'),
]
print(salvar("LPBV-0812-12", sl))
