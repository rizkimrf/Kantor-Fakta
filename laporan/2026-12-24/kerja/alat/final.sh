# final.sh <folder kerja> : render dari salinan mesin beku
F=$1; n=$(basename $F); R=/tmp/ev/r_$n; rm -rf $R; mkdir -p $R/studio-aset $R/scripts
for f in /home/claude/repo-kantor/studio-aset/*; do b=$(basename "$f"); [ "$b" = cetakan-horor ] || ln -sfn "$f" $R/studio-aset/$b; done
cp -r /home/claude/repo-kantor/studio-aset/cetakan-horor $R/studio-aset/; for d in aset data panduan; do ln -sfn /home/claude/repo-kantor/$d $R/$d; done; cp /home/claude/repo-kantor/scripts/*.py $R/scripts/
cd $R; rm -rf $F/_kerja $F/final.mp4 $F/ok.txt; python3 studio-aset/cetakan-horor/mesin.py $F --bagi 2 > $F.log 2>&1
cd /home/claude/repo-kantor; python3 scripts/cek_mulus.py $F > $F.mulus.txt 2>&1; python3 /tmp/ev/audit.py $F $F.aud > $F.aud.txt 2>&1; echo ok > $F/ok.txt
