#!/usr/bin/env python3
"""Infographie 'Rôle propre ou Collaboration ?' — CM PSI, diapos 23-24-26-27."""
from PIL import Image, ImageDraw, ImageFont
import matplotlib, os

FONT_DIR = os.path.join(os.path.dirname(matplotlib.__file__), "mpl-data", "fonts", "ttf")

def F(size, bold=False, italic=False):
    name = "DejaVuSans-Bold.ttf" if bold else ("DejaVuSans-Oblique.ttf" if italic else "DejaVuSans.ttf")
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

W, H = 2480, 3508
BG = "#F7F9FB"
DARK = "#22303C"
GREY = "#5A6B7A"
BLUE = "#1F6FB2"
BLUE_D = "#14567F"
BLUE_L = "#DCEBF8"
YELLOW = "#E39B00"
YELLOW_D = "#8F6400"
YELLOW_L = "#FFF2CF"
GREEN = "#2E9E5B"
WHITE = "#FFFFFF"

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def tlen(text, font):
    return d.textlength(text, font=font)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        test = (cur + " " + w_).strip()
        if tlen(test, font) <= maxw:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def para(x, y, text, font, color, maxw, lh=None, align="left", cx=None):
    lh = lh or int(font.size * 1.28)
    for ln in wrap(text, font, maxw):
        if align == "center":
            xx = cx - tlen(ln, font) / 2
        else:
            xx = x
        d.text((xx, y), ln, font=font, fill=color)
        y += lh
    return y

def para_h(text, font, maxw, lh=None):
    lh = lh or int(font.size * 1.28)
    return len(wrap(text, font, maxw)) * lh

def rbox(x0, y0, x1, y1, fill, outline=None, r=22, width=4):
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=fill, outline=outline, width=width or 0)

def pill(cx, cy, text, font, fill, tcolor, padx=28, pady=12):
    w_ = tlen(text, font) + 2 * padx
    h_ = font.size + 2 * pady
    rbox(cx - w_ / 2, cy - h_ / 2, cx + w_ / 2, cy + h_ / 2, fill, r=h_ / 2)
    d.text((cx - tlen(text, font) / 2, cy - font.size / 2 - font.size * 0.12), text, font=font, fill=tcolor)
    return w_, h_

def arrow_down(x, y0, y1, color, head=26):
    d.line([x, y0, x, y1 - head], fill=color, width=8)
    d.polygon([(x - head * 0.8, y1 - head), (x + head * 0.8, y1 - head), (x, y1)], fill=color)

def arrow_diag(x0, y0, x1, y1, color, head=30):
    import math
    ang = math.atan2(y1 - y0, x1 - x0)
    ex, ey = x1 - head * math.cos(ang), y1 - head * math.sin(ang)
    d.line([x0, y0, ex, ey], fill=color, width=8)
    p1 = (x1, y1)
    p2 = (x1 - head * math.cos(ang - 0.45), y1 - head * math.sin(ang - 0.45))
    p3 = (x1 - head * math.cos(ang + 0.45), y1 - head * math.sin(ang + 0.45))
    d.polygon([p1, p2, p3], fill=color)

def band_title(y, num, text, color):
    rbox(90, y, W - 90, y + 92, WHITE, outline=color, r=24, width=4)
    rbox(90, y, 90 + 92, y + 92, color, r=24)
    d.rectangle([90 + 46, y, 90 + 92, y + 92], fill=color)
    f = F(46, True)
    d.text((90 + 46 - tlen(str(num), f) / 2, y + 46 - f.size / 2 - f.size * 0.12), str(num), font=f, fill=WHITE)
    d.text((215, y + 46 - f.size / 2 - f.size * 0.12), text, font=f, fill=color)

MX = 90  # margin

# ---------------------------------------------------------------- HEADER
d.rectangle([0, 0, W, 300], fill=DARK)
f = F(30, True)
lab = "CM PSI  ·  SYNTHÈSE INFographie  ·  DIAPOS 23 · 24 · 26 · 27"
d.text(((W - tlen(lab, f)) / 2, 52), lab, font=f, fill="#9FB2C1")
f = F(88, True)
t1 = "COLLABORATION"
tot = tlen(t1, f) + tlen(" ou ", F(60, True, True)) + tlen("RÔLE PROPRE ?", f)
x = (W - tot) / 2
d.text((x, 118), t1, font=f, fill="#6FB4E8")
x += tlen(t1, f)
f2 = F(60, True, True)
d.text((x, 140), " ou ", font=f2, fill="#8DA2B3")
x += tlen(" ou ", f2)
d.text((x, 118), "RÔLE PROPRE ?", font=f, fill="#FFD34D")
f = F(34)
sub = "Identifier · Formuler · Traiter les problèmes de santé — fiche pratique L2"
d.text(((W - tlen(sub, f)) / 2, 238), sub, font=f, fill="#C9D6E0")

# ---------------------------------------------------------------- BAND 1 : TRIER
y = 340
band_title(y, 1, "JE TRIE : le problème relève de qui ?", DARK)
y += 130

# central box
cw = 1100
rbox((W - cw) / 2, y, (W + cw) / 2, y + 150, WHITE, outline=GREEN, r=26, width=6)
f = F(40, True)
txt = "PROBLÈME DE SANTÉ constaté"
d.text(((W - tlen(txt, f)) / 2, y + 30), txt, font=f, fill=GREEN)
f = F(30)
txt = "(besoin fondamental perturbé)"
d.text(((W - tlen(txt, f)) / 2, y + 88), txt, font=f, fill=GREY)
cy = y + 150
arrow_diag(W / 2 - 60, cy + 6, W / 4 + 120, cy + 96, BLUE)
arrow_diag(W / 2 + 60, cy + 6, 3 * W / 4 - 120, cy + 96, YELLOW)

cy2 = cy + 110
colw = (W - 2 * MX - 60) / 2
lx, rx = MX, MX + colw + 60

# LEFT blue card
rbox(lx, cy2, lx + colw, cy2 + 400, BLUE_L, outline=BLUE, r=26, width=6)
f = F(38, True)
t = "À TRAITER EN COLLABORATION"
d.text((lx + colw / 2 - tlen(t, f) / 2, cy2 + 26), t, font=f, fill=BLUE_D)
f = F(29)
t = "Interventions de l'IDE SUR PRESCRIPTION"
yy = para(lx + 30, cy2 + 90, t, f, BLUE_D, colw - 60, align="center", cx=lx + colw / 2)
pill(lx + colw * 0.28, cy2 + 205, "PROBLÈMES RÉELS", F(27, True), BLUE, WHITE)
pill(lx + colw * 0.72, cy2 + 205, "PROBLÈMES POTENTIELS", F(27, True), BLUE, WHITE)
f = F(27, True, True)
t = "→ réels et potentiels"
d.text((lx + colw / 2 - tlen(t, f) / 2, cy2 + 300), t, font=f, fill=BLUE_D)
f = F(27)
t = "La solution dépend d'une prescription médicale"
yy = para(lx + 30, cy2 + 345, t, f, GREY, colw - 60, align="center", cx=lx + colw / 2)

# RIGHT yellow card
rbox(rx, cy2, rx + colw, cy2 + 400, YELLOW_L, outline=YELLOW, r=26, width=6)
f = F(38, True)
t = "DU RÔLE PROPRE"
d.text((rx + colw / 2 - tlen(t, f) / 2, cy2 + 26), t, font=f, fill=YELLOW_D)
f = F(29)
t = "Interventions SUR DÉCISION INFIRMIÈRE"
yy = para(rx + 30, cy2 + 90, t, f, YELLOW_D, colw - 60, align="center", cx=rx + colw / 2)
pill(rx + colw * 0.28, cy2 + 205, "PROBLÈMES RÉELS", F(27, True), YELLOW, WHITE)
pill(rx + colw * 0.72, cy2 + 205, "PROBLÈMES POTENTIELS", F(27, True), YELLOW, WHITE)
f = F(27, True, True)
t = "→ se formulent en DIAGNOSTICS INFIRMIERS"
d.text((rx + colw / 2 - tlen(t, f) / 2, cy2 + 300), t, font=f, fill=YELLOW_D)
f = F(27)
t = "L'IDE agit seul(e), selon les BF non satisfaits"
yy = para(rx + 30, cy2 + 345, t, f, GREY, colw - 60, align="center", cx=rx + colw / 2)

y = cy2 + 400 + 30
# reflex strip
rbox(MX, y, W - MX, y + 130, WHITE, outline=GREEN, r=24, width=5)
f = F(32, True)
t = "MON RÉFLEXE :  « Ce problème peut-il être traité SANS prescription médicale ? »"
d.text(((W - tlen(t, f)) / 2, y + 22), t, font=f, fill=GREEN)
f = F(30, True)
t1 = "NON  →  COLLABORATION"
t2 = "      |      "
t3 = "OUI  →  RÔLE PROPRE (avec un BF perturbé)"
tot = tlen(t1, f) + tlen(t2, f) + tlen(t3, f)
x = (W - tot) / 2
d.text((x, y + 76), t1, font=f, fill=BLUE)
x += tlen(t1, f) + tlen(t2, f)
d.text((x, y + 76), t3, font=f, fill=YELLOW_D)
y += 130

# ---------------------------------------------------------------- BAND 2 : FORMULER
y += 40
band_title(y, 2, "JE LE FORMULE correctement", DARK)
y += 130
top = y
colh = 830

# LEFT blue column
rbox(lx, top, lx + colw, top + colh, BLUE_L, outline=BLUE, r=26, width=6)
f = F(36, True)
t = "PROBLÈMES  ·  en collaboration"
d.text((lx + colw / 2 - tlen(t, f) / 2, top + 24), t, font=f, fill=BLUE_D)

def sub_card(x0, y0, w_, h_, label, fill, out):
    rbox(x0 + 24, y0, x0 + 24 + w_, y0 + h_, fill, outline=out, r=20, width=4)
    f = F(28, True)
    d.text((x0 + 24 + 20, y0 + 16), label, font=f, fill=out)

sc_w = colw - 48
# réel
sub_card(lx, top + 80, sc_w, 330, "PROBLÈME RÉEL", WHITE, BLUE)
f = F(27)
yy = para(lx + 68, top + 140, "« Intitulé du problème »  Dû à…", F(30, True), DARK, sc_w - 90)
yy = para(lx + 68, yy + 14, "J'analyse les facteurs favorisants ou déclenchants (causes, étiologies).", f, GREY, sc_w - 90)
f = F(27, True)
yy = para(lx + 68, yy + 20, "Signes évocateurs identifiés : présence de signes / symptômes.", f, GREEN, sc_w - 90)
# potentiel
sub_card(lx, top + 440, sc_w, 360, "PROBLÈME POTENTIEL", WHITE, BLUE)
f = F(30, True)
yy = para(lx + 68, top + 500, "« RISQUE » + « Intitulé du problème »", f, DARK, sc_w - 90)
yy = para(lx + 68, yy + 12, "Risque de… dû à… (facteurs de risque, causes, étiologies).", F(27), GREY, sc_w - 90)
f = F(27, True)
yy = para(lx + 68, yy + 20, "AUCUN signe ni symptôme : le problème n'est pas encore là.", f, "#C0392B", sc_w - 90)

# RIGHT yellow column
rbox(rx, top, rx + colw, top + colh, YELLOW_L, outline=YELLOW, r=26, width=6)
f = F(36, True)
t = "RÔLE PROPRE  ·  diagnostics infirmiers"
d.text((rx + colw / 2 - tlen(t, f) / 2, top + 24), t, font=f, fill=YELLOW_D)

sub_card(rx, top + 80, sc_w, 470, "JE TRANSFORME EN DIAGNOSTIC INFIRMIER", WHITE, YELLOW)
f = F(30, True)
yy = para(rx + 68, top + 155, "« Intitulé »", f, DARK, sc_w - 90)
f = F(28, True)
yy = para(rx + 68, yy + 10, "Lié à…", f, YELLOW_D, sc_w - 90, lh=44)
f = F(27)
yy = para(rx + 68, yy, "(les causes / facteurs favorisants)", f, GREY, sc_w - 90)
f = F(28, True)
yy = para(rx + 68, yy + 12, "Se manifestant par… (SMP)", f, YELLOW_D, sc_w - 90, lh=44)
f = F(27)
yy = para(rx + 68, yy, "(les signes / symptômes observés)", f, GREY, sc_w - 90)
f = F(27, True)
yy = para(rx + 68, yy + 16, "Potentiel : « Risque de… » lié à… (pas de SMP).", f, "#C0392B", sc_w - 90)

f = F(28, True)
yy = para(rx + 68, top + 620, "L'IDE élabore des OBJECTIFS à atteindre pour « résoudre » les problèmes liés aux BF non satisfaits.", f, YELLOW_D, sc_w - 90)

# demarche flow
f = F(28, True)
steps = ["OBJECTIFS", "ACTIONS", "ÉVALUATION"]
sw = (sc_w - 48 - 2 * 70) / 3
sx = rx + 24 + 24
for i, s in enumerate(steps):
    x0 = sx + i * (sw + 70)
    rbox(x0, top + 730, x0 + sw, top + 790, YELLOW, r=16)
    d.text((x0 + sw / 2 - tlen(s, f) / 2, top + 760 - f.size / 2 - f.size * 0.12), s, font=f, fill=WHITE)
    if i < 2:
        arrow_down(x0 + sw + 35, top + 742, top + 778, YELLOW_D, head=20)
f = F(24)
t = "démarche de soin autonome de l'IDE"
d.text((rx + colw / 2 - tlen(t, f) / 2, top + 798), t, font=f, fill=GREY)

y = top + colh

# ---------------------------------------------------------------- BAND 3 : AGIR
y += 40
band_title(y, 3, "J'AGIS : quelles actions, pour quel problème ?", DARK)
y += 130
top = y
lab_w = 420
ccw = (W - 2 * MX - lab_w - 40) / 2
cx0, cy0 = MX + lab_w + 20, top
cx1 = cx0 + ccw + 20
rh1, rh0 = 300, 110

# column headers
f = F(32, True)
t = "COLLABORATION"
rbox(cx0, top, cx0 + ccw, top + 90, BLUE, r=20)
d.text((cx0 + ccw / 2 - tlen(t, f) / 2, top + 45 - f.size / 2 - f.size * 0.12), t, font=f, fill=WHITE)
t = "RÔLE PROPRE"
rbox(cx1, top, cx1 + ccw, top + 90, YELLOW, r=20)
d.text((cx1 + ccw / 2 - tlen(t, f) / 2, top + 45 - f.size / 2 - f.size * 0.12), t, font=f, fill=WHITE)

ry = top + 110
# row label 1
f = F(30, True)
rbox(MX, ry, MX + lab_w, ry + rh1, WHITE, outline=GREY, r=20, width=4)
d.text((MX + 30, ry + 40), "PROBLÈMES RÉELS", font=f, fill=DARK)
f = F(25)
para(MX + 30, ry + 100, "des signes sont là, maintenant", f, GREY, lab_w - 60)
# cells
f = F(27)
rbox(cx0, ry, cx0 + ccw, ry + rh1, BLUE_L, outline=BLUE, r=20, width=4)
yy = para(cx0 + 30, ry + 30, "J'applique les prescriptions médicales pour « résoudre » le problème.", f, BLUE_D, ccw - 60)
yy = para(cx0 + 30, yy + 16, "Travail en équipe pluridisciplinaire.", F(27, True), BLUE_D, ccw - 60)
rbox(cx1, ry, cx1 + ccw, ry + rh1, YELLOW_L, outline=YELLOW, r=20, width=4)
f = F(27)
yy = para(cx1 + 30, ry + 30, "Bien-être · Éducation · Surveillance · Évaluation", f, YELLOW_D, ccw - 60)
f = F(25, True, True)
para(cx1 + 30, yy + 16, "sur décision infirmière", f, GREY, ccw - 60)

ry2 = ry + rh1 + 24
f = F(30, True)
rbox(MX, ry2, MX + lab_w, ry2 + rh1, WHITE, outline=GREY, r=20, width=4)
d.text((MX + 30, ry2 + 40), "PROBLÈMES POTENTIELS", font=f, fill=DARK)
f = F(25)
para(MX + 30, ry2 + 100, "(risques) — pas de signes", f, GREY, lab_w - 60)
f = F(27)
rbox(cx0, ry2, cx0 + ccw, ry2 + rh1, BLUE_L, outline=BLUE, r=20, width=4)
para(cx0 + 30, ry2 + 30, "J'applique les prescriptions qui visent à PRÉVENIR le risque.", f, BLUE_D, ccw - 60)
rbox(cx1, ry2, cx1 + ccw, ry2 + rh1, YELLOW_L, outline=YELLOW, r=20, width=4)
f = F(27)
yy = para(cx1 + 30, ry2 + 30, "Prévention · Surveillance · Éducation · Alerte", f, YELLOW_D, ccw - 60)
f = F(25, True, True)
para(cx1 + 30, yy + 16, "sur décision infirmière", f, GREY, ccw - 60)

y = ry2 + rh1 + 30
rbox(MX, y, W - MX, y + 110, DARK, r=24)
f = F(30, True)
t = "Actions sur rôle propre = PROJET DE SOINS DE L'INFIRMIER (rédigées sur décision infirmière)"
d.text(((W - tlen(t, f)) / 2, y + 55 - f.size / 2 - f.size * 0.12), t, font=f, fill="#FFD34D")
y += 110

# ---------------------------------------------------------------- BAND 4 : A RETENIR
y += 40
band_title(y, 4, "À RETENIR", DARK)
y += 130
items = [
    ("Un problème peut être EN COLLABORATION ou SUR RÔLE PROPRE selon l'évolution de l'état de santé du patient.",
     "Le classement d'un même problème peut varier d'un jour à l'autre : je réévalue à chaque prise de soins."),
    ("Pour les problèmes du RÔLE PROPRE : aucune action sur prescription médicale dans le plan de soins relatif aux diagnostics infirmiers.",
     "Les actions de rôle propre relèvent du projet de soins de l'IDE."),
]
f1, f2 = F(30, True), F(27)
bh = 160
for i, (t1, t2) in enumerate(items):
    by = y + i * (bh + 24)
    col = BLUE if i == 0 else YELLOW
    rbox(MX, by, W - MX, by + bh, WHITE, outline=col, r=24, width=5)
    rbox(MX + 26, by + bh / 2 - 34, MX + 94, by + bh / 2 + 34, col, r=17)
    f = F(36, True)
    d.text((MX + 60 - tlen(str(i + 1), f) / 2, by + bh / 2 - f.size / 2 - f.size * 0.12), str(i + 1), font=f, fill=WHITE)
    yy = para(MX + 130, by + 26, t1, f1, DARK, W - 2 * MX - 200)
    para(MX + 130, yy + 8, t2, f2, GREY, W - 2 * MX - 200)
y += 2 * (bh + 24)

f = F(24)
t = "Synthèse établie d'après les diapositives 23, 24, 26 et 27 du CM PSI (février 2026 — promotion 2025-2028)."
d.text(((W - tlen(t, f)) / 2, H - 90), t, font=f, fill="#9AA9B5")

img.save("Infographie_RolePropre_Collaboration_PSI.png", dpi=(300, 300))
img.save("Infographie_RolePropre_Collaboration_PSI.pdf", resolution=300)
print("saved", img.size)
