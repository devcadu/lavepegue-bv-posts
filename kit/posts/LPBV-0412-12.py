"""LPBV-0412-12 — Na Loja — sex 04/12, 12h. Padrão v3, capa_foto (foto real da loja, só na sexta).
Tema: vai viajar nas férias? Deixe a roupa em dia antes de sair e resolva a mala na volta."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7

sl = [
    # 1 — capa (sexta: capa_foto com foto real da loja)
    capa_foto(N, "salao-interno-01", "Vai viajar nas férias?", "Deixa a roupa", "em dia antes.", "Aberta 24h, todo dia"),
    # 2 — antes de sair
    s(2, N, "ia:ia-varal-sol-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Antes de sair</span>'
      '<h2 class="h md" style="margin-top:14px">Nada de roupa <em>suja</em> no cesto</h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("clock", "Roupa suja parada dias vira <b>cheiro e mancha</b>"),
               ("washer", "Lave tudo <b>antes de viajar</b>"),
               ("closet", "Guarde só peça <b>bem seca</b> no armário")])
      + "</div></div>"),
    # 3 — cama pronta na volta
    s(3, N, "ia:ia-edredom-cama-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Pra voltar tranquilo</span>'
      '<h2 class="h md" style="margin-top:14px">Cama pronta <em>na volta</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("fold", "Lençol e fronha <b>limpos</b> esperando você"),
               ("spark", "Toalhas <b>lavadas e secas</b>"),
               ("closet", "Edredom guardado <b>sem umidade</b>")])
      + "</div></div>"),
    # 4 — na mala
    s(4, N, "ia:ia-cesto-roupas-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Durante a viagem</span>'
      '<h2 class="h md" style="margin-top:14px">Na mala, roupa suja <em>à parte</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("fold", "Use uma <b>sacola só pra roupa usada</b>"),
               ("spark", "Toalha e roupa de banho <b>úmidas</b> longe das limpas"),
               ("clock", "Chegou? <b>Não deixe a sacola fechada</b> por dias")])
      + "</div></div>"),
    # 5 — na loja, de uma vez
    s(5, N, "maquinas-tabela-02", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Na loja</span>'
      '<h2 class="h md" style="margin-top:14px">Tudo <em>de uma vez</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "Várias máquinas <b>ao mesmo tempo</b>"),
               ("clock", "Lava em cerca de <b>30 min</b>"),
               ("dryer", "Seca em <b>até 45 min</b>"),
               ("spark", "<b>OMO e COMFORT</b> inclusos")])
      + "</div></div>", wave=True),
    # 6 — e na volta?
    s(6, N, "entrada-vitrine-01", "fade-bot",
      '<div class="area" style="bottom:150px"><span class="script">e na volta?</span>'
      + boxes(("cy", "Mala chegou cheia?"), ("pl big", "Traz direto"), ("pl big", "pra loja."))
      + '<p class="lead" style="margin-top:40px">Aberta <b>24h</b>: dá pra passar até chegando de madrugada. E tem <b>atendente</b> e <b>delivery</b>.</p></div>'),
    # 7 — CTA
    cta(N, "fachada-01", '<h2 class="h xl">Viaje leve. <em>A roupa fica com a gente.</em></h2>'),
]
print(salvar("LPBV-0412-12", sl))
