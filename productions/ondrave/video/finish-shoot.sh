#!/bin/bash
# Film 3 final: 16-20s replaced by patch1, phone part de-hazed with light sensor noise, vector end card, louder mix.
cd "$(dirname "$0")"
P="curves=all='0/0 0.12/0.07 0.5/0.5 0.85/0.89 1/1',unsharp=5:5:0.7:5:5:0,noise=alls=5:allf=t,setsar=1"
ffmpeg -v error -y -i shoot1/shoot1-480p.mp4 -i patch1/patch1-480p.mp4 -loop 1 -framerate 24 -t 3.5417 -i ../brand/end-card-16x9.png -filter_complex "
[0:v]split=3[a][b][c];
[a]trim=end_frame=384,setpts=PTS-STARTPTS,$P[v1];
[1:v]trim=end_frame=96,setpts=PTS-STARTPTS,$P[v2];
[b]trim=start_frame=480:end_frame=672,setpts=PTS-STARTPTS,$P[v3];
[c]trim=start_frame=672:end_frame=756,setpts=PTS-STARTPTS,setsar=1[v4];
[2:v]scale=854:480:flags=lanczos,format=yuv420p,setsar=1[v5];
[v1][v2][v3][v4][v5]concat=n=5:v=1,format=yuv420p[v];
[0:a]volume=9dB,alimiter=limit=0.84:level=false,afade=t=out:st=34.75:d=0.29[a1]" \
 -map "[v]" -map "[a1]" -r 24 -c:v libx264 -crf 15 -preset medium -c:a aac -b:a 256k -movflags +faststart ondrave-court-shoot-35s-480p.mp4
