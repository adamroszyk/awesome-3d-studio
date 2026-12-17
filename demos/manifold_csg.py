"""Build two meshes with manifold3d (the boolean kernel OpenSCAD uses): a level-3 Menger sponge
and the classic OpenSCAD logo CSG (cube - sphere - 3 cylinders). Writes GLBs to ../build."""
import sys, numpy as np, trimesh
from manifold3d import Manifold
out = sys.argv[1] if len(sys.argv) > 1 else "../build"

def menger(level=3):
    sponge = Manifold.cube((1, 1, 1), center=True)
    hole = Manifold.cube((1/3, 1/3, 1.2), center=True)
    holes = []
    for l in range(level):
        s = 3 ** l; step = 1 / s
        for i in range(s):
            for j in range(s):
                x = -0.5 + step * (i + 0.5); y = -0.5 + step * (j + 0.5)
                h = Manifold.cube((step/3, step/3, 1.2), center=True).translate((x, y, 0))
                holes += [h, h.rotate((90, 0, 0)), h.rotate((0, 90, 0))]
    return sponge - Manifold.batch_boolean(holes, 0) if hasattr(Manifold, "batch_boolean") else sponge - sum(holes[1:], holes[0])

def openscad_logo():
    body = Manifold.cube((1, 1, 1), center=True) ^ Manifold.sphere(0.68, 96)
    cyl = Manifold.cylinder(1.4, 0.32, 0.32, 96, center=True)
    return body - cyl - cyl.rotate((90, 0, 0)) - cyl.rotate((0, 90, 0))

def save(m, path):
    mesh = m.to_mesh()
    t = trimesh.Trimesh(mesh.vert_properties[:, :3], mesh.tri_verts)
    t.export(path); print(path, len(t.faces), "tris, watertight:", t.is_watertight)

save(menger(), f"{out}/menger.glb")
save(openscad_logo(), f"{out}/openscad_logo.glb")
