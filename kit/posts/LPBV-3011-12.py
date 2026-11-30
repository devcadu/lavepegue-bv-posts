"""LPBV-3011-12 — Como Funciona: como ler a etiqueta da roupa (símbolos de lavar, secar, alvejante, passar e lavagem a seco) — seg 30/11, 12h. Padrão v3, capa_cor ameixa (pl)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *
from icons import icon

N = 7
FONTE = '<p class="lead" style="margin-top:22px;font-size:22px;opacity:.85">Fonte: CNN Brasil</p>'

# ---- símbolos de etiqueta desenhados em SVG (traço ameixa sobre tile branco) ----
X = '<path d="M14 14 L86 86 M86 14 L14 86" stroke="#C42D8F" stroke-width="7"/>'
BACIA = '<path d="M12 34 L20 80 H80 L88 34" /><path d="M12 34 C20 26 26 26 33 34 C40 42 46 42 54 34 C61 26 67 26 74 34 C80 40 85 38 88 34"/>'
DOT = lambda x, y: f'<circle cx="{x}" cy="{y}" r="5" fill="#24081F" stroke="none"/>'
SIM = {
    "bacia40": BACIA + '<text x="50" y="70" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="24" fill="#24081F" stroke="none">40</text>',
    "bacia_del": BACIA + '<text x="50" y="70" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="24" fill="#24081F" stroke="none">30</text><path d="M20 92 H80"/>',
    "bacia_x": BACIA + X,
    "quad_circ": '<rect x="12" y="12" width="76" height="76"/><circle cx="50" cy="50" r="28"/>',
    "quad_dot": '<rect x="12" y="12" width="76" height="76"/><circle cx="50" cy="50" r="28"/>' + DOT(50, 50),
    "quad_x": '<rect x="12" y="12" width="76" height="76"/><circle cx="50" cy="50" r="28"/>' + X,
    "quad_varal": '<rect x="12" y="12" width="76" height="76"/><path d="M50 26 V74"/>',
    "tri": '<path d="M50 14 L88 84 H12 Z"/>',
    "tri_x": '<path d="M50 14 L88 84 H12 Z"/>' + X,
    "ferro": '<path d="M14 76 H86 V50 C86 38 78 34 66 34 H38 C24 34 16 52 14 76 Z"/><path d="M42 34 V24 H78"/>' + DOT(40, 62) + DOT(54, 62),
    "ferro_x": '<path d="M14 76 H86 V50 C86 38 78 34 66 34 H38 C24 34 16 52 14 76 Z"/><path d="M42 34 V24 H78"/>' + X,
    "circ": '<circle cx="50" cy="50" r="36"/>',
}

def sym(k):
    return ('<span style="flex:0 0 104px;height:104px;border-radius:24px;background:#fff;display:flex;align-items:center;justify-content:center">'
            f'<svg viewBox="0 0 100 100" width="78" height="78" fill="none" stroke="#24081F" stroke-width="5.5" stroke-linejoin="round" stroke-linecap="round">{SIM[k]}</svg></span>')

def slist(itens):
    out = '<div style="display:flex;flex-direction:column;gap:22px">'
    for k, txt in itens:
        out += f'<div style="display:flex;align-items:center;gap:28px;font:600 34px/1.22 Poppins">{sym(k)}<span>{txt}</span></div>'
    return out + '</div>'

B = lambda t: f'<b style="color:var(--cyan)">{t}</b>'

sl = [
    # 1 — capa (segunda: capa_cor ameixa, imagem de IA nova)
    capa_cor(N, "ia:ia-camisa-etiqueta-01", "pl", "Como funciona", "Etiqueta da roupa: <em>sabe ler?</em>",
             "Os símbolos que dizem como lavar e secar", pos="center 45%"),
    # 2 — por que ler
    s(2, N, "ia:ia-cesto-roupas-01", "veil",
      '<div class="area" style="bottom:150px"><span class="eyebrow">Antes de lavar</span>'
      '<h2 class="h md" style="margin-top:14px">É o <em>manual</em> da sua roupa</h2>'
      '<p class="lead" style="margin-top:40px">Toda roupa vendida no Brasil traz na etiqueta os cuidados de lavagem e secagem. '
      'Quem segue a etiqueta evita peça <b>encolhida, desbotada ou deformada</b>. '
      'São só 5 desenhos. Bora aprender?</p>' + FONTE + '</div>'),
    # 3 — bacia: lavar
    s(3, N, "ia:ia-camisa-etiqueta-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">1 · A bacia</span>'
      '<h2 class="h md" style="margin-top:14px">Como <em>lavar</em></h2>'
      '<div class="glass" style="margin-top:40px">'
      + slist([("bacia40", f"O número é a {B('temperatura máxima')} da água"),
               ("bacia_del", f"Traço embaixo: {B('ciclo delicado')}"),
               ("bacia_x", f"Com X: {B('não lavar')} na água")])
      + '</div><p class="lead" style="margin-top:40px">Na dúvida, água fria e <b>roupa do avesso</b>.</p></div>', pos="center 60%"),
    # 4 — quadrado: secar
    s(4, N, "ia:ia-varal-sol-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">2 · O quadrado</span>'
      '<h2 class="h md" style="margin-top:14px">Como <em>secar</em></h2>'
      '<div class="glass" style="margin-top:40px">'
      + slist([("quad_circ", f"Círculo dentro: {B('pode secadora')}"),
               ("quad_dot", f"Um ponto: secadora em {B('temperatura baixa')}"),
               ("quad_x", f"Com X: {B('nada de secadora')}"),
               ("quad_varal", f"Traço em pé: {B('secar pendurada')}")])
      + '</div><p class="lead" style="margin-top:40px">Não vai na secadora? Seque <b>na sombra</b>, sem torcer.</p></div>'),
    # 5 — triângulo, ferro, círculo
    s(5, N, "ia:ia-toalhas-01", "veil",
      '<div class="area" style="top:290px"><span class="eyebrow">3, 4 e 5 · Os outros</span>'
      '<h2 class="h md" style="margin-top:14px">Alvejante, ferro e <em>seco</em></h2>'
      '<div class="glass" style="margin-top:40px">'
      + slist([("tri", f"Triângulo: {B('alvejante')} liberado"),
               ("tri_x", f"Triângulo com X: {B('sem alvejante')}"),
               ("ferro", f"Ferro: cada ponto {B('esquenta mais')} (1 a 3)"),
               ("circ", f"Círculo sozinho: {B('lavagem a seco')}")])
      + '</div><p class="lead" style="margin-top:40px">Lavagem a seco é serviço profissional: <b>essa peça não vai na máquina</b>.</p></div>', pos="center 60%"),
    # 6 — na loja
    s(6, N, "maquinas-tabela-02", "veil",
      '<div class="area" style="top:330px"><span class="script">leu a etiqueta?</span>'
      '<h2 class="h md" style="margin-top:14px">Agora é <em>com a gente</em></h2>'
      '<div class="glass" style="margin-top:44px">'
      + ilist([("washer", "Sabão OMO e amaciante COMFORT <b>já inclusos</b>"),
               ("clock", "Lava em cerca de <b>30 min</b>"),
               ("dryer", "Pode secadora? Seca em até <b>45 min</b>"),
               ("person", "Ficou na dúvida? Tem <b>serviço de atendente</b>")])
      + "</div></div>", wave=True),
    # 7 — CTA
    cta(N, "salao-interno-01", '<h2 class="h xl">Roupa bem cuidada <em>dura mais.</em></h2>'),
]
print(salvar("LPBV-3011-12", sl))
