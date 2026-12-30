cd /home/claude/video
r(){ python3 rend.py $1 $2 $3 p$1_1.mp4 > r$1_1.log 2>&1 & python3 rend.py $1 $3 $4 p$1_2.mp4 > r$1_2.log 2>&1 & wait; }
r 1 0 948 1728; r 2 0 938 1725; r 3 0 858 1716; echo tamam > bitti.txt
