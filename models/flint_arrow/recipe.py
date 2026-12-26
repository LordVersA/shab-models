"""A Copper Age arrow without its stone: shaft, tar, thread and three feathers; it flies along +X."""
from math import cos, sin, tau

from mathutils import Vector, noise

from shab_modeling import export, joint, material, part


def build(directory):
    root = joint('FlintArrow')
    wood = material('Shaft', '#8a6238', roughness=.6)
    tar = material('Tar', '#17110d', roughness=.35)
    thread = material('Thread', '#b7a27c', roughness=.8)
    vane = material('Feather', '#2a231e', roughness=.7)
    quill = material('Quill', '#cdbb98', roughness=.5)

    def line(x):
        return Vector((x, .0018*sin(x*9), .0015*sin(x*7 + 1)))

    with part('Shaft', root, smooth_angle=1.0) as g:
        rings = []
        for i in range(121):
            x = -.015 - .845*i/120
            r = .0046 + .0002*sin(i*.7) + (.0009 if i > 117 else 0)
            rings.append([tuple(line(x) + Vector((0, cos(tau*j/18), sin(tau*j/18)))*r*(1 + .06*noise.noise((x*40, j*.9, 0)))) for j in range(18)])
        g.loft(rings, wood)
    with part('TarBed', root, smooth_angle=1.2) as g:
        rings = []
        for i in range(15):
            k = i/14
            r = .0052 + .0026*sin(k*3.1)
            c = line(.010 - .050*k)
            rings.append([tuple(c + Vector((0, cos(tau*j/18)*r*(.8 + .2*k), sin(tau*j/18)*r*1.15)) + Vector(noise.noise_vector((k*9, j, 3)))*.0006) for j in range(18)])
        g.loft(rings, tar)

    def wound(g, start, turns, pitch, radius, r):
        rings = []
        for i in range(turns*16 + 1):
            w = tau*i/16
            c = line(start - pitch*i/16) + Vector((0, cos(w), sin(w)))*radius
            out = Vector((0, cos(w), sin(w)))
            rings.append([tuple(c + Vector((1, 0, 0))*cos(tau*j/6)*r + out*sin(tau*j/6)*r) for j in range(6)])
        g.loft(rings, thread)

    with part('Thread', root, smooth_angle=1.5) as g:
        wound(g, -.012, 14, .0016, .0072, .00075)
        wound(g, -.640, 7, .0018, .0052, .0006)
        wound(g, -.700, 8, .009, .0052, .0005)
        wound(g, -.785, 8, .0018, .0052, .0006)
    for f in range(3):
        a = tau*f/3 + .5
        out, side = Vector((0, cos(a), sin(a))), Vector((0, -sin(a), cos(a)))
        with part(f'Feather_{f}', root, smooth_angle=.6) as g:
            n = 46
            for i in range(n):          # barbs: narrow slanted strips with small gaps, so the outline is a real feather's
                k = i/n
                x = -.655 - .125*k
                high = .0135*min(1, k*5 + .25)*(1 - .55*max(0, k - .72)/.28)*(1 + .10*noise.noise((i*.8, f*7, 0)))
                w = .125/n*(.99 if noise.noise((i*1.7, f*3, 2)) < .28 else .6)
                lean = -.011
                base = line(x) + out*.0045
                bend = side*.0016*sin(i*.4 + f)
                p = [base, base - Vector((w, 0, 0)), base + out*high + Vector((lean - w, 0, 0)) + bend, base + out*high + Vector((lean, 0, 0)) + bend]
                g.loft([[tuple(q + side*s*.00018) for q in p] for s in (-1, 1)], vane)
            g.loft([[tuple(line(-.65 - .14*k) + out*(.0045 + .0008*sin(tau*j/6)) + side*.0008*cos(tau*j/6)) for j in range(6)] for k in [i/20 for i in range(21)]], quill)
    joint('Closeup', root, (0, 0, 0))
    export(root, directory, budget=40000)
