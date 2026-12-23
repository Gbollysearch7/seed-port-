#!/bin/bash
# finish.sh <OPEN-30> <seconds>: lays the master song over the raw clip
cd "$(dirname "$0")/video/$1" || exit 1
ffmpeg -v error -y -i raw-480p.mp4 -i ../../../../output/portfolio-songs/8-country-daddys-truck.mp3 -map 0:v -map 1:a -t $2 -c:v copy -c:a aac -b:a 192k -af "afade=t=out:st=$(echo "$2-0.4"|bc):d=0.4" -movflags +faststart daddys-truck-first$2.mp4
