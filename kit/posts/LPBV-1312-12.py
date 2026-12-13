"""LPBV-1312-12 — Dica de Lavagem (domingo sem avaliação real com texto copiado no kit): pano de prato, quando trocar e como lavar — dom 13/12, 12h. Padrão v3, capa_topo.
Dicas: Tua Saúde (24/11/2026, "De quanto em quanto tempo trocar o pano de prato..."), Estado de Minas ("Como lavar pano de prato do jeito certo...") e Catraca Livre ("Com que frequência você deve trocar o pano de prato?")."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7
def fonte(txt):
    return f'<p class="lead" style="margin-top:26px;font-size:22px;opacity:.85">Fonte: {txt}</p>'

sl = [
    # 1 — capa (domingo: capa_topo, imagem de IA nova)
    capa_topo(N, "ia:ia-panos-prato-bancada-01", "Dica de Lavagem", "Pano de prato: <em>quando trocar?</em>",
              "Ele parece limpo, mas pode não estar", pos="center 60%"),
    # 2 — parece limpo
    s(2, N, "ia:ia-toalhas-01", "fade-bot",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Parece limpo"), ("pl big", "não quer dizer"), ("pl big", "que está limpo."))
      + '<div class="glass" style="margin-top:40px">'
      + ilist([("spark", "Úmido e morno, o pano junta micróbios <b>sem mudar de cara</b>"),
               ("nose", "O <b>cheiro</b> só aparece depois"),
               ("clock", "Num estudo, <b>49 de 100</b> panos usados tinham muita bactéria")])
      + "</div>" + fonte("Catraca Livre") + "</div>", pos="center 45%"),
    # 3 — quando trocar
    s(3, N, "ia:ia-panos-prato-bancada-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Quando trocar</span>'
      '<h2 class="h md" style="margin-top:14px">Cada pano, <em>seu tempo</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("calendar", "Pano de <b>louça</b>: troca <b>todo dia</b>"),
               ("person", "Pano de <b>mão</b>: a cada <b>2 dias</b>"),
               ("spark", "Pano de <b>bancada</b>: lava <b>logo depois</b> do uso"),
               ("fold", "Encostou em <b>carne crua</b>? Separa e lava")])
      + "</div>" + fonte("Tua Saúde e Estado de Minas") + "</div>", pos="center 70%"),
    # 4 — como lavar
    s(4, N, "ia:ia-bacia-molho-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Na lavagem</span>'
      '<h2 class="h md" style="margin-top:14px">Lave <em>à parte</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist(["<b>Separado</b> da roupa do dia a dia",
               "Água <b>mais quente</b> que a etiqueta deixar",
               "Muito sujo? <b>Molho</b> com sabão antes",
               "Sabão <b>na medida</b> e <b>enxágue</b> caprichado"], numerada=True)
      + "</div>" + fonte("Tua Saúde e Estado de Minas") + "</div>"),
    # 5 — secar
    s(5, N, "ia:ia-panos-prato-janela-01", "fade-bot",
      '<div class="area" style="bottom:150px"><span class="eyebrow">Na secagem</span>'
      '<h2 class="h md" style="margin-top:14px">Seco <em>por inteiro</em></h2>'
      '<p class="lead" style="margin-top:36px">Pendure <b>aberto</b>, em lugar <b>ventilado</b>, até secar de vez. '
      'Nada de pano <b>dobrado e úmido</b> em cima da pia ou do fogão. '
      'E perfume borrifado <b>não substitui</b> a lavagem.</p></div>', pos="center 40%"),
    # 6 — na loja
    s(6, N, "maquinas-tabela-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Na loja</span>'
      '<h2 class="h md" style="margin-top:14px">Pano numa, roupa <em>na outra</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "Panos de cozinha em <b>máquina separada</b>, ao mesmo tempo"),
               ("clock", "Lava em cerca de <b>30 min</b>, seca em até <b>45</b>"),
               ("spark", "<b>OMO e COMFORT</b> inclusos"),
               ("person", "<b>Atendente</b> pra ajudar · aberta <b>24h</b>")])
      + "</div></div>", wave=True),
    # 7 — CTA
    cta(N, "fachada-01", '<h2 class="h xl">Cozinha limpa começa <em>no pano.</em></h2>'),
]
print(salvar("LPBV-1312-12", sl))
