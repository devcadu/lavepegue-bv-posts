"""LPBV-1412-12 — Como Funciona: saquinho de lavar roupa (pra que serve, o que vai dentro, como usar, secar sutiã com bojo) — seg 14/12, 12h. Padrão v3, capa_cor ameixa (pl).
Dicas: Catraca Livre (saquinho telado para meias, não encher até o limite), Correio Braziliense (sutiã com bojo/aro: secagem pendurada pelo meio, sem dobrar bojos)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7
sl = [
    # 1 — capa (segunda: capa_cor ameixa, imagem de IA nova)
    capa_cor(N, "ia:ia-saquinho-delicadas-01", "pl", "Como funciona", "Saquinho de lavar: <em>pra que serve?</em>",
             "O truque pra lavar as delicadas sem estragar", pos="center 55%"),
    # 2 — pra que serve
    s(2, N, "ia:ia-saquinho-delicadas-01", "veil",
      '<div class="area" style="bottom:150px"><span class="eyebrow">Pra que serve</span>'
      '<h2 class="h md" style="margin-top:14px">Protege a peça do <em>atrito</em></h2>'
      '<p class="lead" style="margin-top:40px">A tela deixa <b>água e sabão passarem</b>, mas a peça '
      'não enrosca em zíper, botão ou em outra roupa. E de quebra as <b>meias não se perdem</b> do par.</p></div>',
      pos="center 35%"),
    # 3 — o que vai no saquinho
    s(3, N, "ia:ia-roupa-macia-01", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">O que vai dentro</span>'
      '<h2 class="h md" style="margin-top:14px">As peças <em>mais frágeis</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("spark", "<b>Sutiã</b>, calcinha, cueca e peças de renda"),
               ("fold", "<b>Meias</b>: os pares lavam juntos e voltam juntos"),
               ("closet", "<b>Meia-calça</b> e blusinha de tecido fino"),
               ("nose", "Peça pequena que <b>some</b> no meio da roupa")])
      + "</div></div>"),
    # 4 — como usar
    s(4, N, "maquinas-tabela-02", "veil",
      '<div class="area" style="top:300px"><span class="eyebrow">Como usar</span>'
      '<h2 class="h md" style="margin-top:14px">Quatro passos <em>simples</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist(["<b>Feche colchetes</b>, zíperes e botões antes",
               "<b>Não encha</b> o saquinho: deixe espaço pra água circular",
               "Separe: <b>sutiã num</b>, meias e miudezas noutro",
               "Feche o saquinho e lave <b>sem lotar</b> a máquina"], numerada=True)
      + "</div></div>"),
    # 5 — secar o sutiã
    s(5, N, "ia:ia-toalha-varal-casa-01", "veil",
      '<div class="area" style="bottom:150px">'
      + boxes(("cy", "Sutiã com bojo"), ("pl big", "Seca no"), ("pl big", "varal."))
      + '<p class="lead" style="margin-top:40px">Pendure <b>pela parte do meio</b>, nunca pelas alças, '
        'e não dobre um bojo dentro do outro. As outras peças seguem o que diz a <b>etiqueta</b>.</p></div>'),
    # 6 — na loja
    s(6, N, "salao-interno-01", "veil",
      '<div class="area" style="top:330px"><span class="script">na Lave &amp; Pegue</span>'
      '<h2 class="h md" style="margin-top:14px">Traga o saquinho <em>na sacola</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "Lava em cerca de <b>30 min</b>, com OMO e COMFORT <b>inclusos</b>"),
               ("dryer", "Seca em até <b>45 min</b> o que pode ir pra secadora"),
               ("person", "Ambiente <b>climatizado</b> e serviço de atendente"),
               ("clock", "<b>Aberta 24h</b>: vem na hora que der")])
      + "</div></div>", wave=True),
    # 7 — CTA
    cta(N, "fachada-02", '<h2 class="h xl">Delicada lavada <em>com cuidado</em>.</h2>'),
]
print(salvar("LPBV-1412-12", sl))
