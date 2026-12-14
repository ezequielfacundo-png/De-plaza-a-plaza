"""Arma el fondo continuo de un nivel nuevo (v234: generaliza empalmar_nivel1_nuevo.py; se usa para el nivel 2 nuevo).
Uso: python3 -I empalmar_nivel_nuevo.py CARPETA_ENTRADA CARPETA_SALIDA [CALIDAD] [TOPE_ESCALA]
  La carpeta tiene orden.json: {"names": [...], "walk": [...], "esc": [...], "len": 9900, "pref": "n2_"}
  names: imagenes en orden; walk: linea de vereda/piso donde camina (fraccion del alto);
  esc: tamano relativo de cada imagen en pantalla (1 = normal; menos de 1 = se ve mas chica y entra mas de su alto);
  len: largo del nivel; pref: nombre de las piezas de salida.
  TOPE_ESCALA 4 deja cada pieza en 1440 px de alto como maximo (lo que dibuja el lienzo).
- Todas quedan a la misma altura y con la vereda a la altura del piso del juego (GY=300 de 360).
- Las uniones se funden con un corte que busca las zonas parecidas (cielo, calle) y un empalme de color suave.
"""
import sys, json, math
from PIL import Image, ImageFilter
import numpy as np
src = sys.argv[1]; out = sys.argv[2]
_o = json.load(open(src + '/orden.json')); names = _o['names']; walk = _o['walk']
N = len(names); ESC = _o.get('esc', [1.0] * N); PREF = _o.get('pref', 'n_')
LEN = _o['len']; GY = 300; H = 360; O = 220; SIG = 18; QUAL = int(sys.argv[3]) if len(sys.argv) > 3 else 88; K = 1.25; MARGIN = 40; F = 10; CR = 320
ims = [Image.open(src + '/' + n).convert('RGB') for n in names]
# v259: "crop" (opcional): [x0, x1] en px de la imagen original para recortar los costados (ej. cuando dos imagenes repiten el mismo edificio)
for _i, _c in enumerate(_o.get('crop', [None] * N)):
    if _c:
        ims[_i] = ims[_i].crop((_c[0], 0, _c[1] if _c[1] else ims[_i].width, ims[_i].height))
A = [im.width / im.height for im in ims]
OV = _o.get('ov', [O] * (N - 1))  # v259: ancho del empalme de cada union (en px de pantalla); chico cuando las imagenes siguen una a la otra sin repetirse
Hd0 = (LEN + MARGIN + sum(OV)) / sum(a * e for a, e in zip(A, ESC))
HD = [Hd0 * e for e in ESC]  # alto en pantalla de cada imagen entera (la pantalla mide 360)
K = max(im.height / h for im, h in zip(ims, HD))  # escala de trabajo: la de mas detalle
TOPE = float(sys.argv[4]) if len(sys.argv) > 4 else 99  # tope de alto de cada pieza (ej. 3 = 1080 px, version tele)
KN = [im.height / h for im, h in zip(ims, HD)]  # cada pieza se guarda a la resolucion de su original, sin agrandar
SIG = SIG * K / 1.25
BH = int(round(H * K))
segs = []; X = 0.0
for i in range(N):
    D = A[i] * HD[i]; segs.append((X, D)); X += D - (OV[i] if i < N - 1 else 0)
total = segs[-1][0] + segs[-1][1]
TW = int(round(total * K))
canvas = np.zeros((BH, TW, 3), np.float32)
starts = [0]


def smooth(a, n):
    k = np.ones(n) / n
    return np.apply_along_axis(lambda r: np.convolve(r, k, mode='same'), 1, a)


for i, im in enumerate(ims):
    X, D = segs[i]
    Hd = HD[i]
    w = int(round(D * K)); h = int(round(Hd * K))
    r = im.resize((w, h), Image.LANCZOS)
    top = int(round((walk[i] * Hd - GY) * K))
    print('imagen %d (%s): se ve del %.0f%% al %.0f%% de su alto%s' % (i + 1, names[i], 100 * (walk[i] - GY / Hd), 100 * (walk[i] + (H - GY) / Hd), '  << SE PASA' if top < 0 or top + BH > h else ''), file=sys.stderr)
    band = np.asarray(r.crop((0, top, w, top + BH)), np.float32)
    x0 = int(round(X * K)); x1 = min(TW, x0 + w); band = band[:, :x1 - x0].copy()
    if i == 0:
        canvas[:, x0:x1] = band; continue
    Oi = OV[i - 1]; ov = int(round(Oi * K)); cr = int(CR * K)
    L = canvas[:, x0:x0 + ov]; R = band[:, :ov]
    # empalme de color: cada lado se acerca un poco a la mitad del camino cerca de la union
    mL = L.reshape(-1, 3).mean(0); mR = R.reshape(-1, 3).mean(0); mid = (mL + mR) / 2
    gL = (mid / np.maximum(mL, 1)) ** 0.6; gR = (mid / np.maximum(mR, 1)) ** 0.6
    a0 = max(0, x0 - cr)
    tl = np.clip((np.arange(a0, x0 + ov) - a0) / max(1, (x0 - a0)), 0, 1)
    canvas[:, a0:x0 + ov] *= (1 + (gL - 1) * tl[None, :, None])
    tr = np.clip(1 - (np.arange(band.shape[1]) - ov) / cr, 0, 1)
    band *= (1 + (gR - 1) * tr[None, :, None])
    L = canvas[:, x0:x0 + ov]; R = band[:, :ov]
    # corte por el camino de menor diferencia
    cost = np.abs(L - R).sum(2); cost = smooth(cost, 5)
    edge = np.minimum(np.arange(ov), ov - 1 - np.arange(ov)); cost += np.where(edge < F + 4, 1e5, 0)[None, :]
    acc = cost.copy(); back = np.zeros(acc.shape, dtype=np.int32)
    for y in range(1, BH):
        p = acc[y - 1]; c = np.stack([np.r_[np.inf, p[:-1]], p, np.r_[p[1:], np.inf]])
        j = c.argmin(0); acc[y] += c[j, np.arange(ov)]; back[y] = j - 1
    path = np.zeros(BH, np.int32); path[-1] = acc[-1].argmin()
    for y in range(BH - 1, 0, -1):
        path[y - 1] = path[y] + back[y, path[y]]
    xs = np.arange(ov)[None, :]
    t = np.clip((xs - (path[:, None] - F)) / (2 * F), 0, 1); a = (t * t * (3 - 2 * t))[:, :, None]
    # dos bandas: lo fino se corta por el camino, lo grueso (color y luz) se funde en todo el ancho
    def blur(arr):
        return np.asarray(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(SIG)), np.float32)
    pad = int(SIG * 3)
    lo_L = blur(canvas[:, x0 - pad:x0 + ov])[:, pad:]
    lo_R = blur(band[:, :ov + pad])[:, :ov]
    tw = np.linspace(0, 1, ov); aw = (tw * tw * (3 - 2 * tw))[None, :, None]
    canvas[:, x0:x0 + ov] = (L - lo_L) * (1 - a) + (R - lo_R) * a + lo_L * (1 - aw) + lo_R * aw
    canvas[:, x0 + ov:x1] = band[:, ov:]
    starts.append(round(X + Oi / 2))
img = Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8))
img.resize((int(TW * 1.25 / K), int(BH * 1.25 / K)), Image.LANCZOS).save(out + '/full.png')
bounds = starts + [total]
tiles = []
for j in range(N):
    xa = bounds[j]; xb = bounds[j + 1]
    p = img.crop((int(round(xa * K)), 0, min(TW, int(round(xb * K))), BH))
    kn = min(K, KN[j], TOPE); th = int(round(H * kn)); tw = int(round((xb - xa) * kn))
    if (tw, th) != p.size:
        p = p.resize((tw, th), Image.LANCZOS)
    fn = PREF + '%d.jpg' % (j + 1)
    p.save(out + '/' + fn, quality=QUAL, subsampling=0, optimize=True, progressive=True)
    tiles.append([fn, round(xa, 2), round(xb - xa, 2), tw, th])
info = {'total': round(total, 1), 'k': 1.25, 'tiles': tiles, 'starts': starts, 'Hd': [round(h, 1) for h in HD]}
json.dump(info, open(out + '/' + PREF + 'info.json', 'w')); print(json.dumps(info))
