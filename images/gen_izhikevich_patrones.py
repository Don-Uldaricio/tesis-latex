# Simula 4 fenotipos de Izhikevich (2003) y genera un tikzpicture 2x2
import sys
pats=[("RS","Regular spiking",.02,.2,-65,8),
      ("IB","Intrinsically bursting",.02,.2,-55,4),
      ("CH","Chattering",.02,.2,-50,2),
      ("FS","Fast spiking",.1,.2,-65,2)]
T,dt,ton,I0=160.0,0.1,15.0,10.0
W,H=5.2,1.7   # ancho y alto de cada traza (cm)
def sim(a,b,c,d):
    v=-65.0;u=b*v;pts=[];t=0.0
    while t<=T:
        I=I0 if t>=ton else 0.0
        if v>=30:
            pts.append((t,30.0)); v=c; u+=d
        pts.append((t,v))
        for _ in range(2):  # medio paso para estabilidad
            v+=dt/2*(0.04*v*v+5*v+140-u+I)
        u+=dt*a*(b*v-u)
        if v>30: v=30.0
        t+=dt
    return pts
def X(t): return t/T*W
def Y(v): return (v+80)/110*H
out=[r"\begin{tikzpicture}[x=1cm,y=1cm]"]
cols=["ckfcol","nsgacol","usachred","semgreen!70!black"]
for k,(ab,name,a,b,c,d) in enumerate(pats):
    ox=(k%2)*(W+0.6); oy=-(k//2)*(H+1.25)
    pts=sim(a,b,c,d)
    pts=[p for i,p in enumerate(pts) if i%3==0 or p[1]>=29.9]
    out.append(r"\begin{scope}[shift={(%.2f,%.2f)}]"%(ox,oy))
    out.append(r"\node[anchor=south west,font=\large,inner sep=1pt] at (0,%.2f) {\textbf{%s} (%s)};"%(H+0.02,ab,name))
    out.append(r"\draw[%s,line width=0.6pt,line join=round] "%cols[k]+" -- ".join("(%.3f,%.3f)"%(X(t),Y(v)) for t,v in pts)+";")
    # corriente de entrada
    out.append(r"\draw[usachgray,line width=0.5pt] (0,-0.32) -- (%.3f,-0.32) -- (%.3f,-0.12) -- (%.3f,-0.12);"%(X(ton),X(ton),W))
    out.append(r"\end{scope}")
out.append(r"\end{tikzpicture}")
open(sys.argv[1],"w").write("\n".join(out)+"\n")
