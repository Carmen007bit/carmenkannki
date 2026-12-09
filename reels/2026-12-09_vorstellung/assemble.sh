#!/bin/bash
# Baut das Reel aus Clips + gerenderten Frames. Aufruf aus dem reel-Ordner.
set -e
mkdir -p seg
ENC="-c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 30"
clipseg () { # $1 clip  $2 overlay-dir  $3 dauer  $4 out
  ffmpeg -v error -y -i "$1" -framerate 30 -i "$2/%04d.png" -filter_complex \
   "[0:v]scale=1080:1920:flags=lanczos,fps=30,trim=0:$3,setpts=PTS-STARTPTS[b];[b][1:v]overlay=0:0:shortest=1[v]" \
   -map "[v]" $ENC -t $3 "$4"
}
gfxseg () { # $1 frames-dir $2 out
  ffmpeg -v error -y -framerate 30 -i "$1/%04d.png" $ENC "$2"
}
[ "$1" != "skipA" ] && clipseg clips/clipA.mp4 f_hook 3.5 seg/1.mp4
gfxseg f_setup seg/2.mp4
[ -f clips/clipB.mp4 ] && clipseg clips/clipB.mp4 f_broll 4.5 seg/3.mp4
[ -d f_proof ] && gfxseg f_proof seg/4.mp4
gfxseg f_ende seg/5.mp4
ls seg
