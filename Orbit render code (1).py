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
