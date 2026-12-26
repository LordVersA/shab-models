"""A Copper Age melting place: clay furnace, blow pipes, crucible in a split stick, open stone mould."""
from math import cos, pi, sin, tau

from mathutils import Vector, noise

from shab_modeling import export, joint, material, part
from shab_modeling.parts import tube


def pot(profile, sides, rough, lip=None):
    """a hand-made round thing: rings of (radius, height), uneven as clay is; `lip` pulls one side out"""
    out = []
    for i, (r, z) in enumerate(profile):
        ring = []
        for j in range(sides):
            a = tau*j/sides
            q = Vector((r*cos(a), r*sin(a), z))
            q += Vector(noise.noise_vector(q*9))*rough + Vector(noise.noise_vector(q*31))*rough*.35
            if lip:
                q += Vector((lip[0], 0, lip[1]))*max(0, cos(a))**12*lip[2](i)
            ring.append(tuple(q))
        out.append(ring)
    return out


def build(directory):
    root = joint('CopperSmelting')
    clay = material('Clay', '#8c5c3c', roughness=.95)
    burnt = material('BurntClay', '#2b1d16', roughness=.9)
    stone = material('Sandstone', '#9b8366', roughness=.95)
    stick = material('Stick', '#5b3e25', roughness=.8)
    with part('Furnace', root, smooth_angle=1.2) as g:
        wall = [(.36, 0), (.37, .10), (.34, .24), (.30, .35), (.275, .385), (.245, .375), (.225, .30), (.235, .16), (.20, .07), (.02, .05)]
        r = pot(wall, 72, .028)
        # both closed through the inside of the wall: a cap would lie across the mouth
        g.loft(r[:6], clay, closed=True)
        g.loft(r[5:] + pot([(.02, .02), (.30, .02)], 72, .004), burnt, closed=True)
    for s in (-1, 1):
        with part(f'BlowPipe_{"L" if s < 0 else "R"}', root, smooth_angle=1.2) as g:
            tube(g, [(.16*s, -.12, .30), (.46*s, -.36, .44), (.80*s, -.58, .52)], .013, stick, 12)
            tube(g, [(.10*s, -.08, .262), (.24*s, -.184, .337)], .024, burnt, 16)
    pin = joint('CruciblePin', root, (.62, .10, .30))
    with part('Crucible', pin, smooth_angle=1.2) as g:
        inside = lambda i: 1 if 3 <= i <= 6 else 0
        r = pot([(.004, -.040), (.030, -.036), (.046, -.012), (.052, .016), (.053, .026), (.046, .026), (.044, .014), (.036, -.014), (.004, -.026)], 48, .0022, (-.018, .002, inside))
        g.loft([[(-x, y, z) for x, y, z in reversed(q)] for q in r], burnt)
    with part('Holder', pin, smooth_angle=1.2) as g:
        for s in (-1, 1):
            tube(g, [(-.02, .060*s, .004), (.06, .060*s, .004), (.13, .012*s, .008), (.62, .010*s, .05)], .0085, stick, 10, .03)
    joint('Pour', pin, (-.066, 0, .024))
    with part('Mould', root, smooth_angle=.35) as g:
        # a block with a blade-shaped hollow: rings from the outside over the top edge down into it
        def ring(sx, sy, z, blade, jag):
            out = []
            for j in range(64):
                a = tau*j/64
                c, s = cos(a), sin(a)
                if blade:
                    half = .022 + .012*max(0, c)**1.5
                    x, y = .055*sx*(abs(c)**.6)*(1 if c > 0 else -1), half*sy*(abs(s)**.6)*(1 if s > 0 else -1)
                else:
                    k = 1/max(abs(c), abs(s))
                    k = min(k, 1.30)
                    x, y = sx*c*k, sy*s*k
                q = Vector((x, y, z))
                q += Vector(noise.noise_vector(q*22))*jag
                out.append((q.x + .62, q.y - .28, q.z))
            return out
        g.loft([ring(.122, .066, 0, 0, .006), ring(.124, .068, .03, 0, .007), ring(.118, .062, .062, 0, .004), ring(.110, .056, .066, 0, .002),
                ring(1.04, 1.06, .066, 1, .0006), ring(1.0, 1.0, .0635, 1, .0004), ring(.95, .92, .054, 1, .0004), ring(.5, .4, .053, 1, .0002)], stone)
    joint('Hollow', root, (.62, -.28, .056))
    joint('Closeup', root, (.62, -.2, .12))
    export(root, directory, budget=40000)
