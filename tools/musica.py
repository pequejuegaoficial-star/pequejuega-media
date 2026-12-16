"""Música original de Peque Juega tocada con instrumentos GRABADOS (no sintetizados).

Las melodías y los acompañamientos son propios (escritos aquí abajo); el sonido sale de MuseScore_General,
un banco de instrumentos libre (licencia MIT, con partes CC0 y dominio público: no exige atribución en los vídeos).
  apt-get install -y fluidsynth musescore-general-soundfont && pip install mido numpy

Uso:  python3 tools/musica.py <salida.wav> <estilo> <tema 0-2> <tono 0-3> [segundos]
      python3 tools/musica.py --biblioteca        → rehace music/<estilo>-<n>.m4a (lo que usa el motor de reels)

Estilos (elegidos por Jorge el 16-dic-2026: ukelele, marimba, lofi y piano; guitarra y bossa, nuevos).
DESCARTADOS por Jorge: palmas, pizzicato, caja de música y festiva (sonaban artificiales). No volver a usarlos.
Compás = 2 s exactos, para que los cortes de escena (segundos enteros) caigan a tiempo.
"""
import os, re, subprocess, sys, tempfile
import numpy as np
import mido

BANCO = next((p for p in ("/usr/share/sounds/sf3/MuseScore_General_Full.sf3", "/usr/share/sounds/sf3/MuseScore_General.sf3") if os.path.exists(p)), None)
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ESTILOS = ["ukelele", "marimba", "lofi", "piano", "guitarra", "bossa"]
LUFS = -18.0
C8 = 0.25                                   # una corchea, en segundos
ESCALA = [0, 2, 4, 5, 7, 9, 11]

# Temas: (acordes por compás, melodía por compás). Melodía: grado:corcheas · ' octava arriba · , octava abajo · - silencio
TEMAS = {
 "ukelele": [
  ("1 5 6 4 1 5 4 1", ["3:1 5:1 5:2 6:1 5:1 3:2", "2:1 5:1 5:2 4:1 3:1 2:2", "1:1 3:1 3:2 5:1 3:1 1:2", "1:1 4:1 6:2 5:1 4:1 6:2", "3:1 5:1 5:2 6:1 5:1 1':2", "7:2 5:2 2':2 7:2", "6:2 4:1 6:1 5:1 4:1 2:2", "1:4 -:4"]),
  ("1 6 4 5 1 6 4 1", ["5:3 3:1 5:2 1':2", "6:3 5:1 3:2 1:2", "4:1 5:1 6:2 6:1 5:1 4:2", "5:6 -:2", "5:3 3:1 5:2 1':2", "1':3 7:1 6:2 3:2", "4:1 6:1 1':2 6:1 5:1 4:2", "3:2 1:4 -:2"]),
  ("4 1 5 6 4 1 5 1", ["6:2 1':2 6:1 5:1 4:2", "5:2 3:1 1:1 3:4", "2:1 3:1 5:2 5:2 2:2", "3:2 1:2 6,:4", "6:2 1':2 2':1 1':1 6:2", "5:2 1':2 5:2 3:2", "2:1 3:1 5:2 7:1 6:1 5:2", "1':4 -:4"])],
 "marimba": [
  ("1 4 1 5 1 4 5 1", ["1:1 3:1 5:1 3:1 1':1 5:1 3:2", "4:1 6:1 1':1 6:1 4:2 6:2", "5:1 3:1 5:1 1':2 5:1 3:2", "2:1 5:1 7:1 5:1 2':2 -:2", "1:1 3:1 5:1 3:1 1':1 5:1 3:2", "4:1 6:1 1':1 6:1 2':1 1':1 6:2", "7:1 5:1 7:1 2':2 7:1 5:2", "1':3 5:1 1':2 -:2"]),
  ("1 6 2 5 1 6 5 1", ["3:2 3:1 5:2 5:1 3:2", "1:2 1:1 3:2 3:1 6:2", "4:2 4:1 6:2 6:1 4:2", "5:1 4:1 2:1 5:3 -:2", "3:2 3:1 5:2 5:1 1':2", "6:2 6:1 1':2 1':1 6:2", "7:1 6:1 5:1 2:1 5:2 7:2", "1':2 1':1 1':3 -:2"]),
  ("1 1 4 5 1 1 5 1", ["5:1 -:1 5:1 6:1 5:1 3:1 1:2", "3:1 -:1 3:1 5:1 3:1 1:1 5,:2", "4:1 -:1 4:1 6:1 4:1 6:1 1':2", "7:1 -:1 5:1 7:1 2':2 -:2", "1':1 -:1 5:1 6:1 5:1 3:1 1:2", "3:1 -:1 3:1 5:1 1':1 5:1 3:2", "2:1 4:1 5:1 7:1 5:1 4:1 2:2", "1:2 5:1 1':3 -:2"])],
 "lofi": [
  ("4 3 2 1 4 3 2 1", ["-:2 3':2 1':1 6:1 5:2", "-:2 5:2 7:1 5:1 3:2", "-:2 4:1 6:1 1':2 6:2", "5:4 -:4", "-:2 3':2 1':1 6:1 1':2", "7:2 5:1 7:1 2':2 7:2", "6:2 4:1 2:1 4:2 6:2", "5:3 3:1 1:4"]),
  ("1 6 2 5 1 6 4 5", ["3:3 5:1 7:4", "1':3 5:1 3:4", "4:3 6:1 1':2 6:2", "5:2 4:2 2:4", "3:3 5:1 7:2 2':2", "1':2 6:1 5:1 3:4", "6:2 1':2 6:1 5:1 4:2", "2:2 4:2 5:4"]),
  ("6 4 1 5 6 4 1 5", ["1':2 3':2 1':1 7:1 6:2", "-:2 6:2 1':2 6:2", "5:2 3:1 5:1 1':4", "7:2 5:2 2:4", "1':2 3':2 5':1 3':1 1':2", "-:2 6:1 1':1 4':2 1':2", "5:2 3:1 5:1 3:4", "2:1 3:1 5:2 5:4"])],
 "piano": [
  ("1 5 6 4 1 5 4 1", ["3':3 2':1 1':2 5:2", "2':3 1':1 7:2 5:2", "1':3 7:1 6:2 3:2", "6:2 1':2 4':2 3':2", "3':3 5':1 3':2 1':2", "2':2 7:1 2':1 5':2 2':2", "1':2 6:2 4:2 6:2", "5:2 1':4 -:2"]),
  ("6 4 1 5 6 4 5 1", ["3':2 1':1 3':1 5':2 3':2", "4':2 1':1 4':1 6:4", "5':2 3':1 1':1 5:2 1':2", "2':2 7:1 2':1 5:4", "3':2 1':1 3':1 5':2 6':2", "4':2 6':1 4':1 1':4", "2':2 3':1 2':1 7:2 5:2", "1':6 -:2"]),
  ("1 3 4 5 1 6 4 1", ["5:2 1':2 3':3 2':1", "2':2 7:2 5:2 7:2", "1':2 6:2 4':3 3':1", "2':4 5:2 7:2", "5:2 1':2 3':3 5':1", "3':2 1':2 6:2 1':2", "4':2 3':1 1':1 6:2 1':2", "3':2 1':4 -:2"])],
 "guitarra": [
  ("1 4 1 5 6 4 5 1", ["3:2 5:2 1':3 7:1", "6:2 4:1 6:1 1':4", "5:2 3:1 5:1 3:2 1:2", "2:2 5:4 -:2", "1':2 3':2 1':1 7:1 6:2", "6:2 1':2 6:1 5:1 4:2", "5:2 7:1 2':1 7:2 5:2", "1':6 -:2"]),
  ("1 5 4 1 1 5 4 1", ["1':1 7:1 5:2 3:1 5:1 1':2", "7:1 5:1 2:2 5:4", "6:1 5:1 4:2 1':1 6:1 4:2", "5:2 3:2 1:4", "1':1 7:1 5:2 3':1 1':1 5:2", "2':1 7:1 5:2 7:2 2':2", "1':1 6:1 4:2 6:1 1':1 4':2", "3':2 1':4 -:2"]),
  ("6 1 4 5 6 1 5 1", ["6:2 1':1 6:1 3:4", "5:2 1':1 5:1 3:4", "4:2 6:1 1':1 6:2 4:2", "5:2 7:2 2':4", "3':2 1':1 6:1 1':4", "5:1 1':1 3':2 1':1 5:1 3:2", "2:1 5:1 7:2 5:1 7:1 2':2", "1':4 -:4"])],
 "bossa": [
  ("1 6 2 5 1 6 2 5", ["5:3 3:1 -:1 5:1 7:2", "6:3 5:1 -:1 3:1 1:2", "4:3 6:1 -:1 1':1 6:2", "5:3 4:1 2:4", "5:3 3:1 -:1 5:1 2':2", "1':3 6:1 -:1 5:1 3:2", "6:1 4:1 6:1 1':1 -:1 2':1 1':2", "7:3 5:1 5:4"]),
  ("4 3 2 1 4 3 2 1", ["1':1 6:1 -:1 1':1 -:1 3':1 1':2", "7:1 5:1 -:1 7:1 -:1 2':1 7:2", "6:1 4:1 -:1 6:1 -:1 1':1 6:2", "5:3 3:5", "1':1 6:1 -:1 1':1 -:1 5':1 3':2", "2':1 7:1 -:1 5:1 -:1 7:1 2':2", "1':1 6:1 -:1 4:1 -:1 6:1 4:2", "3:3 1:5"]),
  ("1 2 5 1 6 2 5 1", ["3:1 5:2 3:1 7:2 5:2", "6:1 4:2 6:1 1':4", "7:1 5:2 4:1 2:2 4:2", "3:3 5:5", "1':1 3':2 1':1 6:2 5:2", "4:1 6:2 1':1 2':4", "2':1 7:2 5:1 4:2 7:2", "1':3 5:5"])],
}

# Posturas reales de ukelele (cuerdas sol-do-mi-la) por acorde
UKE = {"C": "0003", "F": "2010", "G": "0232", "Am": "2000", "Dm": "2210", "Em": "0432", "D": "2220", "A": "2100", "Bm": "4222", "A#": "3211", "Gm": "0231", "F#m": "2120"}
NOTA = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
TONOS = {"ukelele": [0, 5, 7, 2], "marimba": [0, 5, 3, 7], "lofi": [3, 5, 0, 8], "piano": [0, 5, 2, 7], "guitarra": [7, 2, 0, 9], "bossa": [5, 0, 7, 3]}


def melodia(linea):
    t = 0; out = []
    for tok in linea.split():
        g, l = tok.split(":"); l = int(l)
        if g != "-": out.append((t, ESCALA[int(g[0]) - 1] + 12 * (g.count("'") - g.count(",")), l))
        t += l
    assert t == 8, linea
    return out


class Banda:
    def __init__(self, semilla):
        self.ev = []; self.canal = {}; self.rng = np.random.default_rng(semilla)

    def inst(self, nombre, banco, prog, vol=100, pan=64, sala=40, coro=0):
        c = 9 if banco == 128 else [i for i in range(16) if i != 9][len([1 for v in self.canal.values() if v[0] != 9])]
        self.canal[nombre] = (c, banco, prog, vol, pan, sala, coro)

    def nota(self, nombre, n, t, dur, vel, suelto=.006):
        """Toca con pequeñas diferencias de tiempo y fuerza, como una persona."""
        t = max(0, t + self.rng.normal(0, suelto)); v = int(np.clip(vel + self.rng.normal(0, 4), 12, 122)); c = self.canal[nombre][0]
        self.ev += [(t, 1, c, int(n), v), (t + max(.04, dur), 0, c, int(n), 0)]

    def midi(self, ruta):
        mid = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); mid.tracks.append(tr)   # 120 pulsos/min → 960 ticks por segundo
        for c, banco, prog, vol, pan, sala, coro in self.canal.values():
            if c != 9: tr.append(mido.Message("control_change", channel=c, control=0, value=banco))
            tr.append(mido.Message("program_change", channel=c, program=prog))
            for k, v in ((7, vol), (10, pan), (91, sala), (93, coro)): tr.append(mido.Message("control_change", channel=c, control=k, value=v))
        ult = 0
        for t, on, c, n, v in sorted(self.ev, key=lambda e: (e[0], e[1])):
            k = int(round(t * 960)); tr.append(mido.Message("note_on" if on else "note_off", channel=c, note=n, velocity=v, time=k - ult)); ult = k
        mid.save(ruta)


def triada(grado, tono, sept=False):
    i = grado - 1; return [tono + ESCALA[(i + k) % 7] + 12 * ((i + k) // 7) for k in ((0, 2, 4, 6) if sept else (0, 2, 4))]


def cerca(notas, centro):
    """Coloca el acorde alrededor de una altura, para que los cambios suenen enlazados."""
    return sorted(min((n % 12 + 12 * o for o in range(11)), key=lambda x: abs(x - centro + .1)) for n in notas)


def componer(estilo, tema, tono, dur):
    B = Banda(1000 * ESTILOS.index(estilo) + 10 * tema + tono); raiz = TONOS[estilo][tono % 4]
    prog, mel = TEMAS[estilo][tema % 3]; prog = [int(x) for x in prog.split()]; nc = int(np.ceil(dur / 2)) + 1
    nt = B.nota; alto = 60 + raiz if raiz <= 5 else 48 + raiz                      # do central ± media octava

    if estilo == "ukelele":
        B.inst("uke", 8, 24, 92, 48, 34); B.inst("solo", 8, 24, 118, 78, 46); B.inst("bajo", 0, 32, 92, 64, 12); B.inst("perc", 128, 40, 70, 70, 25)
        rasg = [[(0, "D", 88), (2, "D", 74), (3, "U", 58), (5, "U", 64), (6, "D", 76), (7, "U", 56)], [(0, "D", 90), (2, "D", 66), (3, "U", 60), (4, "D", 80), (6, "D", 66), (7, "U", 60)], [(0, "D", 88), (3, "U", 66), (4, "D", 72), (5, "U", 54), (6, "D", 76), (7, "U", 58)]][tema]
        for c in range(nc):
            T = c * 2.0; ch = triada(prog[c % 8], raiz); nom = NOTA[ch[0] % 12] + ("m" if (ch[1] - ch[0]) == 3 else "")
            cuerdas = [67 + int(UKE[nom][0]), 60 + int(UKE[nom][1]), 64 + int(UKE[nom][2]), 69 + int(UKE[nom][3])]
            for k, (p, sentido, v) in enumerate(rasg):
                sig = rasg[k + 1][0] if k + 1 < len(rasg) else 8; orden = cuerdas if sentido == "D" else cuerdas[:0:-1]
                for j, n in enumerate(orden): nt("uke", n, T + p * C8 + j * (.014 if sentido == "D" else .010) + (.02 if p % 2 else 0), (sig - p) * C8 * .95, v - 3 * j, .003)
            q = cerca([ch[0], ch[2]], 40); r = [n for n in q if n % 12 == ch[0] % 12][0]; f5 = [n for n in q if n % 12 == ch[2] % 12][0]
            nt("bajo", r, T, .85, 84); nt("bajo", f5, T + 1, .8, 74)
            for p, g, l in melodia(mel[c % 8]): nt("solo", alto + 12 + g, T + p * C8 + (.02 if p % 2 else 0), l * C8 * 1.1, 100 if p % 4 == 0 else 88)
            if c >= 1:
                for p in range(8): nt("perc", 70, T + p * C8 + (.02 if p % 2 else 0), .08, 60 if p % 2 == 0 else 38)
                for p in (2, 6): nt("perc", 37, T + p * C8, .1, 46)

    elif estilo == "marimba":
        B.inst("mel", 0, 12, 120, 76, 42); B.inst("acomp", 0, 12, 88, 44, 36); B.inst("bajo", 0, 32, 92, 64, 12); B.inst("perc", 128, 0, 78, 64, 25)
        ost = [[0, 3, 6], [0, 2, 3, 5, 6], [0, 3, 4, 6, 7]][tema]
        for c in range(nc):
            T = c * 2.0; ch = triada(prog[c % 8], raiz); v = cerca(ch, 57); r = cerca(ch[:1], 40)[0]; q = cerca(ch[2:], 43)[0]
            for k, p in enumerate(ost):
                for n in ((v[0], v[2]) if k % 2 == 0 else (v[1],)): nt("acomp", n, T + p * C8, .3, 78 if p == 0 else 64)
            for n, p, w in ((r, 0, 88), (r, 3, 66), (q, 4, 80), (q, 7, 60)): nt("bajo", n, T + p * C8, .3, w)
            for p, g, l in melodia(mel[c % 8]):
                nt("mel", alto + 12 + g, T + p * C8, .4, 104 if p % 4 == 0 else 90)
                if l >= 3 and c % 4 == 3: [nt("mel", alto + 12 + g, T + (p + 1 + i / 2) * C8, .12, 52 + 5 * i) for i in range(4)]   # redoble al final de frase
            if c >= 1:
                for p in range(16): nt("perc", 70, T + p * C8 / 2, .05, 62 if p % 4 == 2 else 36)
                for p in (0, 4): nt("perc", 36, T + p * C8, .2, 70)
                for p, n, w in ((1.5, 64, 50), (3, 63, 62), (5, 64, 52), (6, 63, 60), (7, 63, 46)): nt("perc", n, T + p * C8, .1, w)

    elif estilo == "lofi":
        B.inst("ep", 0, 4, 100, 58, 44, 30); B.inst("mel", 0, 4 if tema != 1 else 11, 102, 78, 60, 20); B.inst("bajo", 0, 32, 102, 64, 8); B.inst("bat", 128, 40, 88, 64, 22); sw = .035
        for c in range(nc):
            T = c * 2.0; ch = triada(prog[c % 8], raiz, True); v = cerca(ch[1:] + [ch[0] + 14], 60); r = cerca(ch[:1], 38)[0]
            for j, n in enumerate(v): nt("ep", n, T + .012 * j, 1.15, 66 - 3 * j); nt("ep", n, T + 5 * C8 + sw + .01 * j, .62, 48)
            nt("bajo", r, T, .9, 88); nt("bajo", r, T + 5 * C8 + sw, .28, 66); nt("bajo", cerca(ch[2:3], r + 4)[0], T + 6 * C8, .45, 74)
            for p, g, l in melodia(mel[c % 8]): nt("mel", alto + (12 if alto < 62 else 0) + g, T + p * C8 + (sw if p % 2 else 0), l * C8 * .98, 76 if p % 4 == 0 else 64, .010)
            for p, w in ((0, 82), (3, 46), (5, 68)): nt("bat", 36, T + p * C8 + (sw if p % 2 else 0), .2, w)
            if c >= 1:
                for p in (2, 6): nt("bat", 38, T + p * C8 + .012, .2, 66)
                for p in range(8): nt("bat", 42, T + p * C8 + (sw if p % 2 else 0), .08, 44 if p % 2 == 0 else 28)

    elif estilo == "piano":                     # piano con cuerdas, contrabajo y escobillas: tranquilo pero con pulso
        B.inst("pia", 8, 0, 108, 60, 50); B.inst("cue", 0, 49, 62, 70, 62); B.inst("bajo", 0, 32, 80, 64, 14); B.inst("bat", 128, 40, 62, 66, 28); B.inst("chelo", 0, 42, 60, 46, 58)
        arp = [[0, 2, 1, 2, 0, 2, 1, 2], [0, 1, 2, 1, 2, 1, 2, 1], [0, 2, 1, 2, 1, 2, 0, 2]][tema]
        for c in range(nc):
            T = c * 2.0; ch = triada(prog[c % 8], raiz); v = cerca(ch, 55); r = cerca(ch[:1], 43)[0]
            nt("pia", r, T, 1.9, 66)
            for p, k in enumerate(arp): nt("pia", v[k], T + p * C8, .42, 54 if p % 4 == 0 else 42)
            for p, g, l in melodia(mel[c % 8]): nt("pia", (alto if alto > 62 else alto + 12) - 12 + g + (12 if g < 5 and alto < 62 else 0) * 0, T + p * C8, l * C8 * 1.15, 92 if p % 4 == 0 else 78, .009)
            if c >= 1:
                for n in cerca(ch, 65): nt("cue", n, T, 2.0, 50)
                nt("bajo", r - 12 if r > 45 else r, T, 1.0, 72); nt("bajo", cerca(ch[2:], 43)[0], T + 1.5, .45, 56)
                for p in range(8): nt("bat", 42 if p % 2 else 44, T + p * C8, .08, 40 if p % 2 == 0 else 26)
                for p in (2, 6): nt("bat", 38, T + p * C8, .2, 42)
            if c >= 4: nt("chelo", cerca(ch[1:2], 53)[0], T, 1.95, 58)

    elif estilo == "guitarra":                  # guitarra acústica arpegiada + segunda guitarra con la melodía
        B.inst("arp", 0, 25, 92, 44, 40); B.inst("mel", 0, 24, 118, 82, 46); B.inst("bajo", 0, 32, 84, 64, 12); B.inst("perc", 128, 40, 68, 66, 25)
        pat = [[0, 2, 3, 2, 1, 2, 3, 2], [0, 3, 2, 3, 1, 3, 2, 3], [0, 2, 1, 3, 0, 2, 1, 3]][tema]
        for c in range(nc):
            T = c * 2.0; ch = triada(prog[c % 8], raiz); r = cerca(ch[:1], 45)[0]; v = [r, cerca(ch[2:], 52)[0]] + [n for n in cerca(ch, 62) if n > 56][:3]; v += [v[-1] + 5] * (4 - len(v))
            for p, k in enumerate(pat): nt("arp", v[k], T + p * C8, 1.1 if k < 2 else .6, 80 if p % 4 == 0 else 62)
            nt("bajo", r - 12 if r > 43 else r, T, .95, 74); nt("bajo", cerca(ch[2:], 40)[0], T + 1, .9, 64)
            for p, g, l in melodia(mel[c % 8]): nt("mel", (alto if alto >= 60 else alto + 12) + g, T + p * C8, l * C8 * 1.1, 98 if p % 4 == 0 else 84)
            if c >= 2:
                for p in (0, 4): nt("perc", 36, T + p * C8, .2, 52)
                for p in (2, 6): nt("perc", 39 if False else 37, T + p * C8, .1, 44)
                for p in range(8): nt("perc", 70, T + p * C8, .06, 46 if p % 2 == 0 else 30)

    elif estilo == "bossa":
        B.inst("gui", 0, 24, 100, 46, 36); B.inst("mel", 0, [73, 11, 24][tema], [84, 100, 116][tema], 80, 56); B.inst("bajo", 0, 32, 100, 64, 10); B.inst("bat", 128, 40, 74, 64, 22)
        clave = [[0, 3, 4, 7], [1, 3, 6]]
        for c in range(nc):
            T = c * 2.0; ch = triada(prog[c % 8], raiz, True); v = cerca(ch[1:] + [ch[0] + 14], 58); r = cerca(ch[:1], 41)[0]; q = cerca(ch[2:3], 41)[0]
            for p in clave[c % 2]:
                for j, n in enumerate(v): nt("gui", n, T + p * C8 + .004 * j, .28, 70 - 2 * j)
            for n, p, l, w in ((r, 0, .7, 86), (q, 3, .2, 62), (q, 4, .7, 80), (r, 7, .2, 60)): nt("bajo", n, T + p * C8, l, w)
            for p, g, l in melodia(mel[c % 8]): nt("mel", (alto if alto >= 60 else alto + 12) + g + (12 if tema == 0 else 0), T + p * C8, l * C8 * .92, 84 if p % 4 == 0 else 74, .009)
            for p in range(8): nt("bat", 42, T + p * C8, .06, 44 if p % 2 == 0 else 32)
            if c >= 1:
                for p in ((0, 3, 6) if c % 2 else (2, 5)): nt("bat", 37, T + p * C8, .1, 58)
                for p in (0, 3.5, 4, 7.5): nt("bat", 36, T + p * C8, .15, 46)
    return B


def grabar(estilo, tema, tono, dur, salida):
    if not BANCO: sys.exit("Falta el banco de instrumentos: apt-get install -y fluidsynth musescore-general-soundfont")
    with tempfile.TemporaryDirectory() as d:
        componer(estilo, tema, tono, dur).midi(f"{d}/a.mid")
        subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.7", "-r", "44100", "-o", "synth.reverb.room-size=0.5", "-o", "synth.reverb.damp=0.35", "-o", "synth.reverb.level=0.7", "-F", f"{d}/a.wav", BANCO, f"{d}/a.mid"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        med = subprocess.run(["ffmpeg", "-nostdin", "-nostats", "-i", f"{d}/a.wav", "-t", str(dur), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
        gan = LUFS - float(re.findall(r"I:\s+(-?[\d.]+) LUFS", med)[-1])
        cod = ["-c:a", "aac", "-b:a", "128k"] if salida.endswith(".m4a") else []
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{d}/a.wav", "-t", str(dur), "-af", f"volume={gan:.2f}dB,alimiter=limit=0.84:level=false,afade=t=out:st={dur-1.2}:d=1.2", "-ar", "44100", *cod, salida], check=True)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--biblioteca"]:
        for e in ESTILOS:
            for i in range(6): grabar(e, i % 3, (i + i // 3) % 4, 30, os.path.join(RAIZ, "music", f"{e}-{i+1}.m4a")); print(e, i + 1, flush=True)
    else: grabar(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]) if len(sys.argv) > 5 else 24, sys.argv[1])
