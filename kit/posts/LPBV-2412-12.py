"""LPBV-2412-12 — Delivery (serviço, sem preço): vinho na toalha da ceia — qui 24/12, 12h. Padrão v3, capa_cor cy.
Fontes (lidas em 24/12/2026): Correio Braziliense ("Como tirar manchas de vinho da toalha de mesa com um passo a passo
simples e produtos comuns", 31/10/2026), Catraca Livre ("Como recuperar toalhas de mesa ou roupas brancas manchadas de
vinho tinto usando leite morno ou sal", 27/11/2026)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7

def fonte(v):
    return f'<p class="lead" style="margin-top:26px;font-size:22px;opacity:.85">Fonte: {v}</p>'

sl = [
    # 1 — capa (modelo da quinta: capa_cor ciano, imagem de IA nova)
    capa_cor(N, "ia:ia-vinho-toalha-ceia-01", "cy", "Delivery", "Vinho na toalha <em>da ceia?</em>",
             "O que fazer na hora e quem cuida do resto", pos="center 60%"),
    # 2 — na hora
    s(2, N, "ia:ia-vinho-toalha-ceia-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Derramou? Calma</span>'
      '<h2 class="h md" style="margin-top:14px">O que fazer <em>na hora</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("fold", "Pano ou papel-toalha <b>branco</b> por cima da mancha"),
               ("spark", "<b>Pressione</b> de leve, sem esfregar"),
               ("arrow", "Trabalhe <b>das bordas pro centro</b>"),
               ("closet", "Tire a toalha da mesa <b>com cuidado</b> pra não espalhar")])
      + "</div>" + fonte("Correio Braziliense e Catraca Livre") + "</div>", pos="center 60%"),
    # 3 — água fria e sabão
    s(3, N, "ia:ia-bacia-molho-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Depois</span>'
      '<h2 class="h md" style="margin-top:14px">Água fria, <em>nunca quente</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "Enxágue em <b>água fria</b>, pelo avesso do tecido"),
               ("spark", "Um pouco de <b>sabão líquido</b> de roupa, depois enxágue"),
               ("person", "Qualquer produto: <b>teste antes</b> numa parte escondida")])
      + "</div>" + fonte("Correio Braziliense e Catraca Livre") + "</div>"),
    # 4 — o que evitar
    s(4, N, "ia:ia-toalha-varal-casa-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Cuidado</span>'
      '<h2 class="h md" style="margin-top:14px">O calor <em>fixa</em> a mancha</h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("dryer", "Secadora e ferro <b>só depois</b> que a mancha sair"),
               ("clock", "Confira com <b>boa luz</b> antes de secar"),
               ("nose", "Não misture <b>água sanitária, vinagre</b> e outros produtos"),
               ("closet", "Água sanitária <b>só se a etiqueta</b> deixar")])
      + "</div>" + fonte("Correio Braziliense e Catraca Livre") + "</div>"),
    # 5 — o resto vai pro delivery
    s(5, N, "ia:ia-sacola-porta-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Depois da festa</span>'
      '<h2 class="h md" style="margin-top:14px">O resto vai <em>na sacola</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("fold", "<b>1.</b> Junte toalhas de mesa, guardanapos e roupa de cama das visitas"),
               ("chat", "<b>2.</b> Chama no WhatsApp <b>(95)&nbsp;98115-2711</b>"),
               ("scooter", "<b>3.</b> Recebe <b>lavado e seco</b> em casa")])
      + "</div></div>"),
    # 6 — o que a gente faz (loja)
    s(6, N, "maquinas-tabela-02", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Você descansa, a gente resolve</span>'
      '<h2 class="h md" style="margin-top:14px">Da mesa ao <em>armário</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "Lavagem com <b>OMO e COMFORT</b>"),
               ("dryer", "Secagem <b>completa</b>"),
               ("person", "Atendente <b>cuidando de tudo</b>"),
               ("scooter", "Tudo <b>de volta em casa</b>")])
      + "</div></div>", wave=True),
    # 7 — CTA
    cta(N, "fachada-01", '<h2 class="h xl">Boas festas! <em>A louça é sua, a toalha é nossa.</em></h2>'),
]
print(salvar("LPBV-2412-12", sl))
