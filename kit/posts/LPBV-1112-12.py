"""LPBV-1112-12 — Na Loja — sex 11/12, 12h. Padrão v3, capa_foto (foto real da loja, só na sexta).
Tema: voltou do rio ou da piscina? Como cuidar da roupa de banho e das toalhas do passeio.
Dicas: Correio Braziliense (18/06/2026) e DECO PROteste."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7

sl = [
    # 1 — capa (sexta: capa_foto com foto real da loja)
    capa_foto(N, "entrada-vitrine-01", "Voltou do rio ou da piscina?", "A roupa do passeio", "pede cuidado.", "Aberta 24h, todo dia"),
    # 2 — logo que chegar
    s(2, N, "ia:ia-toalhas-praia-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Logo que chegar</span>'
      '<h2 class="h md" style="margin-top:14px">Nada de bolsa <em>molhada</em> fechada</h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("spark", "Enxágue biquíni e sunga em <b>água fria corrente</b>"),
               ("rain", "Isso tira o <b>cloro e o sal</b> do tecido"),
               ("fold", "Sacuda bem a <b>areia</b> das toalhas"),
               ("clock", "Roupa úmida parada vira <b>cheiro e mofo</b>")])
      + "</div></div>"),
    # 3 — biquíni e maiô
    s(3, N, "ia:ia-bacia-molho-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Biquíni, maiô e sunga</span>'
      '<h2 class="h md" style="margin-top:14px">Lycra pede <em>carinho</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("spark", "Sabão <b>neutro</b>, de preferência à mão"),
               ("rain", "Água <b>fria</b>: quente estraga o elástico"),
               ("fold", "<b>Não torça</b>: aperte com a mão ou na toalha"),
               ("dryer", "<b>Nada de secadora</b> nem ferro na lycra")])
      + '</div><p class="lead" style="margin-top:28px;font-size:24px">Fonte: Correio Braziliense</p></div>'),
    # 4 — secar e guardar
    s(4, N, "ia:ia-roupa-banho-varal-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Pra secar e guardar</span>'
      '<h2 class="h md" style="margin-top:14px">Na <em>sombra</em>, não no sol</h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("spark", "Sol forte <b>desbota</b> a cor da roupa de banho"),
               ("fold", "Pendure pelo meio, <b>não pelas alças</b>"),
               ("closet", "Guarde só <b>bem seca</b>: úmida dá fungo")])
      + '</div><p class="lead" style="margin-top:28px;font-size:24px">Fonte: Correio Braziliense e DECO PROteste</p></div>', pos="center 30%"),
    # 5 — na loja: o resto do passeio
    s(5, N, "maquinas-tabela-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Na loja</span>'
      '<h2 class="h md" style="margin-top:14px">Toalhas e roupa do passeio <em>de uma vez</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "Várias máquinas <b>ao mesmo tempo</b>"),
               ("clock", "Lava em cerca de <b>30 min</b>"),
               ("dryer", "Toalha seca em <b>até 45 min</b>, sem cheiro"),
               ("spark", "<b>OMO e COMFORT</b> inclusos")])
      + "</div></div>", wave=True),
    # 6 — enquanto isso
    s(6, N, "salao-interno-01", "fade-bot",
      '<div class="area" style="bottom:150px"><span class="script" style="display:block;margin-bottom:14px;text-shadow:0 2px 10px rgba(0,0,0,.6)">enquanto isso…</span>'
      + boxes(("cy", "Fora tá quente?"), ("pl big", "Aqui dentro é"), ("pl big", "climatizado."))
      + '<p class="lead" style="margin-top:40px">Tem <b>espaço kids</b> pra criançada, <b>atendente</b> pra ajudar e a loja fica aberta <b>24h</b>.</p></div>'),
    # 7 — CTA
    cta(N, "fachada-01", '<h2 class="h xl">Curta o passeio. <em>A toalha fica com a gente.</em></h2>'),
]
print(salvar("LPBV-1112-12", sl))
