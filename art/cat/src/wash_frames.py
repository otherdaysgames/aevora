# Donut 日常理毛：把使用者的整張圖切成每格一張。用法：python3 wash_frames.py <set> <格數>
# 去背景雜點（只留最大連通塊）、以腳和尾巴對齊（身體不動，只有頭動）、同一組同一畫布
import sys,os,numpy as np
from PIL import Image
from scipy import ndimage as N
from scipy.signal import fftconvolve
BL={'flank':190,'chest':190,'face':150}[sys.argv[1]]
here=os.path.dirname(os.path.abspath(__file__));k,n=sys.argv[1],int(sys.argv[2])
im=np.array(Image.open(f'{here}/donut_wash_{k}_user_v1.png').convert('RGBA')).astype(float)
al=im[...,3];lab,c=N.label(al>110);sz=N.sum(np.ones_like(al),lab,range(1,c+1));ids=np.argsort(sz)[::-1][:n]+1
print('blocks',np.sort(sz)[::-1][:n+2])
bx=N.find_objects(lab);ids=sorted(ids,key=lambda i:(bx[i-1][0].start//400,bx[i-1][1].start))
near=N.distance_transform_edt(~np.isin(lab,ids),return_indices=True);own=lab[tuple(near[1])]
F=[];P=40
for i in ids:
    y,x=bx[i-1];y0,x0=y.start-P,x.start-P;H,W=y.stop+P-y0,x.stop+P-x0;f=np.zeros((H,W,4))
    sy,sx=max(0,y0),max(0,x0);ey,ex=min(im.shape[0],y.stop+P),min(im.shape[1],x.stop+P)
    s=im[sy:ey,sx:ex].copy();m=(own[sy:ey,sx:ex]==i)&(near[0][sy:ey,sx:ex]<9);a=s[...,3]*m;a=np.clip((a-20)*255/235,0,255)
    s[...,3]=a;f[sy-y0:ey-y0,sx-x0:ex-x0]=s;F.append((f,y0,x0))
def fix(f):   # 半透明邊緣的雜色改成附近毛色
    a=f[...,3];_,ix=N.distance_transform_edt(a<235,return_indices=True);e=(a<235);f[...,:3][e]=f[...,:3][tuple(ix)][e];return f
# 對齊：以下半部（腳＋尾巴）的灰階做相關
g=lambda f:(f[...,3]/255*(255-f[...,:3].mean(2)+60))
Z=760;A=[]
for f,_,_ in F:
    c=np.zeros((Z,Z,4));h,w=f.shape[:2];c[Z-40-h:Z-40,40:40+w]=f;A.append(fix(c))
LO=Z-300;ref=g(A[0]);ref[:LO]=0;self0=None;out=[]
ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
Y=np.mgrid[0:Z,0:Z][0];lock=ss((Y-(Z-80-BL))/50)[...,None]   # 1＝腳和尾巴，全部用第 1 格，循環時身體不抖
pm=lambda o:np.concatenate([o[...,:3]*o[...,3:]/255,o[...,3:]],-1)
for c in A:
    b=g(c);b[:LO]=0;r=fftconvolve(ref,b[::-1,::-1],mode='same');q=np.unravel_index(r.argmax(),r.shape)
    if self0 is None:self0=q
    dy,dx=int(q[0]-self0[0]),int(q[1]-self0[1]);d=np.roll(c,(dy,dx),(0,1))
    if out:print('shift',dy,dx,'diff',round(float(np.abs(g(d)-g(A[0]))[Z-80-BL:].mean()),2))
    m=pm(d)*(1-lock)+pm(A[0])*lock;al=m[...,3:];out.append(np.concatenate([np.where(al>.5,m[...,:3]*255/np.maximum(al,.5),m[...,:3]),al],-1))
u=np.max([o[...,3] for o in out],0)>12;ys,xs=np.where(u);b=(xs.min(),ys.min(),xs.max()+1,ys.max()+1);print('canvas',b[2]-b[0],b[3]-b[1])
if k=='chest':   # 使用者的第 1 格眼睛偏棕色 → 換成 Donut 的藍眼睛（只動眼縫裡的虹膜，眼線不動）
    YY,XX=np.mgrid[0:Z,0:Z]
    for cx,cy,rx,ry,t in ((166,248,17,6,-.55),(100,262,13,4.5,.25)):
        X,Y2=XX-b[0]-cx,YY-b[1]-cy;u1=X*np.cos(t)+Y2*np.sin(t);v1=-X*np.sin(t)+Y2*np.cos(t);e=ss((1-(u1/rx)**2-(v1/ry)**2)/.5)
        L=out[0][...,:3].mean(-1);sat=out[0][...,:3].max(-1)-out[0][...,:3].min(-1);w=(e*ss((L-62)/30)*ss((150-L)/30)*.85)[...,None]
        out[0][...,:3]=out[0][...,:3]*(1-w)+np.stack([L*.78+6,L*1.02+18,L*1.3+44],-1)*w
if k=='face':   # 使用者的圖抬起一隻前掌，地上卻還有兩隻前腳 → 左邊那隻換成後腿＋後腳掌（取自使用者的舔肉球圖 cat_lickbow1，大小剛好一樣）
    D=np.array(Image.open(f'{here}/../../../assets/cat_lickbow1_v1.webp').convert('RGBA')).astype(float)
    dn=np.zeros((Z,Z,4));ox,oy=b[0]+2,b[1]-51;dn[oy:oy+D.shape[0],ox:ox+D.shape[1]]=D;dn=fix(dn)
    YY,XX=np.mgrid[0:Z,0:Z];X,Y2=XX-b[0],YY-b[1]
    edge=np.interp(Y2,[330,390,403,412,440],[170,173,172,165,164]);M=ss((Y2-338-np.abs(X-115)*.05)/22)*np.clip((edge-X)/4,0,1)
    R=(M>.9)&(dn[...,3]>250)&(Y2<395);sh=np.mean([o[R][:,:3].mean(0) for o in out],0)-dn[R][:,:3].mean(0);print('color shift',sh.round(1))
    dn[...,:3]=dn[...,:3]+sh;M=M[...,None]
    for i,o in enumerate(out):
        m=pm(dn)*M+pm(o)*(1-M);al=m[...,3:];out[i]=np.concatenate([np.where(al>.5,m[...,:3]*255/np.maximum(al,.5),m[...,:3]),al],-1)
# 右邊／下面補透明，讓腳底和坐姿（cat_sit）落在同一個位置，坐下→理毛不會跳
px,py={'flank':(15,0),'chest':(22,20),'face':(40,32)}[k];b=(b[0],b[1],b[2]+px,b[3]+py)
for i,o in enumerate(out):
    a=o[...,3];a[a<10]=0
    m=Image.fromarray(np.clip(o,0,255).astype('uint8')).crop(b);m.save(f'/tmp/wash_{k}{i+1}.png');m.save(f'{here}/../../../assets/cat_wash_{k}{i+1}_v2.webp',quality=90,method=6)
print('final',m.size)
