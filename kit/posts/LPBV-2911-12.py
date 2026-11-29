"""LPBV-2911-12 — Dica de Lavagem (domingo sem avaliação real com texto copiado no kit): roupa de treino com cheiro de suor — dom 29/11, 12h. Padrão v3, capa_topo."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7
sl = [
    # 1 — capa (modelo do domingo: capa_topo, imagem de IA nova)
    capa_topo(N, "ia:ia-roupa-academia-01", "Dica de lavagem", "Roupa de treino <em>com cheiro?</em>",
              "O que segura o suor no tecido e como resolver", pos="center 70%"),
    # 2 — por que acontece
    s(2, N, "ia:ia-roupa-academia-01", "veil",
      '<div class="area" style="bottom:150px"><span class="eyebrow">Por que acontece</span>'
      '<h2 class="h md" style="margin-top:14px">O suor fica <em>preso</em> no tecido</h2>'
      '<p class="lead" style="margin-top:40px">Legging, top e camiseta dry-fit são de tecido sintético: '
      'o suor e as bactérias grudam nas fibras. No calor de Boa Vista a gente sua mais, '
      'e o cheiro volta <b>mesmo depois de lavar</b>.</p></div>', pos="center 30%"),
    # 3 — depois do treino
    s(3, N, "ia:ia-cesto-roupas-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Logo depois do treino</span>'
      '<h2 class="h md" style="margin-top:14px">Não deixe <em>abafada</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("closet", "<b>Tire da mochila</b> assim que chegar em casa"),
               ("spark", "Não vai lavar agora? <b>Pendure pra arejar</b>"),
               ("nose", "Nada de jogar <b>úmida no cesto</b> com o resto")])
      + "</div></div>"),
    # 4 — na lavagem
    s(4, N, "maquinas-tabela-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Na lavagem</span>'
      '<h2 class="h md" style="margin-top:14px">Lave <em>do jeito certo</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist(["<b>Do avesso</b>: o suor fica do lado de dentro",
               "<b>Água fria</b> e sem lotar a máquina",
               "Amaciante <b>na medida</b>: o excesso cria uma película que prende o cheiro"], numerada=True)
      + "</div></div>"),
    # 5 — secar
    s(5, N, "ia:ia-varal-sol-01", "veil",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "E pra secar?"), ("pl big", "Rápido"), ("pl big", "e na sombra."))
      + '<p class="lead" style="margin-top:40px">Sol forte desbota e cansa o elástico. Seque bem antes de guardar: '
        'roupa úmida na gaveta é <b>cheiro de volta</b>. Secadora só se a etiqueta deixar.</p></div>'),
    # 6 — na loja
    s(6, N, "fachada-02", "veil",
      '<div class="area" style="top:330px"><span class="script">treinou a semana toda?</span>'
      '<h2 class="h md" style="margin-top:14px">Lave tudo <em>de uma vez</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "Sabão OMO e amaciante COMFORT <b>já inclusos</b>"),
               ("clock", "Lava em cerca de <b>30 min</b>"),
               ("dryer", "Seca em até <b>45 min</b>"),
               ("calendar", "<b>Aberta 24h</b>: passa depois do treino")])
      + "</div></div>", wave=True),
    # 7 — CTA
    cta(N, "fachada-01", '<h2 class="h xl">Treino pesado, <em>roupa leve.</em></h2>'),
]
print(salvar("LPBV-2911-12", sl))
