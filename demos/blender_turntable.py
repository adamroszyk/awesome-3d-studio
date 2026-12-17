"""Blender (bpy): import a mesh, give it a material, light it and render a 36-frame turntable.
Run: blender -b -P blender_turntable.py -- in.glb out_dir [hex_color] [smooth|flat|wire]"""
import bpy, sys, math, os
argv = sys.argv[sys.argv.index("--") + 1:]
src, out = argv[0], argv[1]; color = argv[2] if len(argv) > 2 else "e8a33d"; mode = argv[3] if len(argv) > 3 else "smooth"; wire = mode == "wire"
bpy.ops.wm.read_factory_settings(use_empty=True)
if src.endswith(".ply"): bpy.ops.wm.ply_import(filepath=src)
else: bpy.ops.import_scene.gltf(filepath=src)
obj = [o for o in bpy.context.scene.objects if o.type == "MESH"][0]
bpy.context.view_layer.objects.active = obj; obj.select_set(True)
bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS"); obj.location = (0, 0, 0)
s = 1.25 / max(obj.dimensions); obj.scale = (s, s, s)
bpy.ops.object.shade_smooth() if mode == "smooth" else bpy.ops.object.shade_flat()
mat = bpy.data.materials.new("m"); mat.use_nodes = True
b = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
rgb = tuple(int(color[i:i+2], 16) / 255 for i in (0, 2, 4))
b.inputs["Base Color"].default_value = (*[c ** 2.2 for c in rgb], 1)
b.inputs["Metallic"].default_value = 0.6; b.inputs["Roughness"].default_value = 0.3
obj.data.materials.clear(); obj.data.materials.append(mat)
if wire:
    w = obj.modifiers.new("w", "WIREFRAME"); w.thickness = 0.006 / s; w.use_replace = False
    w.material_offset = 1; wm = bpy.data.materials.new("w"); wm.use_nodes = True
    next(n for n in wm.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"].default_value = (0.02, 0.02, 0.03, 1)
    obj.data.materials.append(wm)
pivot = bpy.data.objects.new("pivot", None); bpy.context.scene.collection.objects.link(pivot)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); bpy.context.scene.collection.objects.link(cam)
cam.location = (0, -3.4, 1.5); cam.data.lens = 50; cam.parent = pivot
t = cam.constraints.new("TRACK_TO"); t.target = pivot; bpy.context.scene.camera = cam
for name, loc, e in (("key", (3, -3, 4), 900), ("rim", (-3, 3, 3), 600), ("fill", (-4, -2, 1), 200)):
    L = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA")); L.data.energy = e; L.data.size = 3
    L.location = loc; c = L.constraints.new("TRACK_TO"); c.target = pivot; bpy.context.scene.collection.objects.link(L)
w = bpy.data.worlds.new("w"); w.use_nodes = True; bpy.context.scene.world = w
bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND"); bg.inputs[0].default_value = (0.012, 0.014, 0.02, 1)
sc = bpy.context.scene
try: sc.render.engine = "BLENDER_EEVEE_NEXT"
except TypeError:
    try: sc.render.engine = "BLENDER_EEVEE"
    except TypeError as e: print(e)
sc.render.resolution_x, sc.render.resolution_y = 480, 360; sc.render.film_transparent = False
sc.frame_start, sc.frame_end = 1, 36
pivot.rotation_euler = (0, 0, 0); pivot.keyframe_insert("rotation_euler", frame=1)
pivot.rotation_euler = (0, 0, math.radians(350)); pivot.keyframe_insert("rotation_euler", frame=36)
for fc in (pivot.animation_data.action.fcurves if hasattr(pivot.animation_data.action, "fcurves") else []):
    for k in fc.keyframe_points: k.interpolation = "LINEAR"
sc.render.filepath = os.path.join(out, "f_"); bpy.ops.render.render(animation=True)
