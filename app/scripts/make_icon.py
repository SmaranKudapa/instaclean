"""Draws the Instaclean app icon (original design: a sparkle in a frame)."""
import math, os, sys
import cairocffi as cairo

out = sys.argv[1] if len(sys.argv) > 1 else "icon-1024.png"
S = 1024
surf = cairo.ImageSurface(cairo.FORMAT_RGB24, S, S)
c = cairo.Context(surf)

g = cairo.LinearGradient(0, 0, S, S)
g.add_color_stop_rgb(0, 0.10, 0.74, 0.62)   # teal
g.add_color_stop_rgb(1, 0.20, 0.28, 0.78)   # indigo
c.set_source(g); c.paint()

# soft light
rg = cairo.RadialGradient(S * 0.3, S * 0.25, 0, S * 0.3, S * 0.25, S * 0.8)
rg.add_color_stop_rgba(0, 1, 1, 1, 0.18); rg.add_color_stop_rgba(1, 1, 1, 1, 0)
c.set_source(rg); c.paint()

def rrect(x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()

# frame
c.set_source_rgb(1, 1, 1); c.set_line_width(58)
rrect(232, 232, 560, 560, 150); c.stroke()

# four-point sparkle
def sparkle(cx, cy, R, r):
    c.move_to(cx, cy - R)
    for k in range(4):
        a = -math.pi / 2 + k * math.pi / 2
        b = a + math.pi / 4
        c.line_to(cx + r * math.cos(b), cy + r * math.sin(b))
        a2 = a + math.pi / 2
        c.line_to(cx + R * math.cos(a2), cy + R * math.sin(a2))
    c.close_path(); c.fill()

c.set_source_rgb(1, 1, 1)
sparkle(512, 512, 190, 52)
sparkle(668, 360, 62, 18)
surf.write_to_png(out)
print("wrote", out)
