#!/bin/bash
# Turn upstream demo media (downloaded to $RAW) and our own renders (build/) into uniform 400x300 README GIFs in media/.
# usage: RAW=/path/to/raw scripts/make_gifs.sh
set -e; cd "$(dirname "$0")/.."; RAW=${RAW:?set RAW}; B=build; M=media; mkdir -p $M
FF="ffmpeg -loglevel error -y"
RUN=""; command -v slot >/dev/null && RUN="slot run ffmpeg -- "   # optional local job queue
gif() { # gif <out> <fit: cover|pad> <fps> <input args...>
  out=$1; fit=$2; fps=$3; shift 3
  if [ $fit = cover ]; then v="scale=400:300:force_original_aspect_ratio=increase,crop=400:300"
  else v="scale=400:300:force_original_aspect_ratio=decrease,pad=400:300:(ow-iw)/2:(oh-ih)/2:color=0x0d1117"; fi
  $RUN$FF "$@" -vf "fps=$fps,$v,split[a][b];[a]palettegen=max_colors=128:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle" -loop 0 "$M/$out.gif"
  echo "$out $(du -h $M/$out.gif | cut -f1)"
}
still() { $RUN$FF -i "$2" -vf "scale=800:600:force_original_aspect_ratio=${3:-increase},crop=min(iw\,800):min(ih\,600)" -q:v 3 "$M/$1.jpg"; echo "$1.jpg"; }
# upstream animated media
gif gaussian-splatting cover 10 -ss 4 -t 5 -i $RAW/3dgs.mp4
gif hunyuan3d-2       cover 10 -ss 30.5 -t 5 -i $RAW/hunyuan2.mp4
gif nerfstudio        cover 8 -t 4.5 -i $RAW/nerfstudio.gif
gif triposr           cover 10 -i $RAW/triposr.gif
gif gsplat            cover 10 -ss 9.3 -t 4.5 -i $RAW/gsplat.mp4
gif liveportrait      pad   12 -i $RAW/liveportrait.gif
gif open3d            cover 10 -t 5 -i $RAW/open3dml.gif
gif instantmesh       cover 12 -i $RAW/instantmesh.mp4
# upstream stills (no animated demo upstream)
still blender-mcp $RAW/blendermcp.png decrease; still freecad $RAW/freecad.jpg; still cadquery $RAW/cadquery.png
still trellis $RAW/trellis.png; still supersplat $RAW/supersplat.png
# our renders (demos/)
gif manifold   cover 12 -framerate 12 -i $B/tt_menger/f_%04d.png
gif openscad   cover 12 -framerate 12 -i $B/tt_openscad/f_%04d.png
gif trimesh    cover 12 -framerate 12 -i $B/slices/%03d.png
gif threejs    cover 12 -framerate 12 -i $B/cap_threejs/%03d.png
gif model-viewer cover 12 -framerate 12 -i $B/cap_mv/%03d.png
gif lygia      cover 12 -framerate 12 -i $B/cap_lygia/%03d.png
# MeshLab: one turntable whose mesh steps down LOD0 (81k tris) -> LOD3 (300 tris) every 9 frames, labelled
mkdir -p $B/lods; lab=("81,920 tris" "8,000 tris" "1,500 tris" "300 tris")
for i in $(seq 0 35); do l=$((i/9)); f=$(printf %04d $((i+1)))
  $FF -i $B/tt_lod$l/f_$f.png -vf "drawtext=fontfile=/System/Library/Fonts/Menlo.ttc:text='pymeshlab quadric decimation  ${lab[$l]}':x=12:y=12:fontsize=15:fontcolor=0xc9d1d9" $B/lods/$(printf %03d $i).png; done
gif meshlab cover 12 -framerate 12 -i $B/lods/%03d.png
# Hero: 5x4 animated mosaic of all 20 previews in list order (4 s loop)
order="blender-mcp.jpg freecad.jpg openscad.gif cadquery.jpg manifold.gif gaussian-splatting.gif hunyuan3d-2.gif trellis.jpg nerfstudio.gif triposr.gif threejs.gif supersplat.jpg model-viewer.gif gsplat.gif lygia.gif liveportrait.gif open3d.gif meshlab.gif instantmesh.gif trimesh.gif"
args=(); fl=""; i=0; layout=""
for f in $order; do
  if [[ $f == *.jpg ]]; then args+=(-loop 1 -t 4 -i $M/$f); else args+=(-stream_loop -1 -t 4 -i $M/$f); fi
  fl+="[$i:v]fps=10,scale=192:144:force_original_aspect_ratio=increase,crop=192:144,setsar=1,pad=196:148:2:2:color=0x0d1117[v$i];"
  x=$(( (i % 5) * 196 )); y=$(( (i / 5) * 148 )); layout+="${x}_${y}|"; i=$((i+1))
done
ins=$(for j in $(seq 0 19); do printf "[v$j]"; done)
$RUN$FF "${args[@]}" -filter_complex "${fl}${ins}xstack=inputs=20:layout=${layout%|},split[a][b];[a]palettegen=max_colors=192:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle" -t 4 -loop 0 $M/hero.gif
echo "hero $(du -h $M/hero.gif | cut -f1)"
