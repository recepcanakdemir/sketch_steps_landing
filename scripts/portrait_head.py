"""A sculpted 3D portrait bust for the self-portrait diagrams, rendered by ray marching.

The bust is a signed-distance model (cranium, brow ridge, cheekbones, face mass, jaw, chin, nose,
lips, eye sockets, eyeballs with lids, ears, hair, neck, shoulders, a crew-neck shirt) built on the
same landmarks as the Loomis construction in scripts/loomis-diagrams.py: the ball is the unit sphere,
the brow line is y = 0, the eye line -1/6, the bottom of the nose -2/3, the mouth -0.9, the chin -4/3;
the ears run from the brow line to the nose line; the face is about five eye-widths across at the
eyes. Proportions in between (cheekbones, jaw, lips, ears) are by eye from average adult anatomy.

Everything the diagrams show is computed from this one model:
- outlines: the silhouette, depth jumps (the far side of the nose over the cheek, the jaw over the
  neck, an ear over the head) and the boundaries hair/skin and skin/shirt;
- feature lines (eyelids, crease, iris, nostrils, mouth, ear rims, hair strands): 3D curves on the
  model, hidden where the model covers them;
- light and shadow: the form shadow from the surface normals and the cast shadows by tracing rays
  toward the light, so the shadow under the nose, the lip and the jaw falls where the shapes put it.

Cameras: orthographic with the Loomis View convention (turn, tilt), or a pinhole camera at a given
distance and height (for the camera-distance and camera-height comparisons), scaled so the head has
the same height on the page.
"""

from math import cos, pi, radians, sin

import numpy as np
from PIL import Image, ImageFilter

HAIRLINE, BROW, EYE, NOSE, MOUTH, CHIN = 2 / 3, 0.0, -1 / 6, -2 / 3, -0.9, -4 / 3
PIVOT = np.array([0.0, -0.70, -0.15])  # the head turns and tilts on the neck here (Loomis L5)

EYE_C = np.array([0.30, -0.165, 0.765])  # eyeball center (x mirrored)
EYE_R = 0.122
LID_R = 0.143
GAZE = None  # set per render: the eyes look at the camera


# ------------------------------------------------------------------ SDF primitives (p: 3 x N)
def _len(q):
    return np.sqrt((q * q).sum(0))


def sd_sphere(p, c, r):
    return _len(p - np.asarray(c, float)[:, None]) - r


def sd_ellipsoid(p, c, r):
    r = np.asarray(r, float)[:, None]
    q = (p - np.asarray(c, float)[:, None]) / r
    k0 = _len(q)
    k1 = _len(q / r)
    return k0 * (k0 - 1.0) / np.maximum(k1, 1e-9)


def sd_cone(p, a, b, r1, r2):
    """Capsule whose radius goes from r1 at a to r2 at b (approximate, fine for small changes)."""
    a, b = np.asarray(a, float)[:, None], np.asarray(b, float)[:, None]
    pa, ba = p - a, b - a
    h = np.clip((pa * ba).sum(0) / (ba * ba).sum(), 0, 1)
    return _len(pa - ba * h) - (r1 + (r2 - r1) * h)


def smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h - k * h * (1 - h)


def smax(a, b, k):
    return -smin(-a, -b, k)


def mirror(p):
    q = p.copy()
    q[0] = np.abs(q[0])
    return q


def rot_x(p, ang, c=(0, 0, 0)):
    c = np.asarray(c, float)[:, None]
    q = p - c
    ca, sa = cos(ang), sin(ang)
    return np.stack([q[0], q[1] * ca - q[2] * sa, q[1] * sa + q[2] * ca]) + c


# ------------------------------------------------------------------ the model (head space)
def sd_skull_face(p):
    """Head without eyes, ears and hair."""
    m = mirror(p)
    d = sd_ellipsoid(p, (0, 0.03, -0.07), (0.775, 0.99, 1.02))                      # cranium
    d = smin(d, sd_ellipsoid(m, (0.23, 0.0, 0.79), (0.25, 0.095, 0.18)), 0.07)       # brow ridge
    d = smin(d, sd_ellipsoid(p, (0, -0.60, 0.42), (0.54, 0.50, 0.545)), 0.10)        # face mass
    d = smin(d, sd_ellipsoid(m, (0.49, -0.31, 0.50), (0.225, 0.14, 0.27)), 0.09)     # cheekbones
    d = smin(d, sd_ellipsoid(m, (0.35, -0.76, 0.40), (0.22, 0.28, 0.33)), 0.12)      # cheeks
    d = smin(d, sd_ellipsoid(m, EYE_C + np.array([0.0, 0.0, -0.02]), (0.175, 0.115, 0.15)), 0.05)  # eyelid mounds
    d = smin(d, sd_cone(m, (0.64, -0.38, -0.08), (0.575, -0.97, -0.02), 0.085, 0.095), 0.10)  # ramus
    d = smin(d, sd_ellipsoid(m, (0.50, -0.74, 0.18), (0.15, 0.28, 0.32)), 0.12)        # masseter
    d = smin(d, sd_cone(m, (0.565, -1.0, 0.01), (0.17, -1.245, 0.60), 0.095, 0.115), 0.10)   # jaw
    d = smin(d, sd_ellipsoid(p, (0, -1.195, 0.635), (0.215, 0.145, 0.205)), 0.13)     # chin
    # lips
    d = smin(d, sd_ellipsoid(p, (0, -0.848, 0.868), (0.235, 0.05, 0.095)), 0.06)
    d = smin(d, sd_ellipsoid(p, (0, -0.950, 0.845), (0.19, 0.056, 0.095)), 0.08)
    # nose
    nose = sd_cone(p, (0, -0.07, 0.925), (0, -0.52, 1.075), 0.052, 0.066)
    nose = smin(nose, sd_ellipsoid(p, (0, -0.567, 1.065), (0.083, 0.079, 0.085)), 0.04)
    nose = smin(nose, sd_ellipsoid(m, (0.103, -0.628, 0.965), (0.064, 0.052, 0.072)), 0.03)
    d = smin(d, nose, 0.045)
    # the eye openings: a slit through the lids, from the eyeball's center outward
    q, az, el = _eye_local(p)
    rq = _len(q)
    up, lo, a0, a1 = lid_angles(az)
    slit = np.maximum.reduce([(el - up) * rq, (lo - el) * rq, (a0 - az) * rq, (az - a1) * rq, -q[2] - 0.02])
    d = smax(d, -slit, 0.006)
    return d


def lid_angles(az):
    """Upper and lower lid margins, as elevation angles (rad) over the eye's azimuth (rad; + = outer).
    Upper lid highest a little inside the middle, lower lid lowest a little outside it."""
    a0, a1 = radians(-49), radians(66)  # inner and outer corner
    t = np.clip((az - a0) / (a1 - a0), 0, 1)
    up = radians(31) * np.sin(pi * t ** 0.85) - radians(3)
    lo = -radians(25) * np.sin(pi * t ** 1.25) - radians(3)
    return up, lo, a0, a1


def _eye_local(p):
    """Eye-centered coords for the eye on p's side: (q, azimuth outward +, elevation)."""
    s = np.where(p[0] >= 0, 1.0, -1.0)
    q = np.stack([p[0] - s * EYE_C[0], p[1] - EYE_C[1], p[2] - EYE_C[2]])
    az = np.arctan2(s * q[0], q[2])
    el = np.arctan2(q[1], np.sqrt(q[0] ** 2 + q[2] ** 2))
    return q, az, el


def sd_eyes(p):
    """Eyeballs (the lids are part of the face: sd_skull_face cuts the openings)."""
    q, _, _ = _eye_local(p)
    return _len(q) - EYE_R


def sd_ears(p):
    m = mirror(p)
    q = m - np.array([[0.785], [-0.335], [-0.18]])
    q = rot_x(q, radians(-14))
    # ear stands slightly away from the head at the back
    ang = radians(EAR_OUT)
    x2 = q[0] * cos(ang) + q[2] * sin(ang)
    z2 = -q[0] * sin(ang) + q[2] * cos(ang)
    q = np.stack([x2, q[1], z2])
    return sd_ellipsoid(q, (0, 0, 0), (0.05, 0.35, 0.19))


EAR_OUT = 24  # degrees the ear stands away from the head


# hair: grows from a hairline (by azimuth around the head), thin at the hairline, fuller on top
HAIR_EDGE_DEG = np.array([0, 12, 24, 34, 44, 52, 60, 67, 73, 80, 86, 95, 110, 122, 135, 150, 165, 180])
HAIR_EDGE_Y = np.array([0.58, 0.60, 0.645, 0.66, 0.55, 0.40, 0.18, -0.03, -0.09, -0.02, 0.07, 0.11,
                        0.08, -0.15, -0.42, -0.62, -0.74, -0.78])


def hairline_y(x, z):
    a = np.arctan2(x, z + 0.05)
    deg = np.degrees(np.abs(a))
    wiggle = 0.007 * np.sin(17 * a + 0.7) + 0.004 * np.sin(37 * a + 2.0)  # a slightly uneven hairline
    return np.interp(deg, HAIR_EDGE_DEG, HAIR_EDGE_Y) + wiggle * (deg < 70)


def hair_thickness(p):
    hy = hairline_y(p[0], p[2])
    rise = np.clip((p[1] - hy) / 0.38, 0, 1)
    rise = rise * rise * (3 - 2 * rise)
    az = np.arctan2(p[0], p[2])
    pol = np.arctan2(np.sqrt(p[0] ** 2 + p[2] ** 2), p[1])
    fade = np.clip(np.sin(pol) / 0.6, 0, 1)  # no lumps at the crown, where the azimuth is undefined
    lumps = fade * (0.030 * np.sin(4 * az + 1.3 * pol + 0.4) + 0.022 * np.sin(7 * az - 2.1 * pol + 1.7)
             + 0.014 * np.sin(12 * az + 3.0 * pol) + 0.010 * np.sin(19 * az - 4 * pol + 0.8))
    top = 0.13 * np.clip((p[1] - 0.15) / 0.75, 0, 1)           # volume on top
    front = 0.07 * np.clip(p[2], 0, 1) * np.clip((p[1] - 0.35) / 0.4, 0, 1)  # lift in front
    side = np.where(p[0] > 0, 0.012, 0.0) * np.clip(p[1] + 0.2, 0, 1)        # parted to one side
    return 0.012 + rise * (0.045 + top + front + side + lumps * np.clip(p[1] + 0.3, 0, 1))


def sd_hair(p):
    base = sd_ellipsoid(p, (0, 0.03, -0.07), (0.775, 0.99, 1.02))
    d = base - hair_thickness(p)
    cut = (hairline_y(p[0], p[2]) - p[1]) * 0.6
    return np.maximum(d, cut)


# body space: the neck and shoulders do not tilt with the head
SHIRT, SKIN, HAIR, EYEBALL, EAR, NECK = 1, 2, 3, 4, 5, 6


def sd_body(p):
    m = mirror(p)
    neck = sd_cone(np.stack([p[0] * 1.08, p[1], p[2]]), (0, -0.55, -0.13), (0, -2.3, -0.42), 0.44, 0.50)
    trap = sd_ellipsoid(p, (0, -2.08, -0.60), (1.40, 0.46, 0.40))   # trapezius, behind the neck
    torso = sd_ellipsoid(p, (0, -2.95, -0.40), (1.48, 0.95, 0.62))
    sh = sd_ellipsoid(m, (1.40, -2.45, -0.40), (0.40, 0.33, 0.40))  # shoulders
    d = smin(torso, sh, 0.5)
    d = smin(d, trap, 0.30)
    d = smin(d, neck, 0.30)
    return d


def is_shirt(p):
    """A crew neck: skin on the neck, shirt from a ring around the base of the neck outward."""
    # outside a sphere around the base of the neck: a U in front, higher at the sides
    return _len(p - np.array([[0.0], [-1.6], [-0.42]])) > 0.80


# ------------------------------------------------------------------ camera
class Cam:
    """turn/tilt as Loomis View (tilt moves the head only, about the ball's center; the neck stays
    put, shifted as in neck_silhouette). elev > 0: the camera is lower and looks up at the head.
    d: pinhole distance in ball radii from the ball's center (None: orthographic)."""

    def __init__(self, turn=0.0, tilt=0.0, elev=0.0, d=None):
        self.t, self.p, self.e, self.d = radians(turn), radians(tilt), radians(elev), d
        piv = PIVOT[:, None]
        self.dvec = (rot_x(piv, -self.p) - piv)[:, 0]  # head tilt about the origin vs the pivot
        self.m = 1.0
        if d is not None:
            top = self.project(np.array([[0.0], [1.0], [0.0]]))[1][0]
            chin = self.project(np.array([[0.0], [CHIN], [0.72]]))[1][0]
            self.m = (1 - CHIN) / (top - chin)

    # head space -> scene -> view
    def head_to_scene(self, p):
        return rot_x(p, -self.p)

    def scene_to_head(self, p):
        return rot_x(p, self.p)

    def scene_to_view(self, p):
        q = rot_x(p, -self.e)
        x = q[0] * cos(self.t) - q[2] * sin(self.t)
        z = q[0] * sin(self.t) + q[2] * cos(self.t)
        return np.stack([x, q[1], z])

    def view_to_scene(self, v):
        x = v[0] * cos(self.t) + v[2] * sin(self.t)
        z = -v[0] * sin(self.t) + v[2] * cos(self.t)
        return rot_x(np.stack([x, v[1], z]), self.e)

    def project(self, p_scene):
        v = self.scene_to_view(p_scene)
        if self.d is None:
            return v
        k = self.m * self.d / (self.d - v[2])
        return np.stack([v[0] * k, v[1] * k, v[2]])

    def project_head(self, p_head):
        return self.project(self.head_to_scene(p_head))

    def rays(self, u, v):
        """Scene-space origins and directions for screen coords u, v (ball radii)."""
        n = u.size
        if self.d is None:
            o = np.stack([u, v, np.full(n, 6.0)])
            dv = np.stack([np.zeros(n), np.zeros(n), -np.ones(n)])
        else:
            o = np.stack([np.zeros(n), np.zeros(n), np.full(n, float(self.d))])
            dv = np.stack([u / self.m, v / self.m, -np.full(n, float(self.d))])
            dv = dv / _len(dv)
        zero = np.zeros((3, 1))
        return self.view_to_scene(o), self.view_to_scene(dv) - self.view_to_scene(zero)


# ------------------------------------------------------------------ scene
class Scene:
    def __init__(self, cam: Cam, hair=True, body=True, eyes=True, squash=None):
        """squash: (y0, f) draws the head with everything above y0 squashed by f (the
        "skull too small" mistake)."""
        self.cam, self.hair, self.body, self.eyes, self.squash = cam, hair, body, eyes, squash

    def unsquash(self, ph):
        if not self.squash:
            return ph, 1.0
        y0, f = self.squash
        q = ph.copy()
        up = q[1] > y0
        q[1] = np.where(up, y0 + (q[1] - y0) / f, q[1])
        return q, np.where(up, f, 1.0)

    def squash_pts(self, ph):
        if not self.squash:
            return ph
        y0, f = self.squash
        q = ph.copy()
        q[1] = np.where(q[1] > y0, y0 + (q[1] - y0) * f, q[1])
        return q

    def parts(self, p_scene):
        """(distance, id) for scene points."""
        ph, sc = self.unsquash(self.cam.scene_to_head(p_scene))
        head = sd_skull_face(ph) * sc
        ears = sd_ears(ph) * sc
        head = smin(head, ears, 0.035)
        ds = [head]
        ids = [np.full(p_scene.shape[1], SKIN)]
        if self.eyes:
            ball = sd_eyes(ph) * sc
            ds = [head, ball]
            ids = [np.full(p_scene.shape[1], SKIN), np.full(p_scene.shape[1], EYEBALL)]
        if self.hair:
            ds.append(sd_hair(ph) * sc)
            ids.append(np.full(p_scene.shape[1], HAIR))
        if self.body:
            pb = p_scene - self.cam.dvec[:, None]
            b = sd_body(pb)
            ds.append(b)
            ids.append(np.where(is_shirt(pb), SHIRT, NECK))
        D = np.stack(ds)
        k = D.argmin(0)
        I = np.stack(ids)[k, np.arange(D.shape[1])]
        return D.min(0), I

    def sdf(self, p):
        return self.parts(p)[0]

    def march(self, o, dv, t0=0.0, tmax=20.0, steps=140, eps=6e-4):
        t = np.full(o.shape[1], t0)
        hit = np.zeros(o.shape[1], bool)
        act = np.arange(o.shape[1])
        for _ in range(steps):
            if act.size == 0:
                break
            p = o[:, act] + dv[:, act] * t[act]
            d = self.sdf(p)
            done = d < eps
            hit[act[done]] = True
            t[act] += np.where(done, 0, d * 0.85)
            keep = (~done) & (t[act] < tmax)
            act = act[keep]
        return t, hit

    def normal(self, p):
        e = 1.5e-3
        ex = np.array([[e], [0], [0]])
        ey = np.array([[0], [e], [0]])
        ez = np.array([[0], [0], [e]])
        n = np.stack([self.sdf(p + ex) - self.sdf(p - ex), self.sdf(p + ey) - self.sdf(p - ey),
                      self.sdf(p + ez) - self.sdf(p - ez)])
        return n / np.maximum(_len(n), 1e-9)

    def in_shadow(self, p, n, L):
        o = p + n * 0.012
        dv = np.repeat(L[:, None], p.shape[1], 1)
        t = np.full(p.shape[1], 0.0)
        sh = np.zeros(p.shape[1], bool)
        act = np.arange(p.shape[1])
        for _ in range(90):
            if act.size == 0:
                break
            q = o[:, act] + dv[:, act] * t[act]
            d = self.sdf(q)
            blk = d < 1e-3
            sh[act[blk]] = True
            t[act] += np.maximum(d, 2e-3)
            act = act[(~blk) & (t[act] < 4.0)]
        return sh


LIGHT_VIEW = np.array([-0.62, 0.50, 0.60])  # from the viewer's left, above, in front
LIGHT_VIEW = LIGHT_VIEW / np.linalg.norm(LIGHT_VIEW)


class Render:
    """Ray-marched buffers for one panel at the canvas's supersampled resolution."""

    def __init__(self, panel, scene: Scene, box, shade=False, res=1.0):
        """box: (x0, y0, x1, y1) in final canvas px, the area to render."""
        self.p, self.sc, self.cam = panel, scene, scene.cam
        cv = panel.cv
        self.SS = SS = round(cv.img.width / cv.w)
        x0, y0, x1, y1 = [int(v) for v in box]
        x0, y0 = max(0, x0), max(0, y0)
        x1, y1 = min(cv.w, x1), min(cv.h, y1)
        self.box = (x0, y0, x1, y1)
        k = SS * res
        self.k = k
        W, H = int((x1 - x0) * k), int((y1 - y0) * k)
        self.W, self.H = W, H
        xs = x0 + (np.arange(W) + 0.5) / k
        ys = y0 + (np.arange(H) + 0.5) / k
        X, Y = np.meshgrid(xs, ys)
        u = ((X - panel.cx) / panel.r).ravel()
        v = ((panel.cy - Y) / panel.r).ravel()
        o, dv = self.cam.rays(u, v)
        t, hit = scene.march(o, dv)
        self.hit = hit.reshape(H, W)
        P = o + dv * t
        idx = np.nonzero(hit)[0]
        self.P = np.zeros((3, u.size))
        self.P[:, idx] = P[:, idx]
        vz = np.full(u.size, -1e9)
        vz[idx] = self.cam.scene_to_view(P[:, idx])[2]
        self.zv = vz.reshape(H, W)
        ids = np.zeros(u.size, int)
        _, ids[idx] = scene.parts(P[:, idx])
        self.ids = ids.reshape(H, W)
        self.shade = None
        if shade:
            n = scene.normal(P[:, idx])
            L = self.cam.view_to_scene(LIGHT_VIEW[:, None])[:, 0] - self.cam.view_to_scene(np.zeros((3, 1)))[:, 0]
            L = L / np.linalg.norm(L)
            ndl = (n * L[:, None]).sum(0)
            cast = scene.in_shadow(P[:, idx], n, L)
            form = ndl < 0.06
            sh = np.zeros(u.size, int)
            sh[idx] = np.where(form, 1, np.where(cast, 2, 0))
            # the eyeball reads as lit unless something casts on it
            eb = ids[idx] == EYEBALL
            sh[idx[eb]] = np.where(cast[eb], 1, 0)
            self.shade = sh.reshape(H, W)
        self.head_pts = np.zeros((3, u.size))
        self.head_pts[:, idx] = scene.unsquash(self.cam.scene_to_head(P[:, idx]))[0]

    # ---- helpers
    def to_canvas(self, mask, blur=1.2):
        """A boolean buffer as an 'L' mask over the whole supersampled canvas (smoothed edges)."""
        cv = self.p.cv
        im = Image.fromarray((mask * 255).astype(np.uint8))
        SS = self.SS
        x0, y0, x1, y1 = self.box
        size = ((x1 - x0) * SS, (y1 - y0) * SS)
        if im.size != size:
            im = im.resize(size, Image.BILINEAR)
        if blur:
            im = im.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: 255 if v > 127 else 0)
        full = Image.new("L", cv.img.size, 0)
        full.paste(im, (x0 * SS, y0 * SS))
        return full

    def mask(self):
        return self.to_canvas(self.hit)

    def edges(self, jump=None, pairs=((HAIR, SKIN), (NECK, SHIRT), (HAIR, SHIRT), (HAIR, NECK)),
              only=None, near_in=None):
        """Edge pixels: silhouette, depth jumps, and boundaries between the given part pairs."""
        hit, z, ids = self.hit, self.zv, self.ids
        if jump is None:
            jump = 40.0 / (self.p.r * self.k)  # a depth step steeper than ~88 degrees: an overlap
        e = np.zeros_like(hit)
        for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
            a = (slice(0, hit.shape[0] - dy), slice(max(0, -dx), hit.shape[1] - max(0, dx)))
            b = (slice(dy, None), slice(max(0, dx), hit.shape[1] + min(0, dx) if dx < 0 else None))
            ha, hb = hit[a], hit[b]
            sil = ha != hb
            dz = np.abs(z[a] - z[b]) > jump * (1.4 if dx and dy else 1.0)
            both = ha & hb
            edge = sil | (both & dz)
            ia, ib = ids[a], ids[b]
            for u, w in pairs:
                edge |= both & (((ia == u) & (ib == w)) | ((ia == w) & (ib == u)))
            if only is not None:
                ok = np.isin(ia, only) | np.isin(ib, only)
                edge &= ok
            # mark the nearer side (so lines sit on the object in front)
            near_a = np.where(ha & hb, z[a] >= z[b], ha)
            if near_in is not None:
                nid = np.where(near_a, ia, ib)
                edge &= np.isin(nid, near_in)
            ea = np.zeros_like(hit)
            eb = np.zeros_like(hit)
            ea[a] = edge & near_a
            eb[b] = edge & ~near_a
            e |= ea | eb
        return e

    def draw_edges(self, color, base, **kw):
        cv = self.p.cv
        e = self.edges(**kw)
        im = Image.fromarray((e * 255).astype(np.uint8))
        x0, y0, x1, y1 = self.box
        SS = self.SS
        size = ((x1 - x0) * SS, (y1 - y0) * SS)
        if im.size != size:
            im = im.resize(size, Image.BILINEAR).point(lambda v: 255 if v > 60 else 0)
        w = cv.sw(base)
        k = max(3, int(w * 0.85) | 1)
        im = im.filter(ImageFilter.MaxFilter(k))
        im = im.filter(ImageFilter.GaussianBlur(w * 0.18)).point(lambda v: 255 if v > 110 else 0)
        full = Image.new("L", cv.img.size, 0)
        full.paste(im, (x0 * SS, y0 * SS))
        cv.img.paste(color, (0, 0), full)

    def fill(self, color, where, clean=0):
        m = self.to_canvas(where)
        if clean:  # drop specks smaller than about `clean` px (keeps the shapes simple)
            k = clean | 1
            m = m.filter(ImageFilter.MinFilter(k)).filter(ImageFilter.MaxFilter(k))
        self.p.cv.img.paste(color, (0, 0), m)

    # ---- curves on the model
    def screen(self, p_head):
        """Head-space points -> (canvas px at SS, view z, buffer row/col)."""
        q = self.cam.project_head(self.sc.squash_pts(p_head))
        X = self.p.cx + q[0] * self.p.r
        Y = self.p.cy - q[1] * self.p.r
        return X, Y, q[2]

    def visible(self, p_head, tol=0.02):
        X, Y, z = self.screen(p_head)
        x0, y0, _, _ = self.box
        c = np.floor((X - x0) * self.k).astype(int)
        r = np.floor((Y - y0) * self.k).astype(int)
        ok = (c >= 0) & (c < self.W) & (r >= 0) & (r < self.H)
        vis = np.zeros(X.size, bool)
        zz = np.full(X.size, -1e9)
        rr, cc = np.clip(r, 0, self.H - 1), np.clip(c, 0, self.W - 1)
        best = self.zv[rr, cc]
        for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            best = np.minimum(best, self.zv[np.clip(rr + dr, 0, self.H - 1), np.clip(cc + dc, 0, self.W - 1)])
        zz = best
        vis = ok & (z >= zz - tol)
        return vis, X, Y

    def curve(self, p_head, color, base, tol=0.02, min_run=2):
        if p_head.shape[1] < 2:
            return
        vis, X, Y = self.visible(p_head, tol)
        SS = self.SS
        run = []
        for i in range(X.size):
            if vis[i]:
                run.append((X[i] * SS, Y[i] * SS))
            else:
                if len(run) >= min_run:
                    self.p.cv.poly(run, color, base)
                run = []
        if len(run) >= min_run:
            self.p.cv.poly(run, color, base)

    def decal(self, color, fn):
        """Paint where fn(head-space hit points, ids) is true (respects occlusion and foreshortening)."""
        flat = fn(self.head_pts, self.ids.ravel()) & self.hit.ravel()
        self.fill(color, flat.reshape(self.H, self.W))


# ------------------------------------------------------------------ feature curves (head space)
def project_front(x, y, sdf=sd_skull_face, z0=1.6):
    """Points on the face surface straight in front of (x, y) (head space)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    o = np.stack([x, y, np.full(x.size, z0)])
    t = np.zeros(x.size)
    for _ in range(80):
        p = o.copy()
        p[2] -= t
        d = sdf(p)
        t += np.where(d > 2e-4, d * 0.9, 0)
    p = o.copy()
    p[2] -= t - 0.006  # just in front of the surface, so the line is not hidden by it
    return p


def project_radial(dirs, center=(0, 0.05, -0.07), sdf=None, r0=2.0):
    """Points on a surface along rays from outside toward `center`."""
    c = np.asarray(center, float)[:, None]
    o = c + dirs * r0
    t = np.zeros(dirs.shape[1])
    for _ in range(90):
        p = o - dirs * t
        d = sdf(p)
        t += np.where(d > 2e-4, d * 0.9, 0)
    return o - dirs * t


def eye_curves(s, gaze_head):
    """Upper lid margin, lower lid margin, upper lid crease and iris for the eye on side s, on the
    model's surface (the lids are found by tracing from the eye's center outward)."""
    c = EYE_C * np.array([s, 1, 1])

    def dirs(a, e):
        return np.stack([s * np.cos(e) * np.sin(a), np.sin(e), np.cos(e) * np.cos(a)])

    def on_skin(a, e):
        return project_radial(dirs(a, e), center=c, sdf=sd_skull_face, r0=0.21)

    az = np.linspace(radians(-47), radians(64), 60)
    up, lo, _, _ = lid_angles(az)
    upper = on_skin(az, up + radians(3))
    lower = on_skin(az, lo - radians(3))
    ca = np.linspace(radians(-32), radians(62), 50)
    cu, _, _, _ = lid_angles(ca)
    lift = radians(9) * np.sin(np.clip((ca + radians(32)) / radians(94), 0, 1) * pi) ** 0.8
    crease = on_skin(ca, cu + radians(6) + lift)
    g = gaze_head / np.linalg.norm(gaze_head)
    a = np.cross(g, [0, 1, 0])
    a = a / np.linalg.norm(a)
    b = np.cross(a, g)
    th = np.linspace(0, 2 * pi, 64)
    ir = radians(29)
    iris = c[:, None] + (EYE_R + 0.002) * (np.cos(ir) * g[:, None] + np.sin(ir) * (np.outer(a, np.cos(th)) + np.outer(b, np.sin(th))))
    return upper, lower, crease, iris


def iris_region(hp, ids, gaze_head, frac=1.0):
    """Head-space test: on an eyeball, within the iris (frac < 1: the pupil)."""
    g = gaze_head / np.linalg.norm(gaze_head)
    out = np.zeros(hp.shape[1], bool)
    for s in (1, -1):
        c = (EYE_C * np.array([s, 1, 1]))[:, None]
        q = hp - c
        cosang = (q * g[:, None]).sum(0) / np.maximum(_len(q), 1e-9)
        out |= (ids == EYEBALL) & (np.sign(hp[0]) == s) & (cosang > np.cos(radians(29) * frac))
    return out


def brow_region(hp, s):
    """Head-space test: inside the eyebrow on side s (a tapered band along the brow ridge)."""
    x = hp[0] * s
    t = (x - 0.10) / (0.52 - 0.10)
    inside_x = (t >= 0) & (t <= 1)
    tc = np.clip(t, 0, 1)
    mid = 0.012 + 0.065 * np.sin(pi * np.clip(tc * 1.15, 0, 1) ** 0.8) - 0.035 * tc ** 2
    half = 0.030 * (1 - tc) + 0.012
    return inside_x & (np.abs(hp[1] - mid) < half) & (hp[2] > 0.55)


def mouth_curve(n=60):
    """The line where the lips meet: a slight dip in the middle, rising a little, then turning down
    into the corners (below the pupils)."""
    x = np.linspace(-0.29, 0.29, n)
    t = np.abs(x) / 0.29
    y = MOUTH + 0.004 - 0.010 * np.exp(-(x / 0.045) ** 2) + 0.008 * np.sin(pi * t) - 0.016 * t ** 6
    return project_front(x, y)


def upper_lip_top(n=50):
    """The top edge of the upper lip, drawn only across the middle (the cupid's bow)."""
    x = np.linspace(-0.17, 0.17, n)
    bow = 0.016 * np.exp(-((np.abs(x) - 0.05) / 0.035) ** 2) - 0.006 * np.exp(-(x / 0.02) ** 2)
    y = -0.812 - 0.045 * (np.abs(x) / 0.17) ** 1.5 + bow
    return project_front(x, y)


def lower_lip_bottom(n=40):
    x = np.linspace(-0.11, 0.11, n)
    y = -1.003 + 0.02 * (x / 0.11) ** 2
    return project_front(x, y)


def nostril(s, n=30):
    th = np.linspace(0, 2 * pi, n)
    x = s * (0.060 + 0.024 * np.cos(th))
    y = -0.662 + 0.012 * np.sin(th)
    z = 1.005 + 0.034 * np.sin(th)
    p = np.stack([x, y, z])
    # put them on the underside of the nose
    o = p.copy()
    o[1] = -0.72
    o[2] = np.maximum(o[2], 1.0)
    t = np.zeros(n)
    for _ in range(60):
        q = o.copy()
        q[1] += t
        d = sd_skull_face(q)
        t += np.where(d > 2e-4, d * 0.9, 0)
    q = o.copy()
    q[1] += t
    return q


def alar_groove(s, n=30):
    """The crease around the back and top of the nose wing (a C shape)."""
    a = np.linspace(radians(-70), radians(105), n)
    c = np.array([s * 0.103, -0.632, 0.965])
    x = c[0] + s * 0.058 * np.cos(a)
    y = c[1] + 0.048 * np.sin(a)
    return project_front(x, y)


def ear_curves(s):
    """Helix rim and the inner curve (antihelix/concha) on the ear's outer surface."""
    def on_ear(yz, inset):
        out = []
        for y, z in yz:
            out.append((y, z))
        yz = np.array(out).T
        q = np.stack([np.zeros(yz.shape[1]), yz[0], yz[1]])
        # ear frame -> head: undo the rotations in sd_ears
        ang = radians(EAR_OUT)
        x2 = q[0] * cos(-ang) + q[2] * sin(-ang)
        z2 = -q[0] * sin(-ang) + q[2] * cos(-ang)
        q = np.stack([x2, q[1], z2])
        q = rot_x(q, radians(14))
        q = q + np.array([[0.785], [-0.335], [-0.18]])
        # push out to the ear's outer surface
        dirs = np.repeat(np.array([[1.0], [0.0], [0.0]]), q.shape[1], 1)
        o = q + dirs * 0.3
        t = np.zeros(q.shape[1])
        for _ in range(60):
            p = o - dirs * t
            d = sd_ears(p)
            t += np.where(d > 2e-4, d * 0.9, 0)
        p = o - dirs * (t - 0.004)
        p[0] *= s
        return p
    th = np.linspace(radians(60), radians(330), 50)
    rim = [(0.255 * np.sin(a) - 0.02, -0.135 * np.cos(a) - 0.01) for a in th]
    inner = [(0.15 * np.sin(a) - 0.05, -0.08 * np.cos(a) + 0.01) for a in np.linspace(radians(120), radians(300), 30)]
    concha = [(0.05 * np.sin(a) - 0.06, -0.045 * np.cos(a) + 0.04) for a in np.linspace(radians(-30), radians(200), 20)]
    return on_ear(rim, 0.03), on_ear(inner, 0.06), on_ear(concha, 0.08)


def hair_strands(seed=7, n=70):
    """Strokes that follow the hair's flow: from a side part (on the head's left) the hair is swept
    across the top and back on one side and combed down toward the ear on the other."""
    rng = np.random.default_rng(seed)
    out = []
    part = 0.30  # x of the part on top (head's left in front view is +x... the viewer's right)
    for _ in range(n):
        # start anywhere on the hair, above the hairline
        az = rng.uniform(-pi * 0.75, pi * 0.75)
        el = rng.uniform(0.2, 1.15)
        pts = []
        d = np.array([np.cos(el) * np.sin(az), np.sin(el), np.cos(el) * np.cos(az)])
        steps = rng.integers(10, 22)
        side = 1.0 if d[0] > part * max(d[1], 0.2) else -1.0
        for _k in range(steps):
            pts.append(d.copy())
            x, y, z = d
            # flow: away from the part, then down and back
            v = np.array([side * 0.9, -0.55 - 0.3 * (1 - y), -0.35])
            if side < 0:
                v[0] = -0.85
                v[2] = -0.25 + 0.15 * z
            v = v - d * (v @ d)  # tangent to the sphere
            v = v / (np.linalg.norm(v) + 1e-9)
            d = d + v * 0.05
            d = d / np.linalg.norm(d)
        if len(pts) < 5:
            continue
        dirs = np.array(pts).T
        pp = project_radial(dirs, center=(0, 0.03, -0.07), sdf=sd_hair)
        hy = hairline_y(pp[0], pp[2])
        keep = pp[1] > hy + 0.03
        if keep.sum() >= 5:
            out.append(pp[:, keep])
    return out
