import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'characters')
os.makedirs(OUT, exist_ok=True)


def fill(t, d):
    for k, v in d.items():
        t = t.replace('%' + k + '%', str(v))
    return t


BOSS_CSS = """
.bs-figure{animation:P-breathe 4.2s ease-in-out infinite;transform-origin:180px 480px}
.bs-head{animation:P-head 6.5s ease-in-out infinite;transform-origin:180px 222px}
.bs-lid{transform:scaleY(0);transform-box:fill-box;transform-origin:50% 0;animation:P-blink 4.8s infinite}
.bs-iris{animation:P-look 7s ease-in-out infinite}
.bs-brow{animation:P-brow 3.6s ease-in-out infinite}
.bs-mouth-open{transform-box:fill-box;transform-origin:50% 0;animation:P-talk 1.1s ease-in-out infinite}
.bs-arm-r{transform-origin:246px 270px;animation:P-arm-r 3.6s ease-in-out infinite}
.bs-fore-r{transform-origin:268px 378px;animation:P-fore-r 3.6s ease-in-out infinite}
.bs-arm-l{transform-origin:114px 270px;animation:P-arm-l 4.4s ease-in-out infinite}
.bs-fore-l{transform-origin:92px 378px;animation:P-fore-l 4.4s ease-in-out infinite}
.boss-overlay:not(.is-speaking) .bs-mouth-open{animation:none;transform:scaleY(.06)}
.boss-overlay:not(.is-speaking) .bs-arm-r,.boss-overlay:not(.is-speaking) .bs-fore-r,.boss-overlay:not(.is-speaking) .bs-arm-l,.boss-overlay:not(.is-speaking) .bs-fore-l,.boss-overlay:not(.is-speaking) .bs-brow{animation-play-state:paused}
@keyframes P-breathe{0%,100%{transform:translateY(0) scaleY(1)}50%{transform:translateY(-2px) scaleY(1.008)}}
@keyframes P-head{0%,100%{transform:rotate(0)}30%{transform:rotate(-2deg)}65%{transform:rotate(1.6deg)}}
@keyframes P-blink{0%,91%,100%{transform:scaleY(0)}94%,95%{transform:scaleY(1)}}
@keyframes P-look{0%,100%{transform:translateX(0)}25%{transform:translateX(-1.6px)}55%{transform:translateX(1.4px)}}
@keyframes P-brow{0%,100%{transform:translateY(0)}20%{transform:translateY(-2.5px)}35%{transform:translateY(0)}70%{transform:translateY(-1.5px)}}
@keyframes P-talk{0%{transform:scaleY(.15)}15%{transform:scaleY(1)}30%{transform:scaleY(.35)}48%{transform:scaleY(.85)}62%{transform:scaleY(.2)}80%{transform:scaleY(.7)}100%{transform:scaleY(.15)}}
@keyframes P-arm-r{0%,100%{transform:rotate(0)}35%{transform:rotate(-4deg)}70%{transform:rotate(1.5deg)}}
@keyframes P-fore-r{0%,100%{transform:rotate(0)}25%{transform:rotate(16deg)}50%{transform:rotate(6deg)}75%{transform:rotate(13deg)}}
@keyframes P-arm-l{0%,100%{transform:rotate(0)}40%{transform:rotate(3deg)}}
@keyframes P-fore-l{0%,100%{transform:rotate(0)}35%{transform:rotate(-9deg)}65%{transform:rotate(-3deg)}}
@media (prefers-reduced-motion:reduce){.boss-art *{animation:none!important}}
"""

HAIR = {
    'side': """
<path d="M122 122 C116 72 148 44 182 44 C218 44 244 68 238 122 C234 100 226 88 212 82 C196 76 176 78 160 72 C146 82 132 96 122 122 Z" fill="url(#P-hair)"/>
<path d="M162 72 C182 60 208 62 226 80 M150 82 C160 66 176 58 196 58 M200 66 C214 70 226 82 232 98" stroke="#fff" stroke-opacity=".45" stroke-width="2" fill="none" stroke-linecap="round"/>
<path d="M124 122 C125 134 127 144 130 154 L125 152 C122 142 122 132 124 122 Z M236 122 C235 134 233 144 230 154 L235 152 C238 142 238 132 236 122 Z" fill="url(#P-hair)"/>""",
    'short': """
<path d="M124 120 C122 76 150 50 182 50 C214 50 240 74 236 120 C228 96 210 84 182 84 C154 84 134 96 124 120 Z" fill="url(#P-hair)"/>
<path d="M140 80 C156 66 206 64 224 82 M150 70 C170 60 196 60 214 70" stroke="#fff" stroke-opacity=".4" stroke-width="1.8" fill="none" stroke-linecap="round"/>
<path d="M124 120 C125 132 127 142 130 152 L125 150 C122 140 122 130 124 120 Z M236 120 C235 132 233 142 230 152 L235 150 C238 140 238 130 236 120 Z" fill="url(#P-hair)"/>""",
    'bald': """
<path d="M123 142 C118 112 126 92 140 84 C134 100 132 118 133 142 Z M237 142 C242 112 234 92 220 84 C226 100 228 118 227 142 Z" fill="url(#P-hair)"/>
<path d="M126 108 C130 96 136 90 142 86 M234 108 C230 96 224 90 218 86" stroke="#fff" stroke-opacity=".5" stroke-width="1.6" fill="none"/>
<path d="M160 64 C172 58 190 58 202 64" stroke="%h1%" stroke-opacity=".55" stroke-width="1.4" fill="none"/>
<ellipse cx="170" cy="78" rx="22" ry="9" fill="#fff" opacity=".28"/>""",
    'swept': """
<path d="M122 124 C116 74 146 40 182 40 C220 40 246 70 238 124 C234 100 226 86 214 78 C198 70 168 68 150 74 C136 80 126 98 122 124 Z" fill="url(#P-hair)"/>
<path d="M140 76 C160 56 204 52 228 74 M146 66 C168 50 202 48 222 60 M136 92 C150 70 190 64 216 72" stroke="#fff" stroke-opacity=".5" stroke-width="1.8" fill="none" stroke-linecap="round"/>
<path d="M124 124 C125 136 127 146 130 156 L125 154 C122 144 122 134 124 124 Z M236 124 C235 136 233 146 230 156 L235 154 C238 144 238 134 236 124 Z" fill="url(#P-hair)"/>""",
    'curly': """
<path d="M120 126 C110 100 118 74 136 66 C140 52 158 44 172 48 C182 40 200 40 210 50 C226 50 242 66 240 86 C250 100 244 118 238 128 C234 108 226 96 214 90 C196 82 164 82 146 90 C134 96 126 108 120 126 Z" fill="url(#P-hair)"/>
<g fill="url(#P-hair)" stroke="#fff" stroke-opacity=".35" stroke-width="1.4">
<circle cx="136" cy="74" r="10"/><circle cx="154" cy="58" r="11"/><circle cx="176" cy="52" r="11"/><circle cx="198" cy="54" r="11"/><circle cx="218" cy="64" r="10"/><circle cx="232" cy="82" r="9"/><circle cx="126" cy="94" r="8"/><circle cx="238" cy="104" r="7"/>
</g>""",
}

BEARD = {
    'none': ('', ''),
    'full': ("""
<path d="M128 150 C130 188 150 216 180 222 C210 216 230 188 232 150 C226 174 214 188 200 192 C190 186 170 186 160 192 C146 188 134 174 128 150 Z" fill="%beard%"/>
<path d="M140 180 C150 200 166 210 180 212 M220 180 C210 200 194 210 180 212" stroke="#fff" stroke-opacity=".35" stroke-width="1.4" fill="none"/>""",
             """<path d="M158 184 C166 177 175 179 180 182 C185 179 194 177 202 184 C195 190 186 188 180 186 C174 188 165 190 158 184 Z" fill="%beard%"/>"""),
    'mustache': ('', """<path d="M156 185 C164 176 175 178 180 182 C185 178 196 176 204 185 C198 192 188 189 180 186 C172 189 162 192 156 185 Z" fill="%beard%"/>
<path d="M162 184 C168 181 174 181 178 183 M182 183 C186 181 192 181 198 184" stroke="#fff" stroke-opacity=".4" stroke-width="1" fill="none"/>"""),
    'stubble': ("""<path d="M130 156 C134 190 152 214 180 220 C208 214 226 190 230 156 C222 182 208 196 180 200 C152 196 138 182 130 156 Z" fill="%beard%" opacity=".28"/>""", ''),
}


def boss_svg(v, c, out_name=None):
    P = f'b{v}'
    vy = c.get('vy', 342)
    d = {
        'sk0': c['skin'][0], 'sk1': c['skin'][1], 'skm': c['skin'][2],
        'su0': c['suit'][0], 'su1': c['suit'][1], 'su2': c['suit'][2],
        'lap': c['lapel'], 'h0': c['hair_c'][0], 'h1': c['hair_c'][1],
        'brow': c['brow'], 'beard': c['beard_c'], 'iris': c['iris'],
        'shirt': c['shirt'], 'seed': v * 7,
    }
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 480" class="boss-art" role="img" aria-label="Начальник">']
    s.append('<style>' + BOSS_CSS.replace('P-', P + '-') + '</style>')
    s.append("""<defs>
<linearGradient id="P-skin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%sk0%"/><stop offset="1" stop-color="%sk1%"/></linearGradient>
<linearGradient id="P-suit" x1=".15" y1="0" x2=".85" y2="1"><stop offset="0" stop-color="%su0%"/><stop offset=".5" stop-color="%su1%"/><stop offset="1" stop-color="%su2%"/></linearGradient>
<radialGradient id="P-sheen" cx=".5" cy=".22" r=".7"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".55" stop-color="#fff" stop-opacity=".04"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<linearGradient id="P-hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%h0%"/><stop offset="1" stop-color="%h1%"/></linearGradient>
<filter id="P-velvet" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="%seed%" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .09 0" result="w"/><feComposite in="w" in2="SourceGraphic" operator="in" result="t"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="t"/></feMerge></filter>
<filter id="P-blur"><feGaussianBlur stdDeviation="3"/></filter>
</defs>""")
    s.append('<g class="bs-figure">')
    # neck
    s.append('<path d="M158 188 L158 244 Q180 256 202 244 L202 188 Z" fill="url(#P-skin)"/>')
    s.append('<path d="M158 204 Q180 222 202 204 L202 218 Q180 232 158 218 Z" fill="#000" opacity=".12"/>')
    # shirt / turtleneck
    if c.get('turtle'):
        s.append(f'<path d="M140 236 L220 236 L204 480 L156 480 Z" fill="{c["turtle"]}"/>')
        s.append(f'<path d="M152 222 Q180 238 208 222 L212 258 Q180 272 148 258 Z" fill="{c["turtle"]}"/>')
        s.append('<path d="M152 232 Q180 248 208 232 M151 242 Q180 258 209 242 M150 250 Q180 266 210 250" stroke="#fff" stroke-opacity=".08" stroke-width="2" fill="none"/>')
    else:
        s.append('<path d="M140 236 L220 236 L204 480 L156 480 Z" fill="%shirt%"/>')
        if c.get('tie'):
            s.append(f'<path d="M172 256 L188 256 L185 272 L175 272 Z" fill="{c["tie"]}"/>')
            s.append(f'<path d="M175 272 L185 272 L195 {vy + 20} L180 {vy + 36} L165 {vy + 20} Z" fill="{c["tie"]}"/>')
            s.append(f'<path d="M178 276 L181 {vy}" stroke="#fff" stroke-opacity=".18" stroke-width="2"/>')
        if c.get('bowtie'):
            s.append(f'<path d="M180 262 L156 250 Q151 262 156 274 Z M180 262 L204 250 Q209 262 204 274 Z" fill="{c["bowtie"]}"/>')
            s.append(f'<rect x="174" y="255" width="12" height="14" rx="4" fill="{c["bowtie"]}" stroke="#000" stroke-opacity=".2"/>')
        s.append('<path d="M152 242 L168 236 L179 264 L158 270 Z M208 242 L192 236 L181 264 L202 270 Z" fill="%shirt%" stroke="#000" stroke-opacity=".14"/>')
    if c.get('vest'):
        s.append(f'<path d="M146 252 L162 252 L180 302 L198 252 L214 252 L222 480 L138 480 Z" fill="{c["vest"]}"/>')
        for by in (318, 342, 366, 390):
            s.append(f'<circle cx="180" cy="{by}" r="3.4" fill="#d4af37"/>')
    J = f'M62 480 C64 380 74 296 112 266 C126 256 140 250 152 244 L180 {vy} L208 244 C220 250 234 256 248 266 C286 296 296 380 298 480 Z'
    s.append(f'<path d="{J}" fill="url(#P-suit)" filter="url(#P-velvet)"/>')
    s.append(f'<path d="{J}" fill="url(#P-sheen)"/>')
    s.append('<path d="M112 300 C122 360 120 420 112 480 M248 300 C238 360 240 420 248 480" stroke="#000" stroke-opacity=".18" stroke-width="7" fill="none" filter="url(#P-blur)"/>')
    L = f'M152 246 L126 258 L138 292 L128 302 C144 334 162 {vy - 20} 178 {vy + 4} L180 {vy} Z'
    R = f'M208 246 L234 258 L222 292 L232 302 C216 334 198 {vy - 20} 182 {vy + 4} L180 {vy} Z'
    s.append(f'<path d="{L} {R}" fill="%lap%" filter="url(#P-velvet)"/>')
    s.append(f'<path d="M128 302 C144 334 162 {vy - 20} 178 {vy + 4} M232 302 C216 334 198 {vy - 20} 182 {vy + 4}" stroke="#fff" stroke-opacity=".16" stroke-width="2" fill="none"/>')
    s.append('<path d="M236 322 L272 317" stroke="#000" stroke-opacity=".3" stroke-width="2"/>')
    if c.get('pocket'):
        s.append('<path d="M240 320 L246 308 L252 316 L258 306 L264 316 L270 312 L270 318 Z" fill="#f7f4ef"/>')
    s.append(f'<circle cx="180" cy="{vy + 30}" r="5" fill="{c.get("button", "#d4af37")}"/>')
    s.append(f'<circle cx="180" cy="{vy + 66}" r="5" fill="{c.get("button", "#d4af37")}"/>')

    cuff = c['turtle'] if c.get('turtle') else '%shirt%'
    # arms
    def hand(x, flip):
        sx = -1 if flip else 1
        return (f'<g transform="translate({x} 418) scale({sx} 1)">'
                f'<rect x="-22" y="-13" width="9" height="26" rx="4" fill="{cuff}"/>'
                '<path d="M-14 -12 C-2 -18 14 -14 18 -4 C22 6 16 16 4 17 C-6 18 -14 12 -15 2 Z" fill="url(#P-skin)"/>'
                '<path d="M6 -15 C12 -20 20 -16 19 -9 C17 -4 10 -5 6 -9" fill="url(#P-skin)"/>'
                '<path d="M-2 -6 C4 -4 10 -4 16 -2 M-4 3 C3 5 10 5 16 4 M-3 11 C3 12 8 12 12 11" stroke="#7a4a36" stroke-opacity=".28" stroke-width="1.4" fill="none" stroke-linecap="round"/>'
                '</g>')

    sleeve_edge = '%su2%'
    tablet = ('<g transform="rotate(-8 150 410)"><rect x="118" y="362" width="66" height="88" rx="8" fill="#1b2430"/>'
              '<rect x="123" y="367" width="56" height="78" rx="4" fill="#2f7d5a"/>'
              '<path d="M131 384 h36 M131 396 h26 M131 408 h40" stroke="#fff" stroke-opacity=".6" stroke-width="3"/></g>') if c.get('tablet') else ''
    s.append(f"""<g class="bs-arm-l">
<path d="M114 270 C100 300 92 340 92 378" stroke="{sleeve_edge}" stroke-width="40" fill="none" stroke-linecap="round"/>
<path d="M114 270 C100 300 92 340 92 378" stroke="%su1%" stroke-width="34" fill="none" stroke-linecap="round" filter="url(#P-velvet)"/>
<path d="M108 284 C100 310 96 340 96 366" stroke="%su0%" stroke-opacity=".4" stroke-width="6" fill="none" stroke-linecap="round"/>
<g class="bs-fore-l">
<path d="M92 378 C98 400 112 414 128 418" stroke="{sleeve_edge}" stroke-width="36" fill="none" stroke-linecap="round"/>
<path d="M92 378 C98 400 112 414 128 418" stroke="%su1%" stroke-width="30" fill="none" stroke-linecap="round" filter="url(#P-velvet)"/>
<path d="M90 386 C98 400 106 406 114 410" stroke="#000" stroke-opacity=".18" stroke-width="3" fill="none"/>
{tablet}
{hand(146, False)}
</g></g>""")
    s.append(f"""<g class="bs-arm-r">
<path d="M246 270 C260 300 268 340 268 378" stroke="{sleeve_edge}" stroke-width="40" fill="none" stroke-linecap="round"/>
<path d="M246 270 C260 300 268 340 268 378" stroke="%su1%" stroke-width="34" fill="none" stroke-linecap="round" filter="url(#P-velvet)"/>
<path d="M252 284 C260 310 264 340 264 366" stroke="%su0%" stroke-opacity=".4" stroke-width="6" fill="none" stroke-linecap="round"/>
<g class="bs-fore-r">
<path d="M268 378 C262 400 248 414 232 418" stroke="{sleeve_edge}" stroke-width="36" fill="none" stroke-linecap="round"/>
<path d="M268 378 C262 400 248 414 232 418" stroke="%su1%" stroke-width="30" fill="none" stroke-linecap="round" filter="url(#P-velvet)"/>
<path d="M270 386 C262 400 254 406 246 410" stroke="#000" stroke-opacity=".18" stroke-width="3" fill="none"/>
{hand(214, True)}
</g></g>""")

    # head
    beard_back, beard_front = BEARD[c['beard']]
    s.append(f"""<g class="bs-head">
<ellipse cx="124" cy="142" rx="11" ry="19" fill="url(#P-skin)"/><ellipse cx="236" cy="142" rx="11" ry="19" fill="url(#P-skin)"/>
<path d="M122 132 C116 140 118 152 124 156 M238 132 C244 140 242 152 236 156" stroke="#000" stroke-opacity=".16" stroke-width="2" fill="none"/>
<path d="M124 124 C124 74 150 54 180 54 C210 54 236 74 236 124 C236 164 226 192 206 208 C196 216 188 220 180 220 C172 220 164 216 154 208 C134 192 124 164 124 124 Z" fill="url(#P-skin)"/>
<path d="M134 176 C146 204 166 216 180 216 C194 216 214 204 226 176 C214 196 198 206 180 206 C162 206 146 196 134 176 Z" fill="#000" opacity=".06"/>
<ellipse cx="148" cy="170" rx="14" ry="8" fill="#e8806e" opacity=".16"/><ellipse cx="212" cy="170" rx="14" ry="8" fill="#e8806e" opacity=".16"/>
<path d="M154 98 Q180 92 206 98 M158 107 Q180 102 202 107" stroke="#7a4a36" stroke-opacity=".18" stroke-width="1.6" fill="none"/>
{HAIR[c['hair']]}
<g class="bs-brow"><path d="M144 125 Q157 117 171 122 M216 125 Q203 117 189 122" stroke="%brow%" stroke-width="4.6" stroke-linecap="round" fill="none"/></g>
<ellipse cx="158" cy="138" rx="10.5" ry="6.5" fill="#fbfaf7"/><ellipse cx="202" cy="138" rx="10.5" ry="6.5" fill="#fbfaf7"/>
<g class="bs-iris"><circle cx="158" cy="138" r="4.8" fill="%iris%"/><circle cx="158" cy="138" r="2.3" fill="#1a1412"/><circle cx="159.6" cy="136.4" r="1.2" fill="#fff"/>
<circle cx="202" cy="138" r="4.8" fill="%iris%"/><circle cx="202" cy="138" r="2.3" fill="#1a1412"/><circle cx="203.6" cy="136.4" r="1.2" fill="#fff"/></g>
<path d="M147 136 Q158 129 169 136 M191 136 Q202 129 213 136" stroke="#4a2e22" stroke-width="1.8" fill="none" stroke-linecap="round"/>
<ellipse class="bs-lid" cx="158" cy="137.5" rx="11.5" ry="7.5" fill="%skm%"/><ellipse class="bs-lid" cx="202" cy="137.5" rx="11.5" ry="7.5" fill="%skm%"/>
<path d="M146 131 Q158 125 170 131 M190 131 Q202 125 214 131" stroke="#7a4a36" stroke-opacity=".28" stroke-width="1.3" fill="none"/>
<path d="M149 146 Q158 150 167 146 M193 146 Q202 150 211 146 M171 135 l6 -2 M171 140 l6 1 M189 135 l-6 -2 M189 140 l-6 1" stroke="#7a4a36" stroke-opacity=".22" stroke-width="1.2" fill="none"/>
<path d="M182 138 C182 152 188 162 186 168 C183 172 176 172 172 168" stroke="#a8705a" stroke-width="2" fill="none" stroke-linecap="round" opacity=".75"/>
<ellipse cx="179" cy="169" rx="8" ry="3" fill="#000" opacity=".08"/>
<path d="M164 172 C156 182 156 192 162 200 M196 172 C204 182 204 192 198 200" stroke="#7a4a36" stroke-opacity=".2" stroke-width="1.5" fill="none"/>
{beard_back}
<path d="M166 191 Q180 197 194 191" stroke="#9c5a45" stroke-width="2.4" fill="none" stroke-linecap="round"/>
<g class="bs-mouth-open"><path d="M166 190 Q180 188 194 190 Q190 206 180 207 Q170 206 166 190 Z" fill="#4a2019"/><path d="M168 191 Q180 189.5 192 191 L191 194.5 Q180 196 169 194.5 Z" fill="#f4f1ea"/></g>
{beard_front}
{'<g fill="#fff" fill-opacity=".07" stroke="#2a2a2a" stroke-width="2.4"><rect x="142" y="127" width="32" height="22" rx="6"/><rect x="186" y="127" width="32" height="22" rx="6"/></g><path d="M174 136 Q180 132 186 136 M142 134 L126 132 M218 134 L234 132" stroke="#2a2a2a" stroke-width="2.4" fill="none"/>' if c.get('glasses') else ''}
</g>""")
    s.append('</g></svg>')
    out = fill('\n'.join(s), d).replace('P-', P + '-')
    with open(os.path.join(OUT, out_name or f'boss-{v}.svg'), 'w', encoding='utf-8') as f:
        f.write(out)


# Начальник «Креатив» (бывш. boss-4)
BOSSES = {
    1: dict(skin=('#f4d2b6', '#d9a585', '#ecc1a2'), suit=('#3a9f68', '#0f5a36', '#062818'), lapel='#0b4a2c',
            hair='side', hair_c=('#eef0f2', '#a9afb5'), brow='#8d9297', beard='none', beard_c='#c9cdd1',
            iris='#4f6f5e', shirt='#f7f5f0', tie='#c9a227', pocket=True),
    2: dict(skin=('#eac3a3', '#cf9a77', '#ddb090'), suit=('#2e8352', '#134d30', '#07261a'), lapel='#0e3c25',
            hair='short', hair_c=('#e3e6e9', '#9aa1a8'), brow='#8a8f94', beard='full', beard_c='#cfd3d7',
            iris='#5a4636', shirt='#f4f1ea', tie='#7a1f2b', vest='#0b3a24', vy=400),
    3: dict(skin=('#f5d6bd', '#dcae8f', '#e9c2a6'), suit=('#2a7a50', '#0c4a2e', '#05241a'), lapel='#093d26',
            hair='bald', hair_c=('#e8eaec', '#a3a9ae'), brow='#90959a', beard='none', beard_c='#c9cdd1',
            iris='#3f5f7a', shirt='#dfeaf6', tie='#1f2f4f', glasses=True, tablet=True, button='#1b2a20'),
    4: dict(skin=('#e9bf9c', '#c9926d', '#daa985'), suit=('#6f8f45', '#3b5424', '#1f2e12'), lapel='#2f4419',
            hair='swept', hair_c=('#f1f2f3', '#b1b6bb'), brow='#9a9fa4', beard='mustache', beard_c='#d6d9dc',
            iris='#3d3a33', shirt='#f4f1ea', turtle='#17191b', button='#c9a227'),
    5: dict(skin=('#f3d0b4', '#d8a383', '#e6bb9c'), suit=('#4fb07d', '#1c6a43', '#0b3322'), lapel='#155535',
            hair='curly', hair_c=('#ebedef', '#a5abb1'), brow='#8e9398', beard='stubble', beard_c='#9aa0a6',
            iris='#5b7a4a', shirt='#f7f5f0', bowtie='#c9a227', pocket=True),
}

boss_svg(4, BOSSES[4], 'boss.svg')


ROBOT_CSS = """
.rb-head{transform-origin:150px 190px;animation:P-tilt 6s ease-in-out infinite}
.rb-eyes{animation:P-look 8s ease-in-out infinite}
.rb-eye{transform-box:fill-box;transform-origin:50% 50%;animation:P-blink 5s infinite;transition:fill .3s}
.rb-smile{opacity:0;animation:P-smile 8s ease-in-out infinite}
.rb-glint{animation:P-glint 4.5s ease-in-out infinite}
.rb-hand-r{animation:P-tap 3.2s ease-in-out infinite}
.rb-hand-l{animation:P-tap 3.2s ease-in-out 1.6s infinite}
.rb-pulse{animation:P-pulse 2.4s ease-in-out infinite}
.rb-brow{animation:P-brow 8s ease-in-out infinite}
.is-happy .rb-eye{animation:none;transform:scaleY(.45);fill:#3dffa8}
.is-happy .rb-smile{animation:none;opacity:1;stroke:#3dffa8}
.is-wrong .rb-eye{fill:#ff6b6b}
.is-wrong .rb-head{animation:P-shake .45s ease-in-out}
.is-talking .rb-smile{animation:P-talk .5s ease-in-out infinite}
@keyframes P-tilt{0%,100%{transform:rotate(0)}30%{transform:rotate(-3deg)}65%{transform:rotate(2.5deg)}}
@keyframes P-look{0%,15%,45%,100%{transform:translateX(0)}22%,38%{transform:translateX(-7px)}55%,75%{transform:translateX(7px)}}
@keyframes P-blink{0%,44%,50%,88%,94%,100%{transform:scaleY(1)}47%,91%{transform:scaleY(.1)}}
@keyframes P-smile{0%,36%,64%,100%{opacity:0}42%,58%{opacity:1}}
@keyframes P-glint{0%{transform:translateX(-120px)}55%,100%{transform:translateX(150px)}}
@keyframes P-tap{0%,70%,100%{transform:translateY(0)}78%{transform:translateY(-4px)}86%{transform:translateY(0)}}
@keyframes P-pulse{0%,100%{opacity:.5}50%{opacity:1}}
@keyframes P-brow{0%,36%,64%,100%{transform:translateY(0)}42%,58%{transform:translateY(-4px)}}
@keyframes P-shake{0%,100%{transform:translateX(0)}25%{transform:translateX(-5px)}75%{transform:translateX(5px)}}
@keyframes P-talk{0%,100%{opacity:.5}50%{opacity:1}}
@media (prefers-reduced-motion:reduce){.robot-art *{animation:none!important}}
"""

EGG = 'M150 18 C196 18 226 52 226 100 C226 142 206 170 176 180 L124 180 C94 170 74 142 74 100 C74 52 104 18 150 18 Z'
EGG_BIG = 'M150 8 C208 8 240 48 240 102 C240 150 212 182 170 188 L130 188 C88 182 60 150 60 102 C60 48 92 8 150 8 Z'
EGG_TALL = 'M150 6 C192 6 220 44 222 96 C224 146 204 176 176 184 L124 184 C96 176 76 146 78 96 C80 44 108 6 150 6 Z'
FACE = 'M150 62 C186 62 210 80 210 108 C210 138 186 160 150 160 C114 160 90 138 90 108 C90 80 114 62 150 62 Z'
FACE_BIG = 'M150 50 C202 50 224 76 224 110 C224 144 200 168 150 168 C100 168 76 144 76 110 C76 76 98 50 150 50 Z'


def robot_svg(v, c, out_name=None):
    P = f'r{v}'
    helmet = c.get('helmet', EGG)
    face = c.get('face', FACE)
    eye = c['eye']
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 260" class="robot-art" role="img" aria-label="Робот Макс">']
    s.append('<style>' + ROBOT_CSS + '</style>')
    s.append(f"""<defs>
<linearGradient id="P-shell" x1=".2" y1="0" x2=".8" y2="1"><stop offset="0" stop-color="{c['shell'][0]}"/><stop offset=".5" stop-color="{c['shell'][1]}"/><stop offset="1" stop-color="{c['shell'][2]}"/></linearGradient>
<linearGradient id="P-face" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="{c['facec'][0]}"/><stop offset=".6" stop-color="{c['facec'][1]}"/><stop offset="1" stop-color="{c['facec'][2]}"/></linearGradient>
<filter id="P-glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="2.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="P-shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="5" stdDeviation="5" flood-color="#000" flood-opacity=".35"/></filter>
<clipPath id="P-clip"><path d="{face}"/></clipPath>
</defs>""")
    s.append('<g filter="url(#P-shadow)">')
    # shoulders
    s.append(f"""<path d="M30 262 C34 216 84 194 150 194 C216 194 266 216 270 262 Z" fill="url(#P-shell)"/>
<path d="M60 222 C70 212 84 206 96 204 L92 262 L56 262 Z M240 222 C230 212 216 206 204 204 L208 262 L244 262 Z" fill="#141414" opacity=".85"/>
<path d="M150 204 L150 262" stroke="#000" stroke-opacity=".12" stroke-width="2"/>
<path d="M140 230 L150 238 L160 230" stroke="{c.get('logo', '#8a949e')}" stroke-width="3" fill="none" stroke-linecap="round"/>
<rect x="128" y="160" width="44" height="44" rx="12" fill="#141414"/>
<path d="M130 172 h40 M130 182 h40 M130 192 h40" stroke="#2c2c2c" stroke-width="3"/>
<path d="M116 196 Q150 214 184 196 L178 208 Q150 222 122 208 Z" fill="#101010"/>""")
    # head
    s.append('<g class="rb-head">')
    s.append(f'<path d="{helmet}" fill="url(#P-shell)"/>')
    s.append('<ellipse cx="124" cy="48" rx="28" ry="14" fill="#fff" opacity=".55" transform="rotate(-18 124 48)"/>')
    s.append(c.get('extra_back', ''))
    s.append(f'<path d="{face}" fill="url(#P-face)" {c.get("face_stroke", "")}/>')
    s.append(f'<g clip-path="url(#P-clip)"><path d="M100 80 C120 68 180 68 200 80 C180 74 120 74 100 80 Z" fill="#fff" opacity=".2"/><g transform="skewX(-20)"><rect class="rb-glint" x="150" y="40" width="20" height="140" fill="#fff" opacity=".13"/></g></g>')
    s.append(c.get('bar', ''))
    s.append(f'<g class="rb-eyes" filter="url(#P-glow)">{c["eyes"]}</g>')
    s.append(c.get('brows', ''))
    s.append(f'<path class="rb-smile" d="{c.get("smile", "M134 134 Q150 144 166 134")}" stroke="{eye}" stroke-width="3" fill="none" stroke-linecap="round" filter="url(#P-glow)"/>')
    s.append(c.get('extra_front', ''))
    s.append('</g>')
    # hands gripping the edge
    fingers_l = ''.join(f'<rect x="{x}" y="240" width="12" height="24" rx="6" fill="#141414"/>' for x in (48, 62, 76, 90))
    fingers_r = ''.join(f'<rect x="{x}" y="240" width="12" height="24" rx="6" fill="#141414"/>' for x in (198, 212, 226, 240))
    s.append(f'<g class="rb-hand-l"><path d="M44 238 Q70 224 104 234 L106 250 L42 250 Z" fill="url(#P-shell)"/>{fingers_l}</g>')
    s.append(f'<g class="rb-hand-r"><path d="M256 238 Q230 224 196 234 L194 250 L258 250 Z" fill="url(#P-shell)"/>{fingers_r}</g>')
    s.append('</g></svg>')
    out = '\n'.join(s).replace('P-', P + '-')
    with open(os.path.join(OUT, out_name or f'robot-{v}.svg'), 'w', encoding='utf-8') as f:
        f.write(out)


def pill_eyes(col, w=26, h=11, y=99):
    return (f'<rect class="rb-eye" x="{127 - w / 2}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="{col}"/>'
            f'<rect class="rb-eye" x="{173 - w / 2}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="{col}"/>')


ROBOTS = {
    1: dict(shell=('#ffffff', '#e8edf2', '#b9c4cf'), facec=('#2c3138', '#0b0d10', '#050607'), eye='#ffcf7a',
            eyes=pill_eyes('#ffcf7a'),
            bar='<rect class="rb-pulse" x="96" y="102" width="108" height="5" rx="2.5" fill="#ffcf7a" opacity=".4"/>',
            extra_back='<ellipse cx="76" cy="106" rx="7" ry="18" fill="#1a1a1a"/><ellipse cx="224" cy="106" rx="7" ry="18" fill="#1a1a1a"/>'),
    2: dict(shell=('#4a5058', '#1d2126', '#0a0c0e'), facec=('#15181c', '#050607', '#000'), eye='#5eead4',
            eyes=pill_eyes('#5eead4', 24, 9, 100), logo='#5eead4',
            face_stroke='stroke="#5eead4" stroke-opacity=".45" stroke-width="2"',
            bar='<rect class="rb-pulse" x="100" y="103" width="100" height="2.5" rx="1.25" fill="#5eead4" opacity=".5"/>',
            extra_back='<path d="M80 98 C82 70 94 48 112 38 C102 60 98 80 98 100 Z M220 98 C218 70 206 48 188 38 C198 60 202 80 202 100 Z" fill="#f1f4f7" opacity=".9"/>'),
    3: dict(shell=('#ffffff', '#eef2f6', '#c3ccd6'), facec=('#1f2a36', '#0c1118', '#06090d'), eye='#8be9ff',
            helmet=EGG_BIG, face=FACE_BIG,
            eyes='<ellipse class="rb-eye" cx="122" cy="104" rx="13" ry="15" fill="#8be9ff"/><ellipse class="rb-eye" cx="178" cy="104" rx="13" ry="15" fill="#8be9ff"/>',
            smile='M128 138 Q150 154 172 138',
            extra_front='<ellipse class="rb-pulse" cx="100" cy="134" rx="11" ry="5" fill="#ff8fb1" opacity=".55"/><ellipse class="rb-pulse" cx="200" cy="134" rx="11" ry="5" fill="#ff8fb1" opacity=".55"/>',
            extra_back='<ellipse cx="62" cy="108" rx="8" ry="20" fill="#1a1a1a"/><ellipse cx="238" cy="108" rx="8" ry="20" fill="#1a1a1a"/>'),
    4: dict(shell=('#ffffff', '#e9edf1', '#b4bec9'), facec=('#120c04', '#5a400e', '#e1b85a'), eye='#ffffff',
            helmet=EGG_TALL, eyes=pill_eyes('#ffffff', 28, 6, 104), logo='#c9a227',
            brows='<g class="rb-brow"><rect x="113" y="90" width="26" height="3.5" rx="1.75" fill="#fff" opacity=".85"/><rect x="161" y="90" width="26" height="3.5" rx="1.75" fill="#fff" opacity=".85"/></g>',
            extra_back='<path d="M92 120 C96 150 120 172 150 174 C180 172 204 150 208 120" stroke="#c9a227" stroke-width="2" fill="none" opacity=".6"/>'),
    5: dict(shell=('#ffffff', '#e8edf2', '#b9c4cf'), facec=('#232a2a', '#090c0c', '#040606'), eye='#3dffa8',
            eyes=pill_eyes('#3dffa8', 24, 10, 100), logo='#3dffa8',
            bar='<path d="M110 148 Q150 158 190 148" stroke="#3dffa8" stroke-width="2" fill="none" opacity=".45" class="rb-pulse"/>',
            extra_back='<ellipse cx="76" cy="106" rx="7" ry="18" fill="#1a1a1a"/><ellipse cx="224" cy="106" rx="7" ry="18" fill="#1a1a1a"/><ellipse class="rb-pulse" cx="76" cy="106" rx="10" ry="21" fill="none" stroke="#3dffa8" stroke-width="2.5" filter="url(#P-glow)"/><ellipse class="rb-pulse" cx="224" cy="106" rx="10" ry="21" fill="none" stroke="#3dffa8" stroke-width="2.5" filter="url(#P-glow)"/>'),
}

robot_svg(5, ROBOTS[5], 'robot.svg')

print('ok', sorted(os.listdir(OUT)))
