"""Weiyang Shuhei. Ink coordinates 1000/em, y down, baseline 870."""

def start(c, b=False):
    global strokes
    strokes = []

def ink(name, d):
    strokes.append((name, d))

def h(n, x, y, r, t=63, rise=None):
    a = 2 if rise == None else rise
    s = 1 if a else 0
    ink(n, f'M{x} {y}L{r} {y - a}L{r - s} {y - a + t}L{x - s} {y + t}Z')

def v(n, x, y, b, w=81, foot=0):
    k = round(0.64 * w)
    q = round(0.32 * w)
    if not foot:
        d = f'V{b}H{x}'
    elif foot > 0:
        d = f'V{b - k}Q{x + w} {b} {x + q} {b}H{x}'
    else:
        d = f'V{b}H{x + w - q}Q{x} {b} {x} {b - k}'
    ink(n, f'M{x} {y}h{w}' + d + 'Z')

def turn(n, x, y, r, b, w=80, t=61, a=0):
    k = 47
    ink(n, f'M{x} {y}L{r} {y - a}V{b - k}Q{r} {b} {r - k} {b}H{r - w}V{y - a + t}L{x} {y + t}Z')

def box(n, x, y, r, b, w=80, t=61, a=None):
    if a == None:
        a = 0
    v(n + '左竖', x, y, b, w)
    turn(n + '横折', x, y, r, b, w, t, a)
    h(n + '底横', x + 20, b - t, r - w + 10, t, 0)

def hook(n, x, y, r, b, w=81, t=61, tail=164, a=0):
    u = r - w
    f = r - tail
    end = f'Q{r} {b} {r - 99} {b}Q{f + 39} {b} {f} {b - 9}V{b - 64}L{u - 40} {b - 62}Q{u} {b - 62} {u} {b - 99}'
    ink(n, f'M{x} {y}L{r} {y - a}V{b - 105}' + end + f'V{y - a + t}L{x} {y + t}Z')

def wan(n, x, y, r, b, w=82):
    a = x + w
    k = 104
    ink(n, f'M{x} {y}H{a}V{b - 123}Q{a} {b - 68} {a + 50} {b - 68}H{r - 117}Q{r - 65} {b - 68} {r - 53} {b - 200}L{r} {b - 184}Q{r - 10} {b} {r - 109} {b}H{x + k}Q{x} {b} {x} {b - 117}Z')
