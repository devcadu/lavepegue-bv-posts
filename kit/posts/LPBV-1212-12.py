"""LPBV-1212-12 — Dica de Lavagem (peças grandes): travesseiro, como lavar e secar por dentro — sáb 12/12, 12h. Padrão v3, capa_cartao.
Dicas: Catraca Livre ("Travesseiros laváveis precisam secar por completo..." e "O jeito certo de lavar o travesseiro...") e Correio Braziliense ("Como lavar travesseiros sem deformar o enchimento")."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7
FONTE = '<p class="lead" style="margin-top:26px;font-size:22px;opacity:.85">Fonte: Catraca Livre e Correio Braziliense</p>'
sl = [
    # 1 — capa (sábado: capa_cartao, imagem de IA nova)
    capa_cartao(N, "ia:ia-travesseiro-cama-01", "Peças grandes", "Seu travesseiro <em>já foi lavado?</em>",
                "Como lavar e secar sem deixar ele murcho", pos="center 55%"),
    # 2 — etiqueta primeiro
    s(2, N, "ia:ia-cesto-roupas-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Antes de tudo</span>'
      '<h2 class="h md" style="margin-top:14px">Leia a <em>etiqueta</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "Vai na <b>máquina</b> ou só <b>à mão</b>?"),
               ("clock", "Qual a <b>temperatura máxima</b> da água"),
               ("dryer", "Pode <b>secadora</b>? Em qual calor?"),
               ("spark", "Espuma <b>viscoelástica</b> costuma não ir na máquina")])
      + "</div></div>"),
    # 3 — na máquina
    s(3, N, "ia:ia-travesseiro-cama-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Na máquina</span>'
      '<h2 class="h md" style="margin-top:14px">Com <em>delicadeza</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist(["<b>Tire a fronha</b> e a capa protetora",
               "<b>Dois parecidos juntos</b>: equilibra o peso",
               "Ciclo <b>delicado</b> e centrifugação <b>leve</b>",
               "Sabão <b>na medida</b> e <b>enxágue extra</b>"], numerada=True)
      + "</div></div>", pos="center 50%"),
    # 4 — secar
    s(4, N, "ia:ia-travesseiro-varal-01", "veil",
      '<div class="area" style="bottom:150px"><span class="eyebrow">Na secagem</span>'
      '<h2 class="h md" style="margin-top:14px">O miolo <em>demora mais</em></h2>'
      '<p class="lead" style="margin-top:40px">Sol forte pode <b>amarelar o tecido</b> e estragar o enchimento. '
      'Seque na <b>sombra</b>, em lugar <b>ventilado</b>, virando e <b>afofando</b> de tempos em tempos.</p>' + FONTE + '</div>',
      pos="center 40%"),
    # 5 — secou mesmo?
    s(5, N, "ia:ia-edredom-cama-01", "fade-bot",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Seco por fora"), ("pl big", "não é seco"), ("pl big", "por dentro."))
      + '<div class="glass" style="margin-top:40px">'
      + ilist([("spark", "<b>Aperte em vários pontos</b>, não só na capa"),
               ("nose", "<b>Ponto frio</b> ou cheiro de umidade: espere mais"),
               ("fold", "Úmido na cama vira <b>cheiro e mofo</b>")])
      + "</div></div>", pos="center 40%"),
    # 6 — na loja
    s(6, N, "maquinas-tabela-02", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Na loja</span>'
      '<h2 class="h md" style="margin-top:14px">A cama inteira, <em>de uma vez</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "Lençol, fronha e edredom em <b>várias máquinas</b>"),
               ("clock", "Lava em cerca de <b>30 min</b>, seca em até <b>45</b>"),
               ("spark", "<b>OMO e COMFORT</b> inclusos"),
               ("person", "<b>Atendente</b> pra ajudar · aberta <b>24h</b>")])
      + "</div></div>", wave=True),
    # 7 — CTA
    cta(N, "fachada-02", '<h2 class="h xl">Cama limpinha, <em>sono tranquilo.</em></h2>'),
]
print(salvar("LPBV-1212-12", sl))
