"""A hotel's key cabinet. Brief: brief.md"""
from shab_modeling import export, joint, material, part
from shab_modeling.parts import tube

NX, NZ, CW, CH = 6, 4, .24, .265
W, H, D, T = NX*CW, NZ*CH, .15, .014


def build(directory):
    wood, dark = material('Walnut', '#5a3621', roughness=.4), material('Walnut_Dark', '#3a2215', roughness=.45)
    brass, paper = material('Brass', '#c9973f', metallic=1, roughness=.25), material('Letter_Paper', '#e4dac3', roughness=.85)
    root = joint('KeyRack')
    with part('Back', root) as g: g.box((0, -.006, H/2+.05), (W+.06, .012, H+.06), dark, .001)
    with part('Shelves', root, smooth_angle=.6) as g:
        for i in range(NZ+1): g.box((0, -.012-D/2, .05+i*CH), (W+T, D, T), wood, .002)
        for i in range(NX+1):
            for k in range(NZ): g.box((-W/2+i*CW, -.012-D/2, .05+k*CH+CH/2), (T, D-.004, CH-T-.0005), wood, .002)
        for i in range(NX):
            for k in range(NZ): g.box((-W/2+(i+.5)*CW, -.012-D+.012, .05+k*CH+.062-T/2+.0072), (CW-T-.0005, .016, .108), wood, .002)
    with part('Frame', root, smooth_angle=.6) as g:
        for s in (-1, 1): g.box((s*(W/2+.036), -.085, H/2+.05), (.056, .176, H+.10), dark, .006)
        g.box((0, -.085, .022), (W+.128, .182, .040), dark, .006); g.box((0, -.090, H+.105), (W+.17, .20, .040), dark, .008); g.box((0, -.090, H+.138), (W+.21, .23, .026), dark, .008)
    front = -.012-D+.004
    with part('Plates', root, smooth_angle=.6) as g:
        for i in range(NX):
            for k in range(NZ): g.box((-W/2+(i+.5)*CW, front-.0010, .05+k*CH+.088), (.064, .003, .030), brass, .001)
    with part('Hooks', root, smooth_angle=.9) as g:
        for i in range(NX):
            for k in range(NZ):
                x, z = -W/2+(i+.5)*CW, .05+k*CH+.050
                tube(g, [(x, front+.002, z), (x, front-.022, z), (x, front-.022, z+.014)], .0022, brass, 8, .006)
    with part('Letters', root) as g:
        for n, (i, k, a) in enumerate([(0, 1, .02), (1, 3, .03), (2, 0, .01), (3, 2, .03), (4, 1, .015), (5, 3, .02), (5, 0, .03), (2, 2, .0)]):
            x, z = -W/2+(i+.5)*CW, .05+k*CH+T/2
            g.box((x+a, -.075+a, z+.0745), (.15, .004, .15), paper, 0); g.box((x-a, -.060+a, z+.0655), (.13, .003, .132), paper, 0)
    joint('Grip_Hook', root, (-W/2+2.5*CW, front-.022, .05+2*CH+.05))
    return export(root, directory, budget=60000)
