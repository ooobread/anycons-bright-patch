"""
Catalog of all 85 Anycons Bright Patch icons (59 duplicate-template + 20 singleton + 6 extra)
plus the pack logo `ic_pack_logo`.

Design System (matched to measured Niagara Launcher Anycons Bright pixels):
- Canvas: 512x512 RGBA (transparent outside the outer pastel circle)
- Outer plate: <circle cx="256" cy="256" r="240" fill="PASTEL_HEX" /> (no outer black stroke)
- Safe motif box: centered at (256, 256), diameter ~210..248 px
- Ink color: #1A1D24, round caps & joins, stroke-width 17..20
- Primary fill: #FFFFFF (plus optional soft secondary fills where multi-element icons benefit)
"""

from __future__ import annotations

STROKE = "#1A1D24"
WHITE = "#FFFFFF"

# Icons that convert their extracted official Android 13+ monochrome vector cleanly
# (vectors are baked into svg/*.svg when generate_icons.py runs without --render-only)
MONO_VECTOR_SPEC: dict[str, tuple[str, float]] = {
    # drawable: (pastel_bg_hex, target_size_px)
    "beanbook_cn": ("#6ECBB8", 216),
    "dnd_sync": ("#7DA0EE", 224),
    "pixel_meter": ("#BEA6F2", 218),
    "routineplus": ("#8592EE", 220),
    "oneuicontrol": ("#7AA8EE", 220),
    "gkd": ("#8EA6C4", 216),
    "coolapk_market": ("#78D48E", 232),
    "sspai_cuto": ("#B2B8CE", 212),
    "vidhub": ("#8E9AEE", 224),
    "flclash": ("#EA92C4", 214),
    "pixel_text": ("#8CA4EE", 224),
    "podcast_cosmos": ("#F2A6A0", 238),
}

# Helper SVG style attributes
S18 = f'stroke="{STROKE}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"'
S16 = f'stroke="{STROKE}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"'
S14 = f'stroke="{STROKE}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"'


def cjk_tile(char: str, bg_hex: str, font_size: int = 138, dy: int = 50) -> tuple[str, str]:
    """Rounded white tile with bold CJK character — matches official Anycons Bright 支付宝/小红书/淘宝."""
    body = f"""
    <rect x="148" y="148" width="216" height="216" rx="46" fill="{WHITE}" {S18}/>
    <text x="256" y="{256 + dy}" text-anchor="middle"
          font-family="Hiragino Sans GB, STHeiti, Noto Sans CJK SC, sans-serif"
          font-size="{font_size}" font-weight="700" fill="{STROKE}">{char}</text>
    """
    return bg_hex, body


# Bespoke geometric Anycons Bright SVG definitions: drawable -> (pastel_bg_hex, inner_svg_markup)
BESPOKE_ICONS: dict[str, tuple[str, str]] = {
    # ------------------------------------------------------------------
    # Group #01 (Plain circle generic fallbacks)
    # ------------------------------------------------------------------
    "aa_anything": ("#80B4EE", f"""
        <circle cx="256" cy="256" r="108" fill="none" stroke="{STROKE}" stroke-width="14" stroke-dasharray="1 34" stroke-linecap="round"/>
        <rect x="176" y="218" width="160" height="82" rx="28" fill="{WHITE}" {S18}/>
        <path d="M196 220 L216 176 H296 L316 220 Z" fill="{WHITE}" {S18}/>
        <circle cx="212" cy="260" r="14" fill="#80B4EE" {S14}/>
        <circle cx="300" cy="260" r="14" fill="#80B4EE" {S14}/>
        <line x1="196" y1="304" x2="196" y2="322" {S18}/>
        <line x1="316" y1="304" x2="316" y2="322" {S18}/>
    """),

    "airpush": ("#6EB0F2", f"""
        <path d="M256 144 L344 342 C348 352 338 362 328 356 L264 318 C259 315 253 315 248 318 L184 356 C174 362 164 352 168 342 Z"
              fill="{WHITE}" {S18}/>
        <line x1="256" y1="224" x2="256" y2="312" {S16}/>
    """),

    "baidu_drive": ("#72B2F2", f"""
        <circle cx="256" cy="212" r="56" fill="{WHITE}" {S18}/>
        <circle cx="204" cy="282" r="54" fill="{WHITE}" {S18}/>
        <circle cx="308" cy="282" r="54" fill="{WHITE}" {S18}/>
        <circle cx="256" cy="212" r="24" fill="#72B2F2" {S14}/>
        <circle cx="204" cy="282" r="22" fill="#72B2F2" {S14}/>
        <circle cx="308" cy="282" r="22" fill="#F2949C" {S14}/>
    """),

    "sketchbook": ("#7AB2F0", f"""
        <line x1="204" y1="322" x2="178" y2="372" {S18}/>
        <line x1="308" y1="322" x2="334" y2="372" {S18}/>
        <line x1="256" y1="142" x2="256" y2="174" {S18}/>
        <rect x="150" y="170" width="212" height="154" rx="22" fill="{WHITE}" {S18}/>
        <path d="M188 282 C202 222 226 222 238 264 C250 302 276 210 322 232"
              fill="none" stroke="#5A8EE6" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M188 282 C202 222 226 222 238 264 C250 302 276 210 322 232"
              fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
    """),

    "sibionics_gstoc": ("#7AD4BE", f"""
        <rect x="192" y="144" width="128" height="224" rx="64" fill="{WHITE}" {S18}/>
        <circle cx="256" cy="222" r="24" fill="#7AD4BE" {S16}/>
        <path d="M226 296 Q256 322 286 296" fill="none" {S16}/>
    """),

    "multigravity": ("#74C8D8", f"""
        <path d="M158 326 L192 184 C196 168 216 168 224 182 L256 244 L288 182 C296 168 316 168 320 184 L354 326"
              fill="none" stroke="{STROKE}" stroke-width="46" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M158 326 L192 184 C196 168 216 168 224 182 L256 244 L288 182 C296 168 316 168 320 184 L354 326"
              fill="none" stroke="{WHITE}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>
    """),

    "pixel_telo": ("#84D4F4", f"""
        <path d="M174 204 C174 176 210 176 222 204 L230 226 C234 236 226 248 214 252 C226 276 248 296 274 306 C278 294 290 288 300 292 L322 300 C348 310 344 348 316 350 C236 354 172 284 174 204 Z"
              fill="{WHITE}" {S18}/>
        <circle cx="316" cy="196" r="46" fill="#F4A8BC" {S16}/>
        <circle cx="302" cy="190" r="6" fill="{STROKE}"/>
        <circle cx="330" cy="190" r="6" fill="{STROKE}"/>
        <path d="M302 208 Q316 220 330 208" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
    """),

    "pixel_snooze": ("#8494D8", f"""
        <circle cx="242" cy="272" r="90" fill="{WHITE}" {S18}/>
        <path d="M168 184 Q188 156 218 166" fill="none" {S18}/>
        <path d="M316 184 Q296 156 266 166" fill="none" {S18}/>
        <path d="M210 270 Q222 284 234 270" fill="none" {S14}/>
        <path d="M254 270 Q266 284 278 270" fill="none" {S14}/>
        <path d="M326 150 C306 156 298 180 310 198 C322 214 348 214 360 198 C340 202 326 184 334 164 C336 158 332 152 326 150 Z"
              fill="#F6D870" {S14}/>
    """),

    "jacksparrow_jpmajiang": ("#EA8A80", f"""
        <rect x="174" y="138" width="164" height="236" rx="28" fill="{WHITE}" {S18}/>
        <text x="256" y="302" text-anchor="middle"
              font-family="Hiragino Sans GB, STHeiti, Noto Sans CJK SC, sans-serif"
              font-size="136" font-weight="700" fill="#D94444" stroke="{STROKE}" stroke-width="6" paint-order="stroke fill">中</text>
    """),

    "zfold_multi_dpi": ("#82CCF0", f"""
        <rect x="142" y="162" width="228" height="162" rx="24" fill="{WHITE}" {S18}/>
        <line x1="256" y1="162" x2="256" y2="324" {S16}/>
        <line x1="216" y1="358" x2="296" y2="358" {S18}/>
        <line x1="256" y1="324" x2="256" y2="358" {S18}/>
        <line x1="176" y1="212" x2="222" y2="212" {S14}/>
        <line x1="176" y1="252" x2="212" y2="252" {S14}/>
        <rect x="282" y="196" width="56" height="92" rx="10" fill="#82CCF0" {S14}/>
    """),

    # ------------------------------------------------------------------
    # Group #02 (Wrench generic fallbacks)
    # ------------------------------------------------------------------
    "devcheck": ("#82CC7E", f"""
        <rect x="158" y="158" width="196" height="196" rx="44" fill="{WHITE}" {S18}/>
        <circle cx="262" cy="204" r="14" fill="{STROKE}"/>
        <path d="M236 244 H260 L248 312 H274" fill="none" stroke="{STROKE}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>
    """),

    "display_assistant": ("#8EB4C8", f"""
        <rect x="200" y="156" width="112" height="200" rx="24" fill="{WHITE}" {S18}/>
        <line x1="154" y1="196" x2="154" y2="316" {S16}/>
        <circle cx="154" cy="238" r="16" fill="#F4C86A" {S14}/>
        <line x1="358" y1="196" x2="358" y2="316" {S16}/>
        <circle cx="358" cy="274" r="16" fill="#80D4A8" {S14}/>
    """),

    "good_guardians": ("#80D4D6", f"""
        <path d="M204 204 C166 204 146 226 146 256 C146 286 166 308 204 308 C236 308 256 276 256 256 C256 236 276 204 308 204 C346 204 366 226 366 256 C366 286 346 308 308 308 C286 308 272 298 264 286"
              fill="none" stroke="{STROKE}" stroke-width="46" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M204 204 C166 204 146 226 146 256 C146 286 166 308 204 308 C236 308 256 276 256 256 C256 236 276 204 308 204 C346 204 366 226 366 256 C366 286 346 308 308 308 C286 308 272 298 264 286"
              fill="none" stroke="{WHITE}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>
    """),

    "integrity_checker": ("#74C67A", f"""
        <path d="M256 142 L348 178 V254 C348 312 308 352 256 372 C204 352 164 312 164 254 V178 Z"
              fill="{WHITE}" {S18}/>
        <path d="M214 258 L244 288 L302 224" fill="none" stroke="#3CA448" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M214 258 L244 288 L302 224" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
    """),

    "macrodroid": ("#84A4CC", f"""
        <line x1="210" y1="152" x2="226" y2="184" {S16}/>
        <line x1="302" y1="152" x2="286" y2="184" {S16}/>
        <path d="M180 238 C180 192 214 174 256 174 C298 174 332 192 332 238 Z" fill="{WHITE}" {S18}/>
        <circle cx="226" cy="212" r="9" fill="{STROKE}"/>
        <circle cx="286" cy="212" r="9" fill="{STROKE}"/>
        <rect x="180" y="238" width="152" height="114" rx="28" fill="{WHITE}" {S18}/>
        <path d="M214 316 V272 L256 304 L298 272 V316" fill="none" stroke="{STROKE}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>
    """),

    "nice_catch": ("#80DAA2", f"""
        <path d="M256 154 C214 154 190 186 190 228 V276 L168 308 H344 L322 276 V228 C322 186 298 154 256 154 Z"
              fill="{WHITE}" {S18}/>
        <path d="M230 314 C234 336 278 336 282 314" fill="none" {S18}/>
        <path d="M150 202 C142 222 142 246 150 266" fill="none" {S16}/>
        <path d="M362 202 C370 222 370 246 362 266" fill="none" {S16}/>
    """),

    "game_honeyplayplus": ("#A68CE8", f"""
        <path d="M174 200 H338 C362 200 378 220 374 246 L362 312 C358 336 334 346 314 332 L292 316 H220 L198 332 C178 346 154 336 150 312 L138 246 C134 220 150 200 174 200 Z"
              fill="{WHITE}" {S18}/>
        <line x1="202" y1="234" x2="202" y2="282" {S16}/>
        <line x1="178" y1="258" x2="226" y2="258" {S16}/>
        <circle cx="308" cy="242" r="11" fill="{STROKE}"/>
        <circle cx="330" cy="268" r="11" fill="{STROKE}"/>
        <circle cx="286" cy="268" r="11" fill="#78D48E" stroke="{STROKE}" stroke-width="6"/>
    """),

    # ------------------------------------------------------------------
    # Group #03 ($ Coin finance fallbacks)
    # ------------------------------------------------------------------
    "citiccard_mobilebank": ("#EC887C", f"""
        <rect x="144" y="176" width="224" height="160" rx="28" fill="{WHITE}" {S18}/>
        <line x1="148" y1="226" x2="364" y2="226" {S16}/>
        <rect x="178" y="254" width="52" height="38" rx="8" fill="#F4CC70" {S14}/>
        <circle cx="314" cy="274" r="20" fill="#EC887C" {S14}/>
    """),

    "jd_jrapp": ("#F0C684", f"""
        <ellipse cx="182" cy="224" rx="28" ry="44" transform="rotate(-18 182 224)" fill="{WHITE}" {S18}/>
        <ellipse cx="330" cy="224" rx="28" ry="44" transform="rotate(18 330 224)" fill="{WHITE}" {S18}/>
        <ellipse cx="256" cy="256" rx="84" ry="74" fill="{WHITE}" {S18}/>
        <circle cx="226" cy="242" r="10" fill="{STROKE}"/>
        <circle cx="286" cy="242" r="10" fill="{STROKE}"/>
        <ellipse cx="256" cy="272" rx="18" ry="13" fill="{STROKE}"/>
        <circle cx="322" cy="170" r="28" fill="#F4D470" {S14}/>
        <rect x="313" y="161" width="18" height="18" rx="3" fill="{STROKE}"/>
    """),

    "chinamworld_bocmbci": ("#EA827E", f"""
        <circle cx="256" cy="256" r="108" fill="{WHITE}" {S18}/>
        <circle cx="256" cy="256" r="72" fill="#EA827E" {S16}/>
        <rect x="242" y="152" width="28" height="208" fill="{WHITE}" {S14}/>
        <rect x="224" y="224" width="64" height="64" rx="10" fill="{WHITE}" {S16}/>
        <rect x="242" y="242" width="28" height="28" rx="4" fill="#EA827E" stroke="{STROKE}" stroke-width="10"/>
    """),

    "cmb_pb": ("#ED8480", f"""
        <circle cx="256" cy="256" r="110" fill="{WHITE}" {S18}/>
        <path d="M188 302 L222 194 L256 268 L290 194 L324 302 Z" fill="#ED8480" {S16}/>
        <line x1="176" y1="304" x2="336" y2="304" {S16}/>
    """),

    "ecitic_bank": ("#E88078", f"""
        <circle cx="256" cy="256" r="108" fill="{WHITE}" {S18}/>
        <path d="M236 186 C198 194 184 224 184 256 C184 288 198 318 236 326" fill="none" {S18}/>
        <path d="M276 186 C314 194 328 224 328 256 C328 288 314 318 276 326" fill="none" {S18}/>
        <line x1="238" y1="178" x2="238" y2="334" {S18}/>
        <line x1="274" y1="178" x2="274" y2="334" {S18}/>
    """),

    # ------------------------------------------------------------------
    # Group #04 (Running person fitness fallbacks)
    # ------------------------------------------------------------------
    "cronometer": ("#F4A076", f"""
        <circle cx="252" cy="260" r="102" fill="{WHITE}" {S18}/>
        <circle cx="252" cy="260" r="62" fill="#F4A076" {S16}/>
        <circle cx="252" cy="260" r="22" fill="{WHITE}" {S14}/>
        <line x1="252" y1="260" x2="346" y2="166" {S18}/>
        <path d="M312 164 H348 V200" fill="none" {S18}/>
    """),

    "runna": ("#9CA6B4", f"""
        <circle cx="288" cy="176" r="20" fill="{WHITE}" {S16}/>
        <path d="M204 206 H274 C296 206 308 222 302 242 C296 260 278 268 254 268 H216 L288 346"
              fill="none" stroke="{STROKE}" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M204 206 H274 C296 206 308 222 302 242 C296 260 278 268 254 268 H216 L288 346"
              fill="none" stroke="{WHITE}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>
    """),

    "yazio": ("#8CDCF2", f"""
        <path d="M170 288 C170 212 204 176 256 176 C308 176 342 212 342 288 C342 326 312 344 256 344 C200 344 170 326 170 288 Z"
              fill="{WHITE}" {S18}/>
        <path d="M188 202 L166 164 L214 182" fill="{WHITE}" {S16}/>
        <path d="M324 202 L346 164 L298 182" fill="{WHITE}" {S16}/>
        <circle cx="226" cy="252" r="11" fill="{STROKE}"/>
        <circle cx="286" cy="252" r="11" fill="{STROKE}"/>
        <path d="M234 288 Q256 306 278 288" fill="none" {S14}/>
    """),

    "yunmai": ("#EC8A8E", f"""
        <path d="M186 322 H326 C356 322 374 300 374 274 C374 248 354 228 328 228 C322 184 284 156 242 164 C208 170 184 198 184 232 C158 236 140 256 140 280 C140 304 160 322 186 322 Z"
              fill="{WHITE}" {S18}/>
        <path d="M214 282 V244 L256 272 L298 244 V282" fill="none" {S16}/>
    """),

    # ------------------------------------------------------------------
    # Group #05 (House smart-home fallbacks)
    # ------------------------------------------------------------------
    "aqara_home": ("#829AC8", f"""
        <path d="M256 154 L352 344 H304 L288 308 H224 L208 344 H160 Z" fill="{WHITE}" {S18}/>
        <polygon points="256,222 238,266 274,266" fill="#829AC8" {S14}/>
        <circle cx="256" cy="344" r="14" fill="#80D4C8" {S14}/>
    """),

    "lianjia_beike": ("#74B4F2", f"""
        <path d="M256 154 L356 226 C366 234 368 248 362 260 L334 334 C328 348 316 354 300 354 H212 C196 354 184 348 178 334 L150 260 C144 248 146 234 156 226 Z"
              fill="{WHITE}" {S18}/>
        <path d="M256 206 L310 246 L296 306 H216 L202 246 Z" fill="#74B4F2" {S16}/>
    """),

    "uhome_uplus": ("#74A2EC", f"""
        <path d="M158 246 L256 156 L354 246 V346 C354 354 348 360 340 360 H172 C164 360 158 354 158 346 Z"
              fill="{WHITE}" {S18}/>
        <path d="M214 246 V322 M298 246 V322 M214 284 H298" fill="none" stroke="{STROKE}" stroke-width="20" stroke-linecap="round"/>
    """),

    "dreame_smartlife": ("#E6C496", f"""
        <path d="M188 158 H258 C318 158 354 196 354 256 C354 316 318 354 258 354 H188 Z"
              fill="{WHITE}" {S18}/>
        <path d="M236 204 H258 C290 204 308 224 308 256 C308 288 290 308 258 308 H236 Z"
              fill="#E6C496" {S16}/>
    """),

    # ------------------------------------------------------------------
    # Group #06 (Static 10:10 clock fallbacks)
    # ------------------------------------------------------------------
    "amdroid": ("#8FA6B6", f"""
        <path d="M160 184 A44 44 0 0 1 224 148" fill="{WHITE}" {S18}/>
        <path d="M352 184 A44 44 0 0 0 288 148" fill="{WHITE}" {S18}/>
        <line x1="194" y1="336" x2="174" y2="366" {S18}/>
        <line x1="318" y1="336" x2="338" y2="366" {S18}/>
        <circle cx="256" cy="264" r="92" fill="{WHITE}" {S18}/>
        <path d="M256 212 V264 L292 288" fill="none" {S18}/>
    """),

    "tomato": ("#EC8A74", f"""
        <circle cx="256" cy="274" r="96" fill="{WHITE}" {S18}/>
        <path d="M256 150 C252 174 234 184 202 182 C226 198 232 212 222 230 C244 214 268 214 290 230 C280 212 286 198 310 182 C278 184 260 174 256 150 Z"
              fill="#7CD488" {S16}/>
    """),

    "wear_alarm_sync": ("#80C490", f"""
        <rect x="214" y="132" width="84" height="248" rx="22" fill="#D8E8DC" {S18}/>
        <circle cx="256" cy="256" r="82" fill="{WHITE}" {S18}/>
        <path d="M256 212 V256 L290 274" fill="none" {S16}/>
        <circle cx="348" cy="256" r="10" fill="{STROKE}"/>
    """),

    # ------------------------------------------------------------------
    # Groups #07 - #16 (Pair generic fallbacks)
    # ------------------------------------------------------------------
    "damai": ("#EE88A4", f"""
        <path d="M256 326 L154 240 C166 184 208 158 256 158 C304 158 346 184 358 240 Z" fill="{WHITE}" {S18}/>
        <line x1="256" y1="324" x2="256" y2="162" {S16}/>
        <line x1="256" y1="324" x2="202" y2="178" {S16}/>
        <line x1="256" y1="324" x2="310" y2="178" {S16}/>
        <circle cx="256" cy="336" r="22" fill="#F4CC70" {S16}/>
    """),

    "taobao_movie": ("#F09080", f"""
        <circle cx="256" cy="264" r="96" fill="{WHITE}" {S18}/>
        <path d="M256 168 L236 142 M256 168 L276 142" fill="none" {S16}/>
        <rect x="182" y="226" width="66" height="44" rx="18" fill="{STROKE}"/>
        <rect x="264" y="226" width="66" height="44" rx="18" fill="{STROKE}"/>
        <line x1="244" y1="244" x2="268" y2="244" {S16}/>
        <path d="M234 304 Q256 320 278 304" fill="none" {S14}/>
    """),

    "wudaokou_hippo": ("#78BCEE", f"""
        <circle cx="190" cy="176" r="26" fill="{WHITE}" {S18}/>
        <circle cx="322" cy="176" r="26" fill="{WHITE}" {S18}/>
        <ellipse cx="256" cy="236" rx="88" ry="68" fill="{WHITE}" {S18}/>
        <ellipse cx="256" cy="296" rx="102" ry="60" fill="{WHITE}" {S18}/>
        <circle cx="222" cy="216" r="10" fill="{STROKE}"/>
        <circle cx="290" cy="216" r="10" fill="{STROKE}"/>
        <ellipse cx="218" cy="296" rx="14" ry="18" fill="{STROKE}"/>
        <ellipse cx="294" cy="296" rx="14" ry="18" fill="{STROKE}"/>
    """),

    "xstore_sevenfresh": ("#72C6B4", f"""
        <rect x="150" y="154" width="208" height="208" rx="46" fill="{WHITE}" {S18}/>
        <path d="M200 212 H292 L232 322" fill="none" stroke="{STROKE}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M312 138 C346 134 364 156 350 186 C324 192 304 172 312 138 Z" fill="#7CD488" {S14}/>
    """),

    "notistar": ("#F29296", f"""
        <rect x="150" y="168" width="212" height="74" rx="34" fill="{WHITE}" {S18}/>
        <rect x="150" y="270" width="212" height="74" rx="34" fill="{WHITE}" {S18}/>
        <circle cx="192" cy="205" r="15" fill="#F29296" {S14}/>
        <line x1="230" y1="205" x2="326" y2="205" {S16}/>
        <circle cx="192" cy="307" r="15" fill="#7CD48E" {S14}/>
        <line x1="230" y1="307" x2="310" y2="307" {S16}/>
    """),

    "release_china": ("#70A4DA", f"""
        <path d="M160 246 L256 154 L352 246 V344 C352 352 346 358 338 358 H174 C166 358 160 352 160 344 Z"
              fill="{WHITE}" {S18}/>
        <circle cx="256" cy="272" r="40" fill="#70A4DA" {S16}/>
        <circle cx="256" cy="272" r="12" fill="{WHITE}" {S14}/>
    """),

    "welink": ("#F0927E", f"""
        <path d="M150 184 L194 330 L256 226 L318 330 L362 184"
              fill="none" stroke="{STROKE}" stroke-width="46" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M150 184 L194 330 L256 226 L318 330 L362 184"
              fill="none" stroke="{WHITE}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>
    """),

    "tax_its": cjk_tile("税", "#709EE8", font_size=132, dy=48),

    "xueqiu": ("#74AAF2", f"""
        <circle cx="256" cy="256" r="108" fill="{WHITE}" {S18}/>
        <path d="M190 226 C216 196 254 202 256 256 C258 310 296 316 322 286" fill="none" {S18}/>
        <path d="M306 202 C276 202 260 228 256 256 C252 284 236 310 206 310" fill="none" {S18}/>
        <circle cx="212" cy="256" r="12" fill="{STROKE}"/>
        <circle cx="300" cy="256" r="12" fill="{STROKE}"/>
    """),

    "wonderland_wallpaper": ("#88A0F0", f"""
        <rect x="148" y="156" width="216" height="200" rx="34" fill="{WHITE}" {S18}/>
        <path d="M154 316 Q214 252 266 296 Q314 268 358 308 V324 C358 342 344 352 326 352 H184 C166 352 154 342 154 324 Z"
              fill="#88A0F0" {S14}/>
        <path d="M214 190 L222 212 L244 220 L222 228 L214 250 L206 228 L184 220 L206 212 Z" fill="#F4D066" {S14}/>
        <circle cx="308" cy="212" r="12" fill="{STROKE}"/>
    """),

    "bebird": ("#6CC4D4", f"""
        <path d="M172 332 H234 C254 332 264 316 264 294 V218 C264 196 276 184 298 184 H340"
              fill="none" stroke="{STROKE}" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M172 332 H234 C254 332 264 316 264 294 V218 C264 196 276 184 298 184 H340"
              fill="none" stroke="{WHITE}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="212" cy="242" r="36" fill="{WHITE}" {S18}/>
        <circle cx="212" cy="242" r="12" fill="#6CC4D4" {S14}/>
    """),

    "glucodatahandler": ("#ECC470", f"""
        <circle cx="256" cy="256" r="106" fill="{WHITE}" {S18}/>
        <path d="M256 178 C256 178 206 238 206 276 C206 306 228 328 256 328 C284 328 306 306 306 276 C306 238 256 178 256 178 Z"
              fill="#F2948A" {S16}/>
        <path d="M234 278 L250 262 L264 282 L282 256" fill="none" stroke="{WHITE}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
    """),

    "aurora_store": ("#A494F0", f"""
        <path d="M210 202 V182 C210 156 230 140 256 140 C282 140 302 156 302 182 V202" fill="none" {S18}/>
        <path d="M168 202 H344 L356 334 C358 348 346 360 332 360 H180 C166 360 154 348 156 334 Z"
              fill="{WHITE}" {S18}/>
        <path d="M196 312 L242 246 L278 288 L314 256" fill="none" stroke="#8C7CE6" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M196 312 L242 246 L278 288 L314 256" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
    """),

    "obtainx": ("#B898EC", f"""
        <path d="M256 154 L344 202 V304 L256 352 L168 304 V202 Z" fill="{WHITE}" {S18}/>
        <path d="M172 204 L256 250 L340 204" fill="none" {S16}/>
        <line x1="256" y1="250" x2="256" y2="348" {S16}/>
        <circle cx="256" cy="200" r="14" fill="#B898EC" {S14}/>
    """),

    "quark_browser": ("#6CA6F4", f"""
        <circle cx="252" cy="252" r="98" fill="{WHITE}" {S18}/>
        <circle cx="252" cy="252" r="46" fill="#6CA6F4" {S18}/>
        <circle cx="332" cy="332" r="24" fill="{WHITE}" {S16}/>
    """),

    "tencent_qqlive": ("#F4B668", f"""
        <path d="M188 164 C188 148 206 140 220 148 L354 234 C368 244 368 268 354 278 L220 364 C206 372 188 364 188 348 Z"
              fill="{WHITE}" {S18}/>
        <path d="M196 248 L296 292 L212 348 C200 356 196 346 196 336 Z" fill="#70B4F0" {S14}/>
        <path d="M196 176 C196 166 206 160 216 166 L296 218 L196 248 Z" fill="#7ED48C" {S14}/>
    """),

    # ------------------------------------------------------------------
    # 20 Singleton Generic-Category Apps ("独苗通用图标")
    # ------------------------------------------------------------------
    "zspace": ("#76A2F0", f"""
        <path d="M178 192 L256 148 L334 192 L256 236 Z" fill="{WHITE}" {S18}/>
        <path d="M178 256 L256 212 L334 256 L256 300 Z" fill="#B8D4FA" {S18}/>
        <path d="M178 320 L256 276 L334 320 L256 364 Z" fill="{WHITE}" {S18}/>
    """),

    "ruijie_ywl": ("#78A8EC", f"""
        <path d="M188 348 V164 H268 C306 164 330 186 330 220 C330 250 310 272 276 276 L332 348"
              fill="none" stroke="{STROKE}" stroke-width="46" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M188 348 V164 H268 C306 164 330 186 330 220 C330 250 310 272 276 276 L332 348"
              fill="none" stroke="{WHITE}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="336" cy="176" r="14" fill="#F4D066" {S14}/>
    """),

    "ctrip": ("#72B4F0", f"""
        <path d="M168 296 C172 222 222 162 296 162 C328 162 346 184 338 206 C322 214 316 230 336 244 C314 254 294 252 284 242 C256 250 240 280 254 318 C222 336 176 326 168 296 Z"
              fill="{WHITE}" {S18}/>
        <circle cx="294" cy="202" r="10" fill="{STROKE}"/>
        <path d="M214 336 Q256 356 306 336" fill="none" {S16}/>
    """),

    "railway_12306": ("#6CACEA", f"""
        <circle cx="256" cy="256" r="108" fill="{WHITE}" {S18}/>
        <path d="M196 202 H316 M256 202 V302 M204 302 H308" fill="none" stroke="{STROKE}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M206 196 C220 174 292 174 306 196" fill="none" stroke="#E85A5A" stroke-width="18" stroke-linecap="round"/>
    """),

    "airchina": ("#EC8482", f"""
        <path d="M164 282 C164 214 218 160 288 158 C316 158 338 174 338 196 C338 220 314 232 288 224 C256 214 234 232 234 258 C234 288 264 306 306 294 C330 286 346 268 352 252 C348 312 298 354 238 354 C194 354 164 324 164 282 Z"
              fill="{WHITE}" {S18}/>
        <circle cx="294" cy="192" r="9" fill="{STROKE}"/>
    """),

    "tencent_sports": ("#72A4EE", f"""
        <circle cx="256" cy="256" r="106" fill="{WHITE}" {S18}/>
        <polygon points="256,204 304,238 286,294 226,294 208,238" fill="#EC8A84" {S16}/>
        <line x1="256" y1="154" x2="256" y2="204" {S14}/>
        <line x1="350" y1="224" x2="304" y2="238" {S14}/>
        <line x1="162" y1="224" x2="208" y2="238" {S14}/>
        <line x1="226" y1="294" x2="196" y2="342" {S14}/>
        <line x1="286" y1="294" x2="316" y2="342" {S14}/>
    """),

    "buzzerbeater": ("#F4CA64", f"""
        <rect x="164" y="154" width="184" height="122" rx="18" fill="{WHITE}" {S18}/>
        <rect x="218" y="206" width="76" height="54" rx="8" fill="#F4CA64" {S14}/>
        <line x1="194" y1="276" x2="318" y2="276" stroke="#E0624C" stroke-width="20" stroke-linecap="round"/>
        <path d="M206 286 L224 358 H288 L306 286" fill="{WHITE}" {S16}/>
        <line x1="238" y1="286" x2="246" y2="356" {S14}/>
        <line x1="274" y1="286" x2="266" y2="356" {S14}/>
    """),

    "cast_to_sonos": ("#EB9084", f"""
        <rect x="228" y="154" width="106" height="204" rx="34" fill="{WHITE}" {S18}/>
        <circle cx="281" cy="214" r="20" fill="#EB9084" {S14}/>
        <circle cx="281" cy="296" r="30" fill="#EB9084" {S14}/>
        <path d="M188 214 C172 236 172 276 188 298" fill="none" {S16}/>
        <path d="M156 186 C132 224 132 288 156 326" fill="none" {S16}/>
    """),

    "keys_cafe": ("#A690EE", f"""
        <rect x="148" y="164" width="216" height="184" rx="36" fill="{WHITE}" {S18}/>
        <rect x="178" y="196" width="38" height="38" rx="10" fill="#F294A4" {S14}/>
        <rect x="237" y="196" width="38" height="38" rx="10" fill="#82D4A0" {S14}/>
        <rect x="296" y="196" width="38" height="38" rx="10" fill="#82C4F2" {S14}/>
        <rect x="178" y="256" width="38" height="38" rx="10" fill="#F4CE6A" {S14}/>
        <rect x="237" y="256" width="97" height="38" rx="10" fill="#A690EE" {S14}/>
    """),

    "zfont_3": ("#84D280", f"""
        <path d="M164 202 H288 L164 344 H292"
              fill="none" stroke="{STROKE}" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M164 202 H288 L164 344 H292"
              fill="none" stroke="{WHITE}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M312 154 H358 L312 204 H358" fill="none" {S14}/>
    """),

    "zhihu": cjk_tile("知", "#6EA8F2", font_size=136, dy=48),

    "meituan": cjk_tile("美", "#F4D066", font_size=136, dy=48),

    "taptap": ("#6CD4C6", f"""
        <rect x="144" y="182" width="224" height="148" rx="44" fill="{WHITE}" {S18}/>
        <text x="256" y="284" text-anchor="middle"
              font-family="Hiragino Sans GB, Arial, sans-serif"
              font-size="94" font-weight="800" fill="{STROKE}">Tap</text>
    """),

    "china_telecom": ("#70A8EC", f"""
        <path d="M314 196 C296 172 268 160 238 164 C188 172 158 214 166 264 C174 314 216 348 266 344 C294 342 316 326 330 306"
              fill="none" stroke="{STROKE}" stroke-width="44" stroke-linecap="round"/>
        <path d="M314 196 C296 172 268 160 238 164 C188 172 158 214 166 264 C174 314 216 348 266 344 C294 342 316 326 330 306"
              fill="none" stroke="{WHITE}" stroke-width="20" stroke-linecap="round"/>
        <path d="M232 238 C262 214 314 216 344 242 C314 268 266 276 226 266"
              fill="#F4CC68" {S16}/>
    """),

    "wechat_keyboard": ("#7AD68C", f"""
        <rect x="150" y="150" width="212" height="212" rx="52" fill="{WHITE}" {S18}/>
        <path d="M236 324 L256 188 H292 C318 188 332 204 328 228 C324 252 306 264 280 264 H210"
              fill="none" stroke="{STROKE}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>
    """),

    "galaxy_enhance_x": ("#9A92EE", f"""
        <rect x="154" y="154" width="204" height="204" rx="44" fill="{WHITE}" {S18}/>
        <path d="M256 184 L274 238 L328 256 L274 274 L256 328 L238 274 L184 256 L238 238 Z"
              fill="#9A92EE" {S16}/>
        <circle cx="316" cy="196" r="11" fill="{STROKE}"/>
    """),

    "gallery_assistant": ("#F49488", f"""
        <rect x="148" y="156" width="216" height="200" rx="40" fill="{WHITE}" {S18}/>
        <line x1="202" y1="196" x2="202" y2="316" {S16}/>
        <circle cx="202" cy="242" r="18" fill="#F49488" {S14}/>
        <path d="M286 212 L298 244 L330 256 L298 268 L286 300 L274 268 L242 256 L274 244 Z"
              fill="#F4CC68" {S14}/>
    """),

    "pixel_icon_pack": ("#78BAF0", f"""
        <path d="M206 348 V164 H276 C318 164 344 190 344 228 C344 266 318 292 276 292 H206"
              fill="none" stroke="{STROKE}" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M206 348 V164 H276 C318 164 344 190 344 228 C344 266 318 292 276 292 H206"
              fill="none" stroke="{WHITE}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="322" cy="336" r="16" fill="#F4CC68" {S14}/>
    """),

    "key_attestation": ("#6CBED4", f"""
        <circle cx="208" cy="246" r="52" fill="{WHITE}" {S18}/>
        <circle cx="208" cy="246" r="18" fill="#6CBED4" {S14}/>
        <path d="M260 246 H358 M318 246 V286 M348 246 V278" fill="none" {S18}/>
        <path d="M276 314 L298 336 L344 290" fill="none" {S16}/>
    """),

    # ------------------------------------------------------------------
    # Extra Un-themed Installed Apps
    # ------------------------------------------------------------------
    "antigravity": ("#889EF2", f"""
        <path d="M256 150 L348 338 C352 346 344 354 334 350 L256 316 L178 350 C168 354 160 346 164 338 Z"
              fill="{WHITE}" {S18}/>
        <circle cx="256" cy="252" r="24" fill="#889EF2" {S16}/>
    """),

    "xiaotai_assistant": ("#8AD068", f"""
        <line x1="158" y1="188" x2="216" y2="188"
              stroke="{STROKE}" stroke-width="48" stroke-linecap="round"/>
        <path d="M354 188 H296 A34 34 0 0 0 262 222 V336"
              fill="none" stroke="{STROKE}" stroke-width="48" stroke-linecap="round" stroke-linejoin="round"/>
        <line x1="158" y1="188" x2="216" y2="188"
              stroke="#E4F884" stroke-width="20" stroke-linecap="round"/>
        <path d="M354 188 H296 A34 34 0 0 0 262 222 V336"
              fill="none" stroke="{WHITE}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>
    """),

    "anyauto": ("#6C9EF2", f"""
        <rect x="176" y="158" width="194" height="126" rx="24" fill="{WHITE}" {S18}/>
        <rect x="252" y="186" width="90" height="70" rx="14" fill="#FA9668" {S14}/>
        <rect x="142" y="220" width="74" height="134" rx="20" fill="#FA9668" {S18}/>
        <line x1="168" y1="330" x2="190" y2="330" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
    """),

    "unknownauto": ("#6ED4AE", f"""
        <path d="M168 214 L188 164 H276 L296 214 Z" fill="{WHITE}" {S18}/>
        <rect x="142" y="210" width="180" height="82" rx="25" fill="{WHITE}" {S18}/>
        <line x1="168" y1="294" x2="168" y2="314" {S18}/>
        <circle cx="180" cy="251" r="12" fill="#6ED4AE" {S14}/>
        <circle cx="280" cy="251" r="12" fill="#6ED4AE" {S14}/>
        <circle cx="329" cy="311" r="45" fill="#F6CE64" {S16}/>
        <path d="M309 311 L323 325 L350 296" fill="none" {S16}/>
    """),

    "csg_palmhall": ("#68A8F2", f"""
        <g fill="{STROKE}" stroke="{STROKE}" stroke-width="28" stroke-linecap="round" stroke-linejoin="round">
          <path d="M 151.5 179.0 H 173.0 C 220.5 179.0 263.9 185.3 284.0 195.0 V 217.0 C 263.9 207.3 220.5 201.0 173.0 201.0 H 151.5 Q 146.0 201.0 146.0 195.5 V 184.5 Q 146.0 179.0 151.5 179.0 Z"/>
          <path d="M 151.5 219.0 H 173.0 C 220.5 219.0 263.9 225.3 284.0 235.0 V 257.0 C 263.9 247.3 220.5 241.0 173.0 241.0 H 151.5 Q 146.0 241.0 146.0 235.5 V 224.5 Q 146.0 219.0 151.5 219.0 Z"/>
          <path d="M 151.5 259.0 H 173.0 C 220.5 259.0 263.9 265.3 284.0 275.0 V 297.0 C 263.9 287.3 220.5 281.0 173.0 281.0 H 151.5 Q 146.0 281.0 146.0 275.5 V 264.5 Q 146.0 259.0 151.5 259.0 Z"/>
          <path d="M 283.0 206.0 H 364.5 Q 370.0 206.0 370.0 211.5 V 222.5 Q 370.0 228.0 364.5 228.0 H 283.0 Z"/>
          <path d="M 283.0 246.0 H 364.5 Q 370.0 246.0 370.0 251.5 V 262.5 Q 370.0 268.0 364.5 268.0 H 283.0 Z"/>
          <path d="M 283.0 286.0 H 364.5 Q 370.0 286.0 370.0 291.5 V 302.5 Q 370.0 308.0 364.5 308.0 H 283.0 Z"/>
        </g>
        <g fill="{WHITE}">
          <path d="M 151.5 179.0 H 173.0 C 220.5 179.0 263.9 185.3 284.0 195.0 V 217.0 C 263.9 207.3 220.5 201.0 173.0 201.0 H 151.5 Q 146.0 201.0 146.0 195.5 V 184.5 Q 146.0 179.0 151.5 179.0 Z"/>
          <path d="M 151.5 219.0 H 173.0 C 220.5 219.0 263.9 225.3 284.0 235.0 V 257.0 C 263.9 247.3 220.5 241.0 173.0 241.0 H 151.5 Q 146.0 241.0 146.0 235.5 V 224.5 Q 146.0 219.0 151.5 219.0 Z"/>
          <path d="M 151.5 259.0 H 173.0 C 220.5 259.0 263.9 265.3 284.0 275.0 V 297.0 C 263.9 287.3 220.5 281.0 173.0 281.0 H 151.5 Q 146.0 281.0 146.0 275.5 V 264.5 Q 146.0 259.0 151.5 259.0 Z"/>
          <path d="M 283.0 206.0 H 364.5 Q 370.0 206.0 370.0 211.5 V 222.5 Q 370.0 228.0 364.5 228.0 H 283.0 Z"/>
          <path d="M 283.0 246.0 H 364.5 Q 370.0 246.0 370.0 251.5 V 262.5 Q 370.0 268.0 364.5 268.0 H 283.0 Z"/>
          <path d="M 283.0 286.0 H 364.5 Q 370.0 286.0 370.0 291.5 V 302.5 Q 370.0 308.0 364.5 308.0 H 283.0 Z"/>
        </g>
        <path d="M 276.0 156.0 H 291.0 Q 297.0 156.0 297.0 162.0 V 322.0 Q 297.0 326.0 301.0 326.0 H 364.0 Q 370.0 326.0 370.0 332.0 V 342.0 Q 370.0 348.0 364.0 348.0 H 276.0 Q 270.0 348.0 270.0 342.0 V 162.0 Q 270.0 156.0 276.0 156.0 Z" fill="#F6CE64" stroke="{STROKE}" stroke-width="25" stroke-linecap="round" stroke-linejoin="round" paint-order="stroke fill"/>
    """),

    # ------------------------------------------------------------------
    # Pack Launcher Logo
    # ------------------------------------------------------------------
    "ic_pack_logo": ("#90A8F2", f"""
        <circle cx="256" cy="256" r="112" fill="{WHITE}" {S18}/>
        <path d="M256 172 L278 234 L340 256 L278 278 L256 340 L234 278 L172 256 L234 234 Z"
              fill="#F4CE6A" {S16}/>
        <circle cx="326" cy="186" r="18" fill="#F294A8" {S14}/>
        <circle cx="186" cy="326" r="16" fill="#7CD494" {S14}/>
    """),
}
