# -*- coding: utf-8 -*-
import io
C_BG="#6A22A8"; C_FG="#E9DDFB"
head='<circle cx="512" cy="268" r="96"/>'
body='<path d="M512 364 L512 626"/>'
legs='<path d="M512 626 L420 812"/><path d="M512 626 L604 812"/>'
inner=head+body+legs+'<path d="M512 428 L404 484"/><path d="M512 428 L612 500"/>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">
<circle cx="512" cy="512" r="512" fill="{C_BG}"/>
<g stroke="{C_FG}" fill="none" stroke-width="52" stroke-linecap="round" stroke-linejoin="round">{inner}</g>
<circle cx="404" cy="484" r="38" fill="{C_FG}"/>
<path d="M404 484 L296 330" stroke="{C_FG}" stroke-width="24" stroke-linecap="round" fill="none"/>
</svg>'''
io.open('/tmp/pwa/logo1/l2.svg','w',encoding='utf-8').write(svg)
print('ok')
