#!/usr/bin/env python3
"""The Friday Globe -- front page summing up Friday 27 November 2026.

Draws a 1024x1024 newspaper front page (PNG) with Python's standard
library only: a hand-written 5x7 bitmap font, vector primitives and a
hand-rolled PNG encoder. No network, no system fonts, no randomness,
no clock: two runs are byte-identical.

Output: $MAKEFUN_OUTPUT_DIR/entry.png, else /output/entry.png
(the grader's convention, mirroring the kit starter).
Run locally:  MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import struct
import sys
import zlib

W, H = 1024, 1024
PAPER = (253, 251, 245)
INK = (17, 17, 17)
RED = (155, 28, 28)
NAVY = (20, 38, 74)
GREY = (120, 118, 112)
LIGHT = (238, 234, 222)
SKY = (178, 205, 225)
SEA = (64, 110, 160)
GOLD = (198, 152, 40)
GREEN = (46, 110, 60)
ORANGE = (214, 110, 30)

# ---------------------------------------------------------------- font 5x7
# Each glyph: 7 rows of 5 cells, '#' = ink. Classic 5x7 bitmap letterforms.
FONT = {
    'A': ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    'B': ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    'C': ("01111", "10000", "10000", "10000", "10000", "10000", "01111"),
    'D': ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    'E': ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    'F': ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    'G': ("01111", "10000", "10000", "10111", "10001", "10001", "01110"),
    'H': ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    'I': ("11111", "00100", "00100", "00100", "00100", "00100", "11111"),
    'J': ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    'K': ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    'L': ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    'M': ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    'N': ("10001", "11001", "11001", "10101", "10011", "10011", "10001"),
    'O': ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    'P': ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    'Q': ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    'R': ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    'S': ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    'T': ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    'U': ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    'V': ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    'W': ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    'X': ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    'Y': ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    'Z': ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    'a': ("00000", "00000", "01111", "00001", "01111", "10001", "01111"),
    'b': ("10000", "10000", "11110", "10001", "10001", "10001", "11110"),
    'c': ("00000", "00000", "01111", "10000", "10000", "10000", "01111"),
    'd': ("00001", "00001", "01111", "10001", "10001", "10001", "01111"),
    'e': ("00000", "00000", "01110", "10001", "11111", "10000", "01110"),
    'f': ("00110", "01001", "01000", "11110", "01000", "01000", "01000"),
    'g': ("00000", "00000", "01111", "10001", "10001", "01111", "00001", "01110"),
    'h': ("10000", "10000", "11110", "10001", "10001", "10001", "10001"),
    'i': ("00100", "00000", "01100", "00100", "00100", "00100", "01110"),
    'j': ("00010", "00000", "00110", "00010", "00010", "00010", "00010", "01100"),
    'k': ("10000", "10000", "10010", "10100", "11000", "10100", "10010"),
    'l': ("01100", "00100", "00100", "00100", "00100", "00100", "01110"),
    'm': ("00000", "00000", "11010", "10101", "10101", "10101", "10101"),
    'n': ("00000", "00000", "11110", "10001", "10001", "10001", "10001"),
    'o': ("00000", "00000", "01110", "10001", "10001", "10001", "01110"),
    'p': ("00000", "00000", "11110", "10001", "10001", "11110", "10000", "10000"),
    'q': ("00000", "00000", "01111", "10001", "10001", "01111", "00001", "00001"),
    'r': ("00000", "00000", "10110", "11001", "10000", "10000", "10000"),
    's': ("00000", "00000", "01111", "10000", "01110", "00001", "11110"),
    't': ("01000", "01000", "11110", "01000", "01000", "01000", "00110"),
    'u': ("00000", "00000", "10001", "10001", "10001", "10011", "01101"),
    'v': ("00000", "00000", "10001", "10001", "10001", "01010", "00100"),
    'w': ("00000", "00000", "10001", "10101", "10101", "10101", "01010"),
    'x': ("00000", "00000", "10001", "01010", "00100", "01010", "10001"),
    'y': ("00000", "00000", "10001", "10001", "10001", "01111", "00001", "01110"),
    'z': ("00000", "00000", "11111", "00010", "00100", "01000", "11111"),
    '0': ("01110", "10011", "10101", "11001", "10001", "10001", "01110"),
    '1': ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    '2': ("01110", "10001", "00001", "00010", "00100", "01000", "11111"),
    '3': ("11110", "00001", "00001", "01110", "00001", "00001", "11110"),
    '4': ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    '5': ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    '6': ("01110", "10000", "10000", "11110", "10001", "10001", "01110"),
    '7': ("11111", "00001", "00010", "00010", "00100", "00100", "00100"),
    '8': ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    '9': ("01110", "10001", "10001", "01111", "00001", "00001", "01110"),
    ' ': ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    '.': ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ',': ("00000", "00000", "00000", "00000", "01100", "01100", "01000"),
    ';': ("00000", "00000", "01100", "00000", "01100", "01100", "01000"),
    ':': ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    '!': ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    '?': ("01110", "10001", "00001", "00010", "00100", "00000", "00100"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
    '-': ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    '(': ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ')': ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    '/': ("00001", "00001", "00010", "00100", "01000", "10000", "10000"),
    '%': ("11001", "11010", "00010", "00100", "01000", "10111", "10011"),
    '$': ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    '€': ("01110", "10000", "10000", "11110", "10000", "10000", "01110"),
    '&': ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    '+': ("00000", "00100", "00100", "01110", "00100", "00100", "00000"),
    '=': ("00000", "00000", "01110", "00000", "01110", "00000", "00000"),
    '*': ("00000", "01010", "00100", "11111", "00100", "01010", "00000"),
    '#': ("01010", "01010", "11111", "01010", "11111", "01010", "01010"),
    '@': ("01110", "10001", "10111", "10101", "10111", "10000", "01110"),
    '_': ("00000", "00000", "00000", "00000", "00000", "00000", "11111"),
    '~': ("00000", "00000", "01010", "10101", "00000", "00000", "00000"),
    '<': ("00010", "00100", "01000", "10000", "01000", "00100", "00010"),
    '>': ("01000", "00100", "00010", "00001", "00010", "00100", "01000"),
    '[': ("01110", "01000", "01000", "01000", "01000", "01000", "01110"),
    ']': ("01110", "00010", "00010", "00010", "00010", "00010", "01110"),
    '|': ("00100", "00100", "00100", "00100", "00100", "00100", "00100"),
    '\\': ("10000", "10000", "01000", "00100", "00010", "00001", "00001"),
    '{': ("00011", "00100", "00100", "01100", "00100", "00100", "00011"),
    '}': ("11000", "00100", "00100", "00110", "00100", "00100", "11000"),
    '^': ("00100", "01010", "00000", "00000", "00000", "00000", "00000"),
    '`': ("01000", "00100", "00000", "00000", "00000", "00000", "00000"),
    '·': ("00000", "00000", "00000", "01100", "01100", "00000", "00000"),
    '•': ("00000", "00000", "01110", "01110", "01110", "00000", "00000"),
}

# Normalise lookalike punctuation to glyphs we own.
NORMALISE = {
    '’': "'", '‘': "'", '“': '"', '”': '"', '–': '-',
    '—': '-', '−': '-', '…': '.', '₹': 'R', '×': 'x',
}


def glyph(ch):
    g = FONT.get(ch)
    if g is None:
        g = FONT.get(NORMALISE.get(ch, '?'), FONT['?'])
    return g


def text_width(s, scale):
    return len(s) * 6 * scale - scale


# ---------------------------------------------------------------- PNG writer
def _chunk(typ, data):
    out = struct.pack('>I', len(data)) + typ + data
    out += struct.pack('>I', zlib.crc32(typ + data) & 0xFFFFFFFF)
    return out


def write_png(path, w, h, rgb):
    raw = bytearray()
    for y in range(h):
        raw.append(0)
        raw += rgb[y * w * 3:(y + 1) * w * 3]
    png = b'\x89PNG\r\n\x1a\n'
    png += _chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0))
    png += _chunk(b'IDAT', zlib.compress(bytes(raw), 9))
    png += _chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(png)
    return len(png)


# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = color

    def rect(self, x, y, w, h, color):
        for yy in range(max(0, y), min(self.h, y + h)):
            base = (yy * self.w + max(0, x)) * 3
            for xx in range(max(0, x), min(self.w, x + w)):
                i = (yy * self.w + xx) * 3
                self.px[i], self.px[i + 1], self.px[i + 2] = color

    def hline(self, x0, x1, y, color, thick=1):
        for t in range(thick):
            for x in range(x0, x1 + 1):
                self.set(x, y + t, color)

    def vline(self, x, y0, y1, color, thick=1):
        for t in range(thick):
            for y in range(y0, y1 + 1):
                self.set(x + t, y, color)

    def line(self, x0, y0, x1, y1, color):
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set(x0, y0, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, color, fill=False):
        if fill:
            for yy in range(cy - r, cy + r + 1):
                half = int((r * r - (yy - cy) ** 2) ** 0.5) if abs(yy - cy) <= r else 0
                for xx in range(cx - half, cx + half + 1):
                    self.set(xx, yy, color)
            return
        x, y, d = 0, r, 3 - 2 * r
        while x <= y:
            for px, py in ((cx + x, cy + y), (cx - x, cy + y), (cx + x, cy - y),
                           (cx - x, cy - y), (cx + y, cy + x), (cx - y, cy + x),
                           (cx + y, cy - x), (cx - y, cy - x)):
                self.set(px, py, color)
            if d < 0:
                d += 4 * x + 6
            else:
                d += 4 * (x - y) + 10
                y -= 1
            x += 1

    def poly(self, pts, color, fill=True):
        if not fill:
            for i in range(len(pts)):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % len(pts)]
                self.line(x0, y0, x1, y1, color)
            return
        ys = [p[1] for p in pts]
        for y in range(min(ys), max(ys) + 1):
            xs = []
            for i in range(len(pts)):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % len(pts)]
                if (y0 <= y < y1) or (y1 <= y < y0):
                    xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for i in range(0, len(xs) - 1, 2):
                for x in range(int(xs[i]), int(xs[i + 1]) + 1):
                    self.set(x, y, color)

    def text(self, x, y, s, scale=1, color=INK, bold=False):
        cx = x
        for ch in s:
            g = glyph(ch)
            gh = len(g)
            for r in range(gh):
                row = g[r]
                for c in range(5):
                    if row[c] == '1':
                        self.rect(cx + c * scale, y + r * scale, scale, scale, color)
                        if bold:
                            self.rect(cx + c * scale + 1, y + r * scale, scale, scale, color)
            cx += 6 * scale
        return cx - x

    def wrap(self, s, max_w, scale=1):
        """Greedy word wrap; returns list of lines, each fitting max_w."""
        lines, cur = [], ''
        for word in s.split(' '):
            trial = (cur + ' ' + word).strip() if cur else word
            if text_width(trial, scale) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines

# ---------------------------------------------------------------- scenes
def scene_box(cv, x, y, w, h):
    cv.rect(x, y, w, h, (235, 231, 218))
    cv.rect(x, y, w, 1, GREY)
    cv.rect(x, y + h - 1, w, 1, GREY)
    cv.rect(x, y, 1, h, GREY)
    cv.rect(x + w - 1, y, 1, h, GREY)


def scene_drone(cv, x, y, w, h):
    scene_box(cv, x, y, w, h)
    cv.rect(x + 1, y + 1, w - 2, h - 2, SKY)
    # Kuwait Towers: two needle towers with spheres
    for tx, th in ((x + 26, 62), (x + 58, 48)):
        cv.line(tx, y + h - 22, tx, y + h - 22 - th, INK)
        cv.circle(tx, y + h - 22 - th + 12, 7, INK, fill=True)
        cv.circle(tx, y + h - 22 - th + 12, 7, SKY)
        cv.set(tx, y + h - 22 - th + 12, INK)
    cv.rect(x + 1, y + h - 22, w - 2, 21, (196, 190, 170))
    # drone
    dx, dy = x + w - 42, y + 26
    cv.rect(dx - 12, dy - 3, 24, 6, INK)
    cv.line(dx - 16, dy - 8, dx - 8, dy - 8, INK)
    cv.line(dx + 8, dy - 8, dx + 16, dy - 8, INK)
    cv.circle(dx - 12, dy - 8, 3, INK)
    cv.circle(dx + 12, dy - 8, 3, INK)
    cv.line(dx, dy + 3, dx, dy + 12, INK)
    # blast starburst
    bx, by = x + w - 30, y + h - 34
    for ang in range(0, 360, 30):
        import math as _m
        r = 12
        cv.line(bx, by, bx + int(r * _m.cos(_m.radians(ang))),
                by + int(r * _m.sin(_m.radians(ang))), ORANGE)
    cv.circle(bx, by, 6, ORANGE, fill=True)
    cv.circle(bx, by, 3, GOLD, fill=True)


def scene_gaza(cv, x, y, w, h):
    scene_box(cv, x, y, w, h)
    cv.rect(x + 1, y + 1, w - 2, h - 2, (226, 222, 210))
    # apartment blocks, one damaged
    for bx, bw, bh in ((x + 8, 26, 58), (x + 40, 30, 72), (x + 76, 28, 50)):
        cv.rect(bx, y + h - 14 - bh, bw, bh, (150, 146, 134))
        for wy in range(y + h - 14 - bh + 6, y + h - 18, 12):
            for wx in range(bx + 5, bx + bw - 5, 9):
                cv.rect(wx, wy, 4, 5, INK)
    cv.poly([(x + 40, y + h - 14 - 72), (x + 55, y + h - 14 - 84),
             (x + 70, y + h - 14 - 72)], INK, fill=True)
    cv.rect(x + 1, y + h - 14, w - 2, 13, (120, 116, 104))
    # smoke
    cv.circle(x + 58, y + 18, 9, GREY, fill=True)
    cv.circle(x + 70, y + 12, 7, GREY, fill=True)
    cv.circle(x + 48, y + 12, 6, GREY, fill=True)


def scene_tanker(cv, x, y, w, h):
    scene_box(cv, x, y, w, h)
    cv.rect(x + 1, y + 1, w - 2, h - 2, SKY)
    mid = y + h // 2 + 8
    cv.rect(x + 1, mid, w - 2, h - mid - 1, SEA)
    for wy in range(mid + 6, y + h - 4, 8):
        cv.hline(x + 6, x + w - 8, wy, (120, 165, 205))
    # capsized hull
    cv.poly([(x + 14, mid - 6), (x + w - 14, mid - 6), (x + w - 26, mid - 26),
             (x + 26, mid - 26)], (40, 40, 40), fill=True)
    cv.rect(x + w // 2 - 4, mid - 34, 8, 8, (40, 40, 40))
    # spill slick
    cv.poly([(x + 16, mid + 8), (x + 60, mid + 5), (x + 100, mid + 9),
             (x + 70, mid + 14), (x + 30, mid + 13)], (30, 30, 34), fill=True)
    # smoke
    cv.circle(x + w - 30, y + 16, 7, GREY, fill=True)
    cv.circle(x + w - 40, y + 22, 5, GREY, fill=True)


def scene_storm(cv, x, y, w, h):
    scene_box(cv, x, y, w, h)
    cv.rect(x + 1, y + 1, w - 2, h - 2, (206, 212, 218))
    # cloud
    for cx, cy, r in ((x + 30, y + 26, 16), (x + 52, y + 20, 19),
                      (x + 74, y + 28, 15), (x + 52, y + 30, 17)):
        cv.circle(cx, cy, r, (90, 92, 96), fill=True)
    # lightning
    cv.poly([(x + 56, y + 34), (x + 46, y + 56), (x + 54, y + 56),
             (x + 46, y + 78), (x + 62, y + 50), (x + 54, y + 50)], GOLD, fill=True)
    # power pole + sagging lines
    cv.rect(x + 14, y + 44, 4, h - 58, INK)
    cv.rect(x + 8, y + 48, 16, 3, INK)
    cv.line(x + 10, y + 50, x + 52, y + 62, INK)
    cv.line(x + 22, y + 50, x + 60, y + 60, INK)
    # rain
    for rx in range(x + 78, x + w - 6, 10):
        cv.line(rx, y + 44, rx - 3, y + 56, SEA)
    cv.rect(x + 1, y + h - 12, w - 2, 11, (120, 122, 118))


def scene_football(cv, x, y, w, h):
    scene_box(cv, x, y, w, h)
    cv.rect(x + 1, y + 1, w - 2, h - 2, (206, 222, 190))
    cv.rect(x + 1, y + h - 34, w - 2, 33, GREEN)
    for gx in range(x + 10, x + w - 6, 22):
        cv.vline(gx, y + h - 34, y + h - 2, (220, 228, 210))
    # goalpost
    cv.rect(x + 18, y + 16, 4, 52, GOLD)
    cv.rect(x + 18, y + 16, 44, 4, GOLD)
    cv.rect(x + 58, y + 16, 4, 18, GOLD)
    # football
    bx, by = x + w - 34, y + h - 52
    cv.poly([(bx - 16, by), (bx - 8, by - 7), (bx + 8, by - 7), (bx + 16, by),
             (bx + 8, by + 7), (bx - 8, by + 7)], (122, 74, 30), fill=True)
    cv.line(bx - 8, by, bx + 8, by, PAPER)
    cv.line(bx - 3, by - 3, bx - 3, by + 3, PAPER)
    cv.line(bx + 3, by - 3, bx + 3, by + 3, PAPER)


def scene_document(cv, x, y, w, h):
    scene_box(cv, x, y, w, h)
    cv.rect(x + 1, y + 1, w - 2, h - 2, PAPER)
    # paper
    cv.rect(x + 18, y + 10, 56, 66, (255, 255, 255))
    cv.rect(x + 18, y + 10, 56, 66, INK)
    for ly in range(y + 20, y + 68, 8):
        cv.rect(x + 24, ly, 44, 2, GREY)
    cv.rect(x + 24, y + 20, 30, 4, RED)
    # magnifier
    cv.circle(x + w - 30, y + h - 30, 13, INK)
    cv.circle(x + w - 30, y + h - 30, 10, PAPER)
    cv.line(x + w - 21, y + h - 21, x + w - 10, y + h - 10, INK)
    cv.text(x + w - 34, y + h - 33, "?", 1, RED, bold=True)


def scene_chess(cv, x, y, w, h):
    scene_box(cv, x, y, w, h)
    cv.rect(x + 1, y + 1, w - 2, h - 2, PAPER)
    ox, oy, s = x + 16, y + 12, 19
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                cv.rect(ox + c * s, oy + r * s, s, s, INK)
    cv.rect(ox, oy, 4 * s, 4 * s, INK)
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                cv.rect(ox + c * s + 1, oy + r * s + 1, s - 2, s - 2, INK)
            else:
                cv.rect(ox + c * s + 1, oy + r * s + 1, s - 2, s - 2, PAPER)
    # white pawn + black king
    cv.circle(ox + 9, oy + 28, 6, PAPER, fill=True)
    cv.circle(ox + 9, oy + 28, 6, INK)
    cv.rect(ox + 4, oy + 34, 10, 4, PAPER)
    cv.rect(ox + 4, oy + 34, 10, 4, INK)
    cv.circle(ox + 66, oy + 9, 6, INK, fill=True)
    cv.rect(ox + 61, oy + 15, 10, 4, INK)
    cv.line(ox + 66, oy + 2, ox + 66, oy + 8, INK)
    cv.line(ox + 63, oy + 5, ox + 69, oy + 5, INK)


def scene_ballot(cv, x, y, w, h):
    scene_box(cv, x, y, w, h)
    cv.rect(x + 1, y + 1, w - 2, h - 2, (220, 226, 214))
    # ballot box
    cv.rect(x + 22, y + 34, 62, 44, NAVY)
    cv.rect(x + 22, y + 34, 62, 10, RED)
    cv.rect(x + 38, y + 36, 30, 4, INK)
    # paper going in
    cv.poly([(x + 40, y + 36), (x + 66, y + 36), (x + 62, y + 12), (x + 44, y + 12)],
            PAPER, fill=True)
    cv.poly([(x + 40, y + 36), (x + 66, y + 36), (x + 62, y + 12), (x + 44, y + 12)],
            INK, fill=False)
    cv.line(x + 48, y + 22, x + 58, y + 28, INK)
    cv.line(x + 52, y + 30, x + 60, y + 18, INK)
    # check mark
    cv.line(x + 30, y + 58, x + 40, y + 68, PAPER)
    cv.line(x + 40, y + 68, x + 58, y + 46, PAPER)


def scene_refinery(cv, x, y, w, h):
    scene_box(cv, x, y, w, h)
    cv.rect(x + 1, y + 1, w - 2, h - 2, (228, 220, 204))
    # towers + pipes
    cv.rect(x + 14, y + 26, 12, h - 40, (120, 118, 112))
    cv.rect(x + 32, y + 40, 10, h - 54, (120, 118, 112))
    cv.rect(x + 48, y + 18, 14, h - 32, (150, 146, 134))
    cv.line(x + 14, y + 40, x + 62, y + 40, INK)
    cv.line(x + 26, y + 58, x + 62, y + 58, INK)
    cv.rect(x + 1, y + h - 14, w - 2, 13, (100, 98, 92))
    # flame
    cv.poly([(x + 52, y + 18), (x + 46, y + 2), (x + 58, y + 8), (x + 62, y + 18)],
            ORANGE, fill=True)
    cv.poly([(x + 54, y + 18), (x + 51, y + 8), (x + 58, y + 12), (x + 59, y + 18)],
            GOLD, fill=True)
    # smoke
    cv.circle(x + 84, y + 14, 7, GREY, fill=True)
    cv.circle(x + 92, y + 20, 5, GREY, fill=True)


def scene_bank(cv, x, y, w, h):
    scene_box(cv, x, y, w, h)
    cv.rect(x + 1, y + 1, w - 2, h - 2, PAPER)
    # bank
    cv.poly([(x + 14, y + 40), (x + w // 2, y + 16), (x + w - 14, y + 40)], NAVY, fill=True)
    for cx in range(x + 20, x + w - 16, 18):
        cv.rect(cx, y + 44, 7, 30, NAVY)
    cv.rect(x + 12, y + 74, w - 24, 5, NAVY)
    # rising chart
    pts = [(x + 14, y + h - 18), (x + 34, y + h - 26), (x + 52, y + h - 22),
           (x + 72, y + h - 34), (x + w - 16, y + h - 46)]
    for i in range(len(pts) - 1):
        cv.line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], GREEN)
        cv.line(pts[i][0], pts[i][1] + 1, pts[i + 1][0], pts[i + 1][1] + 1, GREEN)
    ax, ay = pts[-1]
    cv.poly([(ax, ay), (ax - 9, ay + 2), (ax - 3, ay + 8)], GREEN, fill=True)


def scene_court(cv, x, y, w, h):
    scene_box(cv, x, y, w, h)
    cv.rect(x + 1, y + 1, w - 2, h - 2, (226, 222, 210))
    # columns
    for cx in (x + 12, x + w - 20):
        cv.rect(cx, y + 14, 8, h - 28, (150, 146, 134))
        cv.rect(cx - 2, y + 12, 12, 4, (150, 146, 134))
        cv.rect(cx - 2, y + h - 16, 12, 4, (150, 146, 134))
    # gavel
    cv.line(x + 38, y + 30, x + 78, y + 62, INK)
    cv.line(x + 38, y + 31, x + 78, y + 63, INK)
    cv.poly([(x + 34, y + 22), (x + 48, y + 14), (x + 56, y + 26), (x + 42, y + 34)],
            (122, 74, 30), fill=True)
    cv.rect(x + 66, y + 66, 30, 6, (122, 74, 30))
    # scales hint
    cv.line(x + 50, y + 74, x + 50, y + 56, GREY)


def scene_basketball(cv, x, y, w, h):
    scene_box(cv, x, y, w, h)
    cv.rect(x + 1, y + 1, w - 2, h - 2, (206, 214, 200))
    cv.rect(x + 1, y + h - 30, w - 2, 29, (150, 120, 80))
    for gx in range(x + 8, x + w - 4, 24):
        cv.vline(gx, y + h - 30, y + h - 2, (170, 140, 96))
    # backboard + hoop + net
    cv.rect(x + 62, y + 12, 34, 26, PAPER)
    cv.rect(x + 62, y + 12, 34, 26, INK)
    cv.circle(x + 79, y + 44, 11, ORANGE)
    cv.circle(x + 79, y + 44, 11, INK)
    cv.circle(x + 79, y + 44, 8, ORANGE, fill=True)
    cv.line(x + 70, y + 52, x + 74, y + 66, PAPER)
    cv.line(x + 88, y + 52, x + 84, y + 66, PAPER)
    cv.line(x + 74, y + 52, x + 82, y + 66, PAPER)
    # ball
    cv.circle(x + 30, y + h - 44, 12, ORANGE, fill=True)
    cv.circle(x + 30, y + h - 44, 12, INK)
    cv.hline(x + 18, x + 42, y + h - 44, INK)
    cv.vline(x + 30, y + h - 56, y + h - 32, INK)
    cv.line(x + 21, y + h - 53, x + 39, y + h - 35, INK)


SCENES_SMALL = [
    scene_storm, scene_football, scene_document, scene_chess,
    scene_ballot, scene_refinery, scene_bank, scene_court, scene_basketball,
]


# ---------------------------------------------------------------- world map
CONTINENTS = [
    [(40, 8), (150, 4), (175, 18), (160, 30), (130, 28), (120, 45), (95, 50), (70, 38), (35, 25)],
    [(185, 55), (215, 52), (235, 62), (225, 82), (205, 88), (190, 70)],
    [(300, 6), (345, 4), (360, 14), (350, 28), (325, 30), (305, 20)],
    [(300, 38), (355, 36), (370, 50), (350, 78), (320, 84), (300, 60)],
    [(365, 6), (540, 4), (575, 20), (560, 45), (520, 55), (480, 48), (440, 55), (400, 40), (370, 25)],
    [(505, 68), (555, 66), (565, 78), (540, 86), (510, 82)],
]

MAP_DOTS = [
    (95, 22, "N AMERICA", 1, 0), (210, 68, "LATAM", 1, 0),
    (332, 16, "EUROPE", 1, 0), (378, 30, "MIDEAST", 1, 0),
    (335, 56, "AFRICA", 1, 0), (452, 36, "S ASIA", 1, 0),
    (505, 16, "E ASIA", 1, 0), (495, 48, "SE ASIA", 1, 0),
    (535, 66, "OCEANIA", -1, 1), (588, 10, "GLOBAL", -1, 0),
]


def draw_map(cv, mx, my):
    for poly in CONTINENTS:
        pts = [(mx + px, my + py) for px, py in poly]
        cv.poly(pts, (206, 200, 182), fill=True)
        cv.poly(pts, GREY, fill=False)
    for dx, dy, label, lx, ly in MAP_DOTS:
        cv.circle(mx + dx, my + dy, 4, RED, fill=True)
        cv.circle(mx + dx, my + dy, 4, INK)
        lx_px = mx + dx + (8 if lx > 0 else -8 - text_width(label, 1))
        cv.text(lx_px, my + dy - 3 + (12 if ly else 0), label, 1, INK, bold=True)

# ---------------------------------------------------------------- scaled scenes
class Scaled:
    """Maps a 120x90 design space onto a target box (uniform scale)."""

    def __init__(self, cv, x, y, w, h, dw=120, dh=90):
        self.cv = cv
        self.s = min(w / dw, h / dh)
        self.ox = x + (w - dw * self.s) / 2
        self.oy = y + (h - dh * self.s) / 2

    def _p(self, x, y):
        return int(self.ox + x * self.s), int(self.oy + y * self.s)

    def _l(self, v):
        return max(1, int(v * self.s))

    def set(self, x, y, color):
        px, py = self._p(x, y)
        self.cv.set(px, py, color)

    def rect(self, x, y, w, h, color):
        px, py = self._p(x, y)
        self.cv.rect(px, py, self._l(w), self._l(h), color)

    def hline(self, x0, x1, y, color, thick=1):
        a, b = self._p(x0, y)
        _, b2 = self._p(x1, y)
        self.cv.hline(a, b2, b, color, max(1, int(thick * self.s)))

    def vline(self, x, y0, y1, color, thick=1):
        a, b = self._p(x, y0)
        _, b2 = self._p(x, y1)
        self.cv.vline(a, b, b2, color, max(1, int(thick * self.s)))

    def line(self, x0, y0, x1, y1, color):
        ax, ay = self._p(x0, y0)
        bx, by = self._p(x1, y1)
        self.cv.line(ax, ay, bx, by, color)

    def circle(self, cx, cy, r, color, fill=False):
        px, py = self._p(cx, cy)
        self.cv.circle(px, py, self._l(r), color, fill)

    def poly(self, pts, color, fill=True):
        self.cv.poly([self._p(x, y) for x, y in pts], color, fill)

    def text(self, x, y, s, scale=1, color=INK, bold=False):
        px, py = self._p(x, y)
        self.cv.text(px, py, s, scale, color, bold)


def draw_scene(cv, fn, x, y, w, h):
    fn(Scaled(cv, x, y, w, h), 0, 0, 120, 90)


# ---------------------------------------------------------------- data
# (title, fact) -- title carries " (26 Nov)" where dated 26 Nov;
# fact carries " [MEDIUM]"/" [CLAIMED]" unless HIGH (HIGH = no tag).
REGIONS = [
    ("NORTH AMERICA", [
        ("Thanksgiving storm blacks out 500k homes (26 Nov)",
         "Storm lashes East Coast; flights axed."),
        ("Bears stun Lions 39-35 on Thanksgiving (26 Nov)",
         "Williams to Odunze, TD with 3 seconds left."),
        ("Trump demands probe of 'fake' GDP (26 Nov)",
         "Q3 growth revised to 4.3%; no proof of fraud."),
        ("Musk: every US child gets two SpaceX shares",
         "Share giveaway announced on Thanksgiving eve."),
        ("Black Friday: US markets reopen half-day",
         "Stocks trade until 1pm ET after closure. [MEDIUM]"),
    ]),
    ("LATIN AMERICA", [
        ("Colombia marks 10 years since FARC deal (26 Nov)",
         "Church vows role as conflict returns. [MEDIUM]"),
        ("Venezuela signs $400M deal with Shell (26 Nov)",
         "State oil firm signs $400M service order. [MEDIUM]"),
        ("Brazil budget panel cuts US$370M (26 Nov)",
         "Cuts fund amendments; third from health. [MEDIUM]"),
        ("Mexico president blasts DEA tip lines (26 Nov)",
         "President: US 'not fighting fentanyl'. [MEDIUM]"),
        ("Venezuela reveals public debt $237.5B (26 Nov)",
         "Regime report puts public debt at $237.5B. [MEDIUM]"),
    ]),
    ("EUROPE", [
        ("Depardieu to stand trial for alleged rape",
         "French court orders trial over 2018 claim."),
        ("Diesel tanker capsizes off Ibiza, 1 dead",
         "Med Emre carried 7,000t diesel; spill plan on."),
        ("UK net migration falls to 77,000",
         "Lowest since 1997; 738k in, 661k out."),
        ("EU leaders fail on budget, Ukraine loan (26 Nov)",
         "12 hours of talks end without a deal."),
        ("Germany arrests 2 Iraqis over synagogue plot",
         "Two held over alleged synagogue attack plot. [MEDIUM]"),
    ]),
    ("MIDDLE EAST", [
        ("Iranian drone kills 2 Italians in Kuwait",
         "Kuwait blames Iranian drone; Iran denies role."),
        ("Hamas weighs reply as Israel kills 10 in Gaza",
         "Reuters: Hamas weighs reply to deadly strikes."),
        ("Projectile hits Jazan refinery; 1 killed (26 Nov)",
         "Fire halts some Aramco ops; Houthis blamed."),
        ("Iraq raises oil exports to 3.6M bpd",
         "Iraq lifts exports to 3.6M barrels a day. [MEDIUM]"),
        ("Israel kills 9 in Gaza, incl. minister (26 Nov)",
         "Strike hits Deir al-Balah flat; wife also killed."),
    ]),
    ("AFRICA", [
        ("DRC Ebola passes 12,000 cases (26 Nov)",
         "12,021 cases; deadliest outbreak in DRC history."),
        ("Kenya court halts US-backed Ebola site (26 Nov)",
         "Court: deal breached constitution. [MEDIUM]"),
        ("DRC summons Uganda diplomat over posts (26 Nov)",
         "Kinshasa protests rebel-backing posts. [MEDIUM]"),
        ("Sudan army shoots down drone in S. Kordofan",
         "Army claim; no independent check. [CLAIMED]"),
        ("Zambia bans protest on term limits (26 Nov)",
         "Protest on scrapping term limits banned. [MEDIUM]"),
    ]),
    ("SOUTH ASIA", [
        ("India SC: judicial member needed for PMLA",
         "Bench needs judicial member to confirm. [MEDIUM]"),
        ("India cabinet approves Rs 11,000-crore scheme",
         "Boost for construction equipment making. [MEDIUM]"),
        ("Nepal to declare 3,915 missing dead (26 Nov)",
         "Bhotekoshi flood missing to be declared dead."),
        ("Pakistan, Saudi, Turkey meet (26 Nov)",
         "Ministers meet in Islamabad Nov 27-28. [MEDIUM]"),
        ("SC quashes early release of ex-MP Mohan",
         "Bihar move illegal; court quashes early release."),
    ]),
    ("EAST ASIA", [
        ("Hong Kong marks 1 yr since fire (26 Nov)",
         "168 died; families lay flowers at Wang Fuk Court."),
        ("China's drones reshape Asia's militaries",
         "Mint: drones reshape regional forces. [MEDIUM]"),
        ("Bank of Korea hikes rate 0.25% in AI boom",
         "BoK raises key rate as chip exports boom."),
        ("Kim vows to build more nuclear weapons",
         "Kim vows more nukes; snubs Trump. [MEDIUM]"),
        ("Japan's JERA in talks on data centres",
         "JERA eyes data centres near Tokyo plants. [MEDIUM]"),
    ]),
    ("SOUTHEAST ASIA", [
        ("Bogor mine toll up to 13 dead (26 Nov)",
         "13 still trapped; search resumes in gold mine."),
        ("FT: Nvidia halts chip sales to SE Asia (26 Nov)",
         "4 SE Asian states hit; Reuters unverified. [MEDIUM]"),
        ("Bangkok refinery blast injures 9 (26 Nov)",
         "Blast injures 9, 3 critical; evacuations. [MEDIUM]"),
        ("Duterte ICC trial set to start Monday",
         "Ex-president faces 85 murder counts; plea Monday."),
        ("FIBA Asian Qualifiers: six teams play Nov 27",
         "NZ-Jordan, Australia-Iran, Phil-Syria. [MEDIUM]"),
    ]),
    ("OCEANIA", [
        ("NZ final election results due Friday",
         "~400,000 special votes decide slim majority."),
        ("Australia passes LNG reservation law",
         "Exporters must reserve up to 20% of gas."),
        ("NZ-India 2nd Test starts in Christchurch",
         "India seek first NZ series win in 17 yrs. [MEDIUM]"),
        ("Qantas, Air NZ planes in near-miss (26 Nov)",
         "Aborted landing at Sydney under probe. [MEDIUM]"),
        ("Australia braces for severe bushfire season",
         "Flinders Island fire burns in Tasmania. [MEDIUM]"),
    ]),
    ("GLOBAL", [
        ("Gukesh-Sindarov Game 3 ends in 60-move draw",
         "Scores level 1.5-1.5; Game 4 on Saturday."),
        ("Testers say Anthropic tests 'Opus 5.6' (26 Nov)",
         "Anthropic confirmed nothing; unconfirmed. [MEDIUM]"),
        ("Claude now turns artifacts into apps",
         "Claude turns artifacts into apps. [MEDIUM]"),
        ("Black Friday goes global as 'Black November'",
         "NZ: 1 in 3 raise sales; half no cheaper. [MEDIUM]"),
        ("CPTPP, ASEAN, EU trade chiefs meet in Vietnam",
         "Trade chiefs meet amid tariff rows. [MEDIUM]"),
    ]),
]

LEADS = [
    ("LEAD · MIDDLE EAST",
     "IRANIAN DRONE KILLS TWO ITALIANS IN KUWAIT",
     "Kuwait blames Iranian drone; Tehran denies role",
     "HIGH", scene_drone),
    ("LEAD · MIDDLE EAST",
     "HAMAS WEIGHS REPLY AS ISRAEL KILLS 10 IN GAZA",
     "Deadly strikes test fragile ceasefire",
     "HIGH", scene_gaza),
    ("LEAD · EUROPE",
     "DIESEL TANKER CAPSIZES OFF IBIZA, ONE DEAD",
     "Med Emre carried 7,000t diesel; Spain activates spill plan",
     "HIGH", scene_tanker),
]

KPI_LINES = [
    "MARKETS - DOW 50,183 +0.3% · S&P 7,183 -0.3% · NASDAQ 23,586 -0.6% · NIKKEI 57,499 +0.9% · HANG SENG 22,227 +1.2% · DAX 25,180 +1.9% · CAC 8,111 +1.6%",
    "GOLD $3,566 +0.9% · BRENT $96.53 +2.0% · WTI $84.91 +1.5% · BTC $60,766 · Q3 GDP 4.3% · US: 25 NOV CLOSES · ASIA/EUROPE: 26 NOV",
]

TIMELINE = [
    ("01:00", "NZ final election results released"),
    ("01:20", "Chiefs-Bills kickoff, Buffalo"),
    ("06:00", "FIBA: New Zealand vs Jordan tip-off"),
    ("09:00", "FIBA: Australia vs Iran tip-off"),
    ("12:00", "FIBA: Philippines vs Syria tip-off"),
]

FOOTER_SOURCES = ("Sources: Reuters, AP, BBC, NYT, CNN, Mint, India Today, "
                  "FXStreet, FIBA, 1News - 27 Nov 2026")


# ---------------------------------------------------------------- layout
MX = 24
COLW = 317
COLX = [MX, MX + COLW + 12, MX + 2 * (COLW + 12)]


def must_fit(s, scale, max_w):
    w = text_width(s, scale)
    if w > max_w:
        raise SystemExit("OVERFLOW: %r width %d > %d" % (s, w, max_w))


def draw_masthead(cv):
    title = "The Friday Globe"
    tw = text_width(title, 7)
    cv.text((W - tw) // 2, 6, title, 7, INK)
    cv.text(MX, 60, "FRIDAY 27 NOVEMBER 2026", 2, INK)
    right = "50 STORIES · 10 REGIONS"
    cv.text(W - MX - text_width(right, 2), 60, right, 2, INK)
    tag = "50 STORIES · 10 REGIONS · 12 DRAWN SCENES · ALL DATED 27 NOVEMBER 2026"
    cv.text((W - text_width(tag, 1)) // 2, 76, tag, 1, RED, bold=True)
    cv.hline(MX, W - MX - 1, 86, INK, 3)
    cv.hline(MX, W - MX - 1, 90, INK, 1)


def draw_kpi(cv):
    cv.rect(0, 94, W, 54, NAVY)
    for i, line in enumerate(KPI_LINES):
        must_fit(line, 1, W - 2 * MX)
        cv.text(MX, 103 + i * 18, line, 1, PAPER)


def draw_leads(cv):
    for i, (kicker, headline, dek, sure, fn) in enumerate(LEADS):
        x = COLX[i]
        cv.text(x, 156, kicker, 1, RED, bold=True)
        lines = cv.wrap(headline, COLW, 2)
        yy = 170
        for ln in lines:
            must_fit(ln, 2, COLW)
            cv.text(x, yy, ln, 2, INK)
            yy += 16
        dy = yy + 4
        for ln in cv.wrap(dek, COLW, 1):
            must_fit(ln, 1, COLW)
            cv.text(x, dy, ln, 1, INK)
            dy += 9
        draw_scene(cv, fn, x, 228, COLW, 130)
        cv.text(x, 364, "HOW SURE: " + sure, 1, RED, bold=True)


def draw_scenes_strip(cv):
    cv.text(MX, 376, "THE DAY IN PICTURES", 1, RED, bold=True)
    sw, gap = 104, 4
    for i, fn in enumerate(SCENES_SMALL):
        draw_scene(cv, fn, MX + i * (sw + gap), 388, sw, 62)


def draw_stories(cv):
    # columns: 0 = NA+LATAM+EUR, 1 = ME+AFR+SA, 2 = EA+SEA+OCE+GLO
    groups = [[0, 1, 2], [3, 4, 5], [6, 7, 8, 9]]
    y0 = 456
    n = 0
    for ci, regs in enumerate(groups):
        x = COLX[ci]
        yy = y0
        for ri in regs:
            name, stories = REGIONS[ri]
            hdr = "%s - %d" % (name, len(stories))
            cv.text(x, yy, hdr, 1, RED, bold=True)
            yy += 11
            for title, fact in stories:
                n += 1
                tline = "%d. %s" % (n, title)
                must_fit(tline, 1, COLW)
                cv.text(x, yy, tline, 1, INK)
                yy += 8
                must_fit(fact, 1, COLW)
                cv.text(x, yy, fact, 1, (96, 94, 88))
                yy += 8
            yy += 2
        if yy > 828:
            raise SystemExit("STORY COLUMN %d overflows: y=%d" % (ci, yy))
    assert n == 50, n


def draw_map_timeline(cv):
    cv.text(MX, 832, "WORLD MAP - 10 REGIONS", 1, RED, bold=True)
    draw_map(cv, MX, 842)
    cv.vline(628, 846, 928, GREY)
    cv.text(640, 832, "THE DAY IN UTC - VERIFIED TIMES ONLY", 1, RED, bold=True)
    yy = 846
    for t, txt in TIMELINE:
        line = "%s - %s" % (t, txt)
        must_fit(line, 1, 1000 - 640)
        cv.text(640, yy, line, 1, INK)
        yy += 11
    cv.text(640, yy + 6, "27 NOV - All other stories dated 27 Nov;", 1, INK)
    cv.text(640, yy + 17, "(26 Nov) where marked", 1, INK)


def draw_footer(cv):
    cv.hline(MX, W - MX - 1, 936, INK, 1)
    cv.text(MX, 944, FOOTER_SOURCES, 1, INK)
    mid = "50 stories · 10 regions · 12 drawn scenes"
    cv.text((W - text_width(mid, 1)) // 2, 958, mid, 1, INK)
    right = "The Friday Globe - 27 Nov 2026"
    cv.text((W - text_width(right, 1)) // 2, 972, right, 1, INK)


def render():
    cv = Canvas(W, H, PAPER)
    draw_masthead(cv)
    draw_kpi(cv)
    draw_leads(cv)
    draw_scenes_strip(cv)
    draw_stories(cv)
    draw_map_timeline(cv)
    draw_footer(cv)
    return cv


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    cv = render()
    size = write_png(path, W, H, bytes(cv.px))
    import hashlib
    sha = hashlib.sha256(open(path, 'rb').read()).hexdigest()
    print("wrote %s %d bytes sha256=%s" % (path, size, sha))
    if size > 1048576:
        raise SystemExit("PNG over 1 MiB: %d" % size)
    return 0


if __name__ == "__main__":
    sys.exit(main())
