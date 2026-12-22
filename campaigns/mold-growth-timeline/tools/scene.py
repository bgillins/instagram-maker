#!/usr/bin/env python3
"""Blender (bpy) scene for the mold timeline. Units: metres. x right, y into the wall, z up.
Usage: python tools/scene.py <shot|all> [--frames a,b,c] [--res 720x1280] [--spp 32] [--out dir]
Renders are resumable: frames already on disk are skipped."""
import bpy, bmesh, sys, os, math, json, time, argparse
import numpy as np
from mathutils import Vector, Matrix
from scipy.ndimage import gaussian_filter, zoom
from skimage.measure import marching_cubes

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = json.load(open(HERE + "/shots.json"))
FPS = SHOTS["fps"]
ap = argparse.ArgumentParser()
ap.add_argument("shot"); ap.add_argument("--frames"); ap.add_argument("--res", default="720x1280")
ap.add_argument("--device", default="CPU", help="CPU or METAL"); ap.add_argument("--spp", type=int, default=32); ap.add_argument("--out", default=HERE + "/build/frames")
A = ap.parse_args()
rng = np.random.default_rng(7)

def ss(a, b, x):
    x = np.clip((np.asarray(x, dtype=float) - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
def lerp(a, b, f): return a + (b - a) * f
def fbm(h, w, cells, seed, octs=5):
    r = np.random.default_rng(seed); out = np.zeros((h, w), np.float32); amp = 1; tot = 0
    for o in range(octs):
        cy = max(2, int(cells * h / w)) + 3; cx = cells + 3
        g = r.random((cy, cx)).astype(np.float32)
        z = zoom(g, (h / (cy - 2), w / (cx - 2)), order=3)[:h, :w]
        out[:z.shape[0], :z.shape[1]] += amp * z; tot += amp; amp *= .5; cells *= 2
    return out / tot

# ---------- scene ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.preferences.addon_enable(module="cycles")
S = bpy.context.scene
S.render.engine = "CYCLES"
c = S.cycles
c.device = "CPU"
if A.device != "CPU":
    pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = A.device; pr.get_devices()
    for q in pr.devices: q.use = q.type == A.device
    c.device = "GPU"; c.denoising_use_gpu = True; print("devices", [(q.name, q.use) for q in pr.devices], flush=True)
c.samples = A.spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .04
c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.denoising_input_passes = "RGB_ALBEDO_NORMAL"
c.max_bounces = 7; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transmission_bounces = 6; c.transparent_max_bounces = 8
c.caustics_reflective = False; c.caustics_refractive = False; c.sample_clamp_indirect = 3
S.render.use_persistent_data = True; S.render.use_motion_blur = True; S.render.motion_blur_shutter = .5; BLUR = 1.
W, H = map(int, A.res.split("x"))
S.render.resolution_x, S.render.resolution_y, S.render.resolution_percentage = W, H, 100
S.render.image_settings.file_format = "PNG"
S.view_settings.view_transform = "AgX"
S.view_settings.look = "AgX - Medium High Contrast"; S.view_settings.exposure = .42
DAY = []     # Value nodes holding the current day
def set_day(d):
    for n in DAY: n.outputs[0].default_value = d

# ---------- node helper ----------
class M:
    def __init__(s, name):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True
        s.t = s.m.node_tree; s.t.nodes.clear()
        s.out = s.n("ShaderNodeOutputMaterial"); s.b = s.n("ShaderNodeBsdfPrincipled")
        s.l(s.b.outputs[0], s.out.inputs[0])
    def n(s, k, **kw):
        x = s.t.nodes.new(k)
        for a, v in kw.items(): setattr(x, a, v)
        return x
    def l(s, a, b): s.t.links.new(a, b)
    def put(s, sock, v):
        if v is None: return
        if hasattr(v, "is_output"): s.l(v, sock)
        else: sock.default_value = (*v, 1) if isinstance(v, tuple) and len(v) == 3 and sock.type == "RGBA" else v
    def math(s, op, a, b=None, c=None, clamp=False):
        x = s.n("ShaderNodeMath", operation=op, use_clamp=clamp)
        for i, v in enumerate((a, b, c)): s.put(x.inputs[i], v)
        return x.outputs[0]
    def mix(s, f, a, b, mode="MIX"):
        x = s.n("ShaderNodeMix", data_type="RGBA", blend_type=mode)
        s.put(x.inputs[0], f); s.put(x.inputs[6], a); s.put(x.inputs[7], b); return x.outputs[2]
    def step(s, v, a, b, lo=0., hi=1.):
        x = s.n("ShaderNodeMapRange", interpolation_type="SMOOTHSTEP")
        for i, q in enumerate((v, a, b, lo, hi)): s.put(x.inputs[i], q)
        return x.outputs[0]
    def pos(s, scale=(1, 1, 1)):
        x = s.n("ShaderNodeVectorMath", operation="MULTIPLY"); s.l(s.n("ShaderNodeTexCoord").outputs["Object"], x.inputs[0])
        x.inputs[1].default_value = scale; return x.outputs[0]
    def noise(s, vec, scale, detail=4, rough=.55, dist=0.):
        x = s.n("ShaderNodeTexNoise"); s.put(x.inputs["Vector"], vec)
        for k, v in (("Scale", scale), ("Detail", detail), ("Roughness", rough), ("Distortion", dist)): x.inputs[k].default_value = v
        return x.outputs[0]
    def bump(s, h, strength, dist, base=None):
        x = s.n("ShaderNodeBump"); x.inputs["Strength"].default_value = strength; x.inputs["Distance"].default_value = dist
        s.l(h, x.inputs["Height"])
        if base: s.l(base, x.inputs["Normal"])
        return x.outputs[0]
    def tex(s, im, vec, scale=1., box=False, rot=0.):
        mp = s.n("ShaderNodeMapping"); s.l(vec, mp.inputs[0]); mp.inputs["Scale"].default_value = (scale,) * 3; mp.inputs["Rotation"].default_value = (0, 0, rot)
        x = s.n("ShaderNodeTexImage", image=im, extension="MIRROR", interpolation="Cubic"); s.l(mp.outputs[0], x.inputs[0])
        if box: x.projection = "BOX"; x.projection_blend = .15
        return x.outputs[0], x.outputs[1]
    def lum(s, c0): x = s.n("ShaderNodeRGBToBW"); s.l(c0, x.inputs[0]); return x.outputs[0]
    def day(s):
        x = s.n("ShaderNodeValue"); DAY.append(x); return x.outputs[0]
    def set(s, **k):
        names = dict(color="Base Color", rough="Roughness", metal="Metallic", normal="Normal", trans="Transmission Weight", ior="IOR",
                     coat="Coat Weight", sss="Subsurface Weight", spec="Specular IOR Level", sheen="Sheen Weight")
        for a, v in k.items(): s.put(s.b.inputs[names[a]], v)
        return s

# ---------- geometry helper ----------
def faces(f): return f.tolist() if isinstance(f, np.ndarray) else [tuple(q) for q in f]
def obj(name, mesh, mat=None):
    o = bpy.data.objects.new(name, mesh); S.collection.objects.link(o)
    if mat: mesh.materials.append(mat.m if isinstance(mat, M) else mat)
    return o
def mesh_np(name, v, f, mat=None, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, q)) for q in v], [], faces(f)); me.update()
    if smooth: me.shade_smooth()
    return obj(name, me, mat)
def box(name, lo, hi, mat, bevel=.0015, grain=2):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    ctr = [(a + b) / 2 for a, b in zip(lo, hi)]
    for v in bm.verts: v.co = Vector([v.co[i] * (hi[i] - lo[i]) for i in range(3)])
    if bevel: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=2, affect="EDGES", profile=.5)
    lay = bm.loops.layers.uv.new("UVMap"); off = rng.uniform(0, 3, 2)
    for f in bm.faces:
        k = max(range(3), key=lambda q: abs(f.normal[q])); vx = grain if k != grain else (grain + 1) % 3; ux = 3 - k - vx
        for l in f.loops: l[lay].uv = (l.vert.co[ux] + off[0], l.vert.co[vx] + off[1])
        f.smooth = False
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = obj(name, me, mat); o.location = ctr; return o
def tube(name, pts, r, mat, res=10, smooth=True, radii=None):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = res; cu.use_fill_caps = True
    sp = cu.splines.new("POLY"); sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        sp.points[i].co = (*p, 1); sp.points[i].radius = 1 if radii is None else radii[i]
    sp.use_smooth = smooth
    o = bpy.data.objects.new(name, cu); S.collection.objects.link(o); cu.materials.append(mat.m); return o
def chunks(name, r, n, at, size, mat):
    """irregular convex crumbs"""
    from scipy.spatial import ConvexHull
    V = []; F = []
    for _ in range(n):
        p = r.normal(size=(16, 3)); p /= np.linalg.norm(p, axis=1)[:, None]; p *= r.uniform(.7, 1.1, (16, 1)); s_ = size[0] * (size[1] / size[0]) ** (r.random() ** 1.8); p *= np.array([1, r.uniform(.6, 1), r.uniform(.4, .8)]) * s_
        h = ConvexHull(p); c0 = np.array(at()); c0[2] += s_ * .35; k = len(V); ctr = p.mean(0)
        V += [tuple(c0 + q) for q in p]
        for t in h.simplices:
            a, b, c_ = p[t]; t = t if np.dot(np.cross(b - a, c_ - a), a - ctr) > 0 else t[::-1]; F.append(tuple(int(q) + k for q in t))
    return mesh_np(name, V, F, mat, False)
def panel_poly(name, outer, holes, y0, y1, mats):
    """extruded polygon in xz with holes; mats = (front paint, gypsum edge)"""
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "2D"; cu.fill_mode = "BOTH"; cu.extrude = (y1 - y0) / 2
    for ring in [outer] + holes:
        sp = cu.splines.new("POLY"); sp.points.add(len(ring) - 1); sp.use_cyclic_u = True
        for i, (x, z) in enumerate(ring): sp.points[i].co = (x, z, 0, 1)
    o = bpy.data.objects.new(name + "_c", cu); S.collection.objects.link(o)
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o)
    me.transform(Matrix.Rotation(math.radians(90), 4, "X")); me.transform(Matrix.Translation((0, (y0 + y1) / 2, 0)))
    me.materials.clear()
    for m in mats: me.materials.append(m.m)
    for p in me.polygons: p.material_index = 0 if p.normal.y < -.9 else 1; p.use_smooth = False
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o); return o
def jag(x0, z0, x1, z1, amp, seed, n=26):
    r = np.random.default_rng(seed); P = []; nf = lambda m_: np.cumsum(r.normal(0, 1, m_))
    if n == 26:
        n = 150; per = 4 * n; q = np.arange(per); w = sum(a * np.sin(q / per * 6.2832 * k + r.uniform(0, 6.28)) for k, a in ((9, .8), (17, .8), (31, .7), (57, .6), (97, .45), (163, .35), (241, .25)) ) * amp
        cs = [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]; nm = [(0, 1), (-1, 0), (0, -1), (1, 0)]
        for i in range(4):
            a, b = np.array(cs[i]), np.array(cs[(i + 1) % 4])
            for k in range(n): P.append(tuple(a + (b - a) * k / n + np.array(nm[i]) * w[i * n + k] + r.normal(0, amp * .07, 2)))
        return P
    cs = [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
    for i in range(4):
        a, b = np.array(cs[i]), np.array(cs[(i + 1) % 4])
        for k in range(n):
            q = a + (b - a) * (k + r.uniform(-.25, .25) * (k > 0)) / n; P.append(tuple(q + r.normal(0, amp, 2)))
    return P

# ---------- arrival-time maps: wet front and mould, in days ----------
PX0, PX1, PZ0, PZ1 = -.184, .184, .038, .80     # back paper extents
EX, EY, EZ = -.03, .078, .42                     # elbow
MW, MH = 1024, 2120
gx = np.linspace(PX0, PX1, MW)[None]; gz = np.linspace(PZ0, PZ1, MH)[:, None]
n1 = fbm(MH, MW, 5, 1); n2 = fbm(MH, MW, 26, 2, 4); n3 = fbm(MH, MW, 110, 3, 3)
def wet_map():
    up = gz - PZ0 + (n1 - .5) * .10 + (n2 - .5) * .02                    # wicking from the plate
    t_w = .35 + (np.clip(up, 0, None) / .30) ** 2 * 12                    # slows with height (sqrt-time law)
    wid = .012 + .055 * np.clip((EZ - gz) / .35, 0, 1) + (n2 - .5) * .03
    d = np.abs(gx - EX + (n1 - .5) * .06) / np.clip(wid, .006, None)
    t_s = .12 + np.clip((EZ - gz), 0, 1) * 1.0 + d ** 2 * .55 + np.where(gz > EZ + .012 + (n2 - .5) * .03, 60, 0)
    r = np.hypot(gx - EX, gz - EZ) + (n1 - .5) * .03
    t_r = .25 + (np.clip(r, 0, None) / .075) ** 2 * 5
    return np.minimum(np.minimum(t_w, t_s), t_r)
WET = wet_map().astype(np.float32)
def mold_map():
    r = np.random.default_rng(11); T = np.full((MH, MW), 99., np.float32); K = np.zeros((MH, MW), np.float32)
    px = (PX1 - PX0) / MW; n = 0; tries = 0
    warp_x = (n2 - .5) * .016 + (n3 - .5) * .005; warp_z = (np.roll(n2, 300, 0) - .5) * .016 + (np.roll(n3, 200, 1) - .5) * .005
    while n < 620 and tries < 40000:
        tries += 1
        i, j = r.integers(0, MH), r.integers(0, MW)
        w = WET[i, j]
        if w > 9 or r.random() > np.exp(-w / 3.2) * (.35 + n1[i, j]): continue
        t0 = max(10.8, w + 8.5) + r.gamma(2., 1.7)                         # first visible ~ day 10-14
        sp = r.uniform(.0011, .0030)                                      # m/day radial
        R = int(sp * 16 / px * 1.6) + 12
        a, b, c0, d = max(0, i - R), min(MH, i + R), max(0, j - R), min(MW, j + R)
        dist = np.hypot(gx[:, c0:d] - gx[0, j] + warp_x[a:b, c0:d], gz[a:b] - gz[i, 0] + warp_z[a:b, c0:d])
        t = t0 + dist / sp + (n3[a:b, c0:d] - .5) * 3.0
        s = T[a:b, c0:d]; k = t < s; s[k] = t[k]; K[a:b, c0:d][k] = r.random(); n += 1
    return T + np.clip(WET - 9, 0, 40), K
MOLD, KIND = mold_map()
def img(name, *ch):
    im = bpy.data.images.new(name, MW, MH, float_buffer=True, is_data=True)
    a = np.ones((MH, MW, 4), np.float32)
    for i, q in enumerate(ch): a[..., i] = q
    im.pixels.foreach_set(a.ravel()); im.update(); im.pack(); return im
IMG = img("arrival", WET, MOLD, KIND)
def photo(name, alpha=None):
    from PIL import Image
    f = next(q for q in (f"{HERE}/assets/tex/{name}.png", f"{HERE}/assets/tex/{name}.jpg") if os.path.exists(q))
    a = np.asarray(Image.open(f).convert("RGB"), np.float32)[::-1] / 255; h, w = a.shape[:2]; lin = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)
    o = np.ones((h, w, 4), np.float32); o[..., :3] = lin
    if alpha is not None: o[..., 3] = alpha(a)
    im = bpy.data.images.new("tx_" + name, w, h, alpha=True, float_buffer=True, is_data=True); im.alpha_mode = "CHANNEL_PACKED"; im.pixels.foreach_set(o.ravel()); im.update(); im.pack(); return im
def mold_alpha(a):          # brown paper showing between colonies -> 0, dark/grey colony -> 1
    a = gaussian_filter(a, (.6, .6, 0)); q = ss(.27, .10, a[..., 0] - a[..., 2]) * .65 + ss(.62, .28, a.mean(-1)) * .55; return np.clip(q, 0, 1)
T_PAPER, T_MOLD, T_WOOD, T_GYP = photo("paper"), photo("mold", mold_alpha), photo("wood"), photo("gypsum")

# ---------- materials ----------
def grown(m, base, rough, height, wet_t, mold_t, vec, box, edge):
    """layer wetness + photographic mould over a base, both driven by arrival time in days"""
    d = m.day(); m1, a1 = m.tex(T_MOLD, vec, 1 / .205, box, .55); m2, a2 = m.tex(T_MOLD, vec, 1 / .165, box, 2.23)
    k = m.step(m.noise(vec, 13, 3), .44, .56); mc = m.mix(k, m1, m2); ma = m.math("ADD", m.math("MULTIPLY", a1, m.math("SUBTRACT", 1., k)), m.math("MULTIPLY", a2, k))
    wet = m.step(m.math("SUBTRACT", d, m.math("MULTIPLY", wet_t, m.math("MULTIPLY_ADD", edge, .5, .75))), -.1, 1.3)
    age = m.math("SUBTRACT", d, mold_t); cover = m.math("ADD", ma, m.math("MULTIPLY", m.step(age, 1., 12.), .30))
    pres = m.math("MULTIPLY", m.step(age, 0, 2.6), m.step(m.math("ADD", cover, m.math("MULTIPLY", m.step(age, 0, 6.), .35)), .62, 1.05))
    col = m.mix(wet, base, m.mix(1., base, (.46, .39, .33), "MULTIPLY"))
    col = m.mix(m.math("MULTIPLY", m.step(age, -2., 2.), .22), col, (.10, .085, .05))
    young = m.mix(.5, mc, (.17, .175, .14)); old = m.mix(1., mc, (.62, .62, .60), "MULTIPLY")
    col = m.mix(pres, col, m.mix(m.step(age, .5, 5.), young, old))
    rg = m.math("ADD", m.math("MULTIPLY", m.math("SUBTRACT", 1., wet), rough), m.math("MULTIPLY", wet, .30)); rg = m.math("MAXIMUM", rg, m.math("MULTIPLY", pres, .97))
    h = m.math("ADD", height, m.math("MULTIPLY", pres, m.math("ADD", m.lum(mc), .35)))
    m.set(color=col, rough=rg, normal=m.bump(h, .45, .0012), coat=m.math("MULTIPLY", wet, m.math("SUBTRACT", .22, m.math("MULTIPLY", pres, .22)))); m.b.inputs["Coat Roughness"].default_value = .22
def mat_paper():
    m = M("paper"); uv = m.n("ShaderNodeUVMap", uv_map="UVMap"); t = m.n("ShaderNodeTexImage", image=IMG, extension="EXTEND"); m.l(uv.outputs[0], t.inputs[0])
    sp = m.n("ShaderNodeSeparateColor"); m.l(t.outputs[0], sp.inputs[0])
    v = m.n("ShaderNodeVectorMath", operation="MULTIPLY"); m.l(uv.outputs[0], v.inputs[0]); v.inputs[1].default_value = (PX1 - PX0, PZ1 - PZ0, 1); v = v.outputs[0]
    pc, _ = m.tex(T_PAPER, v, 1 / .20); base = m.mix(1., pc, (1., .93, .84), "MULTIPLY"); base = m.mix(m.step(m.noise(v, 9, 4), .35, .75), base, m.mix(1., base, (.82, .80, .78), "MULTIPLY"))
    grown(m, base, .92, m.math("MULTIPLY", m.lum(pc), 1.1), sp.outputs[0], sp.outputs[1], v, False, m.noise(v, 300, 3)); return m
def mat_wood(name, axis, mouldy=True, plate=False):
    m = M(name); uv = m.n("ShaderNodeUVMap", uv_map="UVMap").outputs[0]; wc, _ = m.tex(T_WOOD, uv, 1 / .16); base = m.mix(1., wc, (.93, .84, .74), "MULTIPLY")
    if not mouldy: m.set(color=base, rough=.75, normal=m.bump(m.lum(wc), .5, .0012)); return m
    wp = m.n("ShaderNodeNewGeometry"); sx = m.n("ShaderNodeSeparateXYZ"); m.l(wp.outputs[0], sx.inputs[0]); z = sx.outputs[2]; p = wp.outputs[0]
    big = m.noise(p, 9, 4); up = m.math("ADD", z, m.math("MULTIPLY", m.math("SUBTRACT", big, .5), .16))
    wt = m.math("MULTIPLY_ADD", m.math("MAXIMUM", up, 0.), 48., -1.4 if plate else .4)
    mt = m.math("ADD", m.math("MULTIPLY_ADD", m.noise(p, 45, 6, .72), 26., 1.5), m.math("MULTIPLY", m.math("MAXIMUM", up, 0.), 38.))
    grown(m, base, .75, m.math("MULTIPLY", m.lum(wc), 1.2), wt, mt, uv, False, m.noise(p, 300, 3)); return m
def mat_paint():
    m = M("paint"); p = m.pos(); big = m.noise(p, 3, 5); st = m.noise(p, 420, 3, .6); st2 = m.noise(p, 120, 2)
    g = m.n("ShaderNodeNewGeometry"); sx = m.n("ShaderNodeSeparateXYZ"); m.l(g.outputs[0], sx.inputs[0]); low = m.math("MULTIPLY", m.step(sx.outputs[2], .30, .06), m.noise(p, 22, 5, .7))
    col = m.mix(m.step(big, .3, .7), (.66, .635, .585), (.62, .595, .545)); col = m.mix(m.math("MULTIPLY", low, .28), col, (.40, .37, .32))
    m.set(color=col, rough=m.math("MULTIPLY_ADD", st2, .25, .42), normal=m.bump(m.math("ADD", st, m.math("MULTIPLY", st2, 1.5)), .22, .0011)); return m
def mat_gyp():
    m = M("gypsum"); gc, _ = m.tex(T_GYP, m.pos(), 1 / .05, True); m.set(color=m.mix(1., gc, (.96, .95, .92), "MULTIPLY"), rough=.95, normal=m.bump(m.lum(gc), .9, .003)); return m
def mat_copper(patina):
    m = M("copper"); p = m.pos(); n = m.noise(p, 60, 6, .65); col = m.mix(m.step(n, .35, .7), (.83, .42, .26), (.50, .22, .12))
    rough = m.math("MULTIPLY_ADD", n, .35, .12); metal = 1.
    if patina:
        g = m.n("ShaderNodeNewGeometry"); dv = m.n("ShaderNodeVectorMath", operation="DISTANCE"); m.l(g.outputs[0], dv.inputs[0]); dv.inputs[1].default_value = (EX, EY - .004, EZ - .004)
        k = m.math("MULTIPLY", m.step(m.math("ADD", dv.outputs["Value"], m.math("MULTIPLY", m.noise(p, 180, 5, .7), .04)), .052, .020), m.step(m.noise(p, 420, 4, .7), .36, .56))
        col = m.mix(k, col, m.mix(m.noise(p, 300), (.10, .36, .30), (.42, .62, .53))); metal = m.math("SUBTRACT", 1., k); rough = m.math("MAXIMUM", rough, m.math("MULTIPLY", k, .85))
        m.set(normal=m.bump(k, .6, .0006))
    return m.set(color=col, rough=rough, metal=metal)
def mat_simple(name, color, rough, metal=0., **k): return M(name).set(color=color, rough=rough, metal=metal, **k)
def mat_water():
    m = M("water"); m.set(color=(.93, .97, .98), rough=.02, trans=1., ior=1.33)
    lp = m.n("ShaderNodeLightPath"); tr = m.n("ShaderNodeBsdfTransparent"); tr.inputs[0].default_value = (.86, .92, .93, 1); mx = m.n("ShaderNodeMixShader")
    m.l(lp.outputs["Is Shadow Ray"], mx.inputs[0]); m.l(m.b.outputs[0], mx.inputs[1]); m.l(tr.outputs[0], mx.inputs[2]); m.l(mx.outputs[0], m.out.inputs[0]); return m
def mat_tile():
    m = M("tile"); br = m.n("ShaderNodeTexBrick", offset=0.); m.l(m.pos(), br.inputs[0])
    for k, v in (("Scale", 1.), ("Mortar Size", .003), ("Brick Width", .30), ("Row Height", .30), ("Mortar Smooth", .2)): br.inputs[k].default_value = v
    st = m.noise(m.pos(), 5, 7, .6, 1.5)
    m.put(br.inputs[1], m.mix(st, (.46, .43, .39), (.30, .28, .255))); m.put(br.inputs[2], m.mix(st, (.43, .41, .37), (.28, .26, .24))); br.inputs[3].default_value = (.17, .16, .15, 1)
    m.set(color=br.outputs[0], rough=.32, normal=m.bump(br.outputs[1], -.4, .001)); return m
WATER = mat_water(); PAINT = mat_paint(); GYP = mat_gyp(); TRIM = mat_simple("trim", (.80, .79, .76), .32)
CHROME = mat_simple("chrome", (.80, .81, .82), .07, 1.); SOLDER = mat_simple("solder", (.55, .55, .53), .35, 1.)
WOODZ, PLATE = mat_wood("studs", "z"), mat_wood("plate", "x", plate=True)

# ---------- build ----------
def back_panel(clean=False):
    me = bpy.data.meshes.new("back"); y = .1016
    me.from_pydata([(PX0, y, PZ0), (PX1, y, PZ0), (PX1, y, PZ1), (PX0, y, PZ1)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new(name="UVMap")
    for i, q in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): u.data[i].uv = q
    return obj("back", me, PAPER)
PAPER = mat_paper()
class Relief:
    """colonies physically rise off the paper; wet paper cockles slightly"""
    def __init__(s, nx=420, nz=870):
        i = np.linspace(0, MH - 1, nz).astype(int); j = np.linspace(0, MW - 1, nx).astype(int); X, Z = np.meshgrid(gx[0, j], gz[i, 0]); s.arr = MOLD[np.ix_(i, j)]; s.wet = WET[np.ix_(i, j)]
        a = np.empty(T_MOLD.size[0] * T_MOLD.size[1] * 4, np.float32); T_MOLD.pixels.foreach_get(a); a = a.reshape(T_MOLD.size[1], T_MOLD.size[0], 4)[..., 3]; tr = lambda q, n: (lambda k: np.where(k < 1, k, 2 - k))(np.mod(q / .21, 2)) * (n - 1)
        s.a = gaussian_filter(a, a.shape[0] / 400)[tr(Z - PZ0, a.shape[0]).astype(int), tr(X - PX0, a.shape[1]).astype(int)]; s.ck = (n1[np.ix_(i, j)] - .5) * .006 + (n2[np.ix_(i, j)] - .5) * .0016
        s.X, s.Z = X, Z; k = np.arange((nz - 1) * nx).reshape(nz - 1, nx)[:, :-1].ravel(); s.o = mesh_np("back", np.stack([X, np.full_like(X, .1016), Z], -1).reshape(-1, 3), np.stack([k, k + 1, k + nx + 1, k + nx], -1), PAPER)
        me = s.o.data; u = me.uv_layers.new(name="UVMap"); li = np.empty(len(me.loops), np.int32); me.loops.foreach_get("vertex_index", li); uv = np.stack([(X - PX0) / (PX1 - PX0), (Z - PZ0) / (PZ1 - PZ0)], -1).reshape(-1, 2)[li]; u.data.foreach_set("uv", uv.astype(np.float32).ravel())
    def set(s, day):
        g = ss(0, 7, day - s.arr) * s.a * .0013 + ss(0, 6, day - s.wet) * s.ck; s.o.data.vertices.foreach_set("co", np.stack([s.X, .1012 - g, s.Z], -1).astype(np.float32).ravel()); s.o.data.update()
G = {}      # groups
def cavity():
    G["relief"] = Relief()
    for s in (-1, 1): box("stud", (.184 if s > 0 else -.222, .0127, .038), (.222 if s > 0 else -.184, .1016, .9), WOODZ)
    box("plate", (-.7, .0127, 0), (.7, .1016, .038), PLATE, .002, 0)
    box('behind', (-.7, .1145, -.02), (.7, .118, .95), mat_simple('bh', (.20, .16, .12), .95), 0)
    side = mat_simple("side", (.44, .37, .28), .92)
    for a, b in ((-.7, -.222), (.222, .7)): box("nb", (a, .1016, .038), (b, .114, .95), side, 0)
    COP = mat_copper(True)
    G["supply"] = [tube("supply", [(EX, EY, .95), (EX, EY, EZ + .016)], .0079, COP)]
    a = np.linspace(0, math.pi / 2, 14); r = .014
    el = [(EX, EY, EZ + .016)] + [(EX, EY - r + r * math.cos(q), EZ + r - r * math.sin(q) - .0) for q in a] + [(EX, EY - .032, EZ)]
    piv = bpy.data.objects.new("pivot", None); S.collection.objects.link(piv); piv.location = (EX, -.02, EZ)
    parts = [tube("elbow", el, .0100, COP), tube("cup1", [(EX, EY, EZ + .010), (EX, EY, EZ + .026)], .0113, COP), tube("cup2", [(EX, EY - .020, EZ), (EX, EY - .036, EZ)], .0113, COP),
             tube("sold2", [(EX, EY - .036, EZ), (EX, EY - .0385, EZ)], .0092, SOLDER), tube("stub", [(EX, EY - .03, EZ), (EX, -.03, EZ)], .0079, COP)]
    G["supply"].append(tube("sold1", [(EX, EY, EZ + .026), (EX, EY, EZ + .0285)], .0092, SOLDER))
    parts += [tube("vbody", [(EX, -.020, EZ), (EX, -.056, EZ)], .0125, CHROME), tube("vnut", [(EX, -.018, EZ), (EX, -.030, EZ)], .0150, CHROME, res=1),
              tube("vup", [(EX, -.045, EZ), (EX, -.045, EZ + .030)], .0085, CHROME), tube("vupn", [(EX, -.045, EZ + .020), (EX, -.045, EZ + .034)], .0110, CHROME, res=1),
              tube("vstem", [(EX, -.056, EZ), (EX, -.072, EZ)], .0045, CHROME)]
    V = []; F = []; n = 72; prof = [(.55, -.070), (.93, -.0705), (1., -.0725), (1.02, -.0765), (1., -.0805), (.93, -.0828), (.70, -.0838), (.35, -.0833), (.02, -.0830)]
    for k, y in prof:
        for a in np.linspace(0, 6.2832, n, endpoint=False): fl = 1 + (.045 * math.cos(a * 12) if k > .9 else 0); V.append((EX + .0195 * k * fl * math.cos(a), y, EZ + .0115 * k * fl * math.sin(a)))
    for i in range(len(prof) - 1):
        for j in range(n): F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
    F += [tuple(range(n))[::-1], tuple((len(prof) - 1) * n + j for j in range(n))]; parts.append(mesh_np("vhandle", V, F, CHROME))
    m = M("braid"); w = m.n("ShaderNodeTexWave", wave_type="BANDS", bands_direction="DIAGONAL"); m.l(m.pos(), w.inputs[0]); w.inputs["Scale"].default_value = 260
    m.set(color=(.62, .63, .64), rough=.28, metal=1., normal=m.bump(w.outputs[1], .8, .0008))
    q = np.linspace(0, 1, 30); parts.append(tube("hose", [(EX + .035 * math.sin(t * 3.1) , -.045 - .06 * t, EZ + .034 + .32 * t) for t in q], .0055, m))
    for p in parts: p.parent = piv; p.matrix_parent_inverse = Matrix.Translation(-piv.location)
    G["pivot"] = piv
    # nail plate + staples of realism
    nm = mat_simple("romex", (.78, .74, .60), .42); q = np.linspace(0, 1, 40)
    cb = tube("romex", [(.166 - .010 * math.sin(t * 5.2) ** 2, .066 + .006 * math.sin(t * 7), .95 - .60 * t) for t in q] + [(.166 + .02 * t, .070, .35 - .02 * t) for t in np.linspace(.1, 1, 8)], .0042, nm); cb.data.splines[0].use_smooth = True
    ST = mat_simple("staple", (.55, .55, .56), .4, 1.)
    for z in (.60, .40): tube("staple", [(.183, .058, z), (.158, .058, z), (.158, .076, z), (.183, .076, z)], .0011, ST, 3)
    strap = tube("strap", [(EX - .040, .1000, .60), (EX - .013, .0995, .60), (EX - .0095, EY, .60), (EX - .0060, EY - .0088, .60), (EX, EY - .0100, .60), (EX + .0060, EY - .0088, .60), (EX + .0095, EY, .60), (EX + .013, .0995, .60), (EX + .040, .1000, .60)], .0016, mat_simple("strapm", (.60, .33, .22), .4, 1.), 3)
    r = np.random.default_rng(77); chunks("dust", r, 420, lambda: (r.uniform(-.18, .18), r.uniform(.016, .098), .0385), (.0004, .0022), GYP)
    chunks("saw", r, 260, lambda: (r.uniform(-.18, .18), r.uniform(.016, .098), .0384), (.0004, .0016), mat_simple("sawd", (.55, .38, .20), .9))
    P = []                                                     # beads clinging to the fitting
    for _ in range(11):
        a = r.uniform(-2.6, .2); z = EZ + r.uniform(-.004, .024); rr = r.uniform(.0003, .0008); y = EY + .0112 * math.sin(a) if z > EZ + .010 else EY - .004 + .010 * math.sin(a); x = EX + .0112 * math.cos(a) if z > EZ + .010 else EX + .0095 * math.cos(a)
        P.append(lathe((x, y, z), [(rr * math.sin(b), -rr * 1.25 * math.cos(b)) for b in np.linspace(.03, 3.11, 9)], 10))
    G["beads"] = swap("beads", *join(P))
    esc = tube("escutcheon", [(EX, -.0005, EZ), (EX, -.004, EZ), (EX, -.009, EZ)], .030, CHROME, radii=[1, .95, .45]); G["esc"] = esc
def torn(name, out, hole, seed):
    """painted face paper tears further back than the gypsum core"""
    r = np.random.default_rng(seed); h = np.array(hole); c0 = h.mean(0); n = len(h); q = np.arange(n) / n * 6.2832
    w = np.clip(sum(a * np.sin(q * k + r.uniform(0, 6.28)) for k, a in ((7, 1), (19, .8), (43, .6), (91, .4), (180, .3))) * .0022 + .0022, .0002, .011); d = h - c0; d = np.sign(d) * (np.abs(d) / np.abs(d).max(0) > .86); d = d / np.maximum(np.linalg.norm(d, axis=1), 1)[:, None]
    core = panel_poly(name + "_core", out, [hole], .0005, .0127, (GYP, GYP)); h2 = h + d * w[:, None]; h2[:, 1] = np.maximum(h2[:, 1], .0004)
    face = panel_poly(name, out, [[tuple(x) for x in h2]], 0, .0005, (PAINT, GYP)); core.parent = face; return face
def fronts():
    out = [(-1.3, .0), (1.3, .0), (1.3, 1.6), (-1.3, 1.6)]
    G["f_whole"] = panel_poly("f_whole", out, [], .0, .0127, (PAINT, GYP))
    G["f_cut"] = torn("f_cut", out, jag(-.215, .125, .215, .665, .0021, 3), 3)
    J = [(x, max(z, .0006)) for x, z in jag(-.27, -.012, .33, .69, .0040, 5)]; G["f_open"] = torn("f_open", out, J, 5)
    G["f_neat"] = panel_poly("f_neat", out, [[(-.203, .001), (.203, .001), (.203, .61), (-.203, .61)]], 0, .0127, (PAINT, GYP))
    G["bb"] = box("baseboard", (-1.3, -.014, 0), (1.3, 0, .095), TRIM, .003)
    G["bbL"] = box("bbL", (-1.3, -.014, 0), (-.31, 0, .095), TRIM, .003); G["bbR"] = box("bbR", (.37, -.014, 0), (1.3, 0, .095), TRIM, .003)
def room():
    me = bpy.data.meshes.new("floor"); me.from_pydata([(-2, -3, 0), (2, -3, 0), (2, .013, 0), (-2, .013, 0)], [], [(0, 1, 2, 3)]); obj("floor", me, mat_tile())
    v = M("vanity"); g = v.noise(v.pos((.05, 1, 1)), 70, 6, .6, 1.); v.set(color=v.mix(g, (.20, .115, .062), (.105, .055, .028)), rough=.42)
    box("vanity", (-.62, -.50, .76), (.55, -.0005, 1.2), v, .004)
    # trap for realism
    tube("tail", [(.16, -.24, .80), (.16, -.24, .66)], .016, CHROME)
    q = np.linspace(0, math.pi, 16); tube("trap", [(.16, -.24 + .04 - .04 * math.cos(t), .66 - .04 * math.sin(t)) for t in q] + [(.16, -.16, .70)] + [(.16, -.155 + .01 * k, .715) for k in range(16)], .016, CHROME)
def vis(names):
    for k in ("f_whole", "f_cut", "f_open", "f_neat", "bb", "bbL", "bbR", "esc"): 
        for o in [G[k], *G[k].children]: o.hide_render = k not in names

# ---------- light ----------
def area(name, loc, tgt, size, color, power):
    L = bpy.data.lights.new(name, "AREA"); L.size = size; L.color = color; L.energy = power
    o = bpy.data.objects.new(name, L); S.collection.objects.link(o); o.location = loc; aim(o, tgt); return o
def aim(o, tgt): o.rotation_euler = (Vector(tgt) - Vector(o.location)).to_track_quat("-Z", "Y").to_euler()
def lights():
    G["key"] = area("key", (-1, -1.5, 1.2), (0, 0, .35), .35, (1, .9, .78), 30)
    G["fill"] = area("fill", (.9, -1.7, .75), (0, 0, .35), 1.3, (.85, .92, 1), 8)
    G["rim"] = area("rim", (.05, -.30, .70), (0, .08, .25), .22, (1, .95, .88), .7)
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; t = w.node_tree; G["world"] = t.nodes["Background"]
    from PIL import Image
    a = np.asarray(Image.open(next(q for q in (HERE + "/assets/tex/room.png", HERE + "/assets/tex/room.jpg") if os.path.exists(q))).convert("RGB").resize((1024, 576)), np.float32)[::-1] / 255
    lin = a ** 2.2; L_ = lin.mean(-1, keepdims=True); lin = lin * (1 + 14 * ss(.55, .95, L_))                      # recover window highlights
    eq = np.zeros((1024, 2048, 4), np.float32); eq[..., :3] = lin.mean((0, 1)) * .35; eq[..., 3] = 1; eq[224:800, 512:1536, :3] = lin; eq[800:, 512:1536, :3] = lin[-1:]; eq[:224, 512:1536, :3] = lin[:1]
    eq[..., :3] = gaussian_filter(eq[..., :3], (1, 1, 0)); im = bpy.data.images.new("room", 2048, 1024, float_buffer=True, is_data=True); im.pixels.foreach_set(eq.ravel()); im.update(); im.pack()
    e = t.nodes.new("ShaderNodeTexEnvironment"); e.image = im; mx = t.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 1
    t.links.new(e.outputs[0], mx.inputs[6]); t.links.new(mx.outputs[2], G["world"].inputs[0]); G["wtint"] = mx.inputs[7]
def daylight(d, k=1.):
    """d in days; .0 = 8am. Sun sweeps left to right by day, moonlight by night."""
    h = (d * 24 + 8) % 24; el = math.sin((h - 6) / 12 * math.pi); day = float(ss(-.12, .35, el)); a = (h - 12) / 6
    warm = float(ss(.75, .15, max(el, 0)))
    sun = np.array([1, lerp(.94, .74, warm), lerp(.85, .50, warm)]); moon = np.array([.60, .75, 1.])
    col = sun * day + moon * (1 - day); L = G["key"]
    L.location = (float(np.clip(a, -1.2, 1.2)) * .95 * day - .5 * (1 - day), -1.45, .75 + .75 * max(el, 0) + .5 * (1 - day)); aim(L, (0, .02, .32))
    L.data.color = tuple(col / col.max()); L.data.energy = lerp(15., 34., day) * k
    G["fill"].data.energy = lerp(2.8, 4.5, day) * k; G["fill"].data.color = tuple(lerp(np.array([.62, .77, 1]), np.array([.92, .95, 1]), day))
    G["rim"].data.energy = lerp(.55, .7, day) * k; G["rim"].data.color = tuple(lerp(np.array([.6, .75, 1]), np.array([1, .95, .88]), day))
    b = lerp(.08, .28, day) * k; G["wtint"].default_value = (*lerp(np.array([.42, .58, 1]), np.array([1, 1, 1]), day), 1); G["world"].inputs[1].default_value = float(b) * 3.2
CAM = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(CAM); S.camera = CAM; CAM.data.sensor_fit = "VERTICAL"; CAM.data.clip_start = .002
def cam(loc, tgt, fov, focus=(0, .07, .30), fstop=2.4):
    q = S.frame_current / FPS; d = (Vector(tgt) - Vector(loc)).length; w = lambda k: sum(math.sin(q * f_ + k * 7.3 + i * 2.1) * a for i, (f_, a) in enumerate(((1.7, 1.), (2.9, .6), (5.3, .22))))
    loc = [l + w(i) * .0011 * d for i, l in enumerate(loc)]; tgt = [l + w(i + 5) * .0014 * d for i, l in enumerate(tgt)]
    CAM.location = loc; aim(CAM, tgt); CAM.data.angle = math.radians(fov); CAM.data.dof.use_dof = focus is not None
    if focus is not None: CAM.data.dof.focus_distance = (Vector(focus) - Vector(loc)).length; CAM.data.dof.aperture_fstop = fstop

# ---------- water ----------
def swap(name, v, f, mat=WATER, vel=None):
    o = bpy.data.objects.get(name); me = bpy.data.meshes.new(name)
    if len(v): me.from_pydata([tuple(map(float, q)) for q in v], [], faces(f)); me.update(); me.shade_smooth()
    me.materials.append(mat.m)
    if vel is not None and len(v): a = me.attributes.new("velocity", "FLOAT_VECTOR", "POINT"); a.data.foreach_set("vector", np.asarray(vel, np.float32).ravel())
    if o is None: o = bpy.data.objects.new(name, me); S.collection.objects.link(o)
    else: old = o.data; o.data = me; bpy.data.meshes.remove(old)
    return o
def lathe(ctr, prof, n=20):
    """prof: (r, z) list, closed at both poles"""
    q = np.linspace(0, 2 * math.pi, n, endpoint=False); V = []; F = []
    for r, z in prof: V += [(ctr[0] + r * math.cos(t), ctr[1] + r * math.sin(t), ctr[2] + z) for t in q]
    for i in range(len(prof) - 1):
        for j in range(n): F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
    F.append(tuple(range(n))[::-1]); F.append(tuple((len(prof) - 1) * n + j for j in range(n))); return V, F
def join(parts):
    V = []; F = []
    for v, f in parts: k = len(V); V += list(v); F += [tuple(i + k for i in q) for q in f]
    return V, F
DZ = EZ - .0105; DY = EY - .006      # underside of elbow
def drop(z, r, stretch=1.):
    t = np.linspace(.02, math.pi - .02, 14); return lathe((EX, DY, z), [(r * math.sin(a) / math.sqrt(stretch), -r * stretch * math.cos(a)) for a in t])
def pendant(g):
    """hanging drop, g 0..1"""
    r = .0012 + .0030 * g; L = r * (1.2 + 1.5 * g); s = np.linspace(0, 1, 14)
    return lathe((EX, DY, DZ + .0008), [(max(.00005, r * (.75 + .3 * s_) * math.sqrt(max(0, 1 - max(0, (s_ - .55) / .45) ** 2)) * (1 - .35 * g * math.sin(s_ * math.pi) * (1 - s_))), -L * s_) for s_ in s])
FALL = math.sqrt(2 * (DZ - .042) / 9.81)
def drips(t, period, splash=True):
    P = []; ph = t % period; g = min(1, ph / (period * .97)); P.append(pendant(g ** .7))
    k = 0
    while True:
        tf = ph + k * period
        if tf < FALL:
            v = 9.81 * tf; P.append(drop(DZ - .010 - .5 * 9.81 * tf * tf, .0030, 1 + min(.9, v * .30)))
        elif splash and tf < FALL + .20:
            ts = tf - FALL; r = np.random.default_rng(int(round((t - tf) / period * 1)) + 500)
            for _ in range(9):
                a = r.uniform(0, 6.28); sp = r.uniform(.15, .45); vz = r.uniform(.4, .95); z = .042 + vz * ts - 4.9 * ts * ts
                if z > .040: v, f = drop(0, r.uniform(.0006, .0013)); P.append((np.array(v) + (sp * math.cos(a) * ts, sp * math.sin(a) * ts * .5, z), f))
        if tf > .6: break
        k += 1
    swap("drip", *join(P))
def stream(t, amt=1.):
    s = np.linspace(0, 1, 70); prof = []; n = 16; V = []; F = []
    for i, q in enumerate(s):
        z = lerp(DZ + .001, .039, q); r = .0030 * amt / (1 + 5 * q) ** .25 * (1 + .13 * math.sin(q * 46 - t * 60) * q + .10 * math.sin(q * 21 - t * 37))
        if q < .06: r += .002 * (1 - q / .06) ** 2
        cx = EX + .0012 * math.sin(q * 9 - t * 11) * q; cy = DY + .0010 * math.sin(q * 7 - t * 9 + 1) * q
        V += [(cx + r * math.cos(a), cy + r * math.sin(a), z) for a in np.linspace(0, 6.2832, n, endpoint=False)]
    for i in range(69):
        for j in range(n): F.append((i * n + (j + 1) % n, i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n))
    P = [(V, F)]; r = np.random.default_rng(int(t * FPS))
    for _ in range(int(14 * amt)):
        a = r.uniform(0, 6.28); d = r.uniform(.004, .05); v, f = drop(0, r.uniform(.0005, .0012)); P.append((np.array(v) + (d * math.cos(a), d * math.sin(a) * .4, .042 + r.uniform(0, .03) * (1 - d / .055)), f))
    swap("drip", *join(P))
def pool(level, t, amp=.0004, spread=1., name="pool", x0=PX0, x1=PX1, y0=.0128, y1=.1012, base=.0375, ctr=(EX, DY)):
    """sheet of standing water. spread<1 shrinks to an organic puddle by dropping its rim"""
    nx, ny = (110, 34) if name == "pool" else (420, 300); X, Y = np.meshgrid(np.linspace(x0, x1, nx), np.linspace(y0, y1, ny)); d = np.hypot(X - ctr[0], (Y - ctr[1]) * 1.6)
    Z = level + amp * (np.sin(d * 260 - t * 34) * np.exp(-d * 9) + .7 * np.sin(X * 90 + t * 9) * np.sin(Y * 120 - t * 11))
    if spread < 1:
        nn = zoom(np.random.default_rng(4).random((5, 9)), (ny / 5, nx / 9), order=3)[:ny, :nx]
        k = ss(spread * .20 + .015, spread * .20 - .015, d + (nn - .5) * .06 * min(1, spread * 3)); Z = base - .001 + (Z - base + .001) * k
    V = np.stack([X, Y, Z], -1).reshape(-1, 3); i = np.arange((ny - 1) * nx).reshape(ny - 1, nx)[:, :-1].ravel(); swap(name, V, np.stack([i, i + 1, i + nx + 1, i + nx], -1))
class Burst:
    """ballistic particle water with wall collisions, skinned with marching cubes"""
    def __init__(s, seed=3): s.r = np.random.default_rng(seed); s.p = np.zeros((0, 3)); s.v = np.zeros((0, 3)); s.a = np.zeros(0); s.w = np.zeros(0); s.t = 0.; s.level = .0385
    def step(s, dt, flow):
        n = int(flow * 95000 * dt); r = s.r
        o = np.array([EX, EY - .004, EZ + .020]) + r.normal(0, .0028, (n, 3)); j = s.t
        main = np.array([1.25 + .25 * math.sin(j * 23), -.95 + .2 * math.sin(j * 31), .25 + .3 * math.sin(j * 17)]); v = np.tile(main, (n, 1)); k = r.random(n)
        v[k < .45] = (-.35, -.35, -1.6); v[k > .86] = (-1.1, -.7, .5)
        loose = (r.random((n, 1)) < .12); v = v * (.94 + .12 * r.random((n, 1))) + r.normal(0, .055, (n, 3)) + loose * r.normal(0, .35, (n, 3)); o += v * r.random((n, 1)) * dt
        s.p = np.vstack([s.p, o]); s.v = np.vstack([s.v, v]); s.a = np.append(s.a, np.zeros(n)); s.w = np.append(s.w, np.where((loose[:, 0]) & (r.random(n) < .09), 5., 1.)); s.v[:, 2] -= 9.81 * dt; s.p += s.v * dt; s.a += dt; p, v = s.p, s.v
        for ax, lim, sg in ((0, -.182, 1), (0, .182, -1), (1, .099, -1)):
            q = ((p[:, ax] - lim) * sg < 0) & (p[:, 1] > .0)
            p[q, ax] = lim; v[q, ax] *= -.12; v[q] *= .62; v[q] += r.normal(0, .10, (q.sum(), 3))
        low = (p[:, 1] < .016) & (p[:, 1] > -.02) & (p[:, 2] < .125); p[low, 1] = .016; v[low, 1] = abs(v[low, 1]) * .2
        fl = np.where(p[:, 1] < 0, .001, s.level); keep = (p[:, 2] > fl) & (s.a < 1.6) & (p[:, 1] > -.6); s.p, s.v, s.a, s.w = p[keep], v[keep], s.a[keep], s.w[keep]; s.t += dt; s.level = min(.112, s.level + dt * .024 * flow)
    def skin(s, h=.0026):
        lo = np.array([-.186, -.30, .036]); hi = np.array([.186, .1012, .62]); n = np.ceil((hi - lo) / h).astype(int); pp = np.concatenate([s.p - s.v * a * np.where(s.w > 1, .25, 1.)[:, None] for a in (0, .0035, .007)]); q = (pp - lo) / h; k = ((q > 1) & (q < n - 2)).all(1); q = q[k]; wt = np.tile(s.w, 3)[k]
        g = np.zeros(n, np.float32); b = q.astype(int); f = q - b
        for dx in (0, 1):
            for dy in (0, 1):
                for dz in (0, 1):
                    w = np.abs(1 - dx - f[:, 0]) * np.abs(1 - dy - f[:, 1]) * np.abs(1 - dz - f[:, 2]); np.add.at(g, (b[:, 0] + dx, b[:, 1] + dy, b[:, 2] + dz), w * wt)
        g = gaussian_filter(g, 1.05)
        if g.max() < .2: return swap("spray", [], [])
        v, f, _, _ = marching_cubes(g, .17); v = v * h + lo
        from scipy.spatial import cKDTree
        _, k = cKDTree(s.p).query(v, 6, workers=-1); swap("spray", v, f[:, ::-1], vel=s.v[k].mean(1) * BLUR)

# ---------- mould fuzz ----------
class Fuzz:
    def __init__(s, n=230000):
        r = np.random.default_rng(21); i = r.integers(0, MH, n * 4); j = r.integers(0, MW, n * 4); k = MOLD[i, j] < 32; i, j = i[k][:n], j[k][:n]; n = len(i)
        s.root = np.stack([gx[0, j], np.full(n, .1015), gz[i, 0]], -1); s.arr = MOLD[i, j]; d = r.normal(0, .55, (n, 3)); d[:, 1] = -1; s.d = d / np.linalg.norm(d, axis=1)[:, None]
        s.len = .0004 + r.gamma(2., .00036, n); side = np.cross(s.d, r.normal(size=(n, 3))); s.side = side / np.linalg.norm(side, axis=1)[:, None] * .00006
        F = np.arange(n * 3).reshape(-1, 3); m = M("fuzz"); at = m.n("ShaderNodeAttribute", attribute_name="arr"); age = m.math("SUBTRACT", m.day(), at.outputs["Fac"])
        m.set(color=m.mix(m.step(age, .8, 5.), (.34, .34, .29), (.045, .047, .036)), rough=.95); s.o = mesh_np("fuzz", s.verts(0), F, m, False)
        a = s.o.data.attributes.new("arr", "FLOAT", "POINT"); a.data.foreach_set("value", np.repeat(s.arr, 3).astype(np.float32))
    def verts(s, day):
        g = (ss(0, 3., day - s.arr) * s.len)[:, None]; return np.stack([s.root - s.side * (g > 0), s.root + s.side * (g > 0), s.root + s.d * g], 1).reshape(-1, 3)
    def set(s, day): s.o.data.vertices.foreach_set("co", s.verts(day).astype(np.float32).ravel()); s.o.data.update()

# ---------- shots ----------
def frame_common(day): set_day(day)
def build_wall(fuzz=True):
    cavity(); fronts(); room(); lights()
    if fuzz: G["fuzz"] = Fuzz()
def setday(d, k=1.):
    set_day(d); daylight(d, k)
    if "fuzz" in G: G["fuzz"].set(d)
    if "relief" in G: G["relief"].set(d)
    if "dust" in S.objects: S.objects["dust"].hide_render = S.objects["saw"].hide_render = d > 1.5
CUTCAM = ((.20, -1.02, .47), (.005, .05, .372), 35.5)
ROOMCAM = ((.42, -2.05, .62), (.02, 0, .42), 36.)
class Room:
    """whole wall. pushes in, ends on the cutaway camera so the edit can dissolve through the wall"""
    cut = False
    def init(s): build_wall(s.cut); vis(["f_cut", "bb"] if s.cut else ["f_whole", "bb", "esc"])
    def at(s, u, t, T):
        e = float(ss(.05, .98, u)); setday(.09 + .02 * u)
        cam([lerp(a, b, e) for a, b in zip(ROOMCAM[0], CUTCAM[0])], [lerp(a, b, e) for a, b in zip(ROOMCAM[1], CUTCAM[1])], lerp(ROOMCAM[2], CUTCAM[2], e))
        if s.cut: drips(t, .8)
class RoomCut(Room): cut = True
class Leak:
    def init(s): build_wall(False); vis(["f_cut", "bb"])
    def at(s, u, t, T):
        setday(.10 + .03 * u); e = float(ss(0, 1, u)); drips(t + .35, 1.05); pool(.0386, t, .0002, .1 + .15 * u)
        cam((lerp(.20, .13, e), lerp(-.17, -.13, e), lerp(.44, .418, e)), (EX + .006, EY - .02, lerp(.412, .404, e)), 27, (EX, DY - .008, DZ), 3.2)
class Soak:
    def init(s): build_wall(); vis(["f_cut", "bb"])
    def at(s, u, t, T):
        d = SHOTS["days"]["soak"]; day = lerp(d[0], d[1], u); setday(day); pool(.0388, t, .0004, min(1., .12 + .9 * u))
        if t < 1.0: drips(t, lerp(.42, .22, t))
        else: stream(t, float(lerp(.5, 1, ss(1, 2, t))))
        a, b, f = CUTCAM; cam((a[0] - .03 * u, a[1] + .16 * u, a[2] - .03 * u), (b[0], b[1], b[2] - .035 * u), f)
class Window(Soak):
    def at(s, u, t, T):
        d = SHOTS["days"]["window"]; setday(lerp(d[0], d[1], u)); pool(.0392, t, .0005); stream(t, 1.2); a, b, f = CUTCAM
        cam((a[0] - .03 - .20 * u, a[1] + .16 + .10 * u, a[2] - .03 - .05 * u), (b[0] - .01 * u, b[1], b[2] - .035 - .06 * u), f)
class Grow(Soak):
    def at(s, u, t, T):
        d = SHOTS["days"]["grow"]; e = u ** .9; setday(lerp(d[0], d[1], e)); pool(.0395, t, .0005); stream(t, 1.25); g = float(ss(0, 1, u))
        cam((lerp(.16, .09, g), lerp(-.74, -.44, g), lerp(.37, .31, g)), (lerp(.0, .012, g), .08, lerp(.30, .255, g)), 36)
class Outside(Room):
    def at(s, u, t, T):
        setday(20.12 + .02 * u); G["esc"].hide_render = False
        cam((lerp(-.42, -.30, u), lerp(-1.75, -1.6, u), .60), (.0, 0, .40), 36.)
class BurstS:
    def init(s): build_wall(); vis(["f_cut", "bb"]); s.B = Burst(); s.f = 0
    T0 = .85
    def adv(s, fr):
        while s.f < fr:
            s.f += 1; t = s.f / FPS
            if t > s.T0:
                for _ in range(4): s.B.step(1 / FPS / 4, float(ss(s.T0, s.T0 + .25, t)))
    def at(s, u, t, T):
        s.adv(int(round(t * FPS))); setday(21.1); k = float(ss(s.T0 - .04, s.T0 + .10, t)); sh = (.10 * math.sin(t * 95) * ss(s.T0 - .5, s.T0, t) * (t < s.T0))
        G["pivot"].rotation_euler = (math.radians(7.5 * k + sh * 4 + .5 * math.sin(t * 50) * k), 0, math.radians(3.5 * k)); G["pivot"].location = (EX, -.02, EZ - .004 * k)
        if t < s.T0: stream(t, 1 + .8 * float(ss(0, s.T0, t))); pool(.0395, t, .0005)
        else: swap("drip", [], []); s.B.skin(); pool(s.B.level, t, .0032)
        z = float(ss(0, s.T0, t)); z2 = float(ss(s.T0, s.T0 + 1.0, t)); q = .004 * k * math.exp(-(t - s.T0) * 2.0) if t > s.T0 else 0
        cam((.17 + q * math.sin(t * 77), lerp(lerp(-.60, -.50, z), -1.0, z2), lerp(.44, .46, z2) + q * math.sin(t * 91)), (lerp(EX + .02, .005, z2), .05, lerp(.40, .345, z2)), 36)
def debris():
    r = np.random.default_rng(5)
    def slab(name, w, h, loc, rot, u0, v0, seed):
        P = jag(-w / 2, -h / 2, w / 2, h / 2, .004, seed, 9); o = panel_poly(name, P, [], -.006, .006, (PAPER, GYP)); me = o.data
        while me.uv_layers: me.uv_layers.remove(me.uv_layers[0])
        uv = me.uv_layers.new(name="UVMap")
        for l in me.loops: c0 = me.vertices[l.vertex_index].co; uv.data[l.index].uv = (u0 + (c0.x + w / 2) / (PX1 - PX0), v0 + (c0.z + h / 2) / (PZ1 - PZ0))
        o.location = loc; o.rotation_euler = [math.radians(q) for q in rot]
    slab("piece1", .30, .40, (.50, -.085, .195), (-19, 5, -9), .1, .0, 1)
    slab("piece2", .17, .12, (-.20, -.20, .014), (-84, 0, 25), .3, .05, 2); slab("piece3", .10, .08, (.10, -.27, .010), (-88, 0, -40), .5, .1, 3); slab("piece4", .07, .05, (-.05, -.13, .020), (-70, 10, 70), .4, .02, 4)
    at = lambda: (r.normal(0, .20), -abs(r.normal(.015, .11)) - .004, .0008)
    chunks("crumbs", r, 900, at, (.0006, .006), GYP); chunks("lumps", r, 40, at, (.005, .016), GYP)
class Open:
    def init(s): build_wall(); vis(["f_open", "bbL", "bbR"]); debris(); G["pivot"].rotation_euler = (math.radians(7.5), 0, math.radians(3.5)); G["pivot"].location.z = EZ - .004
    def at(s, u, t, T):
        setday(23.1 + .0 * u, .95); drips(t, .7, True); pool(.0392, t, .0004); e = float(ss(0, 1, u))
        pool(.0032, t, .00012, .985, "floorpool", -.75, .85, -.62, -.0, .0008, (0.05, -.05)); 
        cam((lerp(-.55, -.18, e), lerp(-1.75, -1.0, e), lerp(.72, .50, e)), (lerp(.06, .03, e), 0, lerp(.30, .27, e)), 37)
class Fix1(Open):
    def at(s, u, t, T):
        Open.at(s, 1., t, T); cam((lerp(-.16, .16, u), lerp(-.78, -.62, u), lerp(.40, .34, u)), (lerp(.0, .06, u), .06, lerp(.27, .22, u)), 36)
class Fix2:
    def init(s):
        global COPNEW
        build_wall(False); vis(["f_neat", "bbL", "bbR"]); new = mat_copper(False)
        for o in S.objects:
            if o.type == "CURVE" and o.data.materials and o.data.materials[0].name.startswith("copper") and "patina" not in o.name: o.data.materials[0] = new.m
        S.objects["back"].hide_render = True; b = box("opening", (-.184, .102, .04), (.184, .115, .9), mat_simple("dk", (.62, .60, .56), .9), 0)
        air_mover()
    def at(s, u, t, T):
        setday(-90 + .16); G["fan"].rotation_euler[0] = t * 31; cam((lerp(.40, .30, u), lerp(-1.50, -1.38, u), lerp(.60, .56, u)), (.10, -.05, .29), 38)
def air_mover():
    """snail-shell centrifugal air mover aimed at the open cavity"""
    bl = mat_simple("abs", (.02, .13, .36), .38); dk = mat_simple("rub", (.02, .02, .022), .6); R = .115; w = .15; cx, cy, cz = .30, -.34, .135; V = []; F = []
    prof = [(cy + R * math.cos(a) * (1 + .10 * a / 6), cz + R * math.sin(a) * (1 + .10 * a / 6)) for a in np.linspace(-.5, 4.3, 40)] + [(cy + .19, .012), (cy + .19, .085)]
    n = len(prof); V = [(cx - w / 2, y, z) for y, z in prof] + [(cx + w / 2, y, z) for y, z in prof]; F = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n) if i != n - 2]
    o = mesh_np("snail", V, F, bl, False); piv = bpy.data.objects.new("am", None); S.collection.objects.link(piv); bv = o.modifiers.new("b", "BEVEL"); bv.width = .006; bv.segments = 3
    parts = [o, box("feet", (cx - w / 2 - .01, cy - .12, .0), (cx + w / 2 + .01, cy + .12, .014), dk, .003), tube("grille", [(cx - w / 2 - .002, cy + .075 * math.cos(a), cz + .075 * math.sin(a)) for a in np.linspace(0, 6.2832, 40)], .004, dk), tube("hand", [(cx - .05, cy, cz + .115), (cx - .05, cy, cz + .150), (cx + .05, cy, cz + .150), (cx + .05, cy, cz + .115)], .008, dk)]
    for r in (.055, .035, .016): parts.append(tube("g", [(cx - w / 2 - .003, cy + r * math.cos(a), cz + r * math.sin(a)) for a in np.linspace(0, 6.2832, 30)], .0018, dk))
    for a in np.linspace(0, math.pi, 5)[:-1]: parts.append(tube("g", [(cx - w / 2 - .003, cy + .075 * math.cos(a), cz + .075 * math.sin(a)), (cx - w / 2 - .003, cy - .075 * math.cos(a), cz - .075 * math.sin(a))], .0018, dk))
    parts.append(tube("hole", [(cx - w / 2 - .0005, cy, cz), (cx - w / 2 + .01, cy, cz)], .073, dk, res=12))
    fan = bpy.data.objects.new("fan", None); S.collection.objects.link(fan); fan.location = (cx - w / 2 - .001, cy, cz); G["fan"] = fan
    for p in parts: p.parent = piv
    piv.location = (.02, .0, 0); piv.rotation_euler = (0, 0, math.radians(12))
class EndS(Room):
    def at(s, u, t, T): setday(-90 + .12); cam((lerp(-.30, -.36, u), lerp(-1.75, -1.95, u), .60), (0, 0, .42), 36.)
class Macro:
    """magnified paper surface. 1 unit = 100 microns"""
    def init(s):
        r = np.random.default_rng(9); lights(); s.lines = []
        fm = M("fibre"); a = fm.n("ShaderNodeObjectInfo"); nn = fm.noise(fm.pos((1, 1, 1)), 6, 5, .65); fm.set(color=fm.mix(nn, (.50, .37, .23), (.27, .18, .10)), rough=.42, sss=.0, coat=.35, normal=fm.bump(nn, .5, .03))
        for k in range(330):
            z = -r.gamma(2., .28) ; x, y = r.uniform(-7, 7, 2); th = r.uniform(0, 3.14); L = r.uniform(4, 11); q = np.linspace(-.5, .5, 18); c1, c2 = r.uniform(-.7, .7, 2)
            pts = [(x + L * p_ * math.cos(th) - c1 * math.sin(p_ * 5) * math.sin(th), y + L * p_ * math.sin(th) + c1 * math.sin(p_ * 5) * math.cos(th), z + .16 * math.sin(p_ * 7 + c2 * 9)) for p_ in q]
            o = tube("f", pts, r.uniform(.09, .19), fm, 4); o.data.materials[0] = fm.m
        me = bpy.data.meshes.new("bed"); me.from_pydata([(-12, -12, -1.3), (12, -12, -1.3), (12, 12, -1.3), (-12, 12, -1.3)], [], [(0, 1, 2, 3)]); obj("bed", me, mat_simple("bed", (.13, .085, .05), .8))
        sp = M("spore"); n0 = sp.noise(sp.pos(), 9, 4, .7); sp.set(color=sp.mix(n0, (.16, .20, .09), (.07, .09, .04)), rough=.55, normal=sp.bump(n0, .9, .04))
        hy = M("hypha"); hy.set(color=(.86, .87, .80), rough=.35, sss=.35); hy.b.inputs["Subsurface Radius"].default_value = (.1, .1, .08)
        s.sp = []
        cs = [(0, 0), (1.5, 1.0), (-1.7, .7), (.6, -1.9), (-1.1, -1.6), (2.3, -.7), (-.4, 2.2), (-2.6, -.9), (1.9, 2.6), (3.2, 1.2)]
        for i, (x, y) in enumerate(cs):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, radius=.17 * r.uniform(.85, 1.2), location=(x, y, .24)); o = bpy.context.object; o.scale = (1, 1.15, .95); o.data.shade_smooth(); o.data.materials.append(sp.m); s.sp.append(o)
            for b in range(3 if i else 4): s.grow(r, np.array([x, y, .24]), r.uniform(0, 6.28), r.uniform(.05, .28), 1.0, r.uniform(3., 5.), 0, hy)
        dm = WATER
        for k in range(26):
            x, y = r.uniform(-4, 4, 2); q = r.uniform(.05, .22); v, f = lathe((x, y, .08), [(q * math.sin(a), q * .7 * -math.cos(a)) for a in np.linspace(.03, 3.1, 14)]); mesh_np("bead", v, f, dm)
        G["key"].location = (-6, 3, 5.0); aim(G["key"], (0, 0, 0)); G["key"].data.size = 2.2; G["key"].data.energy = 950; G["key"].data.color = (1, .86, .68)
        G["fill"].location = (6, -4, 4); aim(G["fill"], (0, 0, 0)); G["fill"].data.size = 5; G["fill"].data.energy = 230; G["rim"].location = (3, 7, 2.2); aim(G["rim"], (0, 0, .3)); G["rim"].data.size = 1.5; G["rim"].data.energy = 520; G["rim"].data.color = (.7, .85, 1); G["world"].inputs[1].default_value = .10
    def grow(s, r, p, th, t0, rate, L, depth, mat):
        n = 46; pts = [p.copy()]; v = 0; up = .0; q = p.copy()
        for i in range(n):
            th += r.normal(0, .17); v = np.clip(v + r.normal(0, .10), -.35, .45); q = q + np.array([math.cos(th), math.sin(th), v]) * L / n; q[2] = np.clip(q[2], .10, .75); pts.append(q.copy())
            if depth < 3 and i > 7 and r.random() < (.085 if depth < 2 else .04): s.grow(r, q.copy(), th + r.choice([-1, 1]) * r.uniform(.5, 1.1), t0 + .62 * (i / n) + .04, rate, L * r.uniform(.45, .75), depth + 1, mat)
        rad = np.concatenate([np.full(n - 5, 1.), np.linspace(1, .55, 6)]); o = tube("h", pts, .040 * (.86 ** depth), mat, 4, radii=rad); s.lines.append((o, t0, .62 * (1 if depth == 0 else .7)))
    def at(s, u, t, T):
        for o, a, d in s.lines:
            g = float(np.clip((u - a) / d, 0, 1)); g = 1 - (1 - g) ** 1.4; o.hide_render = g <= .002; o.data.bevel_factor_end = max(g, .003)
        for i, o in enumerate(s.sp): k = 1 + .22 * float(ss(0, .3, u - i * .012)); o.scale = (k, k * 1.12, k)
        e = float(ss(0, 1, u)); cam((lerp(1.7, 2.9, e), lerp(-3.1, -5.0, e), lerp(2.1, 4.1, e)), (0, lerp(0, .15, e), .2), 38, (0, -.15, .3), .075)
CLS = dict(room=Room, roomcut=RoomCut, leak=Leak, soak=Soak, window=Window, macro=Macro, grow=Grow, outside=Outside, burst=BurstS, open=Open, fix1=Fix1, fix2=Fix2, end=EndS)

if __name__ == "__main__":
    info = SHOTS["shots"][A.shot]; T = info["frames"]; sh = CLS[A.shot](); sh.init(); d = f"{A.out}/{A.shot}"; os.makedirs(d, exist_ok=True)
    fr = [int(x) for x in A.frames.split(",")] if A.frames else range(info.get("start", 0), T)
    for f in fr:
        p = f"{d}/{f:04d}.png"
        if os.path.exists(p) and not A.frames: continue
        t0 = time.time(); c.seed = f; S.frame_current = f; sh.at(f / max(1, T - 1), f / FPS, T / FPS); t1 = time.time() - t0; S.render.filepath = p; bpy.ops.render.render(write_still=True); print(f"{A.shot} {f}/{T} {t1:.1f}+{time.time() - t0 - t1:.1f}s", flush=True)
