# Measure the top edge of a dark, green silhouette (treeline, hull, ridge) in film.mp4, column by column.
# Usage (in the Higgsfield sandbox or anywhere with ffmpeg and numpy): python3 sil.py START END STEP
# Writes sil.json {xs, y:{frame:[edge y as 0..1 of height]}}. Tune the `tree` test for your footage, then
# look at an overlay on one frame before you trust it.
import subprocess,numpy as np,json,sys
W,H=480,272
raw=subprocess.run(['ffmpeg','-v','error','-i','film.mp4','-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
A=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3).astype(float)
xs=[round(0.04+0.03*i,3) for i in range(31)]
def edge(fr):
  L=fr.mean(axis=2); G=fr[...,1]; B=fr[...,2]
  tree=((G>B+4)&(L<175))|(L<70)
  out=[]
  for x in xs:
    cx=int(x*W); ys=[]
    for dx in (-3,0,3):
      col=tree[:,min(W-1,max(0,cx+dx))]
      run=np.convolve(col.astype(int),np.ones(4,int),'valid')
      idx=np.where(run==4)[0]
      ys.append(idx[0]/H if len(idx) else 1.0)
    out.append(round(float(np.median(ys)),3))
  return out
res={f:edge(A[f]) for f in range(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))}
json.dump({'xs':xs,'y':res},open('sil.json','w'))
