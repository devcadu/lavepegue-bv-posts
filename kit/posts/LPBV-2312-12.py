"""LPBV-2312-12 — Mito x Verdade: vinagre e bicarbonato — qua 23/12, 12h. Padrão v3, capa_cor mg.
Fontes (lidas em 23/12/2026): Xataka Brasil ("Bicarbonato com vinagre não limpa a máquina de lavar..."),
Catraca Livre ("Vinagre no lugar do amaciante: para que serve e quando vale a pena usar na máquina de lavar"),
Correio Braziliense ("Vinagre na máquina de lavar: cuidados e riscos")."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7

def selo(txt, cls):
    return boxes((cls, txt))

def fonte(v):
    return f'<p class="lead" style="margin-top:26px;font-size:22px;opacity:.85">Fonte: {v}</p>'

sl = [
    # 1 — capa (modelo da quarta: capa_cor magenta, imagem de IA nova)
    capa_cor(N, "ia:ia-vinagre-bicarbonato-01", "mg", "Mito x Verdade", "Vinagre e bicarbonato <em>fazem milagre?</em>",
             "4 crenças sobre as receitas caseiras", pos="30% 60%"),
    # 2 — misturar os dois
    s(2, N, "ia:ia-vinagre-bicarbonato-01", "veil",
      '<div class="area" style="top:290px">' + selo("MITO", "mg big")
      + '<h2 class="h md" style="margin-top:30px">Misturar os dois <em>limpa mais</em></h2>'
      '<div class="glass" style="margin-top:40px"><p class="lead">Um é <b>ácido</b> e o outro é <b>alcalino</b>: '
      'juntos, eles <b>se neutralizam</b> em parte. A espuma é só <b>gás carbônico</b>, '
      'não é sinal de limpeza.</p></div>'
      + fonte("Xataka") + '</div>', pos="30% 60%"),
    # 3 — substitui amaciante
    s(3, N, "ia:ia-roupa-macia-01", "veil",
      '<div class="area" style="top:290px">' + selo("MITO", "mg big")
      + '<h2 class="h md" style="margin-top:30px">Vinagre <em>substitui</em> o amaciante</h2>'
      '<div class="glass" style="margin-top:40px"><p class="lead">O amaciante deixa as fibras <b>macias e perfumadas</b>; '
      'o vinagre não faz isso. E o ácido pode <b>alterar a cor</b> de algumas peças: '
      'teste antes numa parte escondida.</p></div>'
      + fonte("Catraca Livre") + '</div>'),
    # 4 — desgasta a máquina
    s(4, N, "ia:ia-bacia-molho-01", "veil",
      '<div class="area" style="top:290px">' + selo("VERDADE", "cy big")
      + '<h2 class="h md" style="margin-top:30px">Vinagre demais <em>desgasta</em> a máquina</h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("washer", "A acidez pode estragar <b>borrachas e mangueiras</b>"),
               ("calendar", "Nada de usar <b>todo dia</b>; pouca quantidade basta"),
               ("spark", "Leia o <b>manual</b>: tem marca que não recomenda")])
      + "</div>" + fonte("Correio Braziliense e Catraca Livre") + "</div>"),
    # 5 — água sanitária
    s(5, N, "ia:ia-cesto-roupas-01", "veil",
      '<div class="area" style="top:290px">' + selo("VERDADE", "cy big")
      + '<h2 class="h md" style="margin-top:30px">Vinagre com água sanitária <em>é perigoso</em></h2>'
      '<div class="glass" style="margin-top:40px">'
      + ilist([("nose", "A mistura pode liberar <b>gás cloro</b>"),
               ("rain", "Irrita os <b>olhos</b>, dá <b>tosse</b> e falta de ar"),
               ("washer", "Nunca juntos, nem <b>no mesmo ciclo</b>")])
      + "</div>" + fonte("Correio Braziliense e Catraca Livre") + "</div>"),
    # 6 — virada Lave & Pegue
    s(6, N, "maquinas-tabela-01", "fade-bot",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Na Lave & Pegue"), ("pl big", "nada de receita"), ("pl big", "caseira."))
      + '<p class="lead" style="margin-top:40px"><b>OMO</b> e <b>COMFORT</b> já vêm inclusos na medida. '
        'Lava em cerca de <b>30&nbsp;min</b> e seca em até <b>45&nbsp;min</b>, no climatizado, com atendente. <b>Aberta 24h</b>.</p></div>', wave=True),
    # 7 — CTA
    cta(N, "salao-interno-01", '<h2 class="h xl">Roupa limpa <em>sem improviso.</em></h2>'),
]
print(salvar("LPBV-2312-12", sl))
