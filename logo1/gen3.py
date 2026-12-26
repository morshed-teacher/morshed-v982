# -*- coding: utf-8 -*-
import io
C_BG="#6A22A8"; C_FG="#E9DDFB"
def wrap(inner, extra=''):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">
<circle cx="512" cy="512" r="512" fill="{C_BG}"/>
<g stroke="{C_FG}" fill="none" stroke-width="52" stroke-linecap="round" stroke-linejoin="round">{inner}</g>{extra}</svg>'''
head='<circle cx="512" cy="268" r="96"/>'
body='<path d="M512 364 L512 626"/>'
legs='<path d="M512 626 L420 812"/><path d="M512 626 L604 812"/>'
v1=head+body+legs+'<path d="M512 428 L336 348"/><path d="M512 428 L628 556"/>'
io.open('/tmp/pwa/logo1/l1.svg','w',encoding='utf-8').write(wrap(v1))
v4=head+body+legs+'<path d="M512 428 L356 452"/><path d="M512 428 L668 452"/>'
io.open('/tmp/pwa/logo1/l4.svg','w',encoding='utf-8').write(wrap(v4))
print('ok')
