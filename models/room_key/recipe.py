"""A hotel key with a brass drop and a tassel, lying down. Brief: brief.md"""
from math import cos, sin, pi, tau
from shab_modeling import export, joint, material, part
from shab_modeling.parts import tube


def hoop(g, c, R, r, mat, flat=1., n=36, m=10, tilt=0.):
    g.loft([[(c[0]+(R+r*cos(b))*cos(a), c[1]+(R+r*cos(b))*sin(a)*flat*cos(tilt)-r*sin(b)*sin(tilt), c[2]+r*sin(b)*cos(tilt)+(R+r*cos(b))*sin(a)*sin(tilt)) for b in [tau*k/m for k in range(m)]] for a in [tau*i/n for i in range(n)]], mat, closed=True)


def build(directory):
    steel, brass, red = material('Key_Steel', '#8b867c', metallic=1, roughness=.34), material('Brass', '#c9973f', metallic=1, roughness=.22), material('Tassel', '#8e1519', roughness=.8)
    root = joint('RoomKey'); z = .0052
    with part('Key', root, smooth_angle=.7) as g:
        hoop(g, (-.070, 0, z), .0115, .0024, steel, .85)
        g.cylinder((-.060, 0, z), (-.006, 0, z), .0030, steel, 14)
        g.cylinder((-.056, 0, z), (-.052, 0, z), .0046, steel, 16); g.cylinder((-.012, 0, z), (-.009, 0, z), .0040, steel, 16)
        g.box((-.0205, .0085, z), (.0045, .013, .0026), steel, .0004); g.box((-.0135, .0075, z), (.0045, .011, .0026), steel, .0004); g.box((-.0170, .0042, z), (.011, .005, .0026), steel, .0004)
    with part('Ring', root, smooth_angle=.8) as g: hoop(g, (-.089, 0, .0050), .0105, .0011, steel, 1., 32, 8, .24)
    with part('Fob', root, smooth_angle=.6) as g:
        pr = [(.001, .004), (.003, .008), (.012, .0115), (.030, .0145), (.050, .0160), (.062, .0145), (.068, .0100), (.071, .0040)]
        g.loft([[(-.103-u, r*cos(tau*k/28), .0052+.0046*sin(tau*k/28)*min(1, r/.010)) for k in range(28)] for u, r in pr], brass)
        hoop(g, (-.1015, 0, .0052), .0042, .0013, brass, 1., 20, 8)
    with part('Tassel', root, smooth_angle=.7) as g:
        g.cylinder((-.1735, 0, .0052), (-.186, 0, .0052), .0046, red, 14); g.cylinder((-.1845, 0, .0050), (-.1880, 0, .0050), .0052, brass, 14)
        for i in range(17):
            a = (i-8)/8; k = (i*37 % 11)/11
            tube(g, [(-.186, a*.0038, .0050), (-.200, a*.0075, .0042+.0012*k), (-.222-.007*k, a*.0125+.002*(k-.5), .0018+.0009*k)], .00125, red, 6, .006)
    joint('Grip_Fob', root, (-.150, 0, .0052))
    return export(root, directory, budget=14000)
