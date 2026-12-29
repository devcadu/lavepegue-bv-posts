"""LPBV-2912-12 — Dica de Lavagem: toalha com cheiro de azedo — ter 29/12, 12h. Padrão v3, capa_topo.
Dicas: Catraca Livre ("O mau cheiro azedo das toalhas no verão não é culpa da lavagem...", 04/08/2026),
Correio Braziliense ("Como tirar mau cheiro de toalhas de banho com truque simples", 27/09/2026) e
UAI/Estado de Minas ("Quantas vezes você pode usar a mesma toalha de banho?", 14/09/2026)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7
def fonte(txt):
    return f'<p class="lead" style="margin-top:26px;font-size:22px;opacity:.85">Fonte: {txt}</p>'

sl = [
    # 1 — capa (terça: capa_topo, imagem de IA nova)
    capa_topo(N, "ia:ia-toalhas-banheiro-01", "Dica de Lavagem", "Toalha com cheiro de <em>azedo</em>?",
              "Por que acontece e como resolver de vez", pos="center 60%"),
    # 2 — por que acontece
    s(2, N, "ia:ia-toalhas-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Por que acontece</span>'
      '<h2 class="h md" style="margin-top:14px">O vilão é a <em>umidade</em></h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("rain", "Toalha que <b>demora a secar</b> junta micróbios, e no calor eles se multiplicam rápido"),
               ("calendar", "Usar de novo <b>ainda úmida</b>, dia após dia, mantém o cheiro"),
               ("spark", "<b>Sabão e amaciante demais</b> deixam resíduo preso nas fibras")])
      + "</div>" + fonte("Catraca Livre e Correio Braziliense") + "</div>"),
    # 3 — quantas vezes usar
    s(3, N, "ia:ia-toalhas-banheiro-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Quantos banhos ela aguenta</span>'
      '<h2 class="h md" style="margin-top:14px">Depende de <em>como</em> ela seca</h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist(["Esticada em lugar <b>ventilado</b>: lave a cada <b>3 a 4 usos</b>",
               "No gancho do <b>banheiro úmido</b>: a cada <b>1 a 2 usos</b>",
               "Depois do <b>treino</b> ou de suar muito: <b>1 uso</b> e já pro cesto"], numerada=True)
      + "</div>" + fonte("UAI (Estado de Minas)") + "</div>"),
    # 4 — entre um banho e outro
    s(4, N, "ia:ia-toalha-varal-casa-01", "fade-bot",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Depois do banho"), ("pl big", "abra e deixe"), ("pl big", "secar."))
      + '<div class="glass" style="margin-top:40px">'
      + ilist([("fold", "Estique a toalha <b>aberta</b>, de preferência fora do banheiro"),
               ("closet", "Nada de deixar <b>embolada</b> no cesto ou em cima da cama"),
               ("clock", "Só dobre e guarde quando estiver <b>totalmente seca</b>")])
      + "</div>" + fonte("Catraca Livre e Correio Braziliense") + "</div>"),
    # 5 — na lavagem
    s(5, N, "ia:ia-malhas-toalhas-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">Na lavagem</span>'
      '<h2 class="h md" style="margin-top:14px">Mais sabão <em>não</em> resolve</h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("washer", "Toalhas <b>separadas</b> e sem lotar a máquina"),
               ("spark", "Sabão <b>na medida</b>: o excesso vira resíduo e cheiro"),
               ("nose", "Cheiro teimoso? <b>Meia xícara de bicarbonato</b> junto com o sabão"),
               ("calendar", "Teste <b>algumas lavagens sem amaciante</b>")])
      + "</div>" + fonte("Correio Braziliense") + "</div>"),
    # 6 — virada Lave & Pegue
    s(6, N, "maquinas-tabela-02", "fade-bot",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Na Lave & Pegue"), ("pl big", "a toalha volta"), ("pl big", "sequinha."))
      + '<p class="lead" style="margin-top:40px">Sem esperar o varal: as toalhas lavam em cerca de <b>30&nbsp;min</b>, '
        'com <b>OMO</b> e <b>COMFORT</b> inclusos, e <b>secam por inteiro</b> em até <b>45&nbsp;min</b>. '
        'Com atendente. <b>Aberta 24h</b>.</p></div>', wave=True),
    # 7 — CTA
    cta(N, "fachada-02", '<h2 class="h xl">Toalha cheirosa e <em>sequinha</em>.</h2>'),
]
print(salvar("LPBV-2912-12", sl))
