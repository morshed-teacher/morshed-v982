# -*- coding: utf-8 -*-
import io
C_BG="#6A22A8"; C_FG="#E9DDFB"

def build(beam_len=1.0, beam_op=.42, name='f1'):
    head='<circle cx="452" cy="262" r="92"/>'
    body='<path d="M452 356 L452 612"/>'
    legs='<path d="M452 612 L364 796"/><path d="M452 612 L540 796"/>'
    arms='<path d="M452 424 L344 500"/><path d="M452 424 L566 452"/>'
    # flashlight body: angled rounded rect from hand outward
    torch='<g transform="rotate(-18 566 452)"><rect x="548" y="424" width="120" height="56" rx="16" fill="'+C_FG+'"/><rect x="656" y="416" width="26" height="72" rx="10" fill="'+C_FG+'"/></g>'
    L=beam_len
    beam=(f'<polygon points="676,418 676,486 {676+230*L},{486+120*L} {676+230*L},{418-120*L}" '
          f'fill="url(#bg1)" opacity="{beam_op}"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">
<defs><linearGradient id="bg1" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="{C_FG}" stop-opacity="0.95"/>
<stop offset="1" stop-color="{C_FG}" stop-opacity="0"/>
</linearGradient></defs>
<circle cx="512" cy="512" r="512" fill="{C_BG}"/>
{beam}
<g stroke="{C_FG}" fill="none" stroke-width="52" stroke-linecap="round" stroke-linejoin="round">{head}{body}{legs}{arms}</g>
{torch}
</svg>'''

for i,(L,op) in enumerate([(0.75,0.40),(1.0,0.42),(1.15,0.30)],1):
    io.open(f'/tmp/pwa/logo1/f{i}.svg','w',encoding='utf-8').write(build(L,op,f'f{i}'))
print('ok')
