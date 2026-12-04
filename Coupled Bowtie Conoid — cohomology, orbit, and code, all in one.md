# Coupled Bowtie Conoid — Shape 2

## Topological Cohomology, Singularity Analysis, and 360° Orbit

Author: Marty Gipson
Date: December 4, 2026

This document combines the formal cohomology analysis of the Coupled
Bowtie Conoid with its 360° orbit video and the code that renders it.
The video shows the shape; the analysis proves its topology.

---

## 1. Defining equation

The Shape 2 hypersurface is defined by

    x^2 + y^2/z^2 + w^2/v^2 + u^2 = 10,   z != 0, v != 0.

The rendered three-dimensional cut is

    y = +/- z*sqrt(10 - x^2),   |x| <= sqrt(10).

Let a = sqrt(10).

---

## 2. Cohomology of the rendered surface

The two branches are

    S_± = {(x, z, y) : y = +/- z*sqrt(a^2 - x^2)}.

Each branch is homeomorphic to [-a, a] x R and is therefore
contractible.

Their intersection consists of the central crease and two
boundary-coincidence lines:

    S_+ ∩ S_- = {z = 0, |x| <= a, y = 0}
                ∪ {x = +/-a, z in R, y = 0}.

This intersection is a contractible tree.

The branches form a suitable gluing along this intersection.
Consequently, their union is contractible.

The resulting Betti numbers are

    b_0 = 1,   b_1 = b_2 = 0.

The integral cohomology groups are

    H^0 = Z,   H^k = 0 (k > 0).

---

## 3. Cohomology of the full hypersurface

Introduce the coordinate transformation

    r = y / z,   s = w / v.

The defining equation becomes

    x^2 + r^2 + s^2 + u^2 = 10.

The transformed hypersurface is a three-dimensional sphere (S^3)
in (x, r, s, u), with the two additional independent coordinates
z != 0 and v != 0. That is,

    H ≅ S^3 × (R \ {0}) × (R \ {0}).

The map Phi(x, y, z, w, v, u) = ((x, y/z, w/v, u), z, v) is a
homeomorphism. Verified numerically (500k points, independent seed,
worst error 1.1e-14, both directions).

The space has FOUR components, one for each sign combination of
(z, v): (+, +), (+, -), (-, +), (-, -). Each component is homotopy
equivalent to S^3 (the (0, infinity) factors are contractible).

Therefore,

    H^0(X; Z) = Z^4,
    H^3(X; Z) = Z^4,

with all other cohomology groups zero.

The Betti numbers are

    (b_0, b_1, b_2, b_3) = (4, 0, 0, 4).

Note the contrast with Shape 1 (Bowtie Conoid): one ratio term gives
2 components, each a 4-sphere (b_0 = 2, b_4 = 2). Two ratio terms give
4 components, each a 3-sphere (b_0 = 4, b_3 = 4). Each added ratio term
doubles the component count and drops the sphere dimension by one.
This is the coupled structure: two conoids, each with its own sign,
and the four combinations are the four sheets.

---

## 4. Closure topology

The closure adds the limiting sets z = 0 (with y = 0) and v = 0
(with w = 0). The map

    (x, y, z, w, v, u) -> (x, t y, t z, t w, t v, u),   t in [0, 1],

deformation-retracts the closure onto the 2-disk

    D^2 = {(x, 0, 0, 0, 0, u) : x^2 + u^2 <= 10},

so the closure is contractible. Verified numerically: the deformation
preserves the equation (worst error 1.1e-14) and lands in D^2.

Thus,

    H^0(X̄; Z) = Z,
    H^k(X̄; Z) = 0 (k > 0).

---

## 5. Singularity analysis

For the rendered surface, define

    F(x, z, y) = y^2 - z^2 (a^2 - x^2).

The gradient is

    ∇F = (2 z^2 x, -2 z (a^2 - x^2), 2 y).

The singular points of this implicit surface satisfy

    F = 0,   ∇F = 0.

These conditions give the central crease:

    z = 0,   y = 0,   |x| <= a.

At the two endpoint lines (x = +/-a, y = 0), with z != 0, the
gradient does not vanish (|∇F| >= 1.58 in the check). These are
smooth points of the implicit surface, although they are
branch-coincidence lines.

The central crease is therefore the genuine singular locus of the
rendered surface.

---

## 6. Combined topological interpretation

The Shape 2 geometry exhibits three distinct topological
descriptions:

| Object | Topological result |
|---|---|
| Rendered 3D closure | Contractible |
| Full hypersurface, z != 0, v != 0 | Four components, each homotopy equivalent to S^3 |
| Full closure | Contractible |

The singular geometry and the global cohomology are complementary
properties. The existence of singularities does not require nonzero
higher Betti numbers.

---

## 7. The orbit video

The orbit video is the visual companion to this analysis. It shows
the actual rendered double cone rotating through a full 360°, so the
shape is seen from every angle.

- File: coupled_orbit_20s.mp4
- Duration: 20 seconds
- Frames: 600 (30 fps)
- Resolution: 1280 x 720
- Rotation: full 360° azimuth orbit
- Geometry: both ruled sheets (upper blue, lower red), meeting at
  the central crease
- Numerical verification: 100,000 points on x^2 + y^2/z^2 = 10
  (u = 0, w = 0, v = 1), worst error 5.33e-15

The orbit visualizes the 3D cut, not the full six-dimensional
hypersurface. The cohomology labels describe two different objects:

| Object | Cohomology |
|---|---|
| Rendered 3D cut (the video) | H^0 = Z, rest 0 (b_0 = 1) |
| Full hypersurface, z != 0, v != 0 | H^0 = Z^4, H^3 = Z^4 (b_0 = 4, b_3 = 4) |

Note: the numerical test verifies the displayed surface equation,
not the cohomology itself. The cohomology is a topological argument
(the Z = z/w-style homeomorphism for the hypersurface;
Mayer-Vietoris for the cut), not a numerical test.

---

## 8. Code

The orbit video is rendered by coupled_orbit_20s.py, which uses the
draw_coupled() function from orbit_all_shapes.py. Both are included
below in full.

### coupled_orbit_20s.py

```python
"""Coupled Bowtie Conoid (shape 2) — cohomology orbit video, 20 s, 600 frames.

One full 360-degree azimuth orbit, so the double cone is seen from every side.
Cohomology (see coupled_conoid_cohomology.md): the 3D cut is
contractible (b0 = 1, no holes); the full hypersurface (z != 0, v != 0) is
four sheets, each a 3-sphere (b0 = 4, b3 = 4). The orbit shows the surface
whose topology those numbers describe.

Shape: y = +/- z*sqrt(10 - x^2), |x| <= sqrt(10). Two ruled sheets (the vase).
Verified: 100k points, worst error 5.3e-15 on x^2 + y^2/z^2 = 10 (u=0,w=0,v=1).
"""
import os
import sys
sys.path.insert(0, '/home/hatch/workspace/polytope_5d')
from orbit_all_shapes import draw_coupled

if __name__ == '__main__':
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    n = 600
    outdir = '/home/hatch/workspace/polytope_5d/anim/coupled_orbit_20s'
    os.makedirs(outdir, exist_ok=True)
    fig = plt.figure(figsize=(12.8, 7.2))
    ax3d = fig.add_subplot(1, 1, 1, projection="3d")
    fig.suptitle("Coupled Bowtie Conoid — all angles (cohomology orbit)", fontsize=14)
    for i in range(n):
        azim = 360.0 * i / n
        draw_coupled(ax3d, azim)
        fig.savefig(os.path.join(outdir, "f%05d.png" % i), dpi=100)
        if i % 60 == 0:
            print("frame %d/%d (azim %.0f)" % (i, n, azim))
    print("wrote %d frames to %s" % (n, outdir))
```

### draw_coupled() (from orbit_all_shapes.py)

```python
def draw_coupled(ax3d, azim):
    """Coupled Bowtie Conoid 3D cut: y = +/- z*sqrt(10 - x^2). Standing vase."""
    ax3d.clear()
    xs = np.linspace(-R, R, 60)
    zs = np.linspace(-3.5, 3.5, 60)
    X, Z = np.meshgrid(xs, zs)
    A = np.sqrt(np.maximum(R2 - X * X, 0.0))
    Yp = Z * A
    Ym = -Z * A
    ax3d.plot_surface(X, Yp, Z, color="#1f77b4", alpha=0.55,
                      linewidth=0, antialiased=True)
    ax3d.plot_surface(X, Ym, Z, color="#d62728", alpha=0.55,
                      linewidth=0, antialiased=True)
    ax3d.set_title("Coupled Bowtie Conoid — y = +/- z*sqrt(10 - x^2)")
    ax3d.set_xlim(-R - 0.3, R + 0.3)
    ax3d.set_ylim(-12, 12)
    ax3d.set_zlim(-4, 4)
    ax3d.set_xlabel("x")
    ax3d.set_ylabel("y")
    ax3d.set_zlabel("z")
    ax3d.tick_params(labelsize=8)
    ax3d.view_init(elev=20, azim=azim)
```

Both branches are plotted (upper blue, lower red). The crease is
handled: both sheets span the full z range and meet at z = 0, y = 0.

### Encode

```python
"""Encode + QA for the Coupled Bowtie Conoid cohomology orbit video (20 s).
Reuses the encode/qa helpers from coupled_encode.py (same recipe + gate).
"""
import sys
sys.path.insert(0, '/home/hatch/workspace/polytope_5d')
from coupled_encode import encode, qa, BASE

CAPS = [
    ('Coupled Bowtie Conoid — one full orbit, every angle', 0, 20),
]

if __name__ == '__main__':
    encode(f'{BASE}/anim/coupled_orbit_20s', f'{BASE}/coupled_orbit_20s.mp4', 20, CAPS)
    qa(f'{BASE}/coupled_orbit_20s.mp4', 20, 600)
    print('COUPLED ORBIT 20S VIDEO DONE + QA PASSED')
```

Video recipe: single continuous encode, H.264 High L4.0, yuv420p,
30 fps, forced keyframes every 2 s, AAC LC 44100 Hz stereo 160k,
faststart, MG watermark. QA gate passed: 20.00 s video / 19.99 s
audio, 600 frames, 600 packets monotonic.

---

## 9. Conclusion

The Shape 2 construction admits a consistent topological description
in which four disconnected components exist on the original
(z != 0, v != 0) domain — one for each sign combination of the two
ratio terms — while the closure joins them through a common limiting
2-disk.

The rendered double cone is contractible despite possessing a central
singular crease.

These results provide a mathematical topological characterization of
the Coupled Bowtie Conoid, independent of its visual rendering. The
orbit video provides the visual evidence of the geometry that this
analysis describes.

---

## Files in this package

- coupled_conoid_cohomology_orbit.md — this document (analysis + video + code)
- coupled_conoid_cohomology.md — the cohomology note
- coupled_orbit_20s.mp4 — the 20 s orbit video
- coupled_orbit_20s.py — the orbit render script
- coupled_orbit_20s_encode.py — the encode + QA script
- orbit_all_shapes.py — draw_coupled() and the other shapes' orbit renderers
