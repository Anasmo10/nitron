#!/bin/bash
cd /home/user/work/ad1
nice -n 5 python3 base_nat.py 481 712 && ./assemble_nat.sh N /home/user/work/ad1/out_nat_N.mp4 && cp out_nat_N.mp4 /home/user/nitron/deliver-v2/nitron-ad-bundle-v1-natural.mp4 && echo "N READY $(date +%T)"
nice -n 5 python3 base_nat.py --left
./assemble_nat.sh P /home/user/work/ad1/out_nat_P.mp4 && cp out_nat_P.mp4 /home/user/nitron/deliver-v2/nitron-ad-bundle-v2-products-first.mp4 && echo "P READY $(date +%T)"
./assemble_nat.sh O /home/user/work/ad1/out_nat_O.mp4 && cp out_nat_O.mp4 /home/user/nitron/deliver-v2/nitron-ad-bundle-v3-offer-first.mp4 && echo "O READY $(date +%T)"
