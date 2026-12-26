"""A reception call bell. Brief: brief.md"""
from math import cos, sin, pi
from shab_modeling import animate, export, joint, lathe, material, part


def build(directory):
    brass, base = material('Brass', '#d3a04a', metallic=1, roughness=.12), material('Bell_Base', '#17120f', roughness=.35)
    root = joint('Bell')
    with part('Base', root, smooth_angle=.7) as g: lathe(g, [(.043, 0), (.044, .002), (.044, .009), (.040, .012), (.012, .0125), (.010, .018), (.004, .019)], base, 48)
    with part('Dome', root, smooth_angle=.9) as g:
        o = [(.0405*cos(a), .0165+.030*sin(a)) for a in [i*pi/2/14 for i in range(14)]]
        lathe(g, [(.0375, .0168), (.0395, .0152), (.0412, .0156)]+o[1:]+[(.0052, .0468), (.002, .0469)], brass, 56)
    b = joint('Button', root, (0, 0, .046))
    with part('Button_Pin', b, smooth_angle=.9) as g: lathe(g, [(.0028, .0006), (.0028, .008), (.0062, .0095), (.0066, .0125), (.0045, .0150), (.0012, .0156)], brass, 24)
    joint('Grip_Button', b, (0, 0, .016))
    animate(b, 'location', [(0, (0, 0, .046)), (4, (0, 0, .0445)), (9, (0, 0, .046)), (60, (0, 0, .046))])
    return export(root, directory, budget=8000, animated=True)
