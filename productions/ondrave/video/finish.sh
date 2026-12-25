#!/bin/bash
# Finish a take: Mateo's shot reversed (zip goes UP, slowed 2x to meet its sound), exact vector end card, louder mix.
cd "$(dirname "$0")"; IN=take1/take1-480p.mp4
ffmpeg -v error -y -i $IN -loop 1 -framerate 24 -t 4.0417 -i ../brand/end-card-16x9.png -filter_complex "
[0:v]split=3[a][b][c];
[a]trim=0:6,setpts=PTS-STARTPTS[v1];
[b]trim=7.5:9,setpts=PTS-STARTPTS,reverse,minterpolate=fps=48:mi_mode=mci,setpts=2*PTS,fps=24,tpad=stop_mode=clone:stop_duration=1,trim=0:3,setpts=PTS-STARTPTS[v2];
[c]trim=9:41,setpts=PTS-STARTPTS[v3];
[1:v]scale=854:480:flags=lanczos,format=yuv420p,setsar=1[v4];
[v1]setsar=1[w1];[v2]setsar=1[w2];[v3]setsar=1[w3];
[w1][w2][w3][v4]concat=n=4:v=1,format=yuv420p[v];
[0:a]volume=9dB,alimiter=limit=0.84:level=false,afade=t=out:st=44.7:d=0.34[a1]" \
 -map "[v]" -map "[a1]" -r 24 -c:v libx264 -crf 15 -preset slow -c:a aac -b:a 256k -movflags +faststart ondrave-45s-480p.mp4
