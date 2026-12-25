#!/bin/bash
# alle vaste beelden naar renders/, drie tegelijk
cd "$(dirname "$0")"; printf '%s\n' "geheel 175,46 -.05 1700x1200" "foto1910 152,48 -.05 1000x1530" "recht 165,48 -.05 1700x1250" "rechts 110,42 -.05 1600x1150" "veranda 165,46 0 1600x1200" "topgevel 165,45 -.05 1500x1250" "loggia 160,45 0 1300x1300" "tableau 170,42 -.05 1500x1050" "ingang 80,40 0 1500x1150" "achter 310,45 .1 1600x1150" "west 200,45 0 1600x1150" "lucht 170,48 -.1 1700x1250" |
xargs -P 3 -L 1 sh -c './render.sh --camera $0 --zon $1 --licht=$2 --formaat $3 --samples ${SAMPLES:-64} >/dev/null 2>&1 && echo $0'
