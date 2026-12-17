"""pymeshlab (MeshLab's Python API): make a noisy 'asteroid', then smooth it and
quadric-decimate it into 4 levels of detail. Writes lod{0..3}.ply to ../build."""
import sys, numpy as np, trimesh, pymeshlab
out = sys.argv[1] if len(sys.argv) > 1 else "../build"
rng = np.random.default_rng(7)
s = trimesh.creation.icosphere(6)
n = s.vertex_normals
bump = sum(np.sin(s.vertices @ rng.normal(size=3) * f + rng.uniform(0, 6)) / f for f in (2, 4, 8, 16))
s.vertices += n * (0.18 * bump[:, None]) + n * rng.normal(0, 0.01, (len(n), 1))
ms = pymeshlab.MeshSet(); ms.add_mesh(pymeshlab.Mesh(s.vertices, s.faces))
ms.save_current_mesh(f"{out}/lod0.ply")
for i, target in enumerate((8000, 1500, 300), 1):
    ms.meshing_decimation_quadric_edge_collapse(targetfacenum=target, preservenormal=True)
    ms.save_current_mesh(f"{out}/lod{i}.ply"); print("lod", i, ms.current_mesh().face_number())
