#!/bin/bash
# as each clip's model frames finish: its cut-out (matte → relight, no rim → colour) → the frames that use it
cd /home/user/work/ad1
w(){ until [ -f ml/$1/$(printf %04d $2).png ]; do sleep 15; done; }
w IMG_7820 194; ./person.sh IMG_7820 31 194 && nice -n 5 python3 base.py A && nice -n 5 python3 base.py body 203 350
w IMG_7826 220; ./person.sh IMG_7826 69 220 && nice -n 5 python3 base.py body 351 497
w IMG_7811 122; ./person.sh IMG_7811 81 122 && nice -n 5 python3 base.py body 498 537
w IMG_7812 33;  ./person.sh IMG_7812 16 33  && nice -n 5 python3 base.py body 538 627
echo "CHAIN DONE $(date +%T)"
