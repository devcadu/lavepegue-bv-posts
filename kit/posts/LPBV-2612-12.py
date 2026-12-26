"""LPBV-2612-12 — Dica de Lavagem (peças grandes): manta soft e cobertor de microfibra sem perder a maciez — sáb 26/12, 12h. Padrão v3, capa_cartao.
Fontes (lidas em 26/12/2026): Catraca Livre ("Não coloque o cobertor de microfibra de qualquer jeito na máquina de lavar..."
e "Seu cobertor solta pelo toda vez que sai da máquina? O que muda no ciclo") e Tenda Atacado ("Como lavar cobertor")."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7
FONTE = '<p class="lead" style="margin-top:26px;font-size:22px;opacity:.85">Fonte: Catraca Livre e Tenda Atacado</p>'
sl = [
    # 1 — capa (sábado: capa_cartao, imagem de IA nova)
    capa_cartao(N, "ia:ia-manta-soft-dobrada-01", "Peças grandes", "Sua manta soft <em>ficou áspera?</em>",
                "Como lavar sem perder o toque macio", pos="center 60%"),
    # 2 — por que fica áspera
    s(2, N, "ia:ia-malhas-toalhas-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Por que acontece</span>'
      '<h2 class="h md" style="margin-top:14px">O que tira a <em>maciez</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("clock", "<b>Água quente</b> resseca e encolhe as fibras"),
               ("spark", "<b>Sabão e amaciante demais</b> ficam presos no pelo"),
               ("fold", "Lavar junto com <b>toalhas</b>: elas raspam como lixa"),
               ("washer", "<b>Centrifugação forte</b> e máquina lotada")])
      + "</div>" + FONTE + "</div>"),
    # 3 — antes de lavar
    s(3, N, "ia:ia-manta-soft-dobrada-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Antes de lavar</span>'
      '<h2 class="h md" style="margin-top:14px">Dobre em <em>sanfona</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist(["Leia a <b>etiqueta</b> e veja se o peso molhado cabe na máquina",
               "Tire a <b>sujeira grossa</b> antes, à mão",
               "Dobre em <b>zigue-zague</b>: ela não vira uma bola",
               "Coloque <b>em volta do cesto</b>, sozinha, centro livre"], numerada=True)
      + "</div></div>", pos="center 60%"),
    # 4 — na lavagem
    s(4, N, "ia:ia-bacia-molho-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Na lavagem</span>'
      '<h2 class="h md" style="margin-top:14px">Frio e <em>delicado</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("clock", "<b>Água fria</b> ou no máximo morna"),
               ("spark", "Sabão <b>líquido neutro</b>, na medida"),
               ("washer", "Ciclo <b>delicado</b> e centrifugação <b>baixa</b>"),
               ("nose", "<b>Enxágue extra</b>: o pelo segura espuma")])
      + "</div>" + FONTE + "</div>"),
    # 5 — secagem
    s(5, N, "ia:ia-toalha-varal-casa-01", "fade-bot",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Calor demais"), ("pl big", "deixa a manta"), ("pl big", "áspera."))
      + '<div class="glass" style="margin-top:40px">'
      + ilist([("rain", "Seque <b>aberta</b>, na <b>sombra</b> e ventilada"),
               ("fold", "Vire de vez em quando pra <b>não ficar cheiro</b>"),
               ("dryer", "Secadora <b>só se a etiqueta deixar</b>, sem calor forte"),
               ("closet", "Guarde <b>bem seca</b> e sem dobrar apertado")])
      + "</div></div>", pos="center 40%"),
    # 6 — na loja
    s(6, N, "maquinas-tabela-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Na loja</span>'
      '<h2 class="h md" style="margin-top:14px">Manta numa, toalhas <em>na outra</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "<b>Várias máquinas</b> ao mesmo tempo, sem misturar"),
               ("clock", "Lava em cerca de <b>30 min</b>, seca em até <b>45</b>"),
               ("spark", "<b>OMO e COMFORT</b> inclusos"),
               ("person", "<b>Atendente</b> pra ajudar · aberta <b>24h</b>")])
      + "</div></div>", wave=True),
    # 7 — CTA
    cta(N, "salao-interno-01", '<h2 class="h xl">Manta macia, <em>noite gostosa.</em></h2>'),
]
print(salvar("LPBV-2612-12", sl))
