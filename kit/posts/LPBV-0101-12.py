"""LPBV-0101-12 — Na Loja — sex 01/01/2027, 12h. Padrão v3, capa_foto (foto real da loja, só na sexta).
Tema: ano novo, armário em dia — a limpa do guarda-roupa e a roupa parada que pede uma lavada.
Dicas: Jornal de Brasília (01/01/2026), TudoGostoso (27/12/2025), Correio Braziliense (22/04/2026)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7

sl = [
    # 1 — capa (sexta: capa_foto com foto real da loja)
    capa_foto(N, "fachada-02", "Ano novo, armário novo?", "Comece pela", "roupa parada.", "Aberta 24h, todo dia"),
    # 2 — primeiro passo
    s(2, N, "ia:ia-roupa-pilhas-cama-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Primeiro passo</span>'
      '<h2 class="h md" style="margin-top:14px">Tire <em>tudo</em> do armário</h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("closet", "Junte tudo: até o que está em <b>mala e caixa</b>"),
               ("fold", "Separe por tipo: camisetas, calças, vestidos…"),
               ("person", "<b>Experimente</b> peça por peça"),
               ("calendar", "Pergunte: <b>usei no último ano?</b>")])
      + '</div><p class="lead" style="margin-top:28px;font-size:24px">Fonte: Jornal de Brasília e TudoGostoso</p></div>'),
    # 3 — as pilhas
    s(3, N, "ia:ia-cesto-roupas-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Agora, as pilhas</span>'
      '<h2 class="h md" style="margin-top:14px">Fica, doa, conserta ou <em>lava</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist(["<b>Fica:</b> o que serve e está pronto pra usar",
               "<b>Doa:</b> o que não serve mais — e sai de casa logo",
               "<b>Conserta:</b> só se já tiver data com a costureira",
               "<b>Lava:</b> tudo que ficou parado no fundo"], numerada=True)
      + '</div><p class="lead" style="margin-top:28px;font-size:24px">Fonte: TudoGostoso</p></div>'),
    # 4 — roupa parada
    s(4, N, "ia:ia-gaveta-camisetas-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Roupa parada</span>'
      '<h2 class="h md" style="margin-top:14px">Parece limpa, mas pede <em>uma lavada</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("nose", "Suor, protetor e cloro ficam no tecido e viram <b>cheiro</b>"),
               ("washer", "Lave antes de guardar, até a peça que <b>“nem sujou”</b>"),
               ("rain", "Guarde só <b>bem seca</b>: aperte as partes grossas")])
      + '</div><p class="lead" style="margin-top:28px;font-size:24px">Fonte: Correio Braziliense</p></div>'),
    # 5 — guardar sem cheiro
    s(5, N, "ia:ia-roupa-dobrada-cama-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Pra guardar</span>'
      '<h2 class="h md" style="margin-top:14px">Armário <em>sem cheiro</em> de guardado</h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("spark", "Nada de <b>saco plástico</b> comum: abafa a roupa"),
               ("closet", "Prefira saco de <b>TNT</b> ou capa de algodão"),
               ("rain", "<b>Sílica gel ou giz</b> nos cantos seguram a umidade"),
               ("fold", "Mais usadas <b>na frente</b>, o resto no alto")])
      + '</div><p class="lead" style="margin-top:28px;font-size:24px">Fonte: Correio Braziliense e Jornal de Brasília</p></div>'),
    # 6 — na loja
    s(6, N, "maquinas-tabela-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Na loja</span>'
      '<h2 class="h md" style="margin-top:14px">A pilha do “lava” sai <em>de uma vez</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "Várias máquinas <b>ao mesmo tempo</b>"),
               ("clock", "Lava em cerca de <b>30 min</b>"),
               ("dryer", "Seca em <b>até 45 min</b>: sai pronta pra guardar"),
               ("spark", "<b>OMO e COMFORT</b> inclusos")])
      + "</div></div>", wave=True),
    # 7 — CTA
    cta(N, "entrada-vitrine-01", '<h2 class="h xl">2027 começa <em>com o armário em dia.</em></h2>'),
]
print(salvar("LPBV-0101-12", sl))
