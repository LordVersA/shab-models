"""A Copper Age axe: knee haft of yew, copper blade in the fork, leather lashing."""
from math import cos, pi, sin, tau

from mathutils import Vector, noise

from shab_modeling import export, joint, material, part

def rings(path, wide, deep, sides, wobble):
    """a limb of wood along `path`: oval, whittled, never quite straight"""
    out = []
    for i, p in enumerate(path):
        a, b = path[max(0, i-1)], path[min(len(path)-1, i+1)]
        t = (Vector(b) - Vector(a)).normalized()
        u = Vector((0, 1, 0))
        v = t.cross(u).normalized()
        k = i/(len(path)-1)
        ring = []
        for j in range(sides):
            w = tau*j/sides
            facet = 1 + .035*cos(5*w + 2*k) + .02*cos(9*w - 3*k)
            q = Vector(p) + (u*cos(w)*wide(k) + v*sin(w)*deep(k)) * facet
            ring.append(tuple(q + Vector(noise.noise_vector(q*38))*wobble))
        out.append(ring)
    return out


def build(directory):
    root = joint('CopperAxe')
    wood = material('Yew', '#7a4a26', roughness=.55)
    tar = material('Tar', '#17110d', roughness=.4)
    hide = material('LeatherStrip', '#5a3820', roughness=.7)
    copper = material('Copper', '#b8643a', metallic=1, roughness=.36)


    # the haft stands up from its end; the head branch leaves it forwards (+X) at a bit more than a right angle
    haft = [(.012*sin(k*pi*1.1) + .010*sin(k*7), 0, .60*k) for k in [i/44 for i in range(45)]]
    with part('Haft', root, smooth_angle=.9) as g:
        g.loft(rings(haft, lambda k: .0125 + .0035*k + .003*max(0, .06-k)/.06 + .008*max(0, k-.9)/.1,
                     lambda k: .0140 + .0040*k + .003*max(0, .06-k)/.06 + .009*max(0, k-.9)/.1, 28, .0016), wood)
        knee = haft[-3]
        branch = [(knee[0] - .012 + .165*k, 0, knee[2] + .012 + .030*sin(k*1.7) - .028*k) for k in [i/18 for i in range(19)]]
        g.loft(rings(branch, lambda k: .0195 - .0065*k, lambda k: .0215 - .0070*k, 28, .0013), wood)
        # the lip of the fork over and under the blade
    tip = Vector(branch[-1])
    aim = (Vector(branch[-1]) - Vector(branch[-4])).normalized()
    up = Vector((0, 1, 0)).cross(aim).normalized() * -1
    if up.z < 0:
        up = -up
    with part('Blade', root, smooth_angle=.7) as g:
        outline = []
        for i in range(33):                      # along the blade: from inside the fork to the edge
            k = i/32
            half = .0165 + .0045*k + .0095*max(0, k-.62)**1.5/.234
            thick = .0052*(1 - max(0, k-.55)/.45)**.8 + .0004
            c = tip + aim*(-.040 + .095*k)
            ring = []
            for j in range(40):
                w = tau*j/40
                a, b = cos(w), sin(w)
                bow = .006*max(0, k-.9)/.1*(1 - (a if abs(a) < 1 else 1)**2)
                q = c + up*(half*(abs(a)**.55)*(1 if a > 0 else -1)) + Vector((0, 1, 0))*(thick*(abs(b)**.7)*(1 if b > 0 else -1)) + aim*bow
                q += Vector((0, 1, 0))*noise.noise(q*160)*.0005 + up*noise.noise(q*90)*.0004
                ring.append(tuple(q))
            outline.append(ring)
        g.loft(outline, copper)
    with part('TarBed', root, smooth_angle=1.0) as g:
        bed = []
        for i in range(9):
            k = i/8
            c = tip + aim*(-.046 + .055*k)
            bed.append([tuple(c + up*cos(tau*j/24)*(.0205 - .001*k) + Vector((0, 1, 0))*sin(tau*j/24)*(.0165 - .005*k) + Vector(noise.noise_vector((c + up*j)*60))*.0012) for j in range(24)])
        g.loft(bed, tar)
    with part('Lashing', root, smooth_angle=1.0) as g:
        turns, n = 9, 26
        side = []
        for i in range(turns*n + 1):             # one flat strip wound round and round, each turn a little over the last
            w = tau*i/n
            k = i/(turns*n)
            c = tip + aim*(-.050 + .052*k + .0016*sin(w*1.7))
            lift = 1.0 + .05*sin(i*.9)
            r1, r2 = .0232*lift - .001*k, .0190*lift - .005*k
            o = up*cos(w) * r1 + Vector((0, 1, 0))*sin(w)*r2
            out = o.normalized()
            ring = []
            for a, b in ((-.0036, 0), (-.0030, .0013), (.0030, .0016), (.0036, .0003), (.0030, -.0008), (-.0030, -.0008)):
                ring.append(tuple(c + o + aim*a + out*b))
            side.append(ring)
        g.loft(side, hide)
        # the loose end
        c = tip + aim*-.050 + up*.0225
        g.loft([[tuple(c + aim*(-.03*k + a) + up*(b + .002 - .02*k*k) + Vector((0, 1, 0))*(.012*k)) for a, b in ((-.003, 0), (-.003, .0014), (.003, .0014), (.003, 0))] for k in [i/8 for i in range(9)]], hide)
    joint('Grip_haft', root, (0, 0, .16))
    joint('Closeup', root, tuple(tip))
    export(root, directory, budget=60000)
