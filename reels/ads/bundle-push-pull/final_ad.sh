#!/bin/bash
# the three versions (hook A primary, B, C) → deliver-v2 (git-ignored), with the summary
set -e; W=/home/user/work/ad1; D=/home/user/nitron/deliver-v2; mkdir -p $D
for v in A B C; do nice -n 5 $W/assemble.sh $v $W/out_$v.mp4; done
cp $W/out_A.mp4 $D/nitron-ad-bundle-A-split-screen-PRIMARY.mp4
cp $W/out_B.mp4 $D/nitron-ad-bundle-B-value-math.mp4
cp $W/out_C.mp4 $D/nitron-ad-bundle-C-wrap-closeup.mp4
cp /home/user/nitron/reels/ads/bundle-push-pull/README.md $D/nitron-ad-bundle-summary.md
ls -la $D | grep ad-bundle
