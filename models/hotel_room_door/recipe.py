"""A hotel room door. Brief: brief.md"""
from math import radians
from shab_modeling import animate, export, joint, material, part
from shab_modeling.parts import disc, grow, rects, tube

W, H, T = .92, 2.08, .045


def build(directory):
    wood, dark, brass = material('Walnut', '#5a3621', roughness=.36), material('Walnut_Dark', '#3a2215', roughness=.42), material('Brass', '#c9973f', metallic=1, roughness=.22)
    root = joint('RoomDoor')
    with part('Frame', root, smooth_angle=.6) as g:
        for s in (-1, 1):
            g.box((s*(W/2+.055), -.010, H/2), (.102, .050, H), dark, .005); g.box((s*(W/2+.082), -.040, H/2+.030), (.045, .022, H+.060), dark, .008); g.box((s*(W/2+.010), .075, H/2), (.018, .11, H), dark, .002)
        g.box((0, -.010, H+.050), (W+.214, .052, .104), dark, .005); g.box((0, -.041, H+.080), (W+.218, .026, .050), dark, .008); g.box((0, .075, H+.010), (W+.04, .11, .018), dark, .002)
    leaf = joint('Leaf', root, (-W/2, .020+T, 0))      # the pin is on the face it opens towards
    with part('Leaf_Panel', leaf, smooth_angle=.5) as g:
        g.box((W/2, -T/2, H/2+.002), (W-.008, T, H-.012), wood, .003)
        for x0, x1 in ((.11, .41), (.51, .81)):
            for z0, z1 in ((.20, .78), (.98, 1.52), (1.63, 1.92)):
                for face, way in ((-T, -1), (0, 1)):
                    r = (x0, z0, x1, z1); q = lambda h: face+way*h
                    rects(g, [grow(r, 0, q(-.002)), grow(r, 0, q(.009)), grow(r, -.010, q(.013)), grow(r, -.022, q(.005)), grow(r, -.028, q(-.002))], dark, True)
                    rects(g, [grow(r, -.050, q(-.002)), grow(r, -.050, q(.002)), grow(r, -.075, q(.009)), grow(r, -.080, q(.009))], wood)
    with part('Lever', leaf, smooth_angle=.9) as g:
        for face, way in ((-T, -1), (0, 1)):
            g.box((W-.068, face+way*.003, 1.0), (.046, .008, .23), brass, .002)
            disc(g, (W-.068, face+way*.006, 1.035), ((.016, 0), (.016, .008), (.010, .012), (.010, .040), (.006, .046)), brass, 18, way)
            tube(g, [(W-.068, face+way*.046, 1.035), (W-.120, face+way*.050, 1.035), (W-.19, face+way*.046, 1.030)], .0085, brass, 12, .02)
            disc(g, (W-.068, face+way*.006, .945), ((.008, 0), (.008, .004), (.005, .005)), brass, 14, way)
    with part('Number_Plate', leaf, smooth_angle=.6) as g:
        g.box((W/2, -T-.004, 1.575), (.13, .010, .075), brass, .002)
    with part('Hinges', leaf, smooth_angle=.9) as g:
        for z in (.25, 1.05, 1.85): g.cylinder((.004, .006, z-.05), (.004, .006, z+.05), .008, brass, 14)
    joint('Grip_Lever', leaf, (W-.13, -T-.05, 1.033))
    animate(leaf, 'rotation_euler', [(0, (0, 0, 0)), (30, (0, 0, radians(80))), (60, (0, 0, radians(80)))])
    return export(root, directory, budget=25000, animated=True, checks=[('meant', 'Frame', 'Hinges')])
