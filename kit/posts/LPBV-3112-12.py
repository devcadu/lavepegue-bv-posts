"""LPBV-3112-12 — Data comemorativa: card de Feliz Ano Novo — qui 31/12, 12h. Padrão v3.
Pedido do Carlos (22/12/2026): no dia 31/12 sai um card de Feliz Ano Novo (sem carrossel normal).
2 lâminas (o publicador do Make é de carrossel): 1 card de Ano Novo + 1 CTA padrão."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from v3 import *

N = 2

card = (
    f'<section class="s cap-topo">{bg("ia:ia-reveillon-fogos-01", "center bottom")}'
    '<div style="position:absolute;left:0;right:0;top:0;height:74%;'
    'background:linear-gradient(180deg,rgba(36,8,31,.95) 0%,rgba(36,8,31,.88) 66%,rgba(36,8,31,0) 100%)"></div>'
    '<div style="position:absolute;left:0;right:0;bottom:0;height:22%;'
    'background:linear-gradient(0deg,rgba(36,8,31,.55),rgba(36,8,31,0))"></div>'
    f'{hd()}'
    '<div class="area" style="top:180px"><span class="tag">Boas festas</span>'
    '<h1 class="h" style="margin-top:24px;font-size:132px;letter-spacing:-5px;line-height:.98">Feliz <em>Ano</em><br><em>Novo!</em> '
    '<span style="background:linear-gradient(90deg,#F6D27A,#FFF1C9,#E7B451);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent">2027</span></h1>'
    '<span class="ul" style="margin:22px 0 22px"></span>'
    '<p class="lead" style="max-width:940px;font-size:36px"><b>Obrigado, Boa Vista,</b> por confiar na gente em 2026. '
    'Que <b>2027</b> venha cheio de coisas boas para você e sua família!</p>'
    '<p style="margin-top:30px"><span class="script" style="font-size:56px;color:#fff;background:#C42D8F;padding:10px 30px 16px;border-radius:40px;box-shadow:0 10px 30px rgba(36,8,31,.45)">com carinho, Lave &amp; Pegue</span></p></div>'
    f'{dots(1, N)}</section>'
)

sl = [
    card,
    cta(N, "salao-interno-01", '<h2 class="h xl">Feliz 2027! <em>Conte com a gente.</em></h2>'),
]
print(salvar("LPBV-3112-12", sl))
