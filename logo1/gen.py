# -*- coding: utf-8 -*-
import io
C_BG="#6A22A8"; C_FG="#E9DDFB"
def wrap(inner, sw=52):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">
<circle cx="512" cy="512" r="512" fill="{C_BG}"/>
<g stroke="{C_FG}" fill="none" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">
{inner}
</g></svg>'''
head='<circle cx="512" cy="268" r="96"/>'
body='<path d="M512 364 L512 626"/>'
legs='<path d="M512 626 L420 812"/><path d="M512 626 L604 812"/>'
# 1: arm raised (greeting)
v1=head+body+legs+'<path d="M512 428 L392 300"/><path d="M512 428 L624 552"/>'
# 2: teacher with pointer stick pointing up-right
v2=head+body+legs+'<path d="M512 428 L396 486"/><path d="M512 428 L612 500"/><path d="M396 486 L300 380"/>'
# 3: holding a book
v3=head+body+legs+'<path d="M512 428 L432 520"/><path d="M512 428 L592 520"/><rect x="400" y="500" width="224" height="150" rx="16"/>'
# 4: both arms open
v4=head+body+legs+'<path d="M512 428 L380 470"/><path d="M512 428 L644 470"/>'
for i,v in enumerate([v1,v2,v3,v4],1):
    io.open(f'/tmp/pwa/logo1/l{i}.svg','w',encoding='utf-8').write(wrap(v))
print('ok')
