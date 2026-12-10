"""LPBV-1012-12 — Delivery (serviço, sem preço) — qui 10/12, 12h. Padrão v3, capa_cor cy.
Tema: uniforme e roupa de trabalho da semana em dia com o delivery (cuidados pra durar + como pedir)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7

sl = [
    # 1 — capa (modelo da quinta: capa_cor ciano, imagem de IA nova)
    capa_cor(N, "ia:ia-uniforme-trabalho-01", "cy", "Delivery", "Uniforme da semana <em>sempre pronto</em>",
             "Roupa de trabalho em dia sem lavar em casa", pos="center 50%"),
    # 2 — a roupa de trabalho não espera
    s(2, N, "ia:ia-uniforme-trabalho-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Quem trabalha sabe</span>'
      '<h2 class="h md" style="margin-top:14px">O uniforme <em>não espera</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("calendar", "Tem que estar <b>limpo toda manhã</b>"),
               ("spark", "No calor de Boa Vista, <b>suor todo dia</b>"),
               ("closet", "Poucas peças pra <b>semana inteira</b>"),
               ("rain", "Apê pequeno, <b>sem lugar pra secar</b>")])
      + "</div></div>", pos="center 40%"),
    # 3 — pra durar mais
    s(3, N, "ia:ia-camiseta-mancha-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Dica</span>'
      '<h2 class="h md" style="margin-top:14px">Pra o uniforme <em>durar mais</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("spark", "Mancha de graxa, comida ou caneta: <b>trate antes</b> de lavar"),
               ("fold", "Lave <b>do avesso</b> pra cor e o logo durarem"),
               ("washer", "Claras com claras, <b>escuras com escuras</b>"),
               ("dryer", "Tire logo da secadora e <b>pendure no cabide</b>")])
      + "</div></div>"),
    # 4 — como pedir
    s(4, N, "ia:ia-sacola-porta-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Como pedir</span>'
      '<h2 class="h md" style="margin-top:14px">3 passos e <em>pronto</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("fold", "<b>1.</b> Junte os uniformes da semana numa sacola"),
               ("chat", "<b>2.</b> Chama no WhatsApp <b>(95)&nbsp;98115-2711</b>"),
               ("scooter", "<b>3.</b> Recebe <b>lavado e seco</b> em casa")])
      + "</div></div>"),
    # 5 — o que a gente faz (loja)
    s(5, N, "maquinas-tabela-02", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Você chama, a gente resolve</span>'
      '<h2 class="h md" style="margin-top:14px">Do cesto ao <em>cabide</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "Lavagem com <b>OMO e COMFORT</b>"),
               ("dryer", "Secagem <b>completa</b>"),
               ("person", "Atendente <b>cuidando de tudo</b>"),
               ("scooter", "Roupa <b>de volta em casa</b>")])
      + "</div></div>", wave=True),
    # 6 — virada
    s(6, N, "ia:ia-gaveta-camisetas-01", "fade-bot",
      '<div class="area" style="bottom:150px"><span class="script">segunda-feira tranquila</span>'
      + boxes(("cy", "Uniforme limpo e seco"), ("pl big", "esperando"), ("pl big", "por você."))
      + '<p class="lead" style="margin-top:40px">Sua folga fica <b>pra descansar</b>, não pra lavar roupa.</p></div>'),
    # 7 — CTA
    cta(N, "fachada-02", '<h2 class="h xl">Semana puxada? <em>Chama a gente.</em></h2>'),
]
print(salvar("LPBV-1012-12", sl))
