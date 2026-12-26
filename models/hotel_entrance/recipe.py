"""The street doors of an old hotel. Brief: brief.md"""
from math import radians
from shab_modeling import animate, export, joint, material, part
from shab_modeling.parts import tube

W, H, T, TOP = .95, 2.5, .05, .52


def build(directory):
    wood, dark, brass = material('Walnut', '#5a3621', roughness=.36), material('Walnut_Dark', '#3a2215', roughness=.42), material('Brass', '#c9973f', metallic=1, roughness=.2)
    glass = material('Door_Glass', '#dfe8ea', roughness=.03)
    root = joint('Entrance'); full = H+TOP
    with part('Frame', root, smooth_angle=.6) as g:
        for s in (-1, 1): g.box((s*(W+.085), 0, full/2), (.16, .16, full), dark, .008); g.box((s*(W+.085), .088, full/2-.1), (.10, .026, full-.3), wood, .006)
        g.box((0, 0, H+.045), (2*W+.008, .13, .078), dark, .006); g.box((0, 0, full+.055), (2*W+.33, .18, .11), dark, .010); g.box((0, .01, full+.13), (2*W+.42, .24, .042), dark, .010)
        for x in (-W/3, W/3): g.box((x, 0, H+TOP/2+.042), (.035, .05, TOP-.084), dark, .003)
    with part('Top_Glass', root) as g: g.box((0, .0, H+TOP/2+.042), (2*W+.004, .006, TOP-.086), glass, 0)
    for n, s in (('L', -1), ('R', 1)):
        leaf = joint('Leaf_'+n, root, (s*W, T/2, 0)); d, c = -s, -T/2     # the pin is on the face it opens towards
        with part('Wood_'+n, leaf, smooth_angle=.6) as g:
            for x, w in ((.055, .11), (W-.060, .11)): g.box((d*x, c, H/2+.004), (w, T, H-.014), wood, .005)
            for z, h in ((.14, .26), (H-.075, .13)): g.box((d*W/2, c, z), (W-.21, T-.002, h), wood, .004)
            g.box((d*W/2, c, .92), (W-.21, T-.006, .07), wood, .004)
        with part('Glass_'+n, leaf) as g: g.box((d*W/2, c, H/2+.06), (W-.205, .008, H-.36), glass, 0)
        with part('Bar_'+n, leaf, smooth_angle=.9) as g:
            for way in (-1, 1):
                x = d*(W-.060); tube(g, [(x, c+way*(T/2-.002), .86), (x, c+way*.085, .86), (x, c+way*.085, 1.42), (x, c+way*(T/2-.002), 1.42)], .012, brass, 12, .03)
        with part('Kick_'+n, leaf, smooth_angle=.6) as g:
            for way in (-1, 1): g.box((d*W/2, c+way*(T/2+.0005), .14), (W-.26, .003, .20), brass, .001)
        joint('Grip_'+n, leaf, (d*(W-.06), c+.085, 1.14))
        animate(leaf, 'rotation_euler', [(0, (0, 0, 0)), (30, (0, 0, radians(75)*d)), (60, (0, 0, radians(75)*d))])
    return export(root, directory, budget=25000, animated=True)
