#!/bin/bash
# Nitron bundle ad v3: full frames (comp_v3<V>/: picture + liquid glass graphics, rendered by ov/render_v3.js) + voice + music/effects bed
# → −14 LUFS / −1.5 dBTP → H.264 1080×1920 30 fps, AAC 48 kHz 192 kb/s, faststart.   usage: assemble_v3.sh <V> <out.mp4> [frames dir]
set -eo pipefail; V=$1; OUT=$2; W=/home/user/work/ad1; FR=${3:-$W/comp_v3$V}; T=$W/comp/v3$V; rm -rf $T; mkdir -p $T
DUR=23.767
ffmpeg -v error -y -i $W/snd2/voice.wav -i $W/snd3/sfx.wav -filter_complex "[0:a]aresample=48000,pan=stereo|c0=c0|c1=c0[v];[1:a]aresample=48000[b];[v][b]amix=inputs=2:duration=longest:normalize=0,atrim=0:$DUR,afade=t=out:st=$(python3 -c "print($DUR-0.5)"):d=0.5" -ar 48000 $T/mix.wav
J=$(ffmpeg -hide_banner -nostats -i $T/mix.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | python3 -c "import sys,json,re;s=sys.stdin.read();print(json.dumps(json.loads(re.findall(r'\{[^{}]*\}',s)[-1])))")
read II TP LRA TH < <(python3 -c "import json;d=json.loads('$J');print(d['input_i'],d['input_tp'],d['input_lra'],d['input_thresh'])")
ffmpeg -v error -y -i $T/mix.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$II:measured_TP=$TP:measured_LRA=$LRA:measured_thresh=$TH:linear=true" -ar 48000 $T/mix_norm.wav
ffmpeg -v error -y -framerate 30 -i $FR/%05d.jpg -i $T/mix_norm.wav \
  -filter_complex "[0:v]noise=alls=3:allf=t,format=yuv420p[v]" -map "[v]" -map 1:a \
  -c:v libx264 -profile:v high -level 4.1 -preset slow -crf 17 -maxrate 10M -bufsize 20M -pix_fmt yuv420p \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 30 -c:a aac -b:a 192k -ar 48000 -t $DUR -movflags +faststart $OUT
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames:format=duration -of csv=p=0 $OUT | tr '\n' ' '; echo
ffmpeg -hide_banner -nostats -i $OUT -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" | tr -s ' ' | tr '\n' ' '; echo
