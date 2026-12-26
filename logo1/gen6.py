# -*- coding: utf-8 -*-
import io
P="#6A22A8"
def build(ring=34, beam_len=1.0, op=.22, name='g1'):
    head=f'<circle cx="440" cy="258" r="94"/>'
    body='<path d="M440 354 L440 614"/>'
    legs='<path d="M440 614 L352 798"/><path d="M440 614 L528 798"/>'
    arms='<path d="M440 424 L332 502"/><path d="M440 424 L556 448"/>'
    torch=('<g transform="rotate(-14 556 448)">'
           f'<rect x="556" y="418" width="130" height="60" rx="18" fill="{P}"/>'
           f'<rect x="676" y="406" width="30" height="84" rx="12" fill="{P}"/>'
           '</g>')
    L=beam_len
    beam=(f'<polygon points="700,412 700,486 {700+220*L},{500+110*L} {700+220*L},{398-110*L}" fill="url(#bg1)" opacity="{op}"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">
<defs><linearGradient id="bg1" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="{P}" stop-opacity="0.9"/><stop offset="1" stop-color="{P}" stop-opacity="0"/>
</linearGradient></defs>
<circle cx="512" cy="512" r="{512-ring/2}" fill="none" stroke="{P}" stroke-width="{ring}"/>
{beam}
<g stroke="{P}" fill="none" stroke-width="52" stroke-linecap="round" stroke-linejoin="round">{head}{body}{legs}{arms}</g>
{torch}
</svg>'''

for i,(r,L,op) in enumerate([(34,1.0,.22),(24,1.0,.18),(44,1.0,.26)],1):
    io.open(f'/tmp/pwa/logo1/g{i}.svg','w',encoding='utf-8').write(build(r,L,op))
print('ok')
