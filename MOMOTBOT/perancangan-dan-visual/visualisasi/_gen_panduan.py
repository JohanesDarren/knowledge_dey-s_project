# Generator "Panduan Rakit Momot": gambar komponen + langkah pengkabelan + HTML
# Jalankan: python _gen_panduan.py   (dari folder visualisasi)
import os, json
from html import escape as E

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'panduan')
os.makedirs(OUT, exist_ok=True)
FONT = "'Segoe UI', Arial, sans-serif"

# warna kabel (saran) per net
WC = {
    'BAT_MENTAH': ('#991b1b', 'merah tua'), 'VBAT': ('#ef4444', 'merah'),
    '3V3': ('#f97316', 'oranye'), 'GND': ('#111827', 'hitam'),
    'BAT_ADC': ('#9333ea', 'ungu'), 'I2S_BCLK': ('#2563eb', 'biru'),
    'I2S_WS': ('#06b6d4', 'biru muda'), 'MIC_DATA': ('#16a34a', 'hijau'),
    'AMP_DATA': ('#84cc16', 'hijau muda'), 'I2C_SDA': ('#ec4899', 'pink'),
    'I2C_SCL': ('#7c3aed', 'ungu tua'), 'LCD_DC': ('#92400e', 'coklat'),
    'LCD_CS': ('#0d9488', 'tosca'), 'LCD_CLK': ('#2563eb', 'biru'),
    'LCD_DATA': ('#eab308', 'kuning'), 'SPEAKER+': ('#ef4444', 'merah'),
    'SPEAKER-': ('#6b7280', 'abu-abu'),
}
GOLD, GOLD2 = '#e0b12a', '#8a5a00'

def T(x, y, t, size=14, fill='#111827', anchor='start', weight='400', extra=''):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}" {extra}>{E(str(t))}</text>')

def pad(x, y, sq=True):
    if sq:
        return (f'<rect x="{x-7}" y="{y-7}" width="14" height="14" rx="2" fill="{GOLD}" stroke="{GOLD2}"/>'
                f'<circle cx="{x}" cy="{y}" r="3.2" fill="#1f2937"/>')
    return f'<circle cx="{x}" cy="{y}" r="8" fill="{GOLD}" stroke="{GOLD2}"/><circle cx="{x}" cy="{y}" r="3.4" fill="#1f2937"/>'

# ------------------------------------------------------------ komponen
# setiap fungsi -> (svg, anchors{nama: (x, y, dx, dy)}, (w, h))

def xiao(x, y, bottom=False):
    W, H = 200, 290
    s = [f'<rect x="{x}" y="{y}" width="{W}" height="{H}" rx="14" fill="#1e293b" stroke="#0b1220" stroke-width="2"/>',
         f'<rect x="{x+58}" y="{y-16}" width="84" height="34" rx="9" fill="#a3a3a3" stroke="#525252" stroke-width="2"/>',
         f'<rect x="{x+72}" y="{y-6}" width="56" height="13" rx="6" fill="#404040"/>']
    L = ['D0', 'D1', 'D2', 'D3', 'D4', 'D5', 'D6']
    R = ['5V', 'GND', '3V3', 'D10', 'D9', 'D8', 'D7']
    if bottom:
        L, R = R, L
    a = {}
    for i in range(7):
        py = y + 72 + i * 30
        for side, names in (('L', L), ('R', R)):
            px = x if side == 'L' else x + W
            n = names[i]
            s.append(pad(px, py, sq=False))
            if side == 'L':
                s.append(T(px + 16, py + 5, n, 14, '#fff', weight='700'))
                a[n] = (px, py, -1, 0)
            else:
                s.append(T(px - 16, py + 5, n, 14, '#fff', 'end', '700'))
                a[n] = (px, py, 1, 0)
    if not bottom:
        s.append(f'<rect x="{x+62}" y="{y+70}" width="76" height="130" rx="5" fill="#cbd5e1" stroke="#94a3b8"/>')
        s.append(T(x + 100, y + 128, 'ESP32', 12, '#334155', 'middle', '700'))
        s.append(T(x + 100, y + 144, '-S3', 12, '#334155', 'middle', '700'))
        s.append(f'<circle cx="{x+124}" cy="{y+86}" r="6" fill="#facc15" stroke="#a16207"/>')
        s.append(T(x + 100, y + 230, 'U.FL ↑ antena', 10.5, '#94a3b8', 'middle'))
        s.append(T(x + 100, y + 274, 'XIAO ESP32S3 (atas)', 12, '#e2e8f0', 'middle', '700'))
    else:
        for n, px, lab in (('BAT+', x + 72, '+'), ('BAT-', x + 128, '−')):
            s.append(f'<rect x="{px-16}" y="{y+34}" width="32" height="22" rx="3" fill="{GOLD}" stroke="{GOLD2}"/>')
            s.append(T(px, y + 76, lab, 18, '#fff', 'middle', '700'))
            a[n] = (px, y + 45, 0, -1)
        s.append(T(x + 100, y + 150, 'pad BAT', 12, '#cbd5e1', 'middle'))
        s.append(T(x + 100, y + 166, 'dekat USB-C', 12, '#cbd5e1', 'middle'))
        s.append(T(x + 100, y + 274, 'XIAO dilihat dari BAWAH', 12, '#e2e8f0', 'middle', '700'))
    return '\n'.join(s), a, (W, H)

def gc9a01(x, y):
    pins = ['GND', 'VCC', 'SCL', 'SDA', 'RST', 'DC', 'CS', 'BL']
    s = [f'<rect x="{x}" y="{y}" width="240" height="70" rx="8" fill="#1e40af" stroke="#172554" stroke-width="2"/>',
         f'<circle cx="{x+120}" cy="{y+180}" r="118" fill="#1e40af" stroke="#172554" stroke-width="2"/>',
         f'<circle cx="{x+120}" cy="{y+180}" r="100" fill="#0b1020" stroke="#334155" stroke-width="3"/>',
         f'<circle cx="{x+90}" cy="{y+145}" r="30" fill="#ffffff" opacity="0.06"/>',
         T(x + 120, y + 178, 'layar bulat', 15, '#64748b', 'middle'),
         T(x + 120, y + 198, 'GC9A01 1,28"', 13, '#64748b', 'middle')]
    a = {}
    for i, n in enumerate(pins):
        px = x + 29 + i * 26
        s.append(pad(px, y + 18))
        s.append(T(px, y + 46, n, 11, '#fff', 'middle', '700'))
        a[n] = (px, y + 18, 0, -1)
    return '\n'.join(s), a, (240, 300)

def inmp441(x, y):
    s = [f'<circle cx="{x+85}" cy="{y+85}" r="85" fill="#1e3a8a" stroke="#172554" stroke-width="2"/>',
         f'<rect x="{x+62}" y="{y+66}" width="46" height="36" rx="4" fill="#d4d4d8" stroke="#71717a"/>',
         f'<circle cx="{x+85}" cy="{y+84}" r="4" fill="#3f3f46"/>',
         T(x + 85, y + 120, 'INMP441', 11, '#cbd5e1', 'middle', '700'),
         T(x + 85, y + 136, 'lubang mic', 10, '#94a3b8', 'middle')]
    a = {}
    for i, n in enumerate(['L/R', 'WS', 'SCK']):
        py = y + 50 + i * 35
        s.append(pad(x + 22, py)); s.append(T(x + 36, py + 4, n, 11.5, '#fff', weight='700'))
        a[n] = (x + 22, py, -1, 0)
    for i, n in enumerate(['SD', 'VDD', 'GND']):
        py = y + 50 + i * 35
        s.append(pad(x + 148, py)); s.append(T(x + 134, py + 4, n, 11.5, '#fff', 'end', '700'))
        a[n] = (x + 148, py, 1, 0)
    return '\n'.join(s), a, (170, 170)

def max98357(x, y):
    pins = ['LRC', 'BCLK', 'DIN', 'GAIN', 'SD', 'GND', 'Vin']
    s = [f'<rect x="{x}" y="{y}" width="240" height="150" rx="10" fill="#312e81" stroke="#1e1b4b" stroke-width="2"/>',
         f'<rect x="{x+95}" y="{y+58}" width="40" height="40" rx="3" fill="#111827"/>',
         T(x + 115, y + 113, 'MAX98357A', 11, '#c7d2fe', 'middle', '700'),
         f'<rect x="{x+70}" y="{y+125}" width="100" height="48" rx="4" fill="#15803d" stroke="#14532d" stroke-width="2"/>']
    a = {}
    for i, n in enumerate(pins):
        px = x + 30 + i * 30
        s.append(pad(px, y + 18))
        s.append(T(px, y + 44, n, 11, '#fff', 'middle', '700'))
        a[n] = (px, y + 18, 0, -1)
    for n, px, lab in (('SP+', x + 95, '+'), ('SP-', x + 145, '−')):
        s.append(f'<circle cx="{px}" cy="{y+152}" r="11" fill="#d4d4d8" stroke="#52525b"/>')
        s.append(f'<line x1="{px-6}" y1="{y+152}" x2="{px+6}" y2="{y+152}" stroke="#52525b" stroke-width="2.5"/>')
        s.append(T(px, y + 194, lab, 17, '#111827', 'middle', '700'))
        a[n] = (px, y + 165, 0, 1)
    return '\n'.join(s), a, (240, 200)

def gy521(x, y):
    pins = ['VCC', 'GND', 'SCL', 'SDA', 'XDA', 'XCL', 'AD0', 'INT']
    s = [f'<rect x="{x}" y="{y}" width="220" height="150" rx="8" fill="#1d4ed8" stroke="#172554" stroke-width="2"/>',
         f'<rect x="{x+85}" y="{y+70}" width="46" height="46" rx="3" fill="#111827"/>',
         T(x + 108, y + 132, 'MPU-6050', 11, '#dbeafe', 'middle', '700'),
         f'<circle cx="{x+18}" cy="{y+130}" r="8" fill="#fff" stroke="#93c5fd"/>',
         f'<circle cx="{x+202}" cy="{y+130}" r="8" fill="#fff" stroke="#93c5fd"/>',
         T(x + 30, y + 80, 'GY-521', 12, '#dbeafe', weight='700')]
    a = {}
    for i, n in enumerate(pins):
        px = x + 22.5 + i * 25
        s.append(pad(px, y + 18))
        s.append(T(px, y + 44, n, 10.5, '#fff', 'middle', '700'))
        a[n] = (px, y + 18, 0, -1)
    return '\n'.join(s), a, (220, 150)

def ip2312(x, y):
    s = [f'<rect x="{x}" y="{y}" width="180" height="100" rx="8" fill="#0f766e" stroke="#134e4a" stroke-width="2"/>',
         f'<rect x="{x-14}" y="{y+30}" width="34" height="40" rx="7" fill="#a3a3a3" stroke="#525252" stroke-width="2"/>',
         T(x + 3, y + 90, 'USB-C', 10.5, '#ccfbf1', 'middle'),
         f'<rect x="{x+66}" y="{y+34}" width="34" height="34" rx="3" fill="#111827"/>',
         T(x + 83, y + 84, 'IP2312', 11, '#ccfbf1', 'middle', '700'),
         f'<circle cx="{x+50}" cy="{y+18}" r="4" fill="#f87171"/><circle cx="{x+64}" cy="{y+18}" r="4" fill="#60a5fa"/>',
         T(x + 90, y + 22, 'LED', 10, '#ccfbf1')]
    a = {}
    for n, py, lab in (('B+', y + 32, 'B+'), ('B-', y + 70, 'B−')):
        s.append(f'<rect x="{x+146}" y="{py-10}" width="26" height="20" rx="3" fill="{GOLD}" stroke="{GOLD2}"/>')
        s.append(T(x + 140, py + 5, lab, 13, '#fff', 'end', '700'))
        a[n] = (x + 172, py, 1, 0)
    return '\n'.join(s), a, (180, 100)

def lipo(x, y):
    s = [f'<rect x="{x}" y="{y}" width="230" height="120" rx="10" fill="#d4d4d8" stroke="#71717a" stroke-width="2"/>',
         f'<rect x="{x+200}" y="{y+6}" width="26" height="108" rx="4" fill="#fde047" stroke="#ca8a04"/>',
         T(x + 213, y + 64, 'BMS', 10, '#713f12', 'middle', '700', f'transform="rotate(-90 {x+213} {y+60})"'),
         T(x + 100, y + 52, 'LiPo 3,7 V', 16, '#27272a', 'middle', '700'),
         T(x + 100, y + 74, '2000 mAh', 14, '#3f3f46', 'middle'),
         f'<path d="M{x+226} {y+46} C{x+260} {y+46} {x+262} {y+40} {x+300} {y+40}" stroke="#dc2626" stroke-width="6" fill="none"/>',
         f'<path d="M{x+226} {y+74} C{x+260} {y+74} {x+262} {y+80} {x+300} {y+80}" stroke="#111827" stroke-width="6" fill="none"/>',
         T(x + 304, y + 33, '+ merah', 12, '#dc2626', weight='700'),
         T(x + 304, y + 100, '− hitam', 12, '#111827', weight='700')]
    a = {'+': (x + 300, y + 40, 1, 0), '-': (x + 300, y + 80, 1, 0)}
    return '\n'.join(s), a, (300, 120)

def spdt(x, y):
    s = [f'<rect x="{x+38}" y="{y-16}" width="22" height="20" rx="3" fill="#9ca3af" stroke="#4b5563"/>',
         f'<rect x="{x}" y="{y}" width="120" height="44" rx="5" fill="#27272a" stroke="#09090b" stroke-width="2"/>',
         T(x + 60, y + 28, 'ON ◄  ► OFF', 11, '#d4d4d8', 'middle')]
    a = {}
    for i, (n, lab) in enumerate((('1', '1'), ('2', '2'), ('3', '3'))):
        px = x + 25 + i * 35
        s.append(f'<rect x="{px-3}" y="{y+44}" width="6" height="40" fill="#d4d4d8" stroke="#71717a"/>')
        s.append(T(px + 12, y + 70, lab, 12, '#111827', 'start', '700'))
        a[n] = (px, y + 84, 0, 1)
    return '\n'.join(s), a, (120, 105)

def resistor(x, y, w=170, label=''):
    s = [f'<line x1="{x}" y1="{y}" x2="{x+w}" y2="{y}" stroke="#a1a1aa" stroke-width="3"/>',
         f'<rect x="{x+w/2-42}" y="{y-13}" width="84" height="26" rx="11" fill="#7fb2e5" stroke="#1e3a8a"/>']
    for k, c in enumerate(['#7c2d12', '#111', '#111', '#ea580c']):
        s.append(f'<rect x="{x+w/2-30+k*12}" y="{y-13}" width="6" height="26" fill="{c}"/>')
    s.append(f'<rect x="{x+w/2+24}" y="{y-13}" width="6" height="26" fill="#7c2d12"/>')
    if label: s.append(T(x + w / 2, y - 20, label, 13, '#111827', 'middle', '700'))
    a = {'1': (x, y, -1, 0), '2': (x + w, y, 1, 0)}
    return '\n'.join(s), a, (w, 30)

def ceramic(x, y):
    s = [f'<line x1="{x+30}" y1="{y+40}" x2="{x+30}" y2="{y+110}" stroke="#a1a1aa" stroke-width="3"/>',
         f'<line x1="{x+56}" y1="{y+40}" x2="{x+56}" y2="{y+110}" stroke="#a1a1aa" stroke-width="3"/>',
         f'<ellipse cx="{x+43}" cy="{y+30}" rx="34" ry="28" fill="#f59e0b" stroke="#92400e" stroke-width="2"/>',
         T(x + 43, y + 36, '104', 16, '#451a03', 'middle', '700')]
    a = {'1': (x + 30, y + 110, 0, 1), '2': (x + 56, y + 110, 0, 1)}
    return '\n'.join(s), a, (86, 110)

def elco(x, y):
    s = [f'<line x1="{x+18}" y1="{y+92}" x2="{x+18}" y2="{y+160}" stroke="#a1a1aa" stroke-width="3"/>',
         f'<line x1="{x+46}" y1="{y+92}" x2="{x+46}" y2="{y+138}" stroke="#a1a1aa" stroke-width="3"/>',
         f'<rect x="{x}" y="{y}" width="64" height="94" rx="10" fill="#1e3a8a" stroke="#0b1a4a" stroke-width="2"/>',
         f'<rect x="{x+42}" y="{y}" width="18" height="94" fill="#cbd5e1"/>',
         T(x + 51, y + 30, '−', 15, '#1e3a8a', 'middle', '700'), T(x + 51, y + 56, '−', 15, '#1e3a8a', 'middle', '700'),
         T(x + 51, y + 82, '−', 15, '#1e3a8a', 'middle', '700'),
         T(x + 20, y + 44, '100', 11, '#dbeafe', 'middle', '700'), T(x + 20, y + 58, 'µF', 11, '#dbeafe', 'middle', '700'),
         T(x + 6, y + 178, '+ panjang', 11.5, '#111827', weight='700'),
         T(x + 54, y + 154, '− pendek', 11.5, '#111827', weight='700')]
    a = {'+': (x + 18, y + 160, 0, 1), '-': (x + 46, y + 138, 0, 1)}
    return '\n'.join(s), a, (110, 185)

def speaker(x, y):
    s = [f'<circle cx="{x+80}" cy="{y+80}" r="80" fill="#3f3f46" stroke="#18181b" stroke-width="3"/>',
         f'<circle cx="{x+80}" cy="{y+80}" r="64" fill="#52525b"/>',
         f'<circle cx="{x+80}" cy="{y+80}" r="44" fill="#71717a"/>',
         f'<circle cx="{x+80}" cy="{y+80}" r="20" fill="#27272a"/>',
         T(x + 80, y + 85, '4–8 Ω', 11, '#e4e4e7', 'middle', '700')]
    a = {}
    for n, px, lab in (('+', x + 55, '+'), ('-', x + 105, '−')):
        s.append(f'<rect x="{px-8}" y="{y+150}" width="16" height="22" rx="2" fill="{GOLD}" stroke="{GOLD2}"/>')
        s.append(T(px, y + 194, lab, 17, '#111827', 'middle', '700'))
        a[n] = (px, y + 168, 0, 1)
    return '\n'.join(s), a, (160, 200)

def perf(x, y, cols, rows, rails, pitch=28, extra=None):
    """rails: list of (net, row, c1, c2, label)"""
    W, H = cols * pitch + 16, rows * pitch + 16
    s = [f'<rect x="{x}" y="{y}" width="{W}" height="{H}" rx="8" fill="#166534" stroke="#052e16" stroke-width="2"/>']
    hp = lambda c, r: (x + 8 + pitch / 2 + c * pitch, y + 8 + pitch / 2 + r * pitch)
    a = {}
    for net, r, c1, c2, lab in rails:
        (x1, yy), (x2, _) = hp(c1, r), hp(c2, r)
        col = WC[net][0]
        s.append(f'<rect x="{x1-12}" y="{yy-12}" width="{x2-x1+24}" height="24" rx="12" fill="{col}" opacity="0.75"/>')
        s.append(f'<line x1="{x1}" y1="{yy}" x2="{x2}" y2="{yy}" stroke="#e5e7eb" stroke-width="4"/>')
        if lab:
            lx_, ly_ = hp(c1, r)
            s.append(f'<rect x="{lx_-10}" y="{ly_-34}" width="{12+8*len(lab)}" height="19" rx="4" fill="{col}"/>')
            s.append(T(lx_ - 4, ly_ - 20, lab, 12.5, '#fff', 'start', '700'))
        for c in range(c1, c2 + 1):
            a[f'{net}:{c}'] = (*hp(c, r), 0, -1)
    for c in range(cols):
        for r in range(rows):
            px, py = hp(c, r)
            s.append(f'<circle cx="{px}" cy="{py}" r="5" fill="{GOLD}"/><circle cx="{px}" cy="{py}" r="2.3" fill="#052e16"/>')
    s.append(T(x + W / 2, y + H + 22, 'P1 papan bantu (PCB lubang)', 13, '#166534', 'middle', '700'))
    a['_hp'] = hp
    return '\n'.join(s), a, (W, H)

# ------------------------------------------------------------ kabel
def bez(a, b, k=None):
    ax, ay, adx, ady = a; bx, by, bdx, bdy = b
    d = ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5
    k = k or max(60, d * 0.38)
    c1 = (ax + adx * k, ay + ady * k); c2 = (bx + bdx * k, by + bdy * k)
    mid = ((ax + 3 * c1[0] + 3 * c2[0] + bx) / 8, (ay + 3 * c1[1] + 3 * c2[1] + by) / 8)
    return f'M{ax:.1f} {ay:.1f} C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {bx:.1f} {by:.1f}', mid

class Scene:
    def __init__(self, W, H, title, sub):
        self.W, self.H = W, H
        self.base = [f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
                     T(36, 44, title, 25, '#111827', weight='700'), T(36, 72, sub, 15, '#4b5563')]
        self.wires, self.top = [], []
    def add(self, svg): self.base.append(svg)
    def wire(self, a, b, net, num=None, dashed=False, faded=False, k=None):
        col = WC[net][0]
        d, mid = bez(a, b, k)
        op = ' opacity="0.28"' if faded else ''
        da = ' stroke-dasharray="12 8"' if dashed else ''
        self.wires.append(f'<path d="{d}" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round"{op}/>')
        self.wires.append(f'<path d="{d}" stroke="{col}" stroke-width="5.5" fill="none" stroke-linecap="round"{da}{op}/>')
        for (px, py) in ((a[0], a[1]), (b[0], b[1])):
            self.wires.append(f'<circle cx="{px}" cy="{py}" r="5" fill="{col}" stroke="#fff" stroke-width="1.5"{op}/>')
        if num is not None:
            self.top.append(f'<circle cx="{mid[0]:.1f}" cy="{mid[1]:.1f}" r="15" fill="#fff" stroke="{col}" stroke-width="4"/>')
            self.top.append(T(mid[0], mid[1] + 5.5, num, 15, '#111827', 'middle', '800'))
    def note(self, x, y, lines, color='#374151', size=14):
        for i, t in enumerate(lines):
            self.top.append(T(x, y + i * (size + 8), t, size, color))
    def save(self, name):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.W}" height="{self.H}" viewBox="0 0 {self.W} {self.H}" font-family="{FONT}">\n'
               + '\n'.join(self.base + self.wires + self.top) + '\n</svg>')
        open(os.path.join(OUT, name), 'w', encoding='utf-8').write(svg)
        return (name, self.W, self.H)

renders = []

# ------------------------------------------------------------ A. kartu komponen
COMP = [
    ('U1', 'Seeed XIAO ESP32S3', 'Otak Momot',
     ['Papan kecil ±21 × 18 mm, USB-C di satu ujung', '7 kaki di tiap sisi (total 14)', 'Tutup logam bertulisan ESP32-S3',
      'Soket antena U.FL kecil + antena tempel', 'Di bawah: pad BAT+ dan BAT−'],
     lambda x, y: xiao(x, y + 20), (200, 310)),
    ('U2', 'Modul pengisi IP2312', 'Mengisi baterai dari USB-C',
     ['Modul kecil dengan USB-C sendiri', 'Chip IP2312 + LED indikator', 'Pad B+ dan B− untuk baterai',
      'Pilih tegangan penuh 4,2 V'], lambda x, y: ip2312(x + 20, y + 60), (210, 200)),
    ('BT1', 'Baterai LiPo 2000 mAh', 'Sumber daya',
     ['Kantong pipih, tulisan 3,7 V 2000 mAh', 'Kabel MERAH = +, HITAM = −', 'Ada papan BMS kecil di ujung (di bawah selotip)',
      'Disambung PALING AKHIR'], lambda x, y: lipo(x, y + 40), (370, 200)),
    ('SW1', 'Saklar geser SPDT', 'ON / OFF Momot',
     ['Saklar geser kecil, 3 kaki berderet', 'Kaki 2 = kaki TENGAH', 'Yang dipakai: kaki 1 dan kaki 2',
      'Kaki 3 dibiarkan kosong'], lambda x, y: spdt(x + 30, y + 50), (180, 170)),
    ('R1, R2', 'Resistor 100 kΩ 1% (2 buah)', 'Pembagi tegangan untuk membaca baterai',
     ['Badan biru, kaki kawat di kedua ujung', 'Gelang: coklat-hitam-hitam-oranye-coklat', 'Cek multimeter: ±100 kΩ',
      'Tidak ada + / −, boleh dibalik'], lambda x, y: resistor(x, y + 70, 200, '100 kΩ'), (200, 150)),
    ('C1', 'Kapasitor keramik 100 nF', 'Meredam derau pembacaan baterai',
     ['Bulat pipih kecil, oranye/kuning', 'Bertuliskan 104 (= 100 nF)', 'Tidak ada + / −, boleh dibalik'],
     lambda x, y: ceramic(x + 50, y + 30), (190, 160)),
    ('C2', 'Elco 100 µF 16 V', 'Cadangan arus untuk amplifier',
     ['Tabung kecil, tulisan 100µF 16V', 'Sisi bergaris dengan tanda − = kaki NEGATIF', 'Kaki PANJANG = POSITIF (+)',
      'PUNYA polaritas: jangan terbalik!'], lambda x, y: elco(x + 50, y + 10), (190, 210)),
    ('M1', 'Layar bulat GC9A01 1,28"', 'Wajah / mata Momot',
     ['Layar bulat dengan deretan 7–8 pin', 'Tulisan pin: GND VCC SCL SDA RST(RES) DC CS BL(BLK)',
      'Urutan pin bisa beda antar penjual: ikuti TULISANNYA', 'SCL/SDA di sini = SPI, bukan I2C'],
     lambda x, y: gc9a01(x, y + 10), (240, 310)),
    ('M2', 'Mikrofon INMP441', 'Telinga Momot',
     ['Papan bulat kecil dengan 6 pin', 'Tulisan: L/R, WS, SCK, SD, VDD, GND', 'Ada lubang mic kecil di papannya',
      'Lubang mic menghadap keluar casing'], lambda x, y: inmp441(x + 20, y + 20), (210, 210)),
    ('M3', 'Amplifier MAX98357A', 'Mengeraskan suara ke speaker',
     ['Papan kecil dengan 7 pin di satu sisi', 'Tulisan: LRC BCLK DIN GAIN SD GND Vin', 'Terminal + dan − untuk speaker di sisi lain',
      'GAIN dan SD dibiarkan kosong'], lambda x, y: max98357(x, y + 10), (240, 220)),
    ('M4', 'Sensor gerak MPU-6050 (GY-521)', 'Merasakan miring / goyang',
     ['Papan biru tulisan GY-521', 'Chip hitam kotak MPU-6050', '8 pin: VCC GND SCL SDA XDA XCL AD0 INT',
      'Hanya 4 pin dipakai: VCC, GND, SCL, SDA'], lambda x, y: gy521(x, y + 20), (220, 180)),
    ('LS1', 'Speaker 4–8 Ω, 1–3 W', 'Mulut Momot',
     ['Bulat, magnet di belakang', 'Dua tab/kabel: + (merah) dan −', 'Tulisan 4Ω atau 8Ω'],
     lambda x, y: speaker(x + 20, y + 10), (200, 210)),
    ('P1', 'PCB lubang (perfboard) ±3 × 4 cm', 'Papan bantu tempat rel daya',
     ['Papan hijau/coklat penuh lubang', 'Jarak lubang 2,54 mm', 'Dipakai untuk rel VBAT, 3V3, GND',
      'dan tempat R1, R2, C1'],
     lambda x, y: perf(x, y + 20, 8, 6, [('VBAT', 1, 0, 7, ''), ('GND', 3, 0, 7, ''), ('3V3', 5, 0, 7, '')]), (240, 230)),
]

for i, (code, name, fungsi, ciri, fn, (dw, dh)) in enumerate(COMP):
    W, H = 900, max(dh + 70, 300)
    s = [f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="#f8fafc" stroke="#e2e8f0" stroke-width="2"/>']
    dx = 40 + (400 - dw) / 2
    dy = (H - dh) / 2
    svg, _, _ = fn(dx, dy)
    s.append(svg)
    tx = 470
    s.append(f'<rect x="{tx}" y="34" width="{18 + len(code)*14}" height="32" rx="8" fill="#111827"/>')
    s.append(T(tx + 9, 57, code, 18, '#fff', weight='800'))
    s.append(T(tx, 98, name, 21, '#111827', weight='700'))
    s.append(T(tx, 124, fungsi, 15, '#2563eb', weight='600'))
    s.append(T(tx, 160, 'Cara mengenali:', 14, '#6b7280', weight='700'))
    for j, c in enumerate(ciri):
        s.append(T(tx, 186 + j * 25, '• ' + c, 14.5, '#1f2937'))
    fname = f'k{i+1:02d}_{code.split(",")[0].lower()}.svg'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">\n'
           + '\n'.join(s) + '\n</svg>')
    open(os.path.join(OUT, fname), 'w', encoding='utf-8').write(svg)
    renders.append((fname, W, H))
    COMP[i] = (code, name, fungsi, ciri, fname)

# ------------------------------------------------------------ B. langkah pengkabelan
STEPS = []

def step(fname, title, sub, rows, tes, tip=None):
    STEPS.append(dict(img=fname, title=title, sub=sub, rows=rows, tes=tes, tip=tip))

def ip2312_top(x, y):
    s = [f'<rect x="{x}" y="{y}" width="190" height="100" rx="8" fill="#0f766e" stroke="#134e4a" stroke-width="2"/>',
         f'<rect x="{x+172}" y="{y+30}" width="34" height="40" rx="7" fill="#a3a3a3" stroke="#525252" stroke-width="2"/>',
         T(x + 150, y + 92, 'USB-C →', 10.5, '#ccfbf1', 'middle'),
         f'<rect x="{x+20}" y="{y+40}" width="34" height="34" rx="3" fill="#111827"/>',
         T(x + 37, y + 90, 'IP2312', 11, '#ccfbf1', 'middle', '700')]
    a = {}
    for n, px, lab in (('B-', x + 90, 'B−'), ('B+', x + 140, 'B+')):
        s.append(f'<rect x="{px-14}" y="{y+6}" width="28" height="22" rx="3" fill="{GOLD}" stroke="{GOLD2}"/>')
        s.append(T(px, y + 48, lab, 14, '#fff', 'middle', '800'))
        a[n] = (px, y + 17, 0, -1)
    return '\n'.join(s), a, (190, 100)

def speaker_top(x, y):
    s = [f'<circle cx="{x+80}" cy="{y+110}" r="80" fill="#3f3f46" stroke="#18181b" stroke-width="3"/>',
         f'<circle cx="{x+80}" cy="{y+110}" r="62" fill="#52525b"/>', f'<circle cx="{x+80}" cy="{y+110}" r="40" fill="#71717a"/>',
         f'<circle cx="{x+80}" cy="{y+110}" r="18" fill="#27272a"/>', T(x + 80, y + 205, 'LS1 speaker', 13, '#111827', 'middle', '700')]
    a = {}
    for n, px, lab in (('+', x + 55, '+'), ('-', x + 105, '−')):
        s.append(f'<rect x="{px-8}" y="{y+14}" width="16" height="22" rx="2" fill="{GOLD}" stroke="{GOLD2}"/>')
        s.append(T(px + (-16 if n == '+' else 16), y + 32, lab, 17, '#111827', 'middle', '800'))
        a[n] = (px, y + 18, 0, -1)
    return '\n'.join(s), a, (160, 210)

def rpath(pts, r=12):
    d = f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    for i in range(1, len(pts) - 1):
        (x0, y0), (x1, y1), (x2, y2) = pts[i - 1], pts[i], pts[i + 1]
        def towards(ax, ay, bx, by, dist):
            L = max(((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5, 1e-6); dist = min(dist, L / 2)
            return ax + (bx - ax) / L * dist, ay + (by - ay) / L * dist
        p1 = towards(x1, y1, x0, y0, r); p2 = towards(x1, y1, x2, y2, r)
        d += f' L{p1[0]:.1f} {p1[1]:.1f} Q{x1:.1f} {y1:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    d += f' L{pts[-1][0]:.1f} {pts[-1][1]:.1f}'
    return d

def route(sc, pts, net, num=None, seg=None, dashed=False, faded=False):
    pts = [(p[0], p[1]) for p in pts]
    col = WC[net][0]
    d = rpath(pts)
    op = ' opacity="0.3"' if faded else ''
    da = ' stroke-dasharray="12 8"' if dashed else ''
    sc.wires.append(f'<path d="{d}" stroke="#ffffff" stroke-width="11" fill="none" stroke-linejoin="round"{op}/>')
    sc.wires.append(f'<path d="{d}" stroke="{col}" stroke-width="5.5" fill="none" stroke-linecap="round" stroke-linejoin="round"{da}{op}/>')
    for (px, py) in (pts[0], pts[-1]):
        sc.wires.append(f'<circle cx="{px}" cy="{py}" r="5.5" fill="{col}" stroke="#fff" stroke-width="1.5"{op}/>')
    if num is not None:
        if seg is None:
            seg = max(range(len(pts) - 1), key=lambda i: abs(pts[i + 1][0] - pts[i][0]) + abs(pts[i + 1][1] - pts[i][1]))
        (x0, y0), (x1, y1) = pts[seg], pts[seg + 1]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        sc.top.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="15" fill="#fff" stroke="{col}" stroke-width="4"/>')
        sc.top.append(T(mx, my + 5.5, num, 15, '#111827', 'middle', '800'))

DASHB = ' stroke-dasharray="5 3" stroke="#fff" stroke-width="2"'
def ptag(sc, a, net, num=None, text=None, length=22, dashed=False, nb='side'):
    """label daya: kabel pendek dari kaki ke 'rel ...' di P1"""
    x, y, dx, dy = a
    col = WC[net][0]
    text = text or ('rel ' + net)
    ex, ey = x + dx * length, y + dy * length
    da = ' stroke-dasharray="6 4"' if dashed else ''
    sc.wires.append(f'<line x1="{x}" y1="{y}" x2="{ex}" y2="{ey}" stroke="{col}" stroke-width="5.5"{da}/>')
    sc.wires.append(f'<circle cx="{x}" cy="{y}" r="5.5" fill="{col}" stroke="#fff" stroke-width="1.5"/>')
    tw = 9 + 7.6 * len(text)
    if dy != 0:
        bx, by, bw, bh = ex - 12, ey - tw, 24, tw
        sc.top.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="7" fill="{col}"{DASHB if dashed else ""}/>')
        cx, cy = ex, ey - tw / 2
        sc.top.append(T(cx, cy + 4.5, text, 12.5, '#fff', 'middle', '700', f'transform="rotate(-90 {cx} {cy})"'))
        if num is not None:
            sc.top.append(f'<circle cx="{ex}" cy="{by-17}" r="14" fill="#fff" stroke="{col}" stroke-width="4"/>')
            sc.top.append(T(ex, by - 12, num, 14, '#111827', 'middle', '800'))
    else:
        bx = ex if dx > 0 else ex - tw
        sc.top.append(f'<rect x="{bx}" y="{ey-12}" width="{tw}" height="24" rx="7" fill="{col}"/>')
        sc.top.append(T(bx + tw / 2, ey + 4.5, text, 12.5, '#fff', 'middle', '700'))
        if num is not None and nb == 'up':
            sc.top.append(f'<circle cx="{bx+tw/2}" cy="{ey-30}" r="14" fill="#fff" stroke="{col}" stroke-width="4"/>')
            sc.top.append(T(bx + tw / 2, ey - 25, num, 14, '#111827', 'middle', '800'))
        elif num is not None:
            nx = bx + tw + 18 if dx > 0 else bx - 18
            sc.top.append(f'<circle cx="{nx}" cy="{ey}" r="14" fill="#fff" stroke="{col}" stroke-width="4"/>')
            sc.top.append(T(nx, ey + 5, num, 14, '#111827', 'middle', '800'))

def nc(sc, a):
    x, y = a[0], a[1]
    sc.top.append(f'<path d="M{x-6} {y+34} l12 12 M{x+6} {y+34} l-12 12" stroke="#ef4444" stroke-width="3"/>')

def legend(sc, y, extra=None):
    sc.top.append(f'<rect x="36" y="{y}" width="{sc.W-72}" height="{58 if not extra else 82}" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>')
    sc.top.append(f'<circle cx="64" cy="{y+29}" r="13" fill="#fff" stroke="#2563eb" stroke-width="4"/>')
    sc.top.append(T(64, y + 34, '1', 13, '#111827', 'middle', '800'))
    sc.top.append(T(86, y + 34, '= nomor kabel di tabel', 14))
    sc.top.append(f'<rect x="270" y="{y+17}" width="62" height="24" rx="7" fill="{WC["3V3"][0]}"/>')
    sc.top.append(T(301, y + 34, 'rel 3V3', 12.5, '#fff', 'middle', '700'))
    sc.top.append(T(342, y + 34, '= kabel pendek dari kaki ini ke rel tersebut di papan P1', 14))
    if extra:
        sc.top.append(T(64, y + 64, extra, 14, '#b91c1c', weight='600'))

# Langkah 1: rel P1 + XIAO -------------------------------------------------
sc = Scene(1100, 800, 'Langkah 1 — Siapkan rel di papan P1, lalu sambung ke XIAO',
           'Buat 2 rel di P1 (3V3 dan GND). Semua modul nanti mengambil daya dari dua rel ini.')
sv, X, _ = xiao(450, 140); sc.add(sv)
sv, P, _ = perf(330, 540, 16, 5, [('3V3', 1, 0, 15, 'Rel 3V3'), ('GND', 3, 0, 15, 'Rel GND')]); sc.add(sv)
x3 = P['3V3:15'][0]; y3 = P['3V3:15'][1]; xg = P['GND:15'][0]; yg = P['GND:15'][1]
route(sc, [X['3V3'][:2], (720, X['3V3'][1]), (720, y3), (x3, y3)], '3V3', 1, seg=1)
route(sc, [X['GND'][:2], (770, X['GND'][1]), (770, yg), (xg, yg)], 'GND', 2, seg=1)
sc.note(40, 160, ['Cara membuat rel:', '1. Di sisi BAWAH P1, tarik kawat timah', '    menyusuri satu baris lubang.',
                  '2. Solder kawat di setiap lubang.', '3. Rel 3V3 dan rel GND TIDAK boleh', '    bersentuhan.'], size=14.5)
sc.note(40, 420, ['Pin 5V: JANGAN disambung.'], '#b91c1c', 14.5)
renders.append(sc.save('L1_rel_p1.svg'))
step('L1_rel_p1.svg', 'Langkah 1 — Rel P1 dan XIAO',
     'Hanya XIAO dan papan P1. Daya dari USB-C XIAO (belum ada baterai).',
     [(1, '3V3', 'XIAO pin <b>3V3</b> (kanan ke-3 dari atas)', 'Rel <b>3V3</b> di P1', ''),
      (2, 'GND', 'XIAO pin <b>GND</b> (kanan ke-2 dari atas)', 'Rel <b>GND</b> di P1', '')],
     'Multimeter mode bunyi: rel 3V3 ↔ rel GND <b>tidak berbunyi</b>. Colok USB-C, ukur rel 3V3 = 3,3 V.',
     'Pin 5V (kanan paling atas) JANGAN disambung ke mana pun.')

# Langkah 2: layar ---------------------------------------------------------
sc = Scene(1000, 1060, 'Langkah 2 — Layar bulat GC9A01 (M1)',
           '4 kabel dari XIAO ke layar + 4 kabel daya ke rel P1.')
sv, X, _ = xiao(400, 130); sc.add(sv)
sv, M, _ = gc9a01(380, 640); sc.add(sv)
hy = M['DC'][1]
route(sc, [X['D7'][:2], (650, X['D7'][1]), (650, 470), (M['CS'][0], 470), M['CS'][:2]], 'LCD_CS', 2, seg=1)
route(sc, [X['D8'][:2], (680, X['D8'][1]), (680, 495), (M['SCL'][0], 495), M['SCL'][:2]], 'LCD_CLK', 3, seg=1)
route(sc, [X['D10'][:2], (710, X['D10'][1]), (710, 520), (M['SDA'][0], 520), M['SDA'][:2]], 'LCD_DATA', 4, seg=1)
route(sc, [X['D6'][:2], (350, X['D6'][1]), (350, 455), (M['DC'][0], 455), M['DC'][:2]], 'LCD_DC', 1, seg=1)
ptag(sc, M['GND'], 'GND', 8); ptag(sc, M['VCC'], '3V3', 5, length=30)
ptag(sc, M['RST'], '3V3', 6); ptag(sc, M['BL'], '3V3', 7)
legend(sc, 975)
renders.append(sc.save('L2_layar.svg'))
step('L2_layar.svg', 'Langkah 2 — Layar GC9A01 (M1)',
     'Tulisan SCL/SDA di layar ini artinya SPI (clock dan data), bukan I2C. Urutan pin layarmu bisa beda dari gambar: cocokkan dengan TULISAN di layar.',
     [(1, 'LCD_DC', 'XIAO <b>D6</b> (kiri paling bawah)', 'Layar <b>DC</b>', ''),
      (2, 'LCD_CS', 'XIAO <b>D7</b> (kanan paling bawah)', 'Layar <b>CS</b>', ''),
      (3, 'LCD_CLK', 'XIAO <b>D8</b> (kanan ke-6)', 'Layar <b>SCL</b>', 'clock'),
      (4, 'LCD_DATA', 'XIAO <b>D10</b> (kanan ke-4)', 'Layar <b>SDA</b>', 'data'),
      (5, '3V3', 'Layar <b>VCC</b>', 'Rel <b>3V3</b> P1', ''),
      (6, '3V3', 'Layar <b>RST</b> (RES)', 'Rel <b>3V3</b> P1', 'reset diikat ke 3V3'),
      (7, '3V3', 'Layar <b>BL</b> (BLK)', 'Rel <b>3V3</b> P1', 'kalau pin BL ada'),
      (8, 'GND', 'Layar <b>GND</b>', 'Rel <b>GND</b> P1', '')],
     'Upload sketch tes. Layar menampilkan merah → hijau → biru, lalu teks "MOMOT" dan angka yang naik tiap detik.',
     'Layar hitam: cek SCL ↔ D8 dan SDA ↔ D10 (mungkin tertukar), RST harus ke 3V3. Layar putih: cek CS dan DC.')

# Langkah 3: mic -----------------------------------------------------------
sc = Scene(1000, 820, 'Langkah 3 — Mikrofon INMP441 (M2)',
           '3 kabel dari XIAO ke mic + 3 kabel daya ke rel P1.')
sv, X, _ = xiao(560, 130); sc.add(sv)
sv, M, _ = inmp441(190, 500); sc.add(sv)
route(sc, [X['D3'][:2], (520, X['D3'][1]), (520, M['SD'][1]), M['SD'][:2]], 'MIC_DATA', 3, seg=1)
route(sc, [X['D2'][:2], (495, X['D2'][1]), (495, 470), (95, 470), (95, M['WS'][1]), M['WS'][:2]], 'I2S_WS', 2, seg=2)
route(sc, [X['D1'][:2], (470, X['D1'][1]), (470, 445), (65, 445), (65, M['SCK'][1]), M['SCK'][:2]], 'I2S_BCLK', 1, seg=2)
ptag(sc, M['VDD'], '3V3', 4, length=18); ptag(sc, M['GND'], 'GND', 5, length=18)
ptag(sc, M['L/R'], 'GND', 6, length=14)
legend(sc, 735)
renders.append(sc.save('L3_mic.svg'))
step('L3_mic.svg', 'Langkah 3 — Mikrofon INMP441 (M2)',
     'Kabel D1 dan D2 nanti juga dipakai amplifier (Langkah 4). Urutan pin mic bisa beda: cocokkan dengan TULISAN di papan mic.',
     [(1, 'I2S_BCLK', 'XIAO <b>D1</b> (kiri ke-2)', 'Mic <b>SCK</b>', 'clock suara'),
      (2, 'I2S_WS', 'XIAO <b>D2</b> (kiri ke-3)', 'Mic <b>WS</b>', ''),
      (3, 'MIC_DATA', 'XIAO <b>D3</b> (kiri ke-4)', 'Mic <b>SD</b>', 'data mic'),
      (4, '3V3', 'Mic <b>VDD</b>', 'Rel <b>3V3</b> P1', ''),
      (5, 'GND', 'Mic <b>GND</b>', 'Rel <b>GND</b> P1', ''),
      (6, 'GND', 'Mic <b>L/R</b>', 'Rel <b>GND</b> P1', 'boleh juga langsung ke pin GND mic')],
     'Angka <code>mic</code> di Serial Monitor dan di layar naik tajam saat bertepuk tangan.',
     'Mic selalu 0: L/R belum ke GND, atau SD tidak di D3.')

# Langkah 4: amplifier + speaker ---------------------------------------------
sc = Scene(1100, 1190, 'Langkah 4 — Amplifier MAX98357A (M3), elco C2, speaker',
           'BCLK & LRC amplifier diambil dari kaki SCK & WS MIC (kabel kedua di kaki yang sama). Garis pudar = kabel lama.')
sv, X, _ = xiao(560, 100); sc.add(sv)
sv, M2, _ = inmp441(640, 560); sc.add(sv)
sv, M3, _ = max98357(110, 640); sc.add(sv)
sv, LS, _ = speaker_top(380, 860); sc.add(sv)
# kabel lama mic (pudar)
route(sc, [X['D1'][:2], (520, X['D1'][1]), (520, 420), (600, 420), (600, M2['SCK'][1]), M2['SCK'][:2]], 'I2S_BCLK', faded=True)
route(sc, [X['D2'][:2], (535, X['D2'][1]), (535, 405), (615, 405), (615, M2['WS'][1]), M2['WS'][:2]], 'I2S_WS', faded=True)
# baru
route(sc, [X['D9'][:2], (820, X['D9'][1]), (820, 455), (M3['DIN'][0], 455), M3['DIN'][:2]], 'AMP_DATA', 1, seg=2)
route(sc, [M2['SCK'][:2], (580, M2['SCK'][1]), (580, 505), (M3['BCLK'][0], 505), M3['BCLK'][:2]], 'I2S_BCLK', 2, seg=2)
route(sc, [M2['WS'][:2], (560, M2['WS'][1]), (560, 480), (M3['LRC'][0], 480), M3['LRC'][:2]], 'I2S_WS', 3, seg=2)
# C2 berdiri di kaki GND (-) dan Vin (+)
gx, vx, py = M3['GND'][0], M3['Vin'][0], M3['GND'][1]
sc.top.append(f'<line x1="{gx}" y1="{py}" x2="{gx}" y2="{py-40}" stroke="#a1a1aa" stroke-width="3"/>')
sc.top.append(f'<line x1="{vx}" y1="{py}" x2="{vx}" y2="{py-40}" stroke="#a1a1aa" stroke-width="3"/>')
cxm = (gx + vx) / 2
sc.top.append(f'<rect x="{cxm-26}" y="{py-118}" width="52" height="80" rx="9" fill="#1e3a8a" stroke="#0b1a4a" stroke-width="2"/>')
sc.top.append(f'<rect x="{cxm-26}" y="{py-118}" width="15" height="80" fill="#cbd5e1"/>')
sc.top.append(T(cxm - 18.5, py - 82, '−', 14, '#1e3a8a', 'middle', '800'))
sc.top.append(T(cxm + 6, py - 80, 'C2', 12, '#dbeafe', 'middle', '800'))
sc.top.append(T(cxm - 34, py - 104, '− (garis)', 12, '#111827', 'end', '700'))
sc.top.append(T(cxm + 36, py - 70, '+ (kaki panjang)', 12, '#111827', weight='700'))
ptag(sc, (gx, py - 40, -1, 0), 'GND', 4, length=14, nb='up')
ptag(sc, (vx, py - 40, 1, 0), '3V3', 5, text='rel 3V3 (sementara)', length=34, dashed=True)
for n in ('GAIN', 'SD'):
    nc(sc, M3[n])
route(sc, [M3['SP+'][:2], (M3['SP+'][0], 840), (LS['+'][0], 840), LS['+'][:2]], 'SPEAKER+', 6, seg=1)
route(sc, [M3['SP-'][:2], (M3['SP-'][0], 820), (LS['-'][0], 820), LS['-'][:2]], 'SPEAKER-', 7, seg=1)
legend(sc, 1090, 'Kabel 5 (putus-putus) hanya sementara. Di Langkah 6 dipindah ke rel VBAT.  ✕ merah = GAIN dan SD dibiarkan kosong.')
renders.append(sc.save('L4_amp_speaker.svg'))
step('L4_amp_speaker.svg', 'Langkah 4 — Amplifier MAX98357A (M3), C2, speaker',
     'C2 disolder langsung berdiri di kaki GND dan Vin amplifier. Kabel BCLK & LRC disambung dari kaki SCK & WS mic (yang sudah tersambung ke D1/D2).',
     [('C2', 'GND', 'Elco C2 sisi <b>bergaris (−)</b>', 'Amp <b>GND</b>', 'langsung di kaki, JANGAN terbalik'),
      ('C2', 'VBAT', 'Elco C2 kaki <b>panjang (+)</b>', 'Amp <b>Vin</b>', 'langsung di kaki'),
      (1, 'AMP_DATA', 'XIAO <b>D9</b> (kanan ke-5)', 'Amp <b>DIN</b>', 'data suara keluar'),
      (2, 'I2S_BCLK', 'Mic <b>SCK</b> (kaki yang sama dengan kabel dari D1)', 'Amp <b>BCLK</b>', 'total panjang < 15 cm'),
      (3, 'I2S_WS', 'Mic <b>WS</b> (kaki yang sama dengan kabel dari D2)', 'Amp <b>LRC</b>', ''),
      (4, 'GND', 'Amp <b>GND</b>', 'Rel <b>GND</b> P1', ''),
      (5, '3V3', 'Amp <b>Vin</b>', 'Rel <b>3V3</b> P1', '<b>SEMENTARA</b>, dipindah di Langkah 6'),
      (6, 'SPEAKER+', 'Amp terminal <b>+</b>', 'Speaker <b>+</b>', ''),
      (7, 'SPEAKER-', 'Amp terminal <b>−</b>', 'Speaker <b>−</b>', 'jangan ke GND')],
     'Tekan tombol B di XIAO → terdengar beep. Angka mic tetap terbaca (artinya cabang D1/D2 benar).',
     'GAIN dan SD amplifier dibiarkan kosong. Speaker mendesis: GND amp harus ke rel GND P1.')

# Langkah 5: MPU -----------------------------------------------------------
sc = Scene(1000, 820, 'Langkah 5 — Sensor gerak MPU-6050 / GY-521 (M4)',
           '2 kabel dari XIAO + 2 kabel daya ke rel P1. Pin XDA, XCL, AD0, INT dibiarkan kosong.')
sv, X, _ = xiao(600, 130); sc.add(sv)
sv, M, _ = gy521(180, 560); sc.add(sv)
route(sc, [X['D4'][:2], (540, X['D4'][1]), (540, 470), (M['SDA'][0], 470), M['SDA'][:2]], 'I2C_SDA', 1, seg=1)
route(sc, [X['D5'][:2], (565, X['D5'][1]), (565, 495), (M['SCL'][0], 495), M['SCL'][:2]], 'I2C_SCL', 2, seg=1)
ptag(sc, M['VCC'], '3V3', 3, length=30); ptag(sc, M['GND'], 'GND', 4, length=22)
for n in ('XDA', 'XCL', 'AD0', 'INT'):
    nc(sc, M[n])
legend(sc, 735, '✕ merah = pin dibiarkan kosong (AD0 kosong → alamat 0x68).')
renders.append(sc.save('L5_mpu.svg'))
step('L5_mpu.svg', 'Langkah 5 — MPU-6050 / GY-521 (M4)', '',
     [(1, 'I2C_SDA', 'XIAO <b>D4</b> (kiri ke-5)', 'MPU <b>SDA</b>', ''),
      (2, 'I2C_SCL', 'XIAO <b>D5</b> (kiri ke-6)', 'MPU <b>SCL</b>', ''),
      (3, '3V3', 'MPU <b>VCC</b>', 'Rel <b>3V3</b> P1', ''),
      (4, 'GND', 'MPU <b>GND</b>', 'Rel <b>GND</b> P1', '')],
     'Serial Monitor menampilkan <code>MPU-6050: ADA</code>, layar menampilkan "MPU ada".',
     'Muncul "TIDAK ADA": SDA dan SCL kemungkinan tertukar.')

# Langkah 6: daya ----------------------------------------------------------
sc = Scene(1340, 1170, 'Langkah 6 — Baterai, pengisi IP2312, saklar, pembagi tegangan',
           'Cabut USB-C XIAO dulu. Buat rel VBAT + titik ADC di P1, pasang R1/R2/C1. Baterai (kabel 8 & 9) PALING AKHIR.')
sv, BT, _ = lipo(40, 120); sc.add(sv)
sv, U2, _ = ip2312_top(420, 290); sc.add(sv)
sv, SW, _ = spdt(700, 330); sc.add(sv)
sv, XB, _ = xiao(1060, 150, bottom=True); sc.add(sv)
rails = [('VBAT', 1, 0, 15, 'Rel VBAT'), ('BAT_ADC', 4, 11, 14, ''), ('GND', 7, 0, 15, 'Rel GND'), ('3V3', 10, 0, 15, 'Rel 3V3')]
sv, P, _ = perf(400, 600, 17, 12, rails, pitch=30); sc.add(sv)
hp = P['_hp']
def stand(c, r1, r2, kind, lab):
    (x1, y1), (_, y2) = hp(c, r1), hp(c, r2)
    out = [f'<line x1="{x1}" y1="{y1}" x2="{x1}" y2="{y2}" stroke="#d4d4d8" stroke-width="3"/>']
    ym = (y1 + y2) / 2
    if kind == 'R':
        out.append(f'<rect x="{x1-9}" y="{ym-26}" width="18" height="52" rx="8" fill="#7fb2e5" stroke="#1e3a8a"/>')
        for k, c_ in enumerate(['#7c2d12', '#111', '#111', '#ea580c']):
            out.append(f'<rect x="{x1-9}" y="{ym-19+k*8}" width="18" height="4" fill="{c_}"/>')
        out.append(f'<rect x="{x1-9}" y="{ym+16}" width="18" height="4" fill="#7c2d12"/>')
    else:
        out.append(f'<ellipse cx="{x1}" cy="{ym}" rx="14" ry="17" fill="#f59e0b" stroke="#92400e"/>')
        out.append(T(x1, ym + 4, '104', 9.5, '#451a03', 'middle', '700'))
    if lab: out.append(T(x1 - 16, ym + 5, lab, 14, '#fff', 'end', '800'))
    return '\n'.join(out)
sc.top.append(stand(11, 1, 4, 'R', 'R1'))
sc.top.append(stand(12, 4, 7, 'R', 'R2'))
sc.top.append(stand(14, 4, 7, 'C', ''))
cx_, cy_ = hp(14, 5.5)
sc.top.append(T(cx_ + 20, cy_ + 5, 'C1', 14, '#fff', weight='800'))
ax_, ay_ = hp(13.4, 4)
sc.top.append(f'<rect x="{ax_-38}" y="{ay_-36}" width="76" height="20" rx="4" fill="#9333ea"/>')
sc.top.append(T(ax_, ay_ - 21, 'titik ADC', 12, '#fff', 'middle', '700'))
sv, M3, _ = max98357(60, 880); sc.add(sv)

def rail_end(net, side, col=None):
    r = {'VBAT': 1, 'BAT_ADC': 4, 'GND': 7, '3V3': 10}[net]
    c = col if col is not None else (0 if side == 'L' else (14 if net == 'BAT_ADC' else 15))
    return hp(c, r)
PL = 400; PR = 400 + 17 * 30 + 16
bp = U2['B+']; bm = U2['B-']
# 1 B+ -> SW1 kaki1 (kaki menghadap bawah)
route(sc, [(bp[0] + 6, bp[1]), (bp[0] + 6, 262), (660, 262), (660, 470), (SW['1'][0], 470), SW['1'][:2]], 'BAT_MENTAH', 1, seg=3)
# 2 SW1 kaki2 -> rel VBAT (masuk dari kanan)
v_r = rail_end('VBAT', 'R')
route(sc, [SW['2'][:2], (SW['2'][0], 540), (PR + 40, 540), (PR + 40, v_r[1]), v_r], 'VBAT', 2, seg=1)
# 3 B- -> rel GND (masuk dari kiri)
g_l = rail_end('GND', 'L')
route(sc, [(bm[0] + 6, bm[1]), (bm[0] + 6, 250), (380, 250), (380, 560), (340, 560), (340, g_l[1]), g_l], 'GND', 3, seg=5)
# 4 BAT+ -> rel VBAT kanan (lubang 14)
v_r2 = hp(14, 1)
route(sc, [XB['BAT+'][:2], (990, XB['BAT+'][1]), (990, 575), (v_r2[0], 575), v_r2], 'VBAT', 4, seg=1)
# 5 BAT- -> rel GND kanan
g_r = rail_end('GND', 'R')
route(sc, [XB['BAT-'][:2], (XB['BAT-'][0], 174), (1025, 174), (1025, g_r[1]), g_r], 'GND', 5, seg=2)
# 6 titik ADC -> D0 (bottom view: D0 di kanan atas)
a_r = rail_end('BAT_ADC', 'R')
route(sc, [a_r, (1060, a_r[1]), (1060, 480), (1300, 480), (1300, XB['D0'][1]), XB['D0'][:2]], 'BAT_ADC', 6, seg=2)
# 7 M3 Vin -> rel VBAT kiri
v_l = rail_end('VBAT', 'L')
route(sc, [M3['Vin'][:2], (M3['Vin'][0], 840), (360, 840), (360, v_l[1]), v_l], 'VBAT', 7, seg=2)
# 8, 9 baterai -> U2 (PALING AKHIR)
route(sc, [BT['+'][:2], (bp[0] - 6, BT['+'][1]), (bp[0] - 6, bp[1])], 'BAT_MENTAH', 8, seg=0)
route(sc, [BT['-'][:2], (bm[0] - 6, BT['-'][1]), (bm[0] - 6, bm[1])], 'GND', 9, seg=0)
sc.note(40, 330, ['Saklar: kaki 3 kosong.', 'Tuas ke arah kaki 1 = ON.'], size=14)
sc.note(60, 1100, ['Amp M3: lepas kabel Vin dari rel 3V3 (Langkah 4), sambung ke rel VBAT (kabel 7).', 'XIAO digambar dari BAWAH (dibalik): D0 ada di kanan atas. Baca tanda + / − pad BAT di PCB-mu.'], '#b91c1c', 14)
renders.append(sc.save('L6_daya.svg'))
step('L6_daya.svg', 'Langkah 6 — Baterai, IP2312, saklar, pembagi tegangan',
     'Pertama pasang R1, R2, C1 di P1 seperti gambar: R1 dari rel VBAT ke titik ADC, R2 dan C1 dari titik ADC ke rel GND.',
     [(1, 'BAT_MENTAH', 'IP2312 <b>B+</b>', 'Saklar <b>kaki 1</b> (ujung)', ''),
      (2, 'VBAT', 'Saklar <b>kaki 2</b> (TENGAH)', 'Rel <b>VBAT</b> P1', ''),
      (3, 'GND', 'IP2312 <b>B−</b>', 'Rel <b>GND</b> P1', ''),
      (4, 'VBAT', 'XIAO pad <b>BAT+</b> (sisi bawah)', 'Rel <b>VBAT</b> P1', 'solder cepat 1–2 detik'),
      (5, 'GND', 'XIAO pad <b>BAT−</b> (sisi bawah)', 'Rel <b>GND</b> P1', ''),
      (6, 'BAT_ADC', '<b>Titik ADC</b> P1 (R1–R2–C1)', 'XIAO <b>D0</b>', 'membaca tegangan baterai'),
      (7, 'VBAT', 'Amp <b>Vin</b>', 'Rel <b>VBAT</b> P1', '<b>PINDAHKAN</b> dari rel 3V3 (Langkah 4)'),
      (8, 'BAT_MENTAH', 'Baterai <b>+ merah</b>', 'IP2312 <b>B+</b>', '<b>PALING AKHIR</b>'),
      (9, 'GND', 'Baterai <b>− hitam</b>', 'IP2312 <b>B−</b>', '<b>PALING AKHIR</b>')],
     'Sebelum kabel 8 & 9, cek bunyi (harus TIDAK bunyi): rel VBAT ↔ GND, rel 3V3 ↔ GND, IP2312 B+ ↔ B−. '
     'Setelah baterai: saklar OFF → rel VBAT 0 V. Saklar ON → rel VBAT = tegangan baterai, rel 3V3 = 3,3 V, D0 = separuh tegangan baterai.',
     'Baterai terbalik langsung merusak modul. Ukur + baterai dengan multimeter sebelum disolder.')

# ------------------------------------------------------------ HTML
def sw(net):
    c, nm = WC[net]
    return f'<span class="sw" style="background:{c}"></span>{nm}'

cards = []
for code, name, fungsi, ciri, fname in COMP:
    cards.append(f'<figure class="card"><a href="visualisasi/panduan/{fname}" target="_blank"><img src="visualisasi/panduan/{fname[:-4]}.png" alt="{E(name)}"></a></figure>')
steps_html = []
for i, st in enumerate(STEPS):
    rows = ''.join(f'<tr><td class="no" style="border-color:{WC[n][0]}">{no}</td><td>{sw(n)}</td><td>{a}</td><td class="arr">→</td><td>{b}</td><td class="ct">{c}</td></tr>'
                   for no, n, a, b, c in st['rows'])
    tip = f'<div class="tip"><b>Kalau gagal:</b> {st["tip"]}</div>' if st['tip'] else ''
    sub = f'<p class="note">{st["sub"]}</p>' if st['sub'] else ''
    steps_html.append(f'''<section id="l{i+1}"><h2>{E(st["title"])}</h2>{sub}
<a class="img" href="visualisasi/panduan/{st["img"]}" target="_blank"><img src="visualisasi/panduan/{st["img"][:-4]}.png" alt="{E(st["title"])}"></a>
<h3>Kabel yang disambung</h3>
<div class="tw"><table><thead><tr><th>No</th><th>Warna kabel (saran)</th><th>Dari</th><th></th><th>Ke</th><th>Catatan</th></tr></thead><tbody>{rows}</tbody></table></div>
<div class="tes"><b>Tes sebelum lanjut:</b> {st["tes"]}</div>{tip}</section>''')

nav = ''.join(f'<a href="#l{i+1}">Langkah {i+1}</a>' for i in range(len(STEPS)))
html = f'''<!doctype html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Panduan Rakit Momot</title>
<style>
:root {{ --bg:#f1f5f9; --card:#fff; --ink:#111827; --mute:#4b5563; --line:#e2e8f0; --acc:#2563eb; }}
* {{ box-sizing:border-box; }}
body {{ margin:0; background:var(--bg); color:var(--ink); font:16px/1.55 "Segoe UI", Arial, sans-serif; }}
header {{ background:#111827; color:#fff; padding:28px 16px; }}
header div, main {{ max-width:1180px; margin:0 auto; }}
header h1 {{ margin:0 0 6px; font-size:28px; }} header p {{ margin:0; color:#cbd5e1; }}
nav {{ position:sticky; top:0; z-index:5; background:#fff; border-bottom:1px solid var(--line); overflow-x:auto; white-space:nowrap; padding:10px 16px; }}
nav a {{ margin-right:16px; color:var(--acc); text-decoration:none; font-weight:600; font-size:14px; }}
main {{ padding:16px; }}
section {{ background:var(--card); border:1px solid var(--line); border-radius:14px; padding:20px; margin:20px 0; }}
h2 {{ margin:0 0 6px; font-size:23px; }} h3 {{ margin:18px 0 8px; font-size:17px; }}
.note {{ color:var(--mute); margin:0 0 14px; }}
.img {{ display:block; border:1px solid var(--line); border-radius:10px; overflow:hidden; }}
img {{ width:100%; height:auto; display:block; }}
.grid {{ display:grid; grid-template-columns:1fr; gap:14px; max-width:900px; }}
@media (max-width:520px) {{ .grid {{ grid-template-columns:1fr; }} }}
.card {{ margin:0; }} .card img {{ border-radius:12px; }}
.tw {{ overflow-x:auto; }}
table {{ border-collapse:collapse; width:100%; font-size:15px; min-width:640px; }}
th, td {{ border-bottom:1px solid var(--line); padding:8px 10px; text-align:left; vertical-align:middle; }}
th {{ background:#f8fafc; font-size:13px; color:var(--mute); }}
td.no {{ font-weight:800; text-align:center; width:44px; border-left:6px solid; }}
td.arr {{ color:#9ca3af; font-weight:700; width:20px; }} td.ct {{ color:var(--mute); font-size:14px; }}
.sw {{ display:inline-block; width:28px; height:10px; border-radius:5px; margin-right:8px; vertical-align:middle; }}
.tes {{ background:#ecfdf5; border:1px solid #a7f3d0; border-radius:10px; padding:10px 14px; margin-top:14px; }}
.tip {{ background:#fffbeb; border:1px solid #fde68a; border-radius:10px; padding:10px 14px; margin-top:10px; }}
.warn {{ background:#fef2f2; border:1px solid #fecaca; color:#7f1d1d; border-radius:10px; padding:12px 16px; }}
ol li {{ margin:4px 0; }}
@media print {{ nav {{ display:none; }} section {{ break-inside:avoid; }} }}
</style></head><body>
<header><div><h1>Panduan Rakit Momot (XIAO ESP32S3)</h1>
<p>Kenali dulu setiap komponen, lalu sambung kabel langkah demi langkah. Setiap kabel punya nomor: nomor di gambar = nomor di tabel.</p></div></header>
<nav><a href="#kenali">Kenali komponen</a>{nav}</nav>
<main>
<section><h2>Cara memakai panduan ini</h2>
<ol><li>Cocokkan komponen yang kamu punya dengan gambar di bagian <b>Kenali komponen</b>.</li>
<li>Kerjakan <b>satu langkah</b> saja. Sambung kabel sesuai nomor 1, 2, 3, dan seterusnya.</li>
<li>Lakukan <b>tes</b> di akhir langkah. Kalau berhasil, baru lanjut ke langkah berikutnya.</li></ol>
<div class="warn"><b>3 aturan penting:</b> (1) Baterai disambung <b>paling akhir</b> (Langkah 6). (2) Pin <b>5V</b> XIAO tidak disambung ke mana pun. (3) Elco C2 punya + dan −: kaki panjang = +.</div>
<p class="note" style="margin-top:12px">Warna kabel di panduan ini hanya saran supaya mudah diikuti. Yang penting: merah/oranye untuk daya (+), hitam untuk GND. Klik gambar untuk memperbesar.</p></section>
<section id="kenali"><h2>Kenali komponennya</h2><p class="note">13 jenis komponen. Kode di kotak hitam (U1, M1, …) dipakai di seluruh panduan.</p>
<div class="grid">{"".join(cards)}</div></section>
{"".join(steps_html)}
<section><h2>Selesai</h2><p>Setelah Langkah 6 lolos tes, upload firmware lengkap <code>arduino/Momot</code> (pengaturan board ada di bagian 9 dokumen PERANCANGAN_XIAO.md).</p>
<p class="note">Gambar teknis lengkap (semua net dalam satu gambar) ada di <a href="VISUALISASI_XIAO.html">VISUALISASI_XIAO.html</a>, untuk cek ulang di akhir.</p></section>
</main></body></html>'''
open(os.path.join(os.path.dirname(HERE), 'PANDUAN_RAKIT_MOMOT.html'), 'w', encoding='utf-8').write(html)
json.dump(renders, open(os.path.join(OUT, '_render.json'), 'w'))
print('\n'.join(f'{n} {w} {h}' for n, w, h in renders))
