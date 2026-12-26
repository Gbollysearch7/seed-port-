#!/bin/bash
# 1080p court shoot: upscaler output blended with the original (hides its blocking and contrast shift), upscale weighted higher on the group walk, vector card, original sound.
cd "$(dirname "$0")"; A=ondrave-court-shoot-35s-480p.mp4; B=upscale1/ondrave-court-shoot-35s-480p-up-1080p.mp4
ffmpeg -v error -y -i $A -i $B -loop 1 -framerate 24 -t 3.5417 -i ../brand/end-card-16x9.png -filter_complex "
[0:v]trim=end_frame=756,setpts=PTS-STARTPTS,scale=1920:1080:flags=lanczos,format=yuv420p,setsar=1,split[a1][a2];
[1:v]trim=end_frame=756,setpts=PTS-STARTPTS,scale=1920:1080,format=yuv420p,setsar=1,deblock=filter=strong:block=8,split[b1][b2];
[a1]trim=end_frame=672,setpts=PTS-STARTPTS[a1t];[b1]trim=end_frame=672,setpts=PTS-STARTPTS[b1t];
[a2]trim=start_frame=672,setpts=PTS-STARTPTS[a2t];[b2]trim=start_frame=672,setpts=PTS-STARTPTS[b2t];
[a1t][b1t]blend=all_expr='A*0.6+B*0.4',noise=c0s=4:c0f=t[v1];
[a2t][b2t]blend=all_expr='A*0.3+B*0.7',noise=c0s=2:c0f=t[v2];
[2:v]scale=1920:1080:flags=lanczos,format=yuv420p,setsar=1[v3];
[v1][v2][v3]concat=n=3:v=1,format=yuv420p[v]" -map "[v]" -map 0:a -r 24 -c:v libx264 -crf 25 -preset veryfast -c:a copy -movflags +faststart ondrave-court-shoot-35s-1080p.mp4
