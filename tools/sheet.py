import cv2,sys,glob,numpy as np,os
fs=sorted(glob.glob('assets/tex/*.webp')); fs=[f for f in fs if not os.path.basename(f).startswith(('s_','c_','sky'))]
S=150; cells=[]
for f in fs:
    im=cv2.imread(f,cv2.IMREAD_UNCHANGED)[...,:3]; im=cv2.resize(im,(S,S),interpolation=cv2.INTER_AREA); cv2.putText(im,os.path.basename(f)[:-5],(4,14),0,.45,(255,255,255),1,cv2.LINE_AA); cells.append(im)
C=8
while len(cells)%C: cells.append(np.zeros((S,S,3),np.uint8))
cv2.imwrite('/tmp/sheet.jpg',np.vstack([np.hstack(cells[i:i+C]) for i in range(0,len(cells),C)]),[1,88])
sk=[cv2.resize(cv2.imread(f),(600,160)) for f in sorted(glob.glob('assets/tex/sky*.webp'))]
cv2.imwrite('/tmp/skies.jpg',np.vstack([np.hstack(sk[i:i+2]) for i in range(0,6,2)]),[1,86])
sp=[]
for f in sorted(glob.glob('assets/tex/s_*.webp')+glob.glob('assets/tex/c_*.webp')):
    im=cv2.imread(f,cv2.IMREAD_UNCHANGED).astype(np.float32); a=im[...,3:]/255; o=im[...,:3]*a+np.array([70,40,40])*(1-a); sp.append(cv2.resize(o.astype(np.uint8),(200,200),interpolation=cv2.INTER_AREA))
while len(sp)%6: sp.append(np.zeros((200,200,3),np.uint8))
cv2.imwrite('/tmp/sprites.jpg',np.vstack([np.hstack(sp[i:i+6]) for i in range(0,len(sp),6)]),[1,86])
