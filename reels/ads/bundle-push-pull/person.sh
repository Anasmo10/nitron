#!/bin/bash
# one clip: matte (raw space) → relight (key + lilac rim from behind, suits the purple glow) → cooler, cleaner colour → cc/<clip>
set -eo pipefail; cd /home/user/work/ad1; N=$1; K0=$2; K1=$3; K=/home/user/nitron/nitron-kit
python3 matte_ad.py $N $K0 $K1 | tail -1
python3 $K/relight.py persons/$N lit/$N --no-rim | tail -1
python3 $K/cleancool.py lit/$N cc/$N --level A | tail -1
echo "person $N $K0-$K1 done $(date +%T)"
