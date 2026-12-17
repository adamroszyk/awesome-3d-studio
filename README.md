<div align="center">

# Awesome 3D Studio

**20 open-source repos that turn an AI coding agent (Claude Code, Codex, Cursor…) into a 3D studio:**
Blender, CAD, Gaussian splatting, image-to-3D, web 3D and digital humans.

<img src="media/hero.gif" width="100%" alt="Animated grid of all 20 projects">

<sub>Stars are live badges. Every preview links to its repo. Previews marked with a script were rendered by the demos in this repo.</sub>

</div>

## ⚡ Start with 3

| | Why | One command |
|---|---|---|
| **[Blender MCP](https://github.com/ahujasid/mcp-for-blender)** | Your agent gets hands inside Blender | `claude mcp add blender uvx mcp-for-blender` |
| **[Three.js](https://github.com/mrdoob/three.js)** | Anything 3D in one HTML file | `npm install three` |
| **[TRELLIS](https://github.com/microsoft/TRELLIS)** | Image or text to mesh / splat | see [setup](#-ai-textimage-to-3d--gaussian-splatting) |

Paste this into your agent:

```text
Read https://github.com/adamroszyk/awesome-3d-studio. For the 3D thing I want to build,
pick the fewest repos from this list that cover it, install only those, and show me a
render or a running page before you go further.
```

**Contents:** [Modeling & CAD](#-3d-modeling-sculpting--cad) · [AI-to-3D & Splatting](#-ai-textimage-to-3d--gaussian-splatting) · [Web 3D & Shaders](#-webglwebgpu-3d-worlds--shaders) · [Humans, Meshes & Pipelines](#-digital-humans-meshes--3d-pipelines) · [Demos in this repo](#-demos-in-this-repo)


## 🧱 3D modeling, sculpting & CAD

Let an agent drive real modelers: Blender over MCP, parametric CAD in Python, code-first solids and a watertight boolean kernel.

<table>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/ahujasid/mcp-for-blender"><img src="media/blender-mcp.jpg" width="100%" alt="Blender MCP preview"></a><br><sub><i>Codex driving Blender through MCP (upstream screenshot)</i></sub>

**01 · [Blender MCP](https://github.com/ahujasid/mcp-for-blender)** <sub>`blender`</sub> <img src="https://img.shields.io/github/stars/ahujasid/mcp-for-blender?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

MCP server + Blender add-on: your coding agent models, lights, imports assets and renders inside a live Blender.

```bash
claude mcp add blender uvx mcp-for-blender   # or: codex mcp add blender -- uvx mcp-for-blender
uvx mcp-for-blender install-addon
```

</td>
<td width="50%" valign="top">

<a href="https://github.com/FreeCAD/FreeCAD"><img src="media/freecad.jpg" width="100%" alt="FreeCAD preview"></a>

**02 · [FreeCAD](https://github.com/FreeCAD/FreeCAD)** <sub>`cad`</sub> <img src="https://img.shields.io/github/stars/FreeCAD/FreeCAD?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

Full parametric 3D CAD modeler, scriptable end to end in Python (Part, PartDesign, Sketcher, FEM).

```bash
brew install --cask freecad
freecadcmd -c "import Part; Part.show(Part.makeBox(10,10,10))"
```

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/openscad/openscad"><img src="media/openscad.gif" width="100%" alt="OpenSCAD preview"></a><br><sub><i>The OpenSCAD logo CSG (cube ∩ sphere − 3 cylinders), built with its manifold kernel by <a href="demos/manifold_csg.py">demos/manifold_csg.py</a>, rendered in Blender</i></sub>

**03 · [OpenSCAD](https://github.com/openscad/openscad)** <sub>`code cad`</sub> <img src="https://img.shields.io/github/stars/openscad/openscad?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

The programmer's solid CAD: describe parts in code, export STL/3MF for 3D printing.

```bash
echo 'difference(){ intersection(){ cube(1,center=true); sphere(.68,$fn=96);} for(r=[[0,0,0],[90,0,0],[0,90,0]]) rotate(r) cylinder(h=1.4,r=.32,center=true,$fn=96);}' > logo.scad
openscad -o logo.stl logo.scad
```

</td>
<td width="50%" valign="top">

<a href="https://github.com/CadQuery/cadquery"><img src="media/cadquery.jpg" width="100%" alt="CadQuery preview"></a><br><sub><i>CQ-editor (upstream screenshot)</i></sub>

**04 · [CadQuery](https://github.com/CadQuery/cadquery)** <sub>`py cad`</sub> <img src="https://img.shields.io/github/stars/CadQuery/cadquery?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

Clean, fluent Python API on OpenCascade for precise mechanical parts, STEP and STL out.

```bash
pip install cadquery
python -c "import cadquery as cq; cq.exporters.export(cq.Workplane().box(20,20,5).faces('>Z').hole(6), 'plate.step')"
```

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/elalish/manifold"><img src="media/manifold.gif" width="100%" alt="Manifold preview"></a><br><sub><i>Level-3 Menger sponge from 1,000+ boolean cuts, <a href="demos/manifold_csg.py">demos/manifold_csg.py</a></i></sub>

**05 · [Manifold](https://github.com/elalish/manifold)** <sub>`mesh`</sub> <img src="https://img.shields.io/github/stars/elalish/manifold?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

Fast, guaranteed-watertight mesh booleans. The geometry kernel behind OpenSCAD's new backend, three.js and Blender add-ons.

```bash
pip install manifold3d
python demos/manifold_csg.py build
```

</td>
<td width="50%"></td>
</tr>
</table>


## 🪄 AI text/image-to-3D & Gaussian Splatting

Photos or a prompt in, meshes and splats out.

<table>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/graphdeco-inria/gaussian-splatting"><img src="media/gaussian-splatting.gif" width="100%" alt="3D Gaussian Splatting preview"></a>

**06 · [3D Gaussian Splatting](https://github.com/graphdeco-inria/gaussian-splatting)** <sub>`splat`</sub> <img src="https://img.shields.io/github/stars/graphdeco-inria/gaussian-splatting?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

The original real-time radiance-field method: photoreal scenes from a set of photos, rendered at 100+ fps.

```bash
git clone --recursive https://github.com/graphdeco-inria/gaussian-splatting && cd gaussian-splatting
python train.py -s <colmap_dataset>
```

</td>
<td width="50%" valign="top">

<a href="https://github.com/Tencent-Hunyuan/Hunyuan3D-2"><img src="media/hunyuan3d-2.gif" width="100%" alt="Hunyuan3D-2 preview"></a>

**07 · [Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2)** <sub>`gen 3d`</sub> <img src="https://img.shields.io/github/stars/Tencent-Hunyuan/Hunyuan3D-2?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

High-res textured 3D assets from one image (shape DiT + paint model; Turbo and mini variants run on smaller GPUs).

```bash
git clone https://github.com/Tencent-Hunyuan/Hunyuan3D-2 && cd Hunyuan3D-2
pip install -r requirements.txt && pip install -e . && python minimal_demo.py
```

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/microsoft/TRELLIS"><img src="media/trellis.jpg" width="100%" alt="TRELLIS preview"></a><br><sub><i>upstream teaser</i></sub>

**08 · [TRELLIS](https://github.com/microsoft/TRELLIS)** <sub>`3d ai`</sub> <img src="https://img.shields.io/github/stars/microsoft/TRELLIS?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

Microsoft's structured 3D latents: one image or prompt to mesh, radiance field or Gaussians.

```bash
git clone --recurse-submodules https://github.com/microsoft/TRELLIS && cd TRELLIS
. ./setup.sh --new-env --basic --xformers --flash-attn --diffoctreerast --spconv --mipgaussian --kaolin --nvdiffrast
```

</td>
<td width="50%" valign="top">

<a href="https://github.com/nerfstudio-project/nerfstudio"><img src="media/nerfstudio.gif" width="100%" alt="nerfstudio preview"></a>

**09 · [nerfstudio](https://github.com/nerfstudio-project/nerfstudio)** <sub>`neural`</sub> <img src="https://img.shields.io/github/stars/nerfstudio-project/nerfstudio?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

Modular studio for NeRFs and splats: data processing, training (nerfacto, splatfacto), a web viewer and exports.

```bash
pip install nerfstudio
ns-process-data video --data walk.mp4 --output-dir data/walk && ns-train splatfacto --data data/walk
```

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/VAST-AI-Research/TripoSR"><img src="media/triposr.gif" width="100%" alt="TripoSR preview"></a>

**10 · [TripoSR](https://github.com/VAST-AI-Research/TripoSR)** <sub>`img→3d`</sub> <img src="https://img.shields.io/github/stars/VAST-AI-Research/TripoSR?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

Single image to 3D mesh in under a second on a decent GPU.

```bash
git clone https://github.com/VAST-AI-Research/TripoSR && cd TripoSR && pip install -r requirements.txt
python run.py examples/chair.png --output-dir output/
```

</td>
<td width="50%"></td>
</tr>
</table>


## 🌐 WebGL/WebGPU 3D worlds & shaders

Ship 3D to any browser, from one HTML file to a splat editor.

<table>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/mrdoob/three.js"><img src="media/threejs.gif" width="100%" alt="Three.js preview"></a><br><sub><i>180 instanced physical-material knots, <a href="demos/web/threejs.html">demos/web/threejs.html</a></i></sub>

**11 · [Three.js](https://github.com/mrdoob/three.js)** <sub>`webgl`</sub> <img src="https://img.shields.io/github/stars/mrdoob/three.js?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

The JavaScript 3D library: scenes, PBR, post-processing, WebGL and WebGPU renderers, all in one HTML file if you like.

```bash
npm install three
```

</td>
<td width="50%" valign="top">

<a href="https://github.com/playcanvas/supersplat"><img src="media/supersplat.jpg" width="100%" alt="SuperSplat preview"></a><br><sub><i>upstream screenshot</i></sub>

**12 · [SuperSplat](https://github.com/playcanvas/supersplat)** <sub>`editor`</sub> <img src="https://img.shields.io/github/stars/playcanvas/supersplat?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

Browser editor for Gaussian splats: crop, clean, transform, compress and publish.

```bash
open https://superspl.at/editor   # or: npm install && npm run develop
```

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/google/model-viewer"><img src="media/model-viewer.gif" width="100%" alt="model-viewer preview"></a><br><sub><i>One &lt;model-viewer&gt; tag, <a href="demos/web/model-viewer.html">demos/web/model-viewer.html</a></i></sub>

**13 · [model-viewer](https://github.com/google/model-viewer)** <sub>`web/ar`</sub> <img src="https://img.shields.io/github/stars/google/model-viewer?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

Drop-in web component for interactive glTF/GLB with AR on iOS and Android.

```bash
<script type="module" src="https://unpkg.com/@google/model-viewer/dist/model-viewer.min.js"></script>
<model-viewer src="model.glb" camera-controls auto-rotate ar></model-viewer>
```

</td>
<td width="50%" valign="top">

<a href="https://github.com/nerfstudio-project/gsplat"><img src="media/gsplat.gif" width="100%" alt="gsplat preview"></a>

**14 · [gsplat](https://github.com/nerfstudio-project/gsplat)** <sub>`cuda`</sub> <img src="https://img.shields.io/github/stars/nerfstudio-project/gsplat?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

CUDA-accelerated Gaussian splatting rasterizer with a clean PyTorch API; faster and lighter than the reference code.

```bash
pip install gsplat
```

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/patriciogonzalezvivo/lygia"><img src="media/lygia.gif" width="100%" alt="Lygia preview"></a><br><sub><i>fbm + palette + hexSDF from LYGIA, <a href="demos/web/lygia.html">demos/web/lygia.html</a></i></sub>

**15 · [Lygia](https://github.com/patriciogonzalezvivo/lygia)** <sub>`shaders`</sub> <img src="https://img.shields.io/github/stars/patriciogonzalezvivo/lygia?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

Granular shader library (GLSL, HLSL, Metal, WGSL, CUDA): noise, SDFs, lighting, color, include only what you use.

```bash
#include "lygia/generative/fbm.glsl"   // resolve in the browser with https://lygia.xyz/resolve.esm.js
```

</td>
<td width="50%"></td>
</tr>
</table>


## 🧑‍🎤 Digital humans, meshes & 3D pipelines

Animate faces, process point clouds, repair and convert meshes.

<table>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/KlingAIResearch/LivePortrait"><img src="media/liveportrait.gif" width="100%" alt="LivePortrait preview"></a>

**16 · [LivePortrait](https://github.com/KlingAIResearch/LivePortrait)** <sub>`humans`</sub> <img src="https://img.shields.io/github/stars/KlingAIResearch/LivePortrait?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

Drive a portrait (people, animals) with a reference video: controllable expressions, retargeting, stitching. Runs on Apple Silicon too.

```bash
git clone https://github.com/KlingAIResearch/LivePortrait && cd LivePortrait && pip install -r requirements.txt
PYTORCH_ENABLE_MPS_FALLBACK=1 python inference.py
```

</td>
<td width="50%" valign="top">

<a href="https://github.com/isl-org/Open3D"><img src="media/open3d.gif" width="100%" alt="Open3D preview"></a><br><sub><i>Open3D-ML visualizer (upstream)</i></sub>

**17 · [Open3D](https://github.com/isl-org/Open3D)** <sub>`points`</sub> <img src="https://img.shields.io/github/stars/isl-org/Open3D?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

Point clouds, RGB-D, registration, reconstruction and a visualizer, in Python and C++.

```bash
pip install open3d
python -c "import open3d as o3d; o3d.visualization.draw([o3d.geometry.TriangleMesh.create_torus()])"
```

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/cnr-isti-vclab/meshlab"><img src="media/meshlab.gif" width="100%" alt="MeshLab preview"></a><br><sub><i>81,920 → 300 triangles with pymeshlab, <a href="demos/meshlab_simplify.py">demos/meshlab_simplify.py</a></i></sub>

**18 · [MeshLab](https://github.com/cnr-isti-vclab/meshlab)** <sub>`repair`</sub> <img src="https://img.shields.io/github/stars/cnr-isti-vclab/meshlab?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

The mesh processing workbench: clean, repair, remesh, decimate, reconstruct. Fully scriptable through pymeshlab.

```bash
pip install pymeshlab
python demos/meshlab_simplify.py build
```

</td>
<td width="50%" valign="top">

<a href="https://github.com/TencentARC/InstantMesh"><img src="media/instantmesh.gif" width="100%" alt="InstantMesh preview"></a>

**19 · [InstantMesh](https://github.com/TencentARC/InstantMesh)** <sub>`recon`</sub> <img src="https://img.shields.io/github/stars/TencentARC/InstantMesh?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

One image to multi-view images to a textured mesh in about 10 seconds.

```bash
git clone https://github.com/TencentARC/InstantMesh && cd InstantMesh && pip install -r requirements.txt
python run.py configs/instant-mesh-large.yaml examples/hatsune_miku.png --save_video
```

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/mikedh/trimesh"><img src="media/trimesh.gif" width="100%" alt="trimesh preview"></a><br><sub><i>Slicing a mesh into print layers, <a href="demos/trimesh_slices.py">demos/trimesh_slices.py</a></i></sub>

**20 · [trimesh](https://github.com/mikedh/trimesh)** <sub>`stl/glb`</sub> <img src="https://img.shields.io/github/stars/mikedh/trimesh?style=flat&logo=github&label=%E2%98%85&color=0d1117" height="16" alt="stars">

Pure-Python toolkit to load, inspect, repair, slice, voxelize and export STL / OBJ / GLB / 3MF.

```bash
pip install trimesh
python -c "import trimesh; m = trimesh.load('part.stl'); print(m.is_watertight, m.volume); m.export('part.glb')"
```

</td>
<td width="50%"></td>
</tr>
</table>


## 🎬 Demos in this repo

The animated previews for Manifold, OpenSCAD, MeshLab, trimesh, Three.js, model-viewer and Lygia were made with the tools themselves. Everything is reproducible on a Mac or Linux box, no GPU needed:

```bash
python -m venv .venv && .venv/bin/pip install trimesh manifold3d pymeshlab matplotlib networkx shapely
.venv/bin/python demos/manifold_csg.py build        # Menger sponge + OpenSCAD logo via manifold booleans -> GLB
.venv/bin/python demos/meshlab_simplify.py build    # asteroid -> 4 LODs with pymeshlab quadric decimation
.venv/bin/python demos/trimesh_slices.py build/openscad_logo.glb build   # printer-style layer slices
blender -b -P demos/blender_turntable.py -- build/menger.glb build/tt_menger 7fd3ff flat   # Blender turntable
demos/capture_web.sh threejs.html build/cap_threejs 40 0 0.09                              # headless-Chrome frames
RAW=/path/to/upstream/media scripts/make_gifs.sh   # all frames -> 400x300 GIFs in media/
```

Open `demos/web/*.html` in a browser to see the three.js, model-viewer and Lygia demos live.

## Credits

- List idea: [this post by 0xg4tsby on X](https://x.com/0xg4tsby/status/2131856636486504915). Repos, links and star counts were checked against the GitHub API on 2026-12-17.
- Previews not marked as made by a demo here come from each project's own README or site, and belong to their authors under those projects' licenses. Open an issue if you'd like yours changed.
- The Astronaut model in the model-viewer demo is from [modelviewer.dev](https://modelviewer.dev) shared assets.

Code in `demos/` and `scripts/` is MIT. PRs with more great open-source 3D repos are welcome: add an entry to `repos.json`, then run `python scripts/build_readme.py`.
