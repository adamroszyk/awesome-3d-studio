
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
