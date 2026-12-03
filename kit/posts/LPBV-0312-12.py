"""LPBV-0312-12 — Delivery (serviço, sem preço) — qui 03/12, 12h. Padrão v3, capa_cor cy.
Tema: casa cheia no fim de ano — a roupa de visita (cama, banho e mesa) vai pro delivery."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7

sl = [
    # 1 — capa (modelo da quinta: capa_cor ciano, imagem de IA nova)
    capa_cor(N, "ia:ia-cama-visita-01", "cy", "Delivery", "Casa cheia no <em>fim de ano?</em>",
             "A roupa de visita pode ficar com a gente", pos="center 55%"),
    # 2 — o que fica pra última hora
    s(2, N, "ia:ia-cama-visita-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Sempre fica pra última hora</span>'
      '<h2 class="h md" style="margin-top:14px">A roupa de <em>visita</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("fold", "Jogo de cama do <b>quarto de hóspede</b>"),
               ("spark", "Toalhas de <b>banho e de rosto</b>"),
               ("calendar", "Toalha de mesa da <b>ceia</b>"),
               ("closet", "Manta e edredom <b>do sofá</b>")])
      + "</div></div>", pos="center 40%"),
    # 3 — dica: separar antes
    s(3, N, "ia:ia-toalhas-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Dica</span>'
      '<h2 class="h md" style="margin-top:14px">Separe <em>alguns dias</em> antes</h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("closet", "Peça que passou meses no armário pede <b>uma lavada</b> antes de usar"),
               ("spark", "Confira <b>manchas</b> da última festa na toalha de mesa"),
               ("clock", "Assim não vira <b>correria</b> no dia da chegada")])
      + "</div></div>"),
    # 4 — como pedir
    s(4, N, "ia:ia-sacola-porta-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Como pedir</span>'
      '<h2 class="h md" style="margin-top:14px">3 passos e <em>pronto</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("fold", "<b>1.</b> Junte tudo numa sacola"),
               ("chat", "<b>2.</b> Chama no WhatsApp <b>(95)&nbsp;98115-2711</b>"),
               ("scooter", "<b>3.</b> Recebe <b>lavado e seco</b> em casa")])
      + "</div></div>"),
    # 5 — o que a gente faz (loja)
    s(5, N, "maquinas-tabela-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Você chama, a gente resolve</span>'
      '<h2 class="h md" style="margin-top:14px">Do cesto à <em>sua porta</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "Lavagem com <b>OMO e COMFORT</b>"),
               ("dryer", "Secagem <b>completa</b>"),
               ("person", "Atendente <b>cuidando de tudo</b>"),
               ("scooter", "Roupa <b>de volta em casa</b>")])
      + "</div></div>", wave=True),
    # 6 — depois da festa
    s(6, N, "ia:ia-cesto-roupas-01", "fade-bot",
      '<div class="area" style="bottom:150px"><span class="script">e depois da festa?</span>'
      + boxes(("cy", "Toalha, lençol e toalha de mesa"), ("pl big", "voltam pro"), ("pl big", "delivery."))
      + '<p class="lead" style="margin-top:40px">A visita vai embora e a pilha de roupa <b>não fica pra você</b>.</p></div>'),
    # 7 — CTA
    cta(N, "fachada-02", '<h2 class="h xl">Visita chegando? <em>Chama a gente.</em></h2>'),
]
print(salvar("LPBV-0312-12", sl))
