#!/bin/bash
# v2 natural edit: the last two clips' cut-out → the opening frames → the finished video
cd /home/user/work/ad1
until grep -q "ML DONE" ml2.log; do sleep 15; done
./person.sh IMG_7811 3 122 && ./person.sh IMG_7812 16 79 && nice -n 5 python3 base_nat.py 0 175 && \
python3 qa_matte.py IMG_7811 sh/qa7811.jpg 10 50 100 && python3 qa_matte.py IMG_7812 sh/qa7812.jpg 25 50 75 && \
./assemble_nat.sh /home/user/work/ad1/out_nat.mp4
echo "CHAIN2 DONE $(date +%T)"
