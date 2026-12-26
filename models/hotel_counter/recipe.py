"""The reception counter of an old hotel. Brief: brief.md. Realistic: small bevels, real sizes."""
from shab_modeling import animate, export, joint, lathe, material, part
from shab_modeling.parts import grow, rects, tube

W, D, H = 2.6, .62, 1.08
DW, DD, DH = .58, .44, .125      # the drawer, outside
DX, DZ = .0, .885                # its middle along the counter, its underside


def build(directory):
    wood, dark = material('Walnut', '#5a3621', roughness=.38), material('Walnut_Dark', '#3a2215', roughness=.42)
    marble, brass = material('Marble', '#e6e0d4', roughness=.16), material('Brass', '#c9973f', metallic=1, roughness=.24)
    felt = material('Drawer_Felt', '#1d4a35', roughness=.95)
    root = joint('Counter')
    f, b = -D/2+.05, D/2-.04                       # front face, back face of the body
    with part('Body', root, smooth_angle=.6) as g:
        g.box((0, f+.012, .53), (W-.10, .024, .96), wood, .002)                     # front
        for x in (-W/2+.06, W/2-.06): g.box((x, (f+b)/2+.014, .53), (.03, b-f-.03, .96), wood, .002)
        for x in (-DW/2-.02, DW/2+.02): g.box((x, (f+b)/2+.014, .53), (.02, b-f-.03, .96), wood, .002)
        g.box((0, (f+b)/2+.014, DZ-.013), (DW+.016, b-f-.034, .012), wood, .001)     # the drawer runs on this
        g.box((0, b-.012, (DZ-.03)/2+.03), (DW+.014, .02, DZ-.08), wood, .002)       # below the drawer
        for s in (-1, 1): g.box((s*(W/4+DW/4-.005), b-.012, .53), (W/2-DW/2-.10, .02, .95), wood, .002)
    with part('Plinth', root, smooth_angle=.6) as g:
        g.box((0, f-.010, .055), (W-.04, .05, .11), dark, .006)
        for x in (-W/2+.036, W/2-.036): g.box((x, .02, .055), (.05, D-.13, .11), dark, .006)
    with part('Panels', root, smooth_angle=.5) as g:
        n, gap = 4, .10; w = (W-.24-gap*(n-1))/n
        for i in range(n):
            x0 = -W/2+.12+i*(w+gap); r = (x0, .22, x0+w, .90); y = f
            rects(g, [grow(r, 0, y+.002), grow(r, 0, y-.016), grow(r, -.014, y-.022), grow(r, -.030, y-.010), grow(r, -.040, y+.002)], dark, True)
            rects(g, [grow(r, -.075, y+.002), grow(r, -.075, y-.004), grow(r, -.105, y-.016), grow(r, -.110, y-.016)], wood)
    with part('Pilasters', root, smooth_angle=.6) as g:
        for i in range(5):
            x = -W/2+.07+i*(W-.14)/4
            g.box((x, f-.016, .53), (.055, .036, .84), dark, .004)
            for z in (.135, .925): g.box((x, f-.020, z), (.075, .048, .045), dark, .006)
    with part('Cornice', root, smooth_angle=.6) as g:
        g.box((0, .0, 1.022), (W-.045, D-.03, .020), dark, .005)
        g.box((0, f-.014, .995), (W-.07, .042, .030), dark, .008)
    with part('Top', root, smooth_angle=.6) as g:
        g.box((0, 0, 1.056), (W, D, .048), marble, .012)
    with part('Rail', root, smooth_angle=.8) as g:
        y = f-.135
        tube(g, [(-W/2+.10, y, .17), (W/2-.10, y, .17)], .019, brass, 16)
        for i in range(4):
            x = -W/2+.22+i*(W-.44)/3
            tube(g, [(x, y, .17), (x, f-.005, .17)], .011, brass, 12)
            g.cylinder((x, f-.010, .17), (x, f+.002, .17), .030, brass, 20)
    with part('Rail_Ends', root, smooth_angle=.8) as g:
        for s in (-1, 1): g.cylinder((s*(W/2-.112), y, .17), (s*(W/2-.085), y, .17), .025, brass, 20)
    dr = joint('Drawer', root, (DX, b, DZ))
    with part('Drawer_Box', dr, smooth_angle=.6) as g:
        t = .012
        g.box((0, -DD/2, .006), (DW, DD, .012), wood, .001)
        for s in (-1, 1): g.box((s*(DW/2-t/2), -DD/2, DH/2+.004), (t, DD, DH-.012), wood, .002)
        g.box((0, -DD+t/2, DH/2+.004), (DW-2*t, t, DH-.012), wood, .002)
        g.box((0, .006, DH/2), (DW+.012, .022, DH), dark, .004)
        for i in range(1, 5): g.box((-DW/2+t+i*(DW-2*t)/5, -.105-.012, .036), (.006, .20, .046), wood, .001)
        g.box((0, -.222, .040), (DW-2*t, .006, .054), wood, .001)
    with part('Felt', dr) as g:
        g.box((0, -.112, .0135), (DW-.028, .208, .003), felt, 0)
        g.box((0, -.327, .0135), (DW-.028, .196, .003), felt, 0)
    with part('Knob', dr, (0, .017, DH/2), smooth_angle=.9) as g:
        g.loft([[(r*__import__('math').cos(a*.3926991), h, r*__import__('math').sin(a*.3926991)) for a in range(16)] for r, h in ((.017, 0), (.017, .003), (.007, .006), (.007, .015), (.015, .022), (.016, .028), (.009, .034), (.002, .035))], brass)
    joint('Grip_Drawer', dr, (0, .04, DH/2))
    animate(dr, 'location', [(0, (DX, b, DZ)), (30, (DX, b+.34, DZ)), (60, (DX, b+.34, DZ))])
    return export(root, directory, budget=40000, animated=True)
