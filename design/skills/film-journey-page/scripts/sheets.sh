# Cut the film into frame sheets: 896x504 frames, 6 stacked top to bottom per sheet, JPEG q52.
# 1. Export frames:   ffmpeg -i film.mp4 -vf "scale=896:-2,crop=896:504" raw/a%04d.jpg
#    (a bridge clip:  ffmpeg -i bridge.mp4 -vf "scale=-2:504,crop=896:504" raw/b%04d.jpg)
# 2. Pick frames into pick.json {times:[...], src:["a0","a4",...]}: about every 4th frame, denser near cuts and slow moments.
# 3. Stack them:
python3 - <<'PY'
import json,subprocess,os
P=json.load(open('pick.json'));os.makedirs('sheets',exist_ok=True)
fr=[f"raw/{s[0]}{int(s[1:])+1:04d}.jpg" for s in P['src']]
for i in range(0,len(fr),6):
  subprocess.run(['convert',*fr[i:i+6],'-append','-strip','-quality','52',f'sheets/s{i//6:02d}.jpg'],check=True)
PY
# Keep each sheet under 500 KB. Copy the times list into film.py.
