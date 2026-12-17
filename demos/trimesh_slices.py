"""trimesh: slice a mesh into horizontal cross-sections (what a 3D printer slicer does)
and animate the layers building up. Writes frames to ../build/slices/."""
import sys, os, numpy as np, trimesh, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
src = sys.argv[1] if len(sys.argv) > 1 else "../build/openscad_logo.glb"
out = (sys.argv[2] if len(sys.argv) > 2 else "../build") + "/slices"; os.makedirs(out, exist_ok=True)
m = trimesh.load(src, force="mesh")
z0, z1 = m.bounds[:, 2]; heights = np.linspace(z0 + 1e-3, z1 - 1e-3, 48)
secs = [m.section(plane_origin=[0, 0, h], plane_normal=[0, 0, 1]) for h in heights]
for k in range(len(heights)):
    fig = plt.figure(figsize=(4.8, 3.6), dpi=100, facecolor="#0d1117")
    ax = fig.add_subplot(projection="3d", facecolor="#0d1117"); ax.set_axis_off()
    for j in range(k + 1):
        if secs[j] is None: continue
        for poly in secs[j].discrete:
            c = "#ffb347" if j == k else plt.cm.cool(j / len(heights))
            ax.plot(poly[:, 0], poly[:, 1], poly[:, 2], color=c, lw=2.2 if j == k else 0.9)
    ax.set_xlim(-.6, .6); ax.set_ylim(-.6, .6); ax.set_zlim(z0, z1); ax.view_init(28, 40 + k * 2)
    ax.text2D(0.03, 0.93, f"trimesh.section  z={heights[k]:+.2f}", transform=ax.transAxes, color="#c9d1d9", family="monospace", fontsize=9)
    fig.subplots_adjust(0, 0, 1, 1)
    fig.savefig(f"{out}/{k:03d}.png", facecolor=fig.get_facecolor()); plt.close(fig)
print("frames", len(heights))
