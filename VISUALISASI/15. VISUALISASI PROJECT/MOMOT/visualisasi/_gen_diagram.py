# Generator diagram pengkabelan Momot (XIAO ESP32S3) -> SVG
import os, sys
from html import escape as E

OUT = sys.argv[1]
FONT = "'Segoe UI', Arial, sans-serif"

COL = {
    'BAT_MENTAH': '#9f1239', 'VBAT': '#ef4444', '3V3': '#f97316', 'GND': '#1f2937',
    'BAT_ADC': '#9333ea', 'I2S_BCLK': '#2563eb', 'I2S_WS': '#0891b2',
    'MIC_DATA': '#16a34a', 'AMP_DATA': '#65a30d', 'I2C_SDA': '#db2777',
    'I2C_SCL': '#7c3aed', 'LCD_DC': '#b45309', 'LCD_CS': '#0d9488',
    'LCD_CLK': '#4f46e5', 'LCD_DATA': '#c2410c', 'SPEAKER+': '#dc2626',
    'SPEAKER-': '#6b7280',
}
NC = '#9ca3af'

def svg_open(w, h, title, sub):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">',
         f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
         f'<text x="40" y="44" font-size="26" font-weight="700" fill="#111827">{E(title)}</text>']
    if sub:
        s.append(f'<text x="40" y="72" font-size="15" fill="#4b5563">{E(sub)}</text>')
    return s

def tag(x, y, net, w=118):
    c = COL.get(net, NC)
    label = net.replace('-', '−')
    return (f'<rect x="{x}" y="{y-11}" width="{w}" height="22" rx="11" fill="{c}"/>'
            f'<text x="{x+w/2}" y="{y+4.5}" font-size="12.5" font-weight="700" fill="#fff" text-anchor="middle">{E(label)}</text>')

# ---------------------------------------------------------------- harness
ROW, HDR, PAD, GAP, BW, TAGW = 30, 42, 8, 40, 300, 118

def harness(fname, title, sub, left, right, nets, legend=True):
    """left/right: list of blocks {code,name,pins:[(id,label,hint,nctext)]}
    nets: list of (netname, [ 'CODE.pin', ...])"""
    netof = {}
    for n, refs in nets:
        for r in refs:
            netof[r] = n
    y0 = 110
    pos = {}
    def lay(blocks, ystart):
        y = ystart
        for b in blocks:
            b['y'] = y
            b['h'] = HDR + len(b['pins']) * ROW + PAD
            for i, p in enumerate(b['pins']):
                pos[b['code'] + '.' + p[0]] = y + HDR + i * ROW + ROW / 2
            y += b['h'] + GAP
        return y - GAP
    yl = lay(left, y0)
    yr = lay(right, y0 + ROW / 2)
    LX = 40
    LP = LX + BW
    side = {}
    for b in left:
        for p in b['pins']: side[b['code'] + '.' + p[0]] = 'L'
    for b in right:
        for p in b['pins']: side[b['code'] + '.' + p[0]] = 'R'
    # lane ordering
    act = [(n, refs) for n, refs in nets if len(refs) >= 2]
    def key(item):
        n, refs = item
        fr = sum(1 for r in refs if side[r] == 'R') / len(refs)
        grp = 0 if fr == 0 else (2 if fr == 1 else 1)
        avg = sum(pos[r] for r in refs) / len(refs)
        return (grp, avg)
    act.sort(key=key)
    LANE = 26
    lane0 = LP + TAGW + 46
    lanex = {n: lane0 + i * LANE for i, (n, _) in enumerate(act)}
    laneEnd = lane0 + (len(act) - 1) * LANE if act else lane0
    RX = laneEnd + TAGW + 46
    W = RX + BW + 40
    H = int(max(yl, yr)) + (150 if legend else 60)
    s = svg_open(W, H, title, sub)

    def block(b, x, isleft):
        y = b['y']
        s.append(f'<rect x="{x}" y="{y}" width="{BW}" height="{b["h"]}" rx="10" fill="#f9fafb" stroke="#374151" stroke-width="1.6"/>')
        s.append(f'<path d="M{x} {y+10} a10 10 0 0 1 10 -10 h{BW-20} a10 10 0 0 1 10 10 v{HDR-10} h-{BW} z" fill="#1f2937"/>')
        s.append(f'<text x="{x+14}" y="{y+27}" font-size="16" font-weight="700" fill="#fff">{E(b["code"])}</text>')
        s.append(f'<text x="{x+62}" y="{y+27}" font-size="14" fill="#e5e7eb">{E(b["name"])}</text>')
        for i, p in enumerate(b['pins']):
            py = y + HDR + i * ROW + ROW / 2
            if i % 2 == 1:
                s.append(f'<rect x="{x+1}" y="{py-ROW/2}" width="{BW-2}" height="{ROW}" fill="#f1f5f9"/>')
            ref = b['code'] + '.' + p[0]
            n = netof.get(ref)
            c = COL.get(n, NC) if n else NC
            if isleft:
                s.append(f'<text x="{x+BW-14}" y="{py+5}" font-size="14.5" font-weight="700" fill="#111827" text-anchor="end">{E(p[1])}</text>')
                if p[2]: s.append(f'<text x="{x+12}" y="{py+5}" font-size="12.5" fill="#6b7280">{E(p[2])}</text>')
                s.append(f'<circle cx="{x+BW}" cy="{py}" r="5.5" fill="{c}" stroke="#fff" stroke-width="1.5"/>')
            else:
                s.append(f'<text x="{x+14}" y="{py+5}" font-size="14.5" font-weight="700" fill="#111827">{E(p[1])}</text>')
                if p[2]: s.append(f'<text x="{x+BW-12}" y="{py+5}" font-size="12.5" fill="#6b7280" text-anchor="end">{E(p[2])}</text>')
                s.append(f'<circle cx="{x}" cy="{py}" r="5.5" fill="{c}" stroke="#fff" stroke-width="1.5"/>')

    for b in left: block(b, LX, True)
    for b in right: block(b, RX, False)

    # lanes
    for n, refs in act:
        ys = [pos[r] for r in refs]
        x = lanex[n]
        s.append(f'<line x1="{x}" y1="{min(ys)}" x2="{x}" y2="{max(ys)}" stroke="{COL[n]}" stroke-width="3.6" stroke-linecap="round"/>')
    # horizontals with halo
    hz = []
    for n, refs in act:
        for r in refs:
            y = pos[r]
            if side[r] == 'L':
                hz.append((n, LP + 6, lanex[n], y, 'L'))
            else:
                hz.append((n, lanex[n], RX - 6, y, 'R'))
    for n, x1, x2, y, sd in hz:
        s.append(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#fff" stroke-width="10"/>')
        s.append(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{COL[n]}" stroke-width="3.6" stroke-linecap="round"/>')
    for n, x1, x2, y, sd in hz:
        if sd == 'L':
            s.append(tag(LP + 14, y, n))
            s.append(f'<circle cx="{x2}" cy="{y}" r="6" fill="{COL[n]}" stroke="#fff" stroke-width="1.5"/>')
        else:
            s.append(tag(RX - 14 - TAGW, y, n))
            s.append(f'<circle cx="{x1}" cy="{y}" r="6" fill="{COL[n]}" stroke="#fff" stroke-width="1.5"/>')
    # NC pins
    for blocks, isleft in ((left, True), (right, False)):
        for b in blocks:
            for p in b['pins']:
                ref = b['code'] + '.' + p[0]
                if ref in netof: continue
                y = pos[ref]
                txt = p[3] or 'tidak disambung'
                if isleft:
                    x = LP
                    s.append(f'<line x1="{x+6}" y1="{y}" x2="{x+24}" y2="{y}" stroke="{NC}" stroke-width="2.5" stroke-dasharray="3 3"/>')
                    s.append(f'<path d="M{x+24} {y-5} l10 10 M{x+34} {y-5} l-10 10" stroke="#dc2626" stroke-width="2.4"/>')
                    s.append(f'<text x="{x+42}" y="{y+4.5}" font-size="12.5" font-style="italic" fill="#6b7280">{E(txt)}</text>')
                else:
                    x = RX
                    s.append(f'<line x1="{x-6}" y1="{y}" x2="{x-24}" y2="{y}" stroke="{NC}" stroke-width="2.5" stroke-dasharray="3 3"/>')
                    s.append(f'<path d="M{x-24} {y-5} l-10 10 M{x-34} {y-5} l10 10" stroke="#dc2626" stroke-width="2.4"/>')
                    s.append(f'<text x="{x-42}" y="{y+4.5}" font-size="12.5" font-style="italic" fill="#6b7280" text-anchor="end">{E(txt)}</text>')
    if legend:
        ly = H - 100
        s.append(f'<rect x="40" y="{ly}" width="{W-80}" height="70" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>')
        lx = 64
        s.append(f'<line x1="{lx}" y1="{ly+26}" x2="{lx+40}" y2="{ly+26}" stroke="#2563eb" stroke-width="3.6"/><circle cx="{lx+40}" cy="{ly+26}" r="6" fill="#2563eb" stroke="#fff" stroke-width="1.5"/>')
        s.append(f'<text x="{lx+56}" y="{ly+31}" font-size="14" fill="#111827">Titik bulat = tersambung</text>')
        lx2 = lx + 300
        s.append(f'<line x1="{lx2}" y1="{ly+26}" x2="{lx2+44}" y2="{ly+26}" stroke="#16a34a" stroke-width="3.6"/><line x1="{lx2+22}" y1="{ly+12}" x2="{lx2+22}" y2="{ly+40}" stroke="#fff" stroke-width="10"/><line x1="{lx2+22}" y1="{ly+12}" x2="{lx2+22}" y2="{ly+40}" stroke="#2563eb" stroke-width="3.6"/>')
        s.append(f'<text x="{lx2+60}" y="{ly+31}" font-size="14" fill="#111827">Menyilang tanpa titik = TIDAK tersambung</text>')
        lx3 = lx2 + 420
        s.append(f'<path d="M{lx3} {ly+20} l12 12 M{lx3+12} {ly+20} l-12 12" stroke="#dc2626" stroke-width="2.4"/>')
        s.append(f'<text x="{lx3+22}" y="{ly+31}" font-size="14" fill="#111827">= kaki kosong</text>')
        s.append(f'<text x="64" y="{ly+56}" font-size="13" fill="#4b5563">Warna garis = warna kabel yang disarankan. Merah/oranye = daya (+), hitam = GND. Tiap net punya satu warna.</text>')
    s.append('</svg>')
    with open(os.path.join(OUT, fname), 'w', encoding='utf-8') as f:
        f.write('\n'.join(s))
    return W, H

def P(i, label, hint='', nc=None):
    return (i, label, hint, nc)

# ---------------------------------------------------------------- blocks
U1_full = dict(code='U1', name='XIAO ESP32S3', pins=[
    P('D0', 'D0 · GPIO1', 'kiri ke-1'), P('D1', 'D1 · GPIO2', 'kiri ke-2'),
    P('D2', 'D2 · GPIO3', 'kiri ke-3'), P('D3', 'D3 · GPIO4', 'kiri ke-4'),
    P('D9', 'D9 · GPIO8', 'kanan ke-5'), P('D4', 'D4 · GPIO5', 'kiri ke-5'),
    P('D5', 'D5 · GPIO6', 'kiri ke-6'), P('D6', 'D6 · GPIO43', 'kiri ke-7'),
    P('D7', 'D7 · GPIO44', 'kanan ke-7'), P('D8', 'D8 · GPIO7', 'kanan ke-6'),
    P('D10', 'D10 · GPIO9', 'kanan ke-4'), P('3V3', '3V3', 'kanan ke-3'),
    P('GND', 'GND', 'kanan ke-2'), P('5V', '5V', 'kanan ke-1', 'JANGAN disambung'),
    P('BAT+', 'pad BAT+', 'sisi bawah'), P('BAT-', 'pad BAT−', 'sisi bawah')])
BT1 = dict(code='BT1', name='LiPo 2000 mAh', pins=[P('+', '+ (merah)', 'sambung PALING AKHIR'), P('-', '− (hitam)', '')])
U2 = dict(code='U2', name='Pengisi IP2312', pins=[P('B+', 'B+', ''), P('B-', 'B−', ''),
          P('USB', 'USB-C', '', 'khusus charger'), P('OUT', 'OUT+/OUT−', 'kalau ada')])
SW1 = dict(code='SW1', name='Saklar geser SPDT', pins=[P('1', 'kaki 1', 'ujung'), P('2', 'kaki 2', 'TENGAH'), P('3', 'kaki 3', 'ujung lain')])
R1 = dict(code='R1', name='100 kΩ (atas)', pins=[P('1', 'kaki 1', ''), P('2', 'kaki 2', '')])
R2 = dict(code='R2', name='100 kΩ (bawah)', pins=[P('1', 'kaki 1', ''), P('2', 'kaki 2', '')])
C1 = dict(code='C1', name='100 nF "104"', pins=[P('1', 'kaki 1', ''), P('2', 'kaki 2', '')])
C2 = dict(code='C2', name='Elco 100 µF', pins=[P('+', '+ kaki panjang', 'di kaki VIN M3'), P('-', '− sisi bergaris', 'di kaki GND M3')])
M1 = dict(code='M1', name='Layar GC9A01', pins=[P('VCC', 'VCC'), P('GND', 'GND'), P('SCL', 'SCL', 'SPI clock'),
          P('SDA', 'SDA', 'SPI data'), P('DC', 'DC'), P('CS', 'CS'), P('RST', 'RST', 'ikat ke 3V3'), P('BL', 'BL', 'kalau ada')])
M2 = dict(code='M2', name='Mic INMP441', pins=[P('VDD', 'VDD'), P('GND', 'GND'), P('SCK', 'SCK'),
          P('WS', 'WS'), P('SD', 'SD'), P('LR', 'L/R', 'ke GND')])
M3 = dict(code='M3', name='Amp MAX98357A', pins=[P('VIN', 'VIN', '+ C2 di sini'), P('GND', 'GND', '− C2 di sini'),
          P('BCLK', 'BCLK'), P('LRC', 'LRC'), P('DIN', 'DIN'), P('GAIN', 'GAIN', '', 'kosong (9 dB)'),
          P('SD', 'SD', '', 'kosong (mono)'), P('SP+', 'Terminal +', 'speaker'), P('SP-', 'Terminal −', 'speaker')])
M4 = dict(code='M4', name='MPU-6050 GY-521', pins=[P('VCC', 'VCC'), P('GND', 'GND'), P('SCL', 'SCL'), P('SDA', 'SDA'),
          P('XDA', 'XDA'), P('XCL', 'XCL'), P('AD0', 'AD0', '', 'kosong (alamat 0x68)'), P('INT', 'INT')])
LS1 = dict(code='LS1', name='Speaker 4–8 Ω', pins=[P('+', '+ (merah)'), P('-', '−')])

import copy

NETS_FULL = [
    ('BAT_MENTAH', ['BT1.+', 'U2.B+', 'SW1.1']),
    ('VBAT', ['SW1.2', 'U1.BAT+', 'M3.VIN', 'C2.+', 'R1.1']),
    ('GND', ['BT1.-', 'U2.B-', 'U1.BAT-', 'U1.GND', 'R2.2', 'C1.2', 'C2.-', 'M1.GND', 'M2.GND', 'M2.LR', 'M3.GND', 'M4.GND']),
    ('3V3', ['U1.3V3', 'M1.VCC', 'M1.RST', 'M1.BL', 'M2.VDD', 'M4.VCC']),
    ('BAT_ADC', ['U1.D0', 'R1.2', 'R2.1', 'C1.1']),
    ('I2S_BCLK', ['U1.D1', 'M2.SCK', 'M3.BCLK']),
    ('I2S_WS', ['U1.D2', 'M2.WS', 'M3.LRC']),
    ('MIC_DATA', ['U1.D3', 'M2.SD']),
    ('AMP_DATA', ['U1.D9', 'M3.DIN']),
    ('I2C_SDA', ['U1.D4', 'M4.SDA']),
    ('I2C_SCL', ['U1.D5', 'M4.SCL']),
    ('LCD_DC', ['U1.D6', 'M1.DC']),
    ('LCD_CS', ['U1.D7', 'M1.CS']),
    ('LCD_CLK', ['U1.D8', 'M1.SCL']),
    ('LCD_DATA', ['U1.D10', 'M1.SDA']),
    ('SPEAKER+', ['M3.SP+', 'LS1.+']),
    ('SPEAKER-', ['M3.SP-', 'LS1.-']),
]

def sub_nets(blocks):
    have = set()
    for b in blocks:
        for p in b['pins']:
            have.add(b['code'] + '.' + p[0])
    out = []
    for n, refs in NETS_FULL:
        r = [x for x in refs if x in have]
        if r: out.append((n, r))
    return out

def C(b): return copy.deepcopy(b)

def only(b, ids, name=None):
    nb = C(b)
    nb['pins'] = [p for i in ids for p in b['pins'] if p[0] == i]
    if name: nb['name'] = name
    return nb

sizes = {}
# 00 peta lengkap
L = [C(U1_full), C(BT1), C(U2), C(SW1), C(R1), C(R2), C(C1)]
R = [C(M2), C(M3), C(LS1), C(C2), C(M4), C(M1)]
sizes['00_peta_lengkap.svg'] = harness('00_peta_lengkap.svg', 'Peta lengkap pengkabelan Momot (XIAO ESP32S3)',
    'Semua 17 titik sambung (net) dalam satu gambar. Di kenyataan, net VBAT / 3V3 / GND dikumpulkan di rel papan P1 (gambar 06).',
    L, R, sub_nets(L + R))

# 02 daya
L = [C(BT1), C(U2), C(SW1)]
R = [only(U1_full, ['BAT+', 'BAT-', 'GND', 'D0'], 'XIAO (daya + ADC)'), only(M3, ['VIN', 'GND'], 'Amp (daya)'), C(C2), C(R1), C(R2), C(C1)]
sizes['02_daya_baterai.svg'] = harness('02_daya_baterai.svg', 'Bagian daya: baterai, pengisi, saklar, pembagi tegangan',
    'BT1 → IP2312 & SW1 kaki 1 (selalu tersambung) · SW1 kaki 2 = VBAT · R1/R2 membagi dua tegangan baterai ke D0.',
    L, R, sub_nets(L + R))

RAIL = dict(code='P1', name='Rel papan bantu', pins=[P('VBAT', 'Rel VBAT', 'baris merah P1'), P('3V3', 'Rel 3V3', 'baris oranye P1'), P('GND', 'Rel GND', 'baris hitam P1')])
def rail_nets(blocks, extra_nets):
    # rel P1 dipakai sebagai pengganti U1 3V3/GND/BAT+ di gambar per modul
    nets = []
    for n, refs in NETS_FULL:
        r = [x for x in refs if any(x == b['code'] + '.' + p[0] for b in blocks for p in b['pins'])]
        if n in ('VBAT', '3V3', 'GND'):
            r = [x for x in r if not x.startswith('U1.')]
            if r and any(p[0] == n for p in blocks[0 if blocks[0]['code']=='P1' else 1]['pins']):
                pass
        if r: nets.append((n, r))
    out = []
    for n, r in nets:
        if n in ('VBAT', '3V3', 'GND'):
            for b in blocks:
                if b['code'] == 'P1' and any(p[0] == n for p in b['pins']):
                    r = ['P1.' + n] + r
        out.append((n, r))
    return out

# 03 layar
U1s = only(U1_full, ['D6', 'D7', 'D8', 'D10'], 'XIAO ESP32S3')
P1s = only(RAIL, ['3V3', 'GND'])
L = [U1s, P1s]; R = [C(M1)]
sizes['03_layar_M1.svg'] = harness('03_layar_M1.svg', 'M1 — Layar bulat GC9A01 (SPI)',
    'Label SCL/SDA di layar = SPI (clock & data), BUKAN I2C. RST & BL diikat ke 3V3. Tahap rakit 1.', L, R, rail_nets(L + R, None))

# 04 audio
U1s = only(U1_full, ['D1', 'D2', 'D3', 'D9'], 'XIAO ESP32S3')
P1s = only(RAIL, ['VBAT', '3V3', 'GND'])
L = [U1s, P1s]; R = [C(M2), C(M3), C(C2), C(LS1)]
nets = rail_nets(L + R, None)
sizes['04_audio_M2_M3.svg'] = harness('04_audio_M2_M3.svg', 'M2 Mic INMP441 + M3 Amp MAX98357A + Speaker',
    'BCLK & WS dipakai BERSAMA: kabel XIAO → M2, lalu kabel kedua dari kaki M2 yang sama → M3 (total BCLK < 15 cm). Tahap 2–3.', L, R, nets)

# 05 mpu
U1s = only(U1_full, ['D4', 'D5'], 'XIAO ESP32S3')
P1s = only(RAIL, ['3V3', 'GND'])
L = [U1s, P1s]; R = [C(M4)]
sizes['05_mpu_M4.svg'] = harness('05_mpu_M4.svg', 'M4 — MPU-6050 (modul GY-521, I2C)',
    'Hanya 4 kaki dipakai. AD0 dibiarkan kosong → alamat 0x68. Tahap rakit 4.', L, R, rail_nets(L + R, None))

# ---------------------------------------------------------------- 01 pinout XIAO
def pinout():
    W, H = 1320, 900
    s = svg_open(W, H, 'U1 — Pinout XIAO ESP32S3 dan tujuan setiap kaki',
                 'Dilihat dari ATAS, USB-C di atas. Warna label = warna net/kabel. Sambung sesuai tulisan di ujung label.')
    bx1, bx2, by1, by2 = 530, 790, 110, 490
    s.append(f'<rect x="{bx1}" y="{by1}" width="{bx2-bx1}" height="{by2-by1}" rx="16" fill="#1e293b" stroke="#0f172a" stroke-width="2"/>')
    s.append(f'<rect x="615" y="92" width="90" height="38" rx="9" fill="#9ca3af" stroke="#4b5563" stroke-width="2"/>')
    s.append(f'<rect x="628" y="104" width="64" height="14" rx="7" fill="#374151"/>')
    s.append(f'<text x="660" y="155" font-size="13" fill="#cbd5e1" text-anchor="middle">USB-C (upload &amp; Serial)</text>')
    s.append(f'<text x="660" y="468" font-size="16" font-weight="700" fill="#e2e8f0" text-anchor="middle">XIAO ESP32S3</text>')
    left = [('D0', 'GPIO1', 'BAT_ADC', 'titik ADC P1 (R1 · R2 · C1)'),
            ('D1', 'GPIO2', 'I2S_BCLK', 'M2 SCK  +  M3 BCLK'),
            ('D2', 'GPIO3', 'I2S_WS', 'M2 WS  +  M3 LRC'),
            ('D3', 'GPIO4', 'MIC_DATA', 'M2 SD'),
            ('D4', 'GPIO5', 'I2C_SDA', 'M4 SDA'),
            ('D5', 'GPIO6', 'I2C_SCL', 'M4 SCL'),
            ('D6', 'GPIO43', 'LCD_DC', 'M1 DC')]
    right = [('5V', '', None, 'TIDAK disambung (langsung USB-C)'),
             ('GND', '', 'GND', 'rel GND papan P1'),
             ('3V3', '', '3V3', 'rel 3V3 papan P1'),
             ('D10', 'GPIO9', 'LCD_DATA', 'M1 SDA'),
             ('D9', 'GPIO8', 'AMP_DATA', 'M3 DIN'),
             ('D8', 'GPIO7', 'LCD_CLK', 'M1 SCL'),
             ('D7', 'GPIO44', 'LCD_CS', 'M1 CS')]
    for i, (pn, g, net, dest) in enumerate(left):
        y = 190 + i * 42
        c = COL[net]
        s.append(f'<line x1="{bx1}" y1="{y}" x2="470" y2="{y}" stroke="{c}" stroke-width="4"/>')
        s.append(f'<circle cx="{bx1}" cy="{y}" r="12" fill="#d4a017" stroke="#92400e" stroke-width="1.5"/><circle cx="{bx1}" cy="{y}" r="5" fill="#1e293b"/>')
        s.append(f'<text x="{bx1+20}" y="{y+5}" font-size="15" font-weight="700" fill="#fff">{pn}</text>')
        if g: s.append(f'<text x="{bx1+52}" y="{y+5}" font-size="12" fill="#94a3b8">{g}</text>')
        s.append(tag(352, y, net))
        s.append(f'<text x="340" y="{y+5}" font-size="15" fill="#111827" text-anchor="end">{E(dest)}</text>')
    for i, (pn, g, net, dest) in enumerate(right):
        y = 190 + i * 42
        c = COL[net] if net else NC
        if net:
            s.append(f'<line x1="{bx2}" y1="{y}" x2="850" y2="{y}" stroke="{c}" stroke-width="4"/>')
            s.append(tag(850, y, net))
            s.append(f'<text x="980" y="{y+5}" font-size="15" fill="#111827">{E(dest)}</text>')
        else:
            s.append(f'<line x1="{bx2}" y1="{y}" x2="826" y2="{y}" stroke="{NC}" stroke-width="3" stroke-dasharray="4 3"/>')
            s.append(f'<path d="M826 {y-7} l14 14 M840 {y-7} l-14 14" stroke="#dc2626" stroke-width="3"/>')
            s.append(f'<text x="852" y="{y+5}" font-size="15" font-weight="700" fill="#dc2626">{E(dest)}</text>')
        s.append(f'<circle cx="{bx2}" cy="{y}" r="12" fill="#d4a017" stroke="#92400e" stroke-width="1.5"/><circle cx="{bx2}" cy="{y}" r="5" fill="#1e293b"/>')
        tx = bx2 - 20
        if g:
            s.append(f'<text x="{tx}" y="{y+5}" font-size="15" font-weight="700" fill="#fff" text-anchor="end">{pn}</text>')
            s.append(f'<text x="{tx-34 if len(pn)<3 else tx-42}" y="{y+5}" font-size="12" fill="#94a3b8" text-anchor="end">{g}</text>')
        else:
            s.append(f'<text x="{tx}" y="{y+5}" font-size="15" font-weight="700" fill="#fff" text-anchor="end">{pn}</text>')
    s.append(f'<text x="350" y="508" font-size="13" fill="#6b7280">← sisi kiri: D0 (atas) … D6 (bawah)</text>')
    s.append(f'<text x="850" y="508" font-size="13" fill="#6b7280">sisi kanan: 5V (atas) … D7 (bawah) →</text>')

    # bottom view
    s.append(f'<text x="40" y="566" font-size="20" font-weight="700" fill="#111827">Sisi BAWAH XIAO — pad baterai</text>')
    s.append(f'<text x="40" y="590" font-size="14" fill="#4b5563">Board dibalik. Pad ada dekat USB-C, bertanda + dan − di PCB. Selalu baca tanda di PCB-nya sendiri.</text>')
    s.append(f'<rect x="{bx1}" y="620" width="260" height="250" rx="16" fill="#1e293b" stroke="#0f172a" stroke-width="2"/>')
    s.append(f'<rect x="615" y="602" width="90" height="38" rx="9" fill="#9ca3af" stroke="#4b5563" stroke-width="2"/>')
    s.append(f'<text x="660" y="670" font-size="13" fill="#cbd5e1" text-anchor="middle">USB-C</text>')
    for (px, lab, net, dest, ox) in ((590, '+', 'VBAT', 'rel VBAT papan P1 (dari SW1 kaki 2)', 'L'),
                                     (690, '−', 'GND', 'rel GND papan P1', 'R')):
        s.append(f'<rect x="{px}" y="690" width="40" height="30" rx="4" fill="#d4a017" stroke="#92400e" stroke-width="1.5"/>')
        s.append(f'<text x="{px+20}" y="745" font-size="18" font-weight="700" fill="#fff" text-anchor="middle">{lab}</text>')
        c = COL[net]
        if ox == 'L':
            s.append(f'<path d="M{px} 705 H470" stroke="{c}" stroke-width="4" fill="none"/>')
            s.append(tag(352, 705, net))
            s.append(f'<text x="340" y="710" font-size="15" fill="#111827" text-anchor="end">pad BAT+ → {E(dest)}</text>')
        else:
            s.append(f'<path d="M{px+40} 705 H850" stroke="{c}" stroke-width="4" fill="none"/>')
            s.append(tag(850, 705, net))
            s.append(f'<text x="980" y="710" font-size="15" fill="#111827">pad BAT− → {E(dest)}</text>')
    s.append(f'<text x="660" y="800" font-size="12.5" fill="#cbd5e1" text-anchor="middle">tinning ±330 °C, 1–2 detik</text>')
    s.append(f'<text x="660" y="820" font-size="12.5" fill="#cbd5e1" text-anchor="middle">kabel 26–28 AWG, tahan lem panas</text>')
    notes = ['Tombol B (bawaan) = tombol bicara · R = reset',
             'Upload gagal: tahan B, tekan R, lepas B',
             'Antena U.FL wajib dipasang (WiFi)',
             'Cek multimeter: BAT+ ↔ BAT− TIDAK bunyi']
    for i, t in enumerate(notes):
        s.append(f'<text x="852" y="{770+i*24}" font-size="14" fill="#374151">• {E(t)}</text>')
    s.append(f'<rect x="40" y="760" width="440" height="96" rx="10" fill="#fef2f2" stroke="#fca5a5"/>')
    s.append(f'<text x="58" y="788" font-size="15" font-weight="700" fill="#b91c1c">⚠ Jangan pakai pin 5V untuk baterai</text>')
    s.append(f'<text x="58" y="812" font-size="13.5" fill="#7f1d1d">Pin 5V tersambung langsung ke USB-C. Baterai di sana</text>')
    s.append(f'<text x="58" y="832" font-size="13.5" fill="#7f1d1d">= 5 V laptop masuk ke baterai tanpa pengaturan.</text>')
    s.append('</svg>')
    open(os.path.join(OUT, '01_pinout_xiao.svg'), 'w', encoding='utf-8').write('\n'.join(s))
    return W, H
sizes['01_pinout_xiao.svg'] = pinout()

# ---------------------------------------------------------------- 06 perfboard
def perfboard():
    W, H = 1340, 760
    s = svg_open(W, H, 'P1 — Papan bantu (PCB lubang) dilihat dari ATAS',
                 'Rel = kawat timah di sisi BAWAH. Angka bulat = lubang tempat kabel masuk (lihat daftar di kanan).')
    bx, by, pit, cols, rows = 170, 110, 32, 18, 12
    def hp(c, r): return (bx + 22 + c * pit, by + 22 + r * pit)
    s.append(f'<rect x="{bx}" y="{by}" width="{cols*pit+12}" height="{rows*pit+12}" rx="8" fill="#14532d" stroke="#052e16" stroke-width="2"/>')
    rails = [('VBAT', 1, 1, 16, 'Rel VBAT'), ('GND', 7, 1, 16, 'Rel GND'), ('3V3', 10, 1, 16, 'Rel 3V3'), ('BAT_ADC', 4, 12, 15, 'Titik ADC')]
    for net, r, c1, c2, lab in rails:
        x1, y = hp(c1, r); x2, _ = hp(c2, r)
        col = COL[net]
        s.append(f'<rect x="{x1-12}" y="{y-11}" width="{x2-x1+24}" height="22" rx="11" fill="{col}" opacity="0.55"/>')
        s.append(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#e5e7eb" stroke-width="4"/>')
        if net != 'BAT_ADC':
            s.append(f'<text x="{bx-12}" y="{y+5}" font-size="15" font-weight="700" fill="{col}" text-anchor="end">{lab}</text>')
    for c in range(cols):
        for r in range(rows):
            x, y = hp(c, r)
            s.append(f'<circle cx="{x}" cy="{y}" r="5.5" fill="#d4a017"/><circle cx="{x}" cy="{y}" r="2.6" fill="#052e16"/>')
    x, y = hp(13, 4)
    s.append(f'<rect x="{x-6}" y="{y-34}" width="76" height="20" rx="4" fill="#9333ea"/>')
    s.append(f'<text x="{x+32}" y="{y-19}" font-size="13" font-weight="700" fill="#fff" text-anchor="middle">Titik ADC</text>')
    # components
    def resistor(c, r1, r2, label):
        x, ya = hp(c, r1); _, yb = hp(c, r2)
        s.append(f'<line x1="{x}" y1="{ya}" x2="{x}" y2="{yb}" stroke="#d1d5db" stroke-width="2.5"/>')
        ym = (ya + yb) / 2
        s.append(f'<rect x="{x-8}" y="{ym-24}" width="16" height="48" rx="7" fill="#93c5fd" stroke="#1e3a8a"/>')
        for k, bc in enumerate(['#92400e', '#111', '#111', '#ea580c', '#92400e']):
            s.append(f'<rect x="{x-8}" y="{ym-18+k*8}" width="16" height="4" fill="{bc}"/>')
        return x, ym
    x, ym = resistor(12, 1, 4, 'R1')
    s.append(f'<text x="{x-14}" y="{ym+5}" font-size="14" font-weight="700" fill="#fff" text-anchor="end">R1</text>')
    x, ym = resistor(14, 4, 7, 'R2')
    s.append(f'<text x="{x-14}" y="{ym+5}" font-size="14" font-weight="700" fill="#fff" text-anchor="end">R2</text>')
    x, ya = hp(15, 4); _, yb = hp(15, 7)
    s.append(f'<line x1="{x}" y1="{ya}" x2="{x}" y2="{yb}" stroke="#d1d5db" stroke-width="2.5"/>')
    ym = (ya + yb) / 2
    s.append(f'<ellipse cx="{x}" cy="{ym}" rx="12" ry="15" fill="#f59e0b" stroke="#92400e"/>')
    s.append(f'<text x="{x}" y="{ym+4}" font-size="9" font-weight="700" fill="#451a03" text-anchor="middle">104</text>')
    s.append(f'<text x="{x+18}" y="{ym+5}" font-size="14" font-weight="700" fill="#fff">C1</text>')
    # badges
    wires = [  # (no, col, row, net, text)
        (1, 2, 1, 'VBAT', 'SW1 kaki 2 (tengah)'),
        (2, 4, 1, 'VBAT', 'U1 pad BAT+ (bawah XIAO)'),
        (3, 6, 1, 'VBAT', 'M3 VIN (+ C2 di kaki M3)'),
        (4, 13, 4, 'BAT_ADC', 'U1 D0 (GPIO1)'),
        (5, 1, 7, 'GND', 'U2 B−'),
        (6, 2, 7, 'GND', 'U1 pad BAT− (bawah XIAO)'),
        (7, 3, 7, 'GND', 'U1 pin GND'),
        (8, 4, 7, 'GND', 'M1 GND (layar)'),
        (9, 5, 7, 'GND', 'M2 GND (mic)'),
        (10, 6, 7, 'GND', 'M2 L/R (mic)'),
        (11, 7, 7, 'GND', 'M3 GND (+ C2 − di kaki M3)'),
        (12, 8, 7, 'GND', 'M4 GND (MPU)'),
        (13, 1, 10, '3V3', 'U1 pin 3V3'),
        (14, 3, 10, '3V3', 'M1 VCC (layar)'),
        (15, 5, 10, '3V3', 'M1 RST (layar)'),
        (16, 7, 10, '3V3', 'M1 BL (layar, kalau ada)'),
        (17, 9, 10, '3V3', 'M2 VDD (mic)'),
        (18, 11, 10, '3V3', 'M4 VCC (MPU)'),
    ]
    for no, c, r, net, t in wires:
        x, y = hp(c, r)
        s.append(f'<circle cx="{x}" cy="{y}" r="12" fill="#fff" stroke="{COL[net]}" stroke-width="3"/>')
        s.append(f'<text x="{x}" y="{y+4.5}" font-size="12" font-weight="700" fill="#111827" text-anchor="middle">{no}</text>')
    # notes below board
    ny = by + rows * pit + 46
    notes = ['R1: kaki 1 di Rel VBAT, kaki 2 di Titik ADC  ·  R2 & C1: Titik ADC → Rel GND',
             'Tiga rel dan Titik ADC TIDAK boleh bersentuhan (cek multimeter: tidak bunyi).',
             'C2 (elco) tidak di P1: solder langsung di kaki VIN (+) dan GND (−) modul M3.',
             'Sinyal D1–D10 tidak lewat P1: kabel langsung XIAO → modul.']
    for i, t in enumerate(notes):
        s.append(f'<text x="{bx}" y="{ny+i*24}" font-size="14.5" fill="#374151">• {E(t)}</text>')
    # legend list
    lx, ly = 820, 112
    s.append(f'<text x="{lx}" y="{ly}" font-size="17" font-weight="700" fill="#111827">Kabel yang masuk ke P1</text>')
    y = ly + 14
    cur = None
    for no, c, r, net, t in wires:
        if net != cur:
            cur = net
            y += 30
            s.append(tag(lx, y - 4, net))
            y += 8
        y += 24
        s.append(f'<circle cx="{lx+14}" cy="{y-5}" r="10" fill="#fff" stroke="{COL[net]}" stroke-width="3"/>')
        s.append(f'<text x="{lx+14}" y="{y-1}" font-size="11" font-weight="700" fill="#111827" text-anchor="middle">{no}</text>')
        s.append(f'<line x1="{lx+32}" y1="{y-5}" x2="{lx+64}" y2="{y-5}" stroke="{COL[net]}" stroke-width="4"/>')
        s.append(f'<text x="{lx+74}" y="{y}" font-size="14.5" fill="#111827">{E(t)}</text>')
    s.append('</svg>')
    open(os.path.join(OUT, '06_papan_P1.svg'), 'w', encoding='utf-8').write('\n'.join(s))
    return W, H
sizes['06_papan_P1.svg'] = perfboard()

for k, v in sorted(sizes.items()):
    print(k, int(v[0]), int(v[1]))
