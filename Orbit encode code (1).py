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
