"""LPBV-2212-12 — Dica de Lavagem: roupa branca pro Réveillon sem amarelar — ter 22/12, 12h. Padrão v3, capa_topo.
Dicas: Correio Braziliense / CB Radar ("Os 6 erros que fazem a roupa branca ficar amarelada com o tempo", 18/12/2025;
"Erro ao guardar roupas...", 11/10/2026), Catraca Livre ("É por isso que as roupas brancas ficam amareladas depois
de lavadas", 22/07/2026) e A Gazeta ("Confira 5 dicas para manter roupas brancas impecáveis no Réveillon")."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7
def fonte(txt):
    return f'<p class="lead" style="margin-top:26px;font-size:22px;opacity:.85">Fonte: {txt}</p>'

sl = [
    # 1 — capa (terça: capa_topo, imagem de IA nova)
    capa_topo(N, "ia:ia-roupa-branca-reveillon-01", "Dica de Lavagem", "Roupa branca pro <em>Réveillon</em>",
              "Como deixar branquinha e sem amarelado", pos="center 60%"),
    # 2 — por que amarela
    s(2, N, "ia:ia-roupa-macia-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Por que acontece</span>'
      '<h2 class="h md" style="margin-top:14px">O branco <em>amarela</em> por 3 motivos</h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("spark", "<b>Sabão demais</b>: não sai no enxágue e vira uma película no tecido"),
               ("washer", "<b>Misturar com colorida</b>, mesmo as claras: soltam cor"),
               ("closet", "<b>Guardar suja ou mal seca</b>: o resíduo amarela com o tempo")])
      + "</div>" + fonte("Correio Braziliense e Catraca Livre") + "</div>"),
    # 3 — na lavagem
    s(3, N, "ia:ia-cesto-roupas-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Na lavagem</span>'
      '<h2 class="h md" style="margin-top:14px">Branca lava <em>só com branca</em></h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist(["Trate <b>gola, punho e axila</b> antes de lavar",
               "Sabão <b>na medida</b> e enxágue caprichado",
               "<b>Não lote</b> a máquina: a água precisa circular",
               "Água quente só se a <b>etiqueta</b> deixar: ela fixa mancha de suor"], numerada=True)
      + "</div>" + fonte("Catraca Livre") + "</div>"),
    # 4 — secar e passar
    s(4, N, "ia:ia-toalha-varal-casa-01", "fade-bot",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Secar e passar"), ("pl big", "menos calor,"), ("pl big", "mais branco."))
      + '<div class="glass" style="margin-top:40px">'
      + ilist([("spark", "Sol direto <b>por muito tempo</b> desgasta a fibra e favorece o amarelado"),
               ("dryer", "Mancha não saiu? <b>Não seque nem passe</b> antes de tirar"),
               ("fold", "Ferro <b>muito quente</b> fixa sobra de sabão e suor")])
      + "</div>" + fonte("Correio Braziliense e Catraca Livre") + "</div>"),
    # 5 — guardar depois da festa
    s(5, N, "ia:ia-gaveta-camisetas-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Depois da festa</span>'
      '<h2 class="h md" style="margin-top:14px">Pra guardar até o <em>próximo ano</em></h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("washer", "<b>Lave antes de guardar</b>, mesmo que pareça limpa"),
               ("spark", "Guarde só <b>bem seca</b>, em lugar arejado"),
               ("closet", "<b>Saco plástico não</b>: use capa de tecido (TNT) ou caixa com papel")])
      + "</div>" + fonte("A Gazeta e Correio Braziliense") + "</div>"),
    # 6 — virada Lave & Pegue
    s(6, N, "maquinas-tabela-02", "fade-bot",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Na Lave & Pegue"), ("pl big", "uma máquina só"), ("pl big", "pras brancas."))
      + '<p class="lead" style="margin-top:40px">Brancas numa máquina, coloridas na outra, ao mesmo tempo. '
        'Lava em cerca de <b>30&nbsp;min</b>, com <b>OMO</b> e <b>COMFORT</b> inclusos, e seca em até <b>45&nbsp;min</b>. '
        'Com atendente. <b>Aberta 24h</b>.</p></div>', wave=True),
    # 7 — CTA
    cta(N, "fachada-02", '<h2 class="h xl">Branco de <em>Ano Novo</em> pronto pra festa.</h2>'),
]
print(salvar("LPBV-2212-12", sl))
