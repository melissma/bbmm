"""Motor 3D propio de Arrebol (sin programas externos): dibuja envases genéricos, sin marca, en escenas tipo comercial.
cuadro(escena, objetos, t, dur, tema, w, h) -> imagen RGB. Lo usa viral.py en las escenas "tres".
Modelos: labial gloss pestanina compacto frasco lapiz brocha tarro.  Escenas: agua podio orbita ciudad trazo duelo."""
import numpy as np
from math import *
from numba import njit,prange
MOD=dict(labial=0,gloss=1,pestanina=2,compacto=3,frasco=4,lapiz=5,brocha=6,tarro=7)
ALTO=[2.0,2.3,2.4,.9,1.9,2.4,2.5,1.0]
ESC=dict(agua=0,podio=1,orbita=2,ciudad=3,trazo=4,duelo=5)
F=dict(fastmath=True,cache=True)
@njit(**F)
def cil(r,y,y0,y1,R,k):
    a=r-(R-k);b=abs(y-(y0+y1)*.5)-((y1-y0)*.5-k)
    return min(max(a,b),0.)+sqrt(max(a,0.)**2+max(b,0.)**2)-k
@njit(**F)
def ss(a,b,x):
    t=min(max((x-a)/(b-a),0.),1.);return t*t*(3-2*t)
@njit(**F)
def modelo(m,a,x,y,z):
    """distancia y material: 0 cuerpo 1 metal 2 color 3 tapa 4 vidrio con color 5 cerdas 6 espejo 7 negro"""
    r=sqrt(x*x+z*z);d=1e9;k=0
    if m==0:
        d=cil(r,y,0.,.78,.36,.035);e=cil(r,y,.74,1.04,.305,.02)
        if e<d:d=e;k=1
        e=abs(cil(r,y,.70,.745,.368,.01))-.002
        if e<d:d=e;k=1
        u=min(a,1.);top=1.02+u*.72;e=cil(r,y,.8,top+.2,.25,.05);pl=(y-top+x*.75+.02)*.8;e=max(e,pl)
        if e<d:d=e;k=2
        yc=y-a*1.55
        if a<2.4:
            e=max(cil(r,yc,.79,2.0,.362,.035),-cil(r,yc,.5,1.9,.32,.03))
            if e<d:d=e;k=3
    elif m==1:
        d=cil(r,y,0.,1.32,.27,.05);k=4;s=y-a*1.25
        e=cil(r,s,1.36,2.3,.265,.03)
        if e<d:d=e;k=3
        e=cil(r,s,1.31,1.37,.272,.01)
        if e<d:d=e;k=1
        if a>.02:
            e=cil(r,s,.35,1.4,.035,.01)
            if e<d:d=e;k=7
            q=sqrt(x*x*.6+z*z*1.6+max(abs(s-.22)-.13,0.)**2)-.07
            if q<d:d=q;k=2
    elif m==2:
        d=cil(r,y,0.,1.32,.235,.05);k=0;s=y-a*1.35
        e=cil(r,s,1.36,2.4,.235,.05)
        if e<d:d=e;k=3
        e=cil(r,s,1.30,1.38,.242,.01)
        if e<d:d=e;k=1
        if a>.02:
            e=cil(r,s,.75,1.4,.03,.01)
            if e<d:d=e;k=7
            bo=sqrt(r*r+max(abs(s-.42)-.36,0.)**2)-.17
            if bo>.08:
                if bo<d:d=bo
            else:
                an=atan2(z,x);pr=.125*(1-.35*((s-.42)/.42)**2);e=(sqrt(r*r+max(abs(s-.42)-.36,0.)**2)-pr-.020*sin(an*2+s*62)-.009*sin(an*9-s*30))*.5
                if e<d:d=e;k=7
    elif m==3:
        d=max(cil(r,y,0.,.17,.82,.05),-cil(r,y,.11,.4,.70,.02));k=0
        e=cil(r,y,.03,.135,.69,.015)
        if r<.7:e+=.012*sin(r*34)*ss(.68,.6,r)
        if e<d:d=e;k=2
        e=abs(r-.735);e=sqrt(e*e+(y-.165)**2)-.012
        if e<d:d=e;k=1
        # tapa con bisagra atrás
        an=a*1.8;yy=y-.18;zz=z+.82;c=cos(an);s_=sin(an);y2=yy*c-zz*s_;z2=yy*s_+zz*c-.82;r2=sqrt(x*x+z2*z2)
        e=cil(r2,y2,0.,.10,.82,.045)
        if e<d:
            d=e;k=6 if (y2<.02 and r2<.68) else 3
    elif m==4:
        rx=max(abs(x)-.24,0.);rz=max(abs(z)-.10,0.);q=sqrt(rx*rx+rz*rz)
        d=cil(q,y,0.,1.18,.22,.07);k=4;s=y-a*.9
        e=cil(r,y,1.15,1.30,.15,.02)
        if e<d:d=e;k=1
        e=cil(r,s,1.24,1.9,.2,.03)
        if e<d:d=e;k=3
        if a>.02:
            e=cil(r,s,.45,1.3,.04,.02)
            if e<d:d=e;k=2
    elif m==5:
        an=atan2(z,x);R=.105+.004*cos(6*an);d=cil(r,y,0.,2.0,R,.01);k=0
        e=cil(r,y,0.,.16,.109,.02)
        if e<d:d=e;k=1
        h=(y-2.0);e=max(max((r-(.105-h*.21))*.97,-h),h-.42)
        if e<d:
            d=e;k=2 if h>.2 else 3
    elif m==6:
        R=.075+.05*ss(0.,.7,y)*ss(1.6,.9,y);d=cil(r,y,0.,1.3,R,.03)*.8;k=0
        e=cil(r,y,1.22,1.62,.13+.04*ss(1.3,1.6,y),.02)*.8
        if e<d:d=e;k=1
        h=(y-1.98)
        if abs(h)<.8:
            an=atan2(z,x);R=.17+.17*ss(-.4,.1,h);e=(sqrt(r*r+(max(h-.12,0.)*.85)**2+(max(-h-.38,0.)*3)**2)-R-.006*sin(an*46)*ss(.02,.2,r)-.004*sin(an*83+h*9))*.6
            if e<d:d=e;k=5
    else:
        d=max(cil(r,y,0.,.55,.62,.09),-cil(r,y,.40,.9,.50,.03));k=4
        an=atan2(z,x);e=(cil(r,y,.2,.46+.10*ss(.5,0.,r)+.03*sin(an+r*17)*ss(.02,.12,r),.495,.02))*.6
        if e<d:d=e;k=2
        s=y-a*1.1;zz=z;e=cil(r,s,.56,.86,.635,.05)
        if e<d:d=e;k=3
        e=cil(r,s,.555,.60,.64,.012)
        if e<d:d=e;k=1
    return d,k
@njit(**F)
def hsh(a,b):
    v=sin(a*127.1+b*311.7)*43758.5453;return v-floor(v)
@njit(**F)
def caja(x,y,z,a,b,c,k):
    x=abs(x)-a+k;y=abs(y)-b+k;z=abs(z)-c+k
    return sqrt(max(x,0.)**2+max(y,0.)**2+max(z,0.)**2)+min(max(x,max(y,z)),0.)-k
@njit(**F)
def objs(x,y,z,O):
    d=1e9;k=-1
    for i in range(O.shape[0]):
        s=O[i,5];X=x-O[i,2];Y=y-O[i,3];Z=z-O[i,4];b=sqrt(X*X+Y*Y+Z*Z)-O[i,16]*s
        if b>.35:
            if b<d:d=b;k=-1
            continue
        a=(O[i,6]*X+O[i,7]*Y+O[i,8]*Z)/s;c=(O[i,9]*X+O[i,10]*Y+O[i,11]*Z)/s;e=(O[i,12]*X+O[i,13]*Y+O[i,14]*Z)/s
        q,m=modelo(int(O[i,0]),O[i,1],a,c+O[i,15],e);q*=s
        if q<d:d=q;k=i*10+m
    return d,k
@njit(**F)
def mapa(x,y,z,E,t,O,B):
    d,k=objs(x,y,z,O)
    if E==1 or E==5:
        e=y+.62
        if e<d:d=e;k=100
        if E==1:
            r=sqrt(x*x+z*z);e=cil(r,y,-.62,0.,1.05,.04)
            if e<d:d=e;k=101
            e=cil(r,y,-.62,-.3,1.5,.04)
            if e<d:d=e;k=100
            # arco de fondo
            w=z+2.6;q=sqrt(x*x+max(y-1.7,0.)**2) if y>1.7 else abs(x);e=max(abs(q-1.75)-.2,abs(w)-.25)-.03
            if e<d:d=e;k=101
        else:
            for sx in(-1.,1.):
                r=sqrt((x-sx*.82)**2+z*z);e=cil(r,y,-.62,0. if sx<0 else .0,.68,.04)
                if e<d:d=e;k=101
        e=z+4.2
        if e<d:d=e;k=102
    elif E==2:
        e=1e9
        for i in range(B.shape[0]):
            q=sqrt((x-B[i,0])**2+(y-B[i,1])**2+(z-B[i,2])**2)-B[i,3];h=max(.28-abs(e-q),0.)/.28;e=min(e,q)-h*h*.07
        if e<d:d=e;k=103
    elif E==3:
        # ciudad en miniatura
        e=y
        if e<d:d=e;k=104
        c=.62;xx=x*.9+z*.436;zz=z*.9-x*.436;ix=floor(xx/c+.5);iz=floor(zz/c+.5);X=xx-ix*c+.07*(hsh(ix+5,iz)-.5);Z=zz-iz*c+.07*(hsh(ix,iz+9)-.5);r2=(ix*ix+iz*iz)
        if y<1.3:
            H=.14+.8*hsh(ix,iz)**2.2*(1+.10*sqrt(r2));H=min(H,1.1);wx=.17+.07*hsh(ix+2,iz+3);wz=.17+.07*hsh(ix+8,iz+1)
            if r2<5.:e=9.
            else:e=caja(X,y-H*.5,Z,wx,H*.5,wz,.015)
            bo=max(c*.5-max(abs(X),abs(Z)),0.)+.07
            if e<d:d=e;k=105
            if bo<d:d=bo;k=-1
        else:
            if y-1.12<d:d=y-1.12;k=-1
        # montañas
        rr=sqrt(x*x+(z+3)**2)
        if z<-5:
            q=(y-(1.15+.75*sin(x*.55+1.)+.35*sin(x*1.35+2.)+.12*sin(x*3.1))*ss(-7.,-11.,z)*1.5)*.6
            if q<d:d=q;k=106
        # cable y cabinas
        cy=2.55+.16*x;q=sqrt((y-cy)**2+(z-1.25)**2)-.012
        if q<d:d=q;k=107
        L=2.1;u=x-t*.42;iu=floor(u/L+.5);u=u-iu*L;q=caja(u,y-cy+.36,z-1.25,.21,.17,.15,.05)
        if q<d:d=q;k=108
        q=caja(u,y-cy+.1,z-1.25,.012,.11,.012,.005)
        if q<d:d=q;k=107
    elif E==4:
        e=y
        if e<d:d=e;k=100
        # trazo cremoso
        X0=B[0,0];X1=B[0,1]
        if X1>X0+.02:
            bo=sqrt(max(max(X0-x,x-X1),0.)**2+max(abs(z)-.42,0.)**2+max(y-.18,0.)**2)
            if bo>.12:
                if bo<d:d=bo;k=-1
                return d,k
            zz=z-.05*sin(x*2.2);q=min(max(x,X0+.1),X1-.05);w=.30+.03*sin(x*3.1+1)+.012*sin(x*17)-.10*ss(X1-.5,X1,x);h=.07+.05*ss(.06,.30,abs(zz))+.007*sin(zz*40+.5*sin(x*3))+.012*rui(x*3,zz*4)
            e=(sqrt(max(abs(x-q)-.03,0.)**2+max(abs(zz)-w,0.)**2+max(y-h,0.)**2)-.045)*.6
            if e<d:d=e;k=103
    return d,k
@njit(**F)
def marcha(ox,oy,oz,dx,dy,dz,tm,N,E,t,O,B):
    s=.02
    for i in range(N):
        d,k=mapa(ox+dx*s,oy+dy*s,oz+dz*s,E,t,O,B)
        if d<.0007*s+.0004:return s,k
        s+=d*.95
        if s>tm:break
    return -1.,-1
@njit(**F)
def rui(x,y):
    i=floor(x);j=floor(y);u=x-i;v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v)
    return (hsh(i,j)*(1-u)+hsh(i+1,j)*u)*(1-v)+(hsh(i,j+1)*(1-u)+hsh(i+1,j+1)*u)*v
@njit(**F)
def cielo(dx,dy,dz,rg,T,E):
    if E==3:
        h=min(max(dy*1.7+.06,0.),1.);a=ss(0.,.28,h);b=ss(.2,.95,h)
        r=T[0,0]*(1-a)+T[1,0]*a;g=T[0,1]*(1-a)+T[1,1]*a;l=T[0,2]*(1-a)+T[1,2]*a
        r=r*(1-b)+T[2,0]*b;g=g*(1-b)+T[2,1]*b;l=l*(1-b)+T[2,2]*b
        q=1/(max(dy,0.)+.16);u=dx*q*1.5+3;v=q*2.1;n=.5*rui(u,v*1.6)+.27*rui(u*2.3+4,v*3.4)+.15*rui(u*4.9,v*7.1+3)+.08*rui(u*11,v*13);n=ss(.46,.72,n)*ss(.01,.12,dy)*ss(.75,.35,dy)*.8
        return r*(1-n)+n*1.0,g*(1-n)+n*.36,l*(1-n)+n*.30
    v=dy*.5+.5;r=T[0,0]*(1-v)+T[1,0]*v;g=T[0,1]*(1-v)+T[1,1]*v;b=T[0,2]*(1-v)+T[1,2]*v
    return r,g,b
@njit(**F)
def luzref(dx,dy,dz,rg,T,E):
    """estudio con ventanas de luz: lo que se refleja en el brillo"""
    r,g,b=cielo(dx,dy,dz,rg,T,E);az=atan2(dx,dz);k=.05+rg*.5
    f=1.9*ss(.30+k,.30-k,abs(az+.95))*ss(-.35-k,-.35+k,dy)*ss(.97,.8,dy)+1.1*ss(.10+k,.10-k,abs(az-.75))*ss(-.3-k,-.3+k,dy)*ss(.95,.75,dy)+1.3*ss(.80-k,.80+k,dy)+.5*ss(.35+k,.35-k,abs(abs(az)-2.7))*ss(-.2,.2,dy)
    if E==3:f*=.65
    return r*.75+f,g*.75+f*.985,b*.75+f*.965
@njit(**F)
def sombra(x,y,z,lx,ly,lz,E,t,O,B):
    s=.03;r=1.
    for i in range(22):
        d,k=mapa(x+lx*s,y+ly*s,z+lz*s,E,t,O,B);r=min(r,9*d/s) if k>=0 else r
        if r<.02 or s>4.5:break
        s+=min(max(d,.03),.35)
    return max(r,0.)
@njit(**F)
def pinta(ox,oy,oz,dx,dy,dz,E,t,O,B,M,T,G,prof):
    s,k=marcha(ox,oy,oz,dx,dy,dz,30.,110 if prof==0 else 48,E,t,O,B)
    # agua: plano analítico
    ag=1e9
    if E==0 and dy<-1e-4:ag=-(oy-G[0])/dy
    if ag<1e8 and (s<0 or ag<s) and ag<40:
        x=ox+dx*ag;z=oz+dz*ag;r=sqrt(x*x+z*z)+1e-4;tt=t-G[1];nx=0.;nz=0.
        if tt>0:
            c=2.1;fr=ss(c*tt,c*tt-.6,r);q=.085*exp(-r*.42)*exp(-tt*.75)*fr*cos(13*(r-c*tt)*.9);nx+=q*x/r*1.7;nz+=q*z/r*1.7
        nx+=.006*sin(x*9+t*2)+.005*sin(z*14-t*1.7+x*4);nz+=.006*sin(z*8-t*1.6+x*3)
        ny=1/sqrt(1+nx*nx+nz*nz);nx*=ny;nz*=ny;c=dx*nx+dy*ny+dz*nz;rx=dx-2*c*nx;ry=abs(dy-2*c*ny);rz=dz-2*c*nz;f=.30+.7*(1+c)**4
        s2,k2=-1.,-1
        if prof==0:
            s2,k2=marcha(x,G[0]+.004,z,rx,ry,rz,9.,60,E,t,O,B)
        if s2>0:R=pinta2(x,G[0]+.004,z,rx,ry,rz,s2,k2,E,t,O,B,M,T,G)
        else:R=luzref(rx,ry,rz,.25,T,E);R=(R[0]*.8,R[1]*.8,R[2]*.8)
        w=ss(3.,14.,ag);bg=cielo(dx,.02,dz,1.,T,E);o=1.
        a0=T[2,0]*.75*(1-f)+R[0]*f;a1=T[2,1]*.75*(1-f)+R[1]*f;a2=T[2,2]*.75*(1-f)+R[2]*f
        return a0*(1-w)+bg[0]*w,a1*(1-w)+bg[1]*w,a2*(1-w)+bg[2]*w
    if s<0:return cielo(dx,dy,dz,0.,T,E)
    return pinta2(ox,oy,oz,dx,dy,dz,s,k,E,t,O,B,M,T,G)
@njit(**F)
def pinta2(ox,oy,oz,dx,dy,dz,s,k,E,t,O,B,M,T,G):
    x=ox+dx*s;y=oy+dy*s;z=oz+dz*s;e=.0012+.0004*s
    a=mapa(x+e,y-e,z-e,E,t,O,B)[0];b=mapa(x-e,y-e,z+e,E,t,O,B)[0];c=mapa(x-e,y+e,z-e,E,t,O,B)[0];d=mapa(x+e,y+e,z+e,E,t,O,B)[0]
    nx=a-b-c+d;ny=-a-b+c+d;nz=-a+b-c+d;l=1/sqrt(nx*nx+ny*ny+nz*nz+1e-12);nx*=l;ny*=l;nz*=l
    if k==100 and E!=1 and y<-.6:nx,ny,nz=0.,1.,0.
    lx,ly,lz=G[2],G[3],G[4];m=k
    if k<0:k=0
    if k<100:c0,c1,c2,rg,me,cl=M[k]
    elif k==103:c0,c1,c2,rg,me,cl=M[80]
    elif k==100:c0,c1,c2=T[2];rg=.7;me=0.;cl=0.
    elif k==101:c0,c1,c2=T[3];rg=.6;me=0.;cl=0.
    elif k==102:c0,c1,c2=T[1];rg=.9;me=0.;cl=0.
    elif k==104:c0,c1,c2=.10,.05,.07;rg=.9;me=0.;cl=0.
    elif k==105:
        c0,c1,c2=T[3];q=.72+.5*hsh(floor((x*.9+z*.436)/.62+.5)+3,floor((z*.9-x*.436)/.62+.5));c0*=q;c1*=q;c2*=q;rg=.8;me=0.;cl=0.
    elif k==106:c0,c1,c2=T[4];rg=.95;me=0.;cl=0.
    elif k==107:c0,c1,c2=.05,.04,.05;rg=.5;me=0.;cl=0.
    else:c0,c1,c2=.75,.03,.07;rg=.2;me=0.;cl=0.
    nd=nx*lx+ny*ly+nz*lz;sh=1.
    if nd>-.2:sh=sombra(x+nx*.01,y+ny*.01,z+nz*.01,lx,ly,lz,E,t,O,B)
    ao=0.;w=1.
    for i in range(4):
        h=.04+.11*i;q=mapa(x+nx*h,y+ny*h,z+nz*h,E,t,O,B)[0];ao+=max(h-q,0.)*w;w*=.62
    ao=min(max(1-1.5*ao,.15),1.)
    c=dx*nx+dy*ny+dz*nz;rx=dx-2*c*nx;ry=dy-2*c*ny;rz=dz-2*c*nz;fr=(1-min(max(-c,0.),1.))**5
    R=luzref(rx,ry,rz,rg,T,E);am=cielo(nx,max(ny,-.2)*.7+.3,nz,1.,T,E);df=max(nd,0.)*sh*1.55;am_=(.42+.22*ny)*ao
    L0,L1,L2=G[5],G[6],G[7]
    D0=c0*(df*L0+am_*(am[0]*.6+.55));D1=c1*(df*L1+am_*(am[1]*.6+.55));D2=c2*(df*L2+am_*(am[2]*.6+.55))
    if m>=0 and m<100 and m%10==5:
        i=m//10;Y=(O[i,9]*(x-O[i,2])+O[i,10]*(y-O[i,3])+O[i,11]*(z-O[i,4]))/O[i,5]+O[i,15];q=ss(1.6,2.35,Y);D0=D0*(.35+q*1.1);D1=D1*(.3+q*1.0);D2=D2*(.3+q*1.0)
    if k==105:
        # ventanas encendidas
        if abs(ny)<.5:
            X=x*.9+z*.436;Z=z*.9-x*.436;u=(X if abs(nx*.9+nz*.436)<.7 else Z)*15;v=y*13;p=hsh(floor(u)+7,floor(v)+floor(X/.62+.5)*13+floor(Z/.62+.5)*5);q=ss(13.,7.,s)
            if p>.70 and .22<u-floor(u)<.75 and .25<v-floor(v)<.78:D0+=1.1*q;D1+=.62*q;D2+=.26*q
            D0+=.12*(1-q);D1+=.06*(1-q);D2+=.03*(1-q)
    if me>.5:
        q=.25+.75*ao;r0=R[0]*(c0+(1-c0)*fr)*q;r1=R[1]*(c1+(1-c1)*fr)*q;r2=R[2]*(c2+(1-c2)*fr)*q
    else:
        F0=.045 if rg<.65 else .015
        f=(F0+(1-F0)*fr)*(1-rg*.75)*(.4+.6*ao)
        if cl>.5:
            th=min(max(-c,0.),1.);q=.55+.6*th;D0=D0*q+c0*.28*(1-th)**.5;D1=D1*q+c1*.28*(1-th)**.5;D2=D2*q+c2*.28*(1-th)**.5;f=f*1.5+.03
        r0=D0*(1-f)+R[0]*f*1.9;r1=D1*(1-f)+R[1]*f*1.9;r2=D2*(1-f)+R[2]*f*1.9
    if (k==100 or k==102):
        w=ss(4.,13.,s);bg=cielo(dx,dy,dz,0.,T,E);r0=r0*(1-w)+bg[0]*w;r1=r1*(1-w)+bg[1]*w;r2=r2*(1-w)+bg[2]*w
    if E==3:
        w=1-exp(-max(s-6.,0.)*.055);r0=r0*(1-w)+T[0,0]*w*.85;r1=r1*(1-w)+T[0,1]*w*.85;r2=r2*(1-w)+T[0,2]*w*.85
    return r0,r1,r2
@njit(**F)
def tono(r):
    # curva de cine que conserva el color (tres cuartas partes por brillo, una por canal)
    a=max(r[0],0.);b=max(r[1],0.);c=max(r[2],0.);m=max(a,max(b,c))+1e-5;k=(m*(2.51*m+.03)/(m*(2.43*m+.59)+.14))/m
    f=lambda q:q*(2.51*q+.03)/(q*(2.43*q+.59)+.14)
    return .65*a*k+.35*f(a),.65*b*k+.35*f(b),.65*c*k+.35*f(c)
@njit(parallel=True,fastmath=True,cache=True)
def dibuja(W,H,C,E,t,O,B,M,T,G):
    I=np.zeros((H,W,3),np.float32)
    def_=1./(W*.5)
    for j in prange(H):
        for i in range(W):
            u=(i+.5-W*.5)*def_;v=(H*.5-j-.5)*def_
            dx=C[3]*C[12]+C[6]*u+C[9]*v;dy=C[4]*C[12]+C[7]*u+C[10]*v;dz=C[5]*C[12]+C[8]*u+C[11]*v;l=1/sqrt(dx*dx+dy*dy+dz*dz)
            r=pinta(C[0],C[1],C[2],dx*l,dy*l,dz*l,E,t,O,B,M,T,G,0)
            q=tono(r);I[j,i,0]=q[0];I[j,i,1]=q[1];I[j,i,2]=q[2]
    # bordes: tres muestras más donde cambia el color
    A=I.copy()
    for j in prange(1,H-1):
        for i in range(1,W-1):
            g=0.
            for c in range(3):
                g=max(g,abs(A[j,i,c]-A[j,i+1,c]),abs(A[j,i,c]-A[j+1,i,c]),abs(A[j,i,c]-A[j,i-1,c]),abs(A[j,i,c]-A[j-1,i,c]))
            if g>.07:
                a0=A[j,i,0];a1=A[j,i,1];a2=A[j,i,2]
                for q in range(3):
                    fx=(-.33,.33,.05)[q];fy=(-.1,-.28,.34)[q]
                    u=(i+.5+fx-W*.5)*def_;v=(H*.5-j-.5+fy)*def_
                    dx=C[3]*C[12]+C[6]*u+C[9]*v;dy=C[4]*C[12]+C[7]*u+C[10]*v;dz=C[5]*C[12]+C[8]*u+C[11]*v;l=1/sqrt(dx*dx+dy*dy+dz*dz)
                    r=pinta(C[0],C[1],C[2],dx*l,dy*l,dz*l,E,t,O,B,M,T,G,0)
                    p=tono(r);a0+=p[0];a1+=p[1];a2+=p[2]
                I[j,i,0]=a0/4;I[j,i,1]=a1/4;I[j,i,2]=a2/4
    return I
lin=lambda h:tuple((int(h[i:i+2],16)/255)**2.2 for i in(1,3,5))
# abajo, arriba, piso, podio/edificios, montañas
TEMAS=dict(rosa=('#F27C94','#F9B4BE','#EE7088','#F9C3C8','#7A2E4C'),vino=('#A3183A','#560D26','#7C1231','#A8203F','#3A0A1C'),lila=('#A98BEB','#CDB9F7','#9A78E4','#CDB8FA','#5B4696'),coral=('#FF7A55','#FFAE8E','#F9683F','#FFB596','#8A3A34'),
 cielo=('#FFA25E','#F2607A','#5C4796','#B0604E','#5A2A50'),noche=('#F2596A','#96326F','#231A4E','#7A3F52','#33163E'))
OSCUROS=('vino','cielo','noche')
ESTILOS=[('#4A0E22','#E0A060','#4A0E22'),('#F4E9E4','#D9A066','#F4E9E4'),('#17131A','#D8D8DC','#17131A'),('#E79AA6','#E8B27C','#E79AA6'),('#C9102B','#E3AC68','#C9102B')]
def mats(objs):
    M=np.zeros((81,6))
    for i,o in enumerate(objs[:8]):
        cu,me,ta=ESTILOS[o.get('estilo',0)%len(ESTILOS)];co=o['color'];mate=o['modelo'] in('compacto','lapiz')
        for k,(h,rg,mt,cl) in enumerate([(cu,.12,0,0),(me,.16,1,0),(co,.75 if mate else .28,0,0),(ta,.12,0,0),(co,.05,0,1),(co,.95,0,0),('#EDEDF2',.02,1,0),('#1A1216',.8,0,0)]):q=.68 if k in(2,4) else 1.;M[i*10+k]=(*[v*q for v in lin(h)],rg,mt,cl)
    M[80]=(*[v*.66 for v in lin(objs[0]['color'])],.2,0,1);return M
def rot(yaw,tx=0,tz=0):
    c,s=cos(yaw),sin(yaw);Y=np.array([[c,0,s],[0,1,0],[-s,0,c]]);c,s=cos(tx),sin(tx);X=np.array([[1,0,0],[0,c,-s],[0,s,c]]);c,s=cos(tz),sin(tz);Z=np.array([[c,-s,0],[s,c,0],[0,0,1]]);return X@Z@Y
su=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(max((x-a)/(b-a),0),1))
rebote=lambda t:1-exp(-6*t)*cos(11*t) if t>0 else 0
def camara(ro,ta,f):
    ro=np.array(ro,float);w=np.array(ta,float)-ro;w/=np.linalg.norm(w);u=np.cross(w,[0,1,0]);u/=np.linalg.norm(u);v=np.cross(u,w);return np.array([*ro,*w,*u,*v,f])
def cuadro(escena,objs,t,dur,tema='rosa',w=720,h=1280,abre=True):
    E=ESC[escena];p=t/dur;T=np.array([lin(x) for x in TEMAS[tema]]);O=[];B=np.zeros((1,4));L=np.array([-.55,.75,.62]);G=np.zeros(8);G[5:8]=(1.0,.96,.92)
    def pon(o,pos,s,R,a,piv=None):
        m=MOD[o['modelo']];al=ALTO[m];piv=al/2 if piv is None else piv;ext=(al/2+max(a,0)*1.5+.35) if piv else al+a*1.5+.3
        if m==3:ext=1.9
        O.append([m,a,*pos,s,*R.T.reshape(-1),piv,max(ext,1.0)])
    o=objs[0];m=MOD[o['modelo']];al=ALTO[m];pl=m==3;ap=(lambda a,b:su(a,b,p)) if abre else (lambda a,b:0)
    amax=[1.0,1.0,1.0,1,1.0,0,0,1][m]
    if E==0:
        # cae, toca el agua, salpica en ondas y gira
        ti=.42;cae=max(0,1-(t/ti)) if t<ti else 0;fl=.10*sin((t-ti)*1.9)*su(0,.6,t-ti);s=2.05/max(al,1.7)
        if pl:a_=ap(.42,.72);R=rot(.35*sin(t*.9)+.2,.95-.45*a_,0);s=.92;y0=1.12
        else:R=rot(t*1.5,.06*sin(t*1.3),.10*sin(t*1.1));y0=al*s/2+.12
        pon(o,(0,y0+fl+cae**1.6*3.2,0),s,R,amax*ap(.42,.72));G[0]=0;G[1]=ti
        z=6.6-.7*su(0,1,p);C=camara((.5*sin(t*.4),1.75,z),(0,.98,0),3.35)
    elif E==1:
        s=1.72/max(al,1.5);a=amax*ap(.18,.52)
        if m==0:a=max(0,a*2.3-0);a=a if a<2.3 else 2.45
        if pl:R=rot(.35*sin(t*.9),.62-.17*a,0);pon(o,(0,.78,0),.86,R,a)
        else:
            if m in(5,6):R=rot(t*1.2,0,-.28);pon(o,(0,al*s/2+.12+.05*sin(t*2),0),s,R,0)
            else:pon(o,(0,.0,0),s,rot(t*1.1+.4),a,0)
        an=.42*cos(p*pi);C=camara((6.6*sin(an),1.7,6.6*cos(an)-.35*p),(0,.92+(.10 if not pl else 0),0),3.05)
    elif E==2:
        s=2.0/max(al,1.6);R=rot(.2+.35*sin(t),.95-.45*ap(.4,.7)+.08*sin(t*1.3),0) if pl else rot(t*1.7,.10*sin(t*1.5),.24*sin(t*.8)+.1);pon(o,(0,1.25+.07*sin(t*2.1),0),1.0 if pl else s,R,amax*ap(.4,.7));n=7;B=np.zeros((n,4));k=1-.75*(1-su(0,.35,p))
        for i in range(n):
            g=i*2*pi/n+t*1.15;ra=(1.25+.14*sin(i*2.3))*k+.03;B[i]=(ra*cos(g),1.25+.95*sin(g*1.0+i*.9)*k,ra*.8*sin(g),.15+.15*((i*37)%5)/4)
        C=camara((.8*sin(t*.5),1.5,6.7-.6*p),(0,1.05,0),3.2)
    elif E==3:
        s=4.3/al if not pl else 1.7;sube=rebote(max(0,t-.15)*.55)
        if pl:R=rot(.2*sin(t*.6),1.05,0);pon(o,(0,1.9*sube-.2,0),1.55,R,amax*ap(.35,.65))
        else:
            a=amax*ap(.42,.72);a=a*2.3 if m==0 else a*.55;a=2.45 if m==0 and a>2.29 else a
            pon(o,(0,(sube-1)*al*s*1.05,0),s,rot(.5+t*.35),a,0)
        an=-.35+.5*p;C=camara((9.2*sin(an),2.9+.5*p,9.2*cos(an)),(0,2.35,0),2.1);L=np.array([-.75,.42,.55]);G[5:8]=(1.5,.95,.8)
    elif E==4:
        q=su(.04,.62,p);x0,x1=-1.0,1.05;X=x0+(x1-x0)*q;lev=su(.64,.85,p);s=1.25
        tz=-.75;R=rot(0,0,pi-.62) if m in(0,5) else rot(0,0,pi-.5)
        punta=1.80 if m==0 else (2.4 if m==5 else 1.0);v=R@np.array([0,punta-al/2,0])*s*.8
        pon(o,(X-v[0]+.02,.10-v[1]+lev*.9+.02*sin(t*9)*(1-lev),.05*sin(X*2.2)),s*.8,R,1.0 if m!=1 else 1.0);O[-1][1]=2.45 if m==0 else 1.0
        B=np.array([[x0,X,0,0]]);C=camara((.7-.5*p,2.6,4.3),(0.02,.38,0),2.75)
    else:
        for i,oo in enumerate(objs[:2]):
            mm=MOD[oo['modelo']];aa=ALTO[mm];sx=-.82 if i==0 else .82;s=1.5/max(aa,1.45);e=rebote(max(0,t-.12-i*.25)*.9)
            if mm==3:pon(oo,(sx,.72+(1-e)*2.4,0),.62,rot(.2*sin(t)-sx*.2,.75,0),su(.3,.55,p))
            else:pon(oo,(sx,aa*s/2+.10+(1-e)*2.4+.03*sin(t*2+i),0),s,rot(t*1.3+i),[1,.8,.8,1,.7,0,0,.8][mm]*su(.35,.65,p)*(1 if abre else 0))
        C=camara((.35*sin(t*.7),1.6,7.4),(0,.78,0),3.0)
    L=L/np.linalg.norm(L);G[2:5]=L
    I=dibuja(w,h,C,E,float(t),np.array(O,float),B,mats(objs),T,G);return (np.clip(I,0,1)**(1/2.2)*255+.5).astype('uint8')
if __name__=='__main__':
    import sys,time
    from PIL import Image
    pr=[('agua','labial','rosa','#B3121F',0),('podio','labial','coral','#C9202E',1),('orbita','gloss','lila','#D9698A',1),('ciudad','pestanina','cielo','#1A1216',4),('trazo','labial','rosa','#B3121F',0),('agua','compacto','vino','#E3A0A8',1),('podio','tarro','lila','#E88A6A',1),('duelo','frasco','rosa','#D9A47E',1),('orbita','brocha','coral','#8A3A34',0),('ciudad','labial','noche','#C9102B',1)]
    H=Image.new('RGB',(5*250,2*446*2),'white')
    for i,(e,m,te,c,s) in enumerate(pr):
        for j,p in enumerate((.4,.9)):
            a=time.time();im=cuadro(e,[dict(modelo=m,color=c,estilo=s),dict(modelo='compacto',color='#E58A6C',estilo=3)],p*4,4,te,360,640);print(e,m,round(time.time()-a,2));H.paste(Image.fromarray(im).resize((246,438)),((i%5)*250,(i//5)*892+j*446))
    H.save('/tmp/3d.jpg',quality=88)
