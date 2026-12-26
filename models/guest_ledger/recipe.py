"""An open guest book. Brief: brief.md"""
from math import exp, sin, pi
from shab_modeling import export, joint, material, part

W, L = .235, .32


def height(x):
    """top of the page x metres from the spine"""
    u = min(1, abs(x)/W); return .007+.021*(1-exp(-u*14))*(1-.42*u*u)


def build(directory):
    leather, brass = material('Leather', '#4a1f17', roughness=.55), material('Brass', '#c9973f', metallic=1, roughness=.28)
    page, edge, rib = material('Page', '#efe6cf', roughness=.85), material('Page_Edge', '#d9cba8', roughness=.9), material('Ribbon', '#9c1b1f', roughness=.6)
    root = joint('Ledger')
    with part('Cover', root, smooth_angle=.6) as g:
        for s in (-1, 1): g.box((s*(W/2+.012), 0, .003), (W+.016, L+.022, .005), leather, .0015)
        g.box((0, 0, .0025), (.026, L+.018, .0042), leather, .001)
    for s, n in ((-1, 'L'), (1, 'R')):
        with part('Pages_'+n, root, smooth_angle=.5) as g:
            rings = []
            for i in range(25):
                x = .001+(W-.001)*i/24
                rings.append([(s*x, -L/2, .0058), (s*x, L/2, .0058), (s*x, L/2, height(x)), (s*x, -L/2, height(x))])
            g.loft(rings, page)
    with part('Corners', root, smooth_angle=.6) as g:
        for s in (-1, 1):
            for t in (-1, 1): g.box((s*(W+.007), t*(L/2-.001), .003), (.030, .030, .0076), brass, .0015)
    with part('Ribbon', root, smooth_angle=.6) as g:
        P = [(.012+.004*sin(i*.7), .16-.018*i, height(.012)+.0016) for i in range(19)]+[(.014, -.178, .0125), (.016, -.188, .0072), (.018, -.200, .0006), (.022, -.225, .0006)]
        g.loft([[(x-.004, y, z), (x+.004, y, z), (x+.004, y, z+.0008), (x-.004, y, z+.0008)] for x, y, z in P], rib)
    return export(root, directory, budget=12000)
