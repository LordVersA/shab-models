"""A porter's round cap. Brief: brief.md"""
from math import cos, sin, tau
from shab_modeling import export, joint, material, part

A, B = .096, .112


def build(directory):
    cloth, gold, brass = material('Cap_Cloth', '#6b1420', roughness=.9), material('Gold_Braid', '#c79a45', metallic=.6, roughness=.42), material('Brass', '#d3a04a', metallic=1, roughness=.2)
    root = joint('Cap'); n = 64
    ring = lambda k, z, a=0.: [((A+a)*k*cos(tau*i/n), (B+a)*k*sin(tau*i/n), z+.006*(cos(tau*i/n+tau/4)) if k > .3 else z) for i in range(n)]
    with part('Shell', root, smooth_angle=.9) as g:
        g.loft([ring(.955, .060), ring(.955, .001), ring(.985, .0), ring(1, .002), ring(1.012, .040), ring(1.02, .074), ring(1.012, .080), ring(.97, .0845), ring(.6, .089), ring(.12, .091)], cloth)
    with part('Braid', root, smooth_angle=.9) as g:
        for z0, h in ((.006, .010), (.020, .003), (.066, .006)):
            k = 1+.0125*z0/.04
            g.loft([ring(k, z0-.001, -.001), ring(k, z0, .0016), ring(k+.002, z0+h, .0016), ring(k+.002, z0+h+.001, -.001)], gold, closed=True)
    with part('Button', root, smooth_angle=.9) as g:
        g.loft([[(r*cos(tau*i/24), r*sin(tau*i/24), z) for i in range(24)] for r, z in ((.010, .089), (.0105, .092), (.008, .096), (.002, .0975))], brass)
        for s in (-1, 1): g.loft([[(s*(A*1.0+h), r*cos(tau*i/16), .026+r*sin(tau*i/16)) for i in range(16)] for r, h in ((.006, -.002), (.006, .003), (.003, .005))], brass)
    return export(root, directory, budget=14000)
