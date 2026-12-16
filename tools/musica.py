"""Música original y libre de derechos para los reels de Peque Juega (todo se sintetiza aquí, sin muestras de terceros).

Uso: python3 musica.py <salida.wav> <semilla> [segundos] [estilo]

Estilos (16-dic-2026, Jorge: música distinta y cruzada con lo que enseña el reel):
  ukelele · marimba · palmas · pizzicato · lofi · piano · caja · festiva
La semilla cambia tono, acordes, patrón y melodía dentro del estilo.
Todos los compases duran 1 o 2 segundos exactos (120 pulsos, vals a 180 o balada a 60),
porque las escenas del motor cortan en segundos enteros: así los cortes caen a compás.
Quién elige el estilo: tools/animado/musica-estilo.js.
"""
import sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import fftconvolve, butter, sosfilt

SR = 44100
# Estilo → sonoridad medida (LUFS) antes de igualar; todos salen a OBJETIVO para que ninguno suene más fuerte que otro
OBJETIVO = -18.0
NIVEL = {"ukelele": -14.4, "marimba": -14.3, "palmas": -14.2, "pizzicato": -12.2, "lofi": -15.0, "piano": -14.2, "caja": -12.4, "festiva": -13.3}
ESTILOS = list(NIVEL)
f = lambda m: 440 * 2 ** ((m - 69) / 12)


class Pista:
    def __init__(self, dur, rng):
        self.n = int(dur * SR); self.dur = dur; self.rng = rng
        self.seco = np.zeros((self.n, 2)); self.eco = np.zeros((self.n, 2))

    def pon(self, onda, t, amp=1.0, pan=0.0, eco=0.25):
        s = int(t * SR)
        if s >= self.n or s < 0: return
        onda = onda[:self.n - s] * amp
        st = np.column_stack([onda * np.sqrt((1 - pan) / 2), onda * np.sqrt((1 + pan) / 2)])
        self.seco[s:s + len(onda)] += st; self.eco[s:s + len(onda)] += st * eco

    def final(self, sala=1.2):
        m = int(sala * SR); t = np.arange(m) / SR
        r = np.random.default_rng(7)
        ir = r.standard_normal((m, 2)) * np.exp(-t * 5 / sala)[:, None]
        ir = sosfilt(butter(2, 4500, "low", fs=SR, output="sos"), ir, axis=0); ir /= np.sqrt((ir ** 2).sum(0))
        mix = self.seco + np.column_stack([fftconvolve(self.eco[:, c], ir[:, c])[:self.n] for c in (0, 1)])
        mix = sosfilt(butter(2, 45, "high", fs=SR, output="sos"), mix, axis=0)
        mix = mix / (np.sqrt(np.mean(mix ** 2)) + 1e-9) * 0.15        # mismo volumen medio en todos los estilos
        mix = np.tanh(mix * 1.1) / 1.1                                  # sin picos bruscos
        mix *= 0.89 / max(0.89, np.max(np.abs(mix)))
        a, z = int(0.02 * SR), int(1.0 * SR)
        mix[:a] *= np.linspace(0, 1, a)[:, None]; mix[-z:] *= np.linspace(1, 0, z)[:, None]
        return mix


# ---------------- instrumentos ----------------
def _t(L): return np.arange(int(L * SR)) / SR


def cuerda(fr, L=1.2, brillo=0.5, apag=0.996, rng=None):
    """Cuerda pulsada (Karplus-Strong por bloques): ukelele, pizzicato."""
    N = max(2, round(SR / fr - .5)); n0 = int(L * SR); paso = (N + .5) * fr / SR      # el filtro añade media muestra: se corrige la afinación
    n = int(n0 * paso) + 2
    x = rng.uniform(-1, 1, N)
    for _ in range(int((1 - brillo) * max(6, N / 10)) + 1): x = (x + np.roll(x, 1)) / 2
    x -= x.mean(); x /= np.max(np.abs(x)) + 1e-9
    out = np.empty(n); i = 0
    while i < n:
        k = min(N, n - i); out[i:i + k] = x[:k]; i += k
        x = apag * (x + np.roll(x, 1)) / 2
    out = np.interp(np.arange(n0) * paso, np.arange(n), out)
    out[-200:] *= np.linspace(1, 0, 200)
    return out


def lamina(fr, L=0.9, metal=False):
    """Marimba / xilófono (metal=False) o carillón / caja de música (metal=True)."""
    t = _t(L)
    if metal:
        return (np.sin(2*np.pi*fr*t)*np.exp(-t*3.2) + .45*np.sin(2*np.pi*fr*2.76*t)*np.exp(-t*7) + .2*np.sin(2*np.pi*fr*5.4*t)*np.exp(-t*14)) * np.minimum(1, t*900)
    return (np.sin(2*np.pi*fr*t)*np.exp(-t*7) + .35*np.sin(2*np.pi*fr*3.93*t)*np.exp(-t*20) + .12*np.sin(2*np.pi*fr*9.2*t)*np.exp(-t*45)) * np.minimum(1, t*700)


def tecla(fr, L=2.4):
    """Piano de fieltro."""
    t = _t(L); s = np.zeros_like(t)
    for k in range(1, 8):
        fk = fr * k * np.sqrt(1 + 0.0004 * k * k)
        if fk < 9000: s += np.sin(2*np.pi*fk*t + k) * 0.55 ** (k-1) * np.exp(-t * (1.3 + .8*k))
    return s * np.minimum(1, t*180) * np.minimum(1, (L - t) * 20)


def electrico(fr, L=1.8):
    """Piano eléctrico suave (FM)."""
    t = _t(L); mod = 1.3 * np.exp(-t*5) * np.sin(2*np.pi*fr*2*t)
    return np.sin(2*np.pi*fr*t + mod) * np.exp(-t*1.8) * np.minimum(1, t*150) * np.minimum(1, (L - t)*12) * (1 + .12*np.sin(2*np.pi*4.5*t))


def silbido(fr, L, rng):
    t = _t(L); vib = 1 + .006*np.sin(2*np.pi*5.5*t) * np.minimum(1, t*5)
    aire = sosfilt(butter(2, [fr*.9, fr*1.15], "band", fs=SR, output="sos"), rng.standard_normal(len(t)))
    return (np.sin(2*np.pi*np.cumsum(fr*vib)/SR) + .25*aire) * np.minimum(1, t*25) * np.minimum(1, np.maximum(0, (L - t)*18))


def bajo(fr, L=0.5):
    t = _t(L); return (np.sin(2*np.pi*fr*t) + .3*np.sin(4*np.pi*fr*t)) * np.exp(-t*4.5) * np.minimum(1, t*200) * np.minimum(1, (L - t)*40)


def bombo(suave=False):
    t = _t(.28); return np.sin(2*np.pi*(48*t - (3 if not suave else 1.5)*np.exp(-t*30))) * np.exp(-t*13)


def ruido(L, lo, hi, caida, rng):
    t = _t(L); return sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), rng.standard_normal(len(t))) * np.exp(-t*caida)


def palma(rng):
    g = np.zeros(int(.2*SR))
    for d in (0, .011, .022):
        h = ruido(.17, 900, 3200, 32, rng); s = int(d*SR); g[s:s+len(h)] += h[:len(g)-s]
    return g


def cascabel(rng):
    t = _t(.16); return sum(np.sin(2*np.pi*fr*t) for fr in (4100, 5300, 6700, 7900)) * .25 * np.exp(-t*26) + .5*ruido(.16, 5000, 11000, 30, rng)


# ---------------- armonía y melodía ----------------
MAY = [0, 2, 4, 5, 7, 9, 11]
PROGS = {  # grados de la escala mayor (0 = tónica)
    "alegre": [[0, 4, 5, 3], [0, 3, 0, 4], [0, 5, 3, 4], [0, 3, 4, 3]],
    "suave": [[0, 5, 3, 4], [3, 0, 3, 4], [0, 2, 3, 4], [5, 3, 0, 4]],
    "fiesta": [[0, 0, 3, 4], [0, 4, 0, 4], [0, 3, 4, 0], [0, 5, 1, 4]],
}


def grado(g, base): return base + 12 * (g // 7) + MAY[g % 7]
def acorde(g, base, sept=False): return [grado(g + k, base) for k in ((0, 2, 4, 6) if sept else (0, 2, 4))]


def melodia(rng, prog, pasos, densidad):
    """Frase de 2 compases con motivo, que se repite con respuesta (A A' B A'): suena a canción, no a notas al azar."""
    def motivo():
        r = rng.random(pasos) < densidad; r[0] = True
        return r
    A, B = motivo(), motivo()
    giro = rng.integers(-2, 3, pasos)
    out = []
    for c in range(4):
        ritmo = B if c == 2 else A; notas = []; g = prog[c % len(prog)] + int(rng.choice([0, 2, 4])) if c == 0 else g
        base = prog[c % len(prog)]
        for p in range(pasos):
            if not ritmo[p]: continue
            if p % (pasos // 2 if pasos % 2 == 0 else pasos) == 0:
                cand = [base + k + 7*o for k in (0, 2, 4) for o in (0, 1)]; g = min(cand, key=lambda x: (abs(x - g), x))
            else: g += int(np.sign(giro[p])) if giro[p] else 0
            g = int(np.clip(g, 0, 11)); notas.append((p, g))
        out.append(notas)
    return out


def componer(estilo, semilla, dur):
    rng = np.random.default_rng(semilla * 101 + ESTILOS.index(estilo)); P = Pista(dur, rng)
    tono = int(rng.choice([0, 2, 3, 5, 7])) ; var = semilla % 4
    clase = {"lofi": "suave", "piano": "suave", "caja": "suave", "festiva": "fiesta"}.get(estilo, "alegre")
    prog = PROGS[clase][int(rng.integers(4))]
    base = 60 + (tono if tono <= 5 else tono - 12)
    compas = 2.0; nc = int(np.ceil(dur / compas)) + 1
    entra = lambda c: c >= (0 if dur < 12 else 1)          # la percusión completa entra en el 2.º compás

    if estilo == "ukelele":            # rasgueo isleño + melodía de ukelele
        pat = [[0, 1, 1.5, 2.5, 3, 3.5], [0, 1, 2, 2.5, 3.5], [0, .5, 1.5, 2, 3, 3.5], [0, 1.5, 2, 3]][var]
        mel = melodia(rng, prog, 8, .5)
        for c in range(nc):
            T = c*compas; ch = acorde(prog[c % 4], base); notas = [ch[0]+12, ch[1]+12, ch[2]+12 if ch[2]+12 < 80 else ch[2], ch[0]+24 if ch[0] < 62 else ch[1]]
            for k, b in enumerate(pat):
                orden = notas if k % 2 == 0 else notas[::-1]
                for j, m in enumerate(orden): P.pon(cuerda(f(m), .7, .55, .993, rng), T + b*.5 + j*.011, .20 if b % 1 == 0 else .14, -.25, .18)
            P.pon(bajo(f(ch[0]-24)), T, .5, 0, .05); P.pon(bajo(f(ch[2]-24)), T+1, .4, 0, .05)
            for p, g in mel[c % 4]: P.pon(cuerda(f(grado(g, base+12)), .9, .75, .995, rng), T + p*.25, .42, .25, .3)
            if entra(c):
                for b in range(8): P.pon(ruido(.05, 5000, 12000, 70, rng), T + b*.25, .10 if b % 2 else .05, .4, .1)
                for b in (1, 3): P.pon(ruido(.08, 1500, 4000, 45, rng), T + b*.5, .22, .1, .2)

    elif estilo == "marimba":          # ostinato sincopado + maracas
        pat = [[0, 3, 6, 8, 11, 14], [0, 3, 6, 10, 12], [0, 2, 5, 8, 10, 13], [0, 4, 6, 10, 12, 14]][var]
        mel = melodia(rng, prog, 8, .55)
        for c in range(nc):
            T = c*compas; ch = acorde(prog[c % 4], base)
            for k, s in enumerate(pat): P.pon(lamina(f(ch[k % 3] + (0 if k % 2 else 12) - 12), .7), T + s*.125, .42, -.3, .2)
            P.pon(lamina(f(ch[0]-24), .9), T, .7, 0, .1); P.pon(lamina(f(ch[2]-24), .9), T+1.25, .5, 0, .1)
            for p, g in mel[c % 4]: P.pon(lamina(f(grado(g, base+12)), .8), T + p*.25, .5, .3, .3)
            if entra(c):
                for s in range(16): P.pon(ruido(.04, 4500, 11000, 90, rng), T + s*.125, .13 if s % 4 == 2 else .06, .45, .1)
                P.pon(bombo(True), T, .45, 0, .05); P.pon(bombo(True), T+.75, .3, 0, .05); P.pon(bombo(True), T+1, .4, 0, .05)

    elif estilo == "palmas":           # palmas, bajo saltarín y silbido
        mel = melodia(rng, prog, 8, .45)
        for c in range(nc):
            T = c*compas; ch = acorde(prog[c % 4], base)
            for b, k in zip((0, .75, 1, 1.75), (0, 0, 2, 1)): P.pon(bajo(f(ch[k]-24), .4), T+b, .6, 0, .04)
            P.pon(bombo(), T, .75, 0, .04); P.pon(bombo(), T+1, .7, 0, .04)
            if var % 2: P.pon(bombo(), T+1.25, .45, 0, .04)
            for b in ((.5, 1.5) if c % 2 == 0 or not entra(c) else (.5, 1.5, 1.75)): P.pon(palma(rng), T+b, .55, .05, .35)
            for b in (.25, .75, 1.25, 1.75):
                for m in ch: P.pon(cuerda(f(m+12), .25, .6, .985, rng), T+b, .13, -.35, .15)
            if entra(c):
                ns = mel[c % 4]
                for i, (p, g) in enumerate(ns):
                    L = min(.5, ((ns[i+1][0] if i+1 < len(ns) else 8) - p)*.25); P.pon(silbido(f(grado(g, base+24)), L, rng), T + p*.25, .17, .2, .45)

    elif estilo == "pizzicato":        # cuerdas pellizcadas, curioso y juguetón
        mel = melodia(rng, prog, 16 if var % 2 else 8, .4 if var % 2 else .6); paso = .125 if var % 2 else .25
        for c in range(nc):
            T = c*compas; ch = acorde(prog[c % 4], base)
            for b, m in zip((0, .5, 1, 1.5), (ch[0]-24, ch[2]-24, ch[0]-24, ch[1]-12)): P.pon(cuerda(f(m), .5, .25, .985, rng), T+b, .75, -.1, .25)
            for b in (.25, .75, 1.25, 1.75):
                for j, m in enumerate(ch[1:]): P.pon(cuerda(f(m), .3, .35, .98, rng), T+b, .28, -.4 + .2*j, .25)
            for p, g in mel[c % 4]: P.pon(cuerda(f(grado(g, base+12)), .45, .45, .988, rng), T + p*paso, .6, .3, .35)
            if entra(c): P.pon(lamina(f(ch[2]+24), .3), T+1.75, .15, .5, .4); P.pon(ruido(.03, 2500, 6000, 120, rng), T+.5, .25, .2, .2); P.pon(ruido(.03, 2500, 6000, 120, rng), T+1.5, .25, .2, .2)

    elif estilo == "lofi":             # piano eléctrico y ritmo suave con balanceo
        mel = melodia(rng, prog, 8, .35); sw = .045
        for c in range(nc):
            T = c*compas; ch = acorde(prog[c % 4], base - 12, True)
            for j, m in enumerate(ch): P.pon(electrico(f(m+12 if m < 55 else m)), T + j*.012, .20, -.2+.13*j, .3); P.pon(electrico(f(m+12 if m < 55 else m), .8), T+1.25+sw, .10, -.2+.13*j, .3)
            P.pon(bajo(f(ch[0]-12 if ch[0] > 50 else ch[0]), .9), T, .6, 0, .03); P.pon(bajo(f(ch[2]-12), .5), T+1.25+sw, .4, 0, .03)
            for p, g in mel[c % 4]: P.pon(electrico(f(grado(g, base+12)), 1.1), T + p*.25 + (sw if p % 2 else 0), .20, .3, .45)
            P.pon(bombo(True), T, .7, 0, .03); P.pon(bombo(True), T+(.75 if var % 2 else 1.25)+sw, .5, 0, .03)
            if entra(c):
                for b in (.5, 1.5): P.pon(ruido(.14, 700, 3500, 26, rng), T+b, .35, .05, .3)
                for b in range(8): P.pon(ruido(.04, 6000, 12000, 80, rng), T+b*.25+(sw if b % 2 else 0), .07, .35, .05)

    elif estilo == "piano":            # balada tranquila a 60: arpegio de fieltro
        arp = [[0, 2, 1, 2], [0, 1, 2, 1], [0, 2, 3, 2], [0, 1, 2, 3]][var]; mel = melodia(rng, prog, 4, .6)
        for c in range(nc):
            T = c*compas; ch = acorde(prog[c % 4], base - 12); ch4 = ch + [ch[0]+12]
            P.pon(tecla(f(ch[0]-12), 2.6), T, .5, -.2, .35)
            for s in range(8): P.pon(tecla(f(ch4[arp[s % 4]]), 1.2), T + s*.25, .20 if s % 4 else .26, -.25, .4)
            for p, g in mel[c % 4]: P.pon(tecla(f(grado(g, base+12)), 2.0), T + p*.5, .34, .2, .5)
            if entra(c):
                t = _t(2.2); colchon = sum(np.sin(2*np.pi*f(m+12)*t*(1+d)) for m in ch for d in (-.002, .002)) * np.sin(np.pi*t/2.2)**2
                P.pon(colchon, T, .028, 0, .6)

    elif estilo == "caja":             # caja de música, vals (compás de 1 s)
        mel = melodia(rng, prog, 6, .6)
        for c in range(nc):
            T = c*compas; ch = acorde(prog[c % 4], base)
            for v in (0, 1):
                P.pon(lamina(f(ch[0] if v == 0 else ch[2]), 1.6, True), T+v, .42, -.3, .4)
                for k in (1, 2):
                    for m in ch[1:]: P.pon(lamina(f(m+12), .9, True), T+v+k/3, .13, -.1, .4)
            for p, g in mel[c % 4]: P.pon(lamina(f(grado(g, base+24)), 1.6, True), T + p/3, .34, .25, .5)
            if entra(c) and var % 2: P.pon(cuerda(f(ch[0]-24), .9, .2, .99, rng), T, .4, 0, .2); P.pon(cuerda(f(ch[2]-24), .9, .2, .99, rng), T+1, .35, 0, .2)

    elif estilo == "festiva":          # cascabeles y carillón (melodía propia, ningún villancico)
        mel = melodia(rng, prog, 8, .6)
        for c in range(nc):
            T = c*compas; ch = acorde(prog[c % 4], base)
            for b in range(4): P.pon(cascabel(rng), T+b*.5, .30, .35, .2); P.pon(cascabel(rng), T+b*.5+.25, .15, .35, .2)
            for b, k in zip((0, .5, 1, 1.5), (0, 2, 0, 2)): P.pon(cuerda(f(ch[k]-24), .5, .3, .988, rng), T+b, .7, -.1, .2)
            for b in (.25, .75, 1.25, 1.75):
                for m in ch: P.pon(cuerda(f(m), .3, .4, .98, rng), T+b, .2, -.35, .2)
            for p, g in mel[c % 4]: P.pon(lamina(f(grado(g, base+12)), 1.3, True), T + p*.25, .42, .2, .45)
            if entra(c): P.pon(bombo(True), T, .45, 0, .05); P.pon(bombo(True), T+1, .4, 0, .05)

    return P.final({"piano": 2.0, "caja": 1.8, "festiva": 1.6, "lofi": 1.2}.get(estilo, .9))


if __name__ == "__main__":
    out, semilla = sys.argv[1], int(sys.argv[2]); dur = float(sys.argv[3]) if len(sys.argv) > 3 else 24
    estilo = sys.argv[4] if len(sys.argv) > 4 else ESTILOS[semilla % len(ESTILOS)]
    if estilo not in ESTILOS: sys.exit(f"Estilo desconocido: {estilo}. Hay: {', '.join(ESTILOS)}")
    wavfile.write(out, SR, (componer(estilo, semilla, dur) * 10 ** ((OBJETIVO - NIVEL[estilo]) / 20) * 32767).astype(np.int16))
