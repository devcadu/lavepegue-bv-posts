"""LPBV-2512-12 — Data comemorativa: card de Feliz Natal — sex 25/12, 12h. Padrão v3.
Pedido do Carlos (22/12/2026): no dia 25/12 sai um card de Feliz Natal (sem carrossel normal).
2 lâminas (o publicador do Make é de carrossel): 1 card de Natal + 1 CTA padrão."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *

N = 2

card = (
    f'<section class="s cap-topo">{bg("ia:ia-natal-toalhas-luzes-01", "center bottom")}'
    '<div style="position:absolute;left:0;right:0;top:0;height:66%;'
    'background:linear-gradient(180deg,rgba(36,8,31,.97) 0%,rgba(36,8,31,.9) 60%,rgba(36,8,31,0) 100%)"></div>'
    '<div style="position:absolute;left:0;right:0;bottom:0;height:22%;'
    'background:linear-gradient(0deg,rgba(36,8,31,.55),rgba(36,8,31,0))"></div>'
    f'{hd()}'
    '<div class="area" style="top:180px"><span class="tag">Boas festas</span>'
    '<h1 class="h" style="margin-top:24px;font-size:150px;letter-spacing:-5px;line-height:.95">Feliz <em>Natal!</em></h1>'
    '<span class="ul" style="margin:26px 0 22px"></span>'
    '<p class="lead" style="max-width:940px;font-size:36px">Que o Natal traga <b>paz e união</b> para todas as famílias de Boa Vista. '
    '<b>Obrigado pela confiança</b> neste ano!</p>'
    '<p style="margin-top:30px"><span class="script" style="font-size:56px;color:#fff;background:#C42D8F;padding:10px 30px 16px;border-radius:40px;box-shadow:0 10px 30px rgba(36,8,31,.45)">com carinho, Lave &amp; Pegue</span></p></div>'
    f'{dots(1, N)}</section>'
)

sl = [
    card,
    cta(N, "fachada-02", '<h2 class="h xl">Boas festas! <em>Conte com a gente.</em></h2>'),
]
print(salvar("LPBV-2512-12", sl))
