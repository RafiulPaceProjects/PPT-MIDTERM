# Architecture v2: "the table is the poster". Every number sits at the end of
# its own ontology row, so the poster obeys its rule by construction.
# Geometry in percent of board (48 x 36 in assumed). 1 in = 20 px.
# Item counts in the LAYA bar are derived from swarm/math_audits/mmfb_resim_out.json:
# n 9,999; decided 6,373 (correct 4,070, wrong 2,303); uncertain 3,626
# (label correct 2,059, label wrong 1,567).
W_IN, H_IN, PX = 48, 36, 20
W, H = W_IN*PX, H_IN*PX
X = lambda p: p/100*W
Y = lambda p: p/100*H
BG, INK, GREY, PANEL, LINE = "#FAFAF7", "#1A1A1A", "#595959", "#EEF1F4", "#8C8C8C"
BLUE, BLUE_DK, BLUE_LT, ACC, ACC_T, FAINT = "#0072B2", "#005A8C", "#A6CDE6", "#D55E00", "#F9E7D9", "#767676"
F = 'font-family="Inter, Arial, sans-serif"'
out = []
def rect(x,y,w,h,fill,stroke="none",sw=0,r=6,dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<rect x="{X(x):.1f}" y="{Y(y):.1f}" width="{X(w):.1f}" height="{Y(h):.1f}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def text(x,y,s,size,fill=INK,weight=400,anchor="start"):
    if "|" in s:
        parts = s.split("|"); step = size*1.25/H*100
        for i,p in enumerate(parts): text(x,y+(i-(len(parts)-1)/2)*step,p,size,fill,weight,anchor)
        return
    out.append(f'<text x="{X(x):.1f}" y="{Y(y):.1f}" {F} font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>')
def line(x1,y1,x2,y2,c,w,dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<line x1="{X(x1):.1f}" y1="{Y(y1):.1f}" x2="{X(x2):.1f}" y2="{Y(y2):.1f}" stroke="{c}" stroke-width="{w}"{d}/>')
def dot(x,y,c,r=5): out.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r}" fill="{c}"/>')

out.append(f'<rect width="{W}" height="{H}" fill="{BG}"/>')
# template 02 header (kept as given): logos 0.5-6.6 in and 41.4-47.5 in, text centred, header to 14.4% H
out.append(f'<rect x="0" y="0" width="{W}" height="{Y(1.2):.1f}" fill="#C9DBF7"/>')
rect(1.0,2.2,12.7,10.3,"#0B2A6B",r=0); text(7.4,8.0,"PACE logo",10,"#FFFFFF",700,"middle")
rect(86.3,2.2,12.7,10.3,"#0B2A6B",r=0); text(92.6,8.0,"PACE logo",10,"#FFFFFF",700,"middle")
text(50,5.4,"Multimodal Misinformation Detection: What Does Each Kind of Evidence Tell Us?",15,INK,700,"middle")
text(50,9.2,"[Authors]  and Faculty Advisor Dr. Krishna Bathula",12,INK,600,"middle")
text(50,12.4,"Seidenberg School of Computer Science &amp; Information Systems, Pace University",10.5,INK,600,"middle")
line(0,14.4,100,14.4,"#9DBBEA",2)
# claim band 15.8-28.0
rect(2.5,15.8,95,12.2,BLUE_DK,r=10)
text(50,21.0,"A misinformation score is only as strong",29,"#FFFFFF",600,"middle")
text(50,26.0,"as the axis it does not report.",29,"#FFFFFF",600,"middle")
# columns
LAB0, LABW = 2.5, 11.0
AX0, AXW, AXG = 14.0, 9.6, 0.5
PR0, PRW = 55.0, 42.5
# header 29.2-35.0
text(LAB0,32.3,"Three detectors,|three ways to fail",10.5,INK,700)
for j,(c,q) in enumerate([("Evidence kind","What may it look at?"),("Decision form","How does it decide?"),("Claim form","What does it claim?"),("Transfer kind","How far from home?")]):
    cx = AX0+j*(AXW+AXG)+AXW/2
    text(cx,31.6,c,11.5,INK,700,"middle"); text(cx,33.6,q,8.5,GREY,400,"middle")
text(PR0+1.0,31.6,"The proof",11.5,INK,700); text(PR0+1.0,33.6,"Every number sits at the end of its own row.",8.5,GREY)
rows = [
 ("Text","SVM + DistilBERT|trained on WELFake",["The article's|words","Score, then|cut at 0.5","Accuracy home,|read abroad","New source;|short claims"],2,"Confidence did|not travel",34.6,13.0),
 ("Image","CLIP + DINOv2|trained on CIFAKE|+ 6 generators",["Pixels only","Score, then|threshold","Ranking|(AUC)","Held-out gen;|outside source"],3,"Best size|reverses",48.2,13.0),
 ("Combined (LAYA)","small vision-language|model, 3 benchmarks",["Image + caption|+ retrieved text","Typed questions;|may say 'uncertain'","Macro-F1; risk|on decided items","New source,|same task"],0,"Signal on 1|of 3 benchmarks",61.8,15.2),
]
for (name,sub,cells,acc,tag,y0,h) in rows:
    rect(LAB0,y0,LABW,h,PANEL,r=8)
    text(LAB0+0.8,y0+h/2-2.2,name,11.5,INK,700); text(LAB0+0.8,y0+h/2+2.0,sub,8.5,GREY)
    for j,c in enumerate(cells):
        x0 = AX0+j*(AXW+AXG)
        if j==acc:
            rect(x0,y0,AXW,h,ACC_T,ACC,3.2,8)
            text(x0+AXW/2,y0+h/2-2.4,c,8.5,INK,400,"middle"); text(x0+AXW/2,y0+h/2+3.4,"▲ "+tag,8.5,INK,700,"middle")
        else:
            rect(x0,y0,AXW,h,"#FFFFFF",LINE,1,8); text(x0+AXW/2,y0+h/2+0.6,c,8.5,INK,400,"middle")
    rect(PR0,y0,PRW,h,PANEL,r=8)
# connector arrows from accent cell to proof (thin, grey)
# proof 1: text dot plot
y0,h = 34.6,13.0
text(PR0+1.0,y0+2.8,"99.5% at home; at or below the majority line abroad.",9.5,INK,700)
px0, px1 = PR0+9.5, PR0+26.5
def xs(v): return px0+(v-40)/60*(px1-px0)
for i,(lab,v,b,c) in enumerate([("WELFake",99.5,54.6,BLUE),("FakeNewsNet",56.1,57.5,GREY),("LIAR",51.0,55.9,ACC)]):
    yy = y0+5.6+i*2.5
    text(PR0+1.0,yy+0.5,lab,8,GREY); line(px0,yy,px1,yy,"#D0D0D0",1)
    line(xs(b),yy-0.9,xs(b),yy+0.9,INK,2); dot(xs(v),yy,c,5)
text(px0,y0+h-1.0,"40%",7,GREY,400,"middle"); text(px1,y0+h-1.0,"100%",7,GREY,400,"middle")
text(PR0+29.0,y0+6.0,"99.5%",20,BLUE_DK,600); text(PR0+29.0,y0+7.7,"WELFake, n = 9,552",7.5,GREY)
text(PR0+29.0,y0+10.8,"51.0%",20,ACC,600); text(PR0+29.0,y0+12.5,"LIAR; majority line 55.9%",7.5,GREY)
# proof 2: image slope chart
y0,h = 48.2,13.0
text(PR0+1.0,y0+2.8,"The best image size inside the benchmark is the worst outside it.",9.5,INK,700)
gx0,gx1 = PR0+4.0,PR0+18.0
gy = lambda v: y0+h-1.6-(v-0.4)/0.5*(h-5.4)
line(gx0,gy(0.5),gx1,gy(0.5),GREY,1,"4,3"); text(gx0+3.0,gy(0.5)+1.5,"chance (0.5)",7,GREY)
line(gx0,gy(0.693),gx1,gy(0.886),BLUE,3); dot(gx0,gy(0.693),BLUE); dot(gx1,gy(0.886),BLUE)
line(gx0,gy(0.818),gx1,gy(0.427),ACC,3); dot(gx0,gy(0.818),ACC); dot(gx1,gy(0.427),ACC)
text(gx0,y0+h-0.4,"32 px",7,GREY,400,"middle"); text(gx1,y0+h-0.4,"224 px",7,GREY,400,"middle")
text(gx1+0.6,gy(0.886)+0.4,"held-out gens",7,BLUE_DK); text(gx1+0.6,gy(0.427)-0.2,"CIFAKE test",7,ACC)
text(PR0+29.0,y0+6.0,"0.886",20,BLUE_DK,600); text(PR0+29.0,y0+7.7,"held-out generators, 224 px",7.5,GREY)
text(PR0+29.0,y0+10.8,"0.427",20,ACC,600); text(PR0+29.0,y0+12.5,"CIFAKE test, same model and size",7.5,GREY)
# proof 3: LAYA, ranking + the 9,999-item bar
y0,h = 61.8,15.2
text(PR0+1.0,y0+2.8,"Ranking AUC 0.84 on MMFakeBench, 0.47 to 0.54 on the other two.",9.5,INK,700)
text(PR0+1.0,y0+4.9,"Counting 'uncertain' honestly (MMFakeBench test, n = 9,999):",8.5,GREY)
bx0, bw = PR0+1.0, PRW-2.0
segs = [(4070,BLUE_DK,"decided, right|4,070"),(2303,"#6E6E6E","decided, wrong|2,303"),(2059,BLUE_LT,"held back, right|2,059"),(1567,"#D9D9D9","held back,|wrong 1,567")]
x = bx0
for n,c,lab in segs:
    w = bw*n/9999; rect(x,y0+5.8,w,2.6,c,r=0); x += w
line(bx0+bw*6373/9999,y0+5.3,bx0+bw*6373/9999,y0+8.9,INK,2)
x = bx0
for n,c,lab in segs:
    w = bw*n/9999; text(x+w/2,y0+9.9,lab,6.5,INK,400,"middle"); x += w
for k,(v,cap) in enumerate([("63.7%","decided"),("2,059","right answers held back"),("0.361","error on decided [0.350, 0.373]")]):
    text(PR0+1.0+k*13.8,y0+12.9,v,17,INK,600); text(PR0+1.0+k*13.8,y0+14.5,cap,7,GREY)
# literature row 78.6-84.0
y0,h = 77.6,5.4
rect(LAB0,y0,LABW,h,"none",LINE,1,8,"4,3"); text(LAB0+0.8,y0+h/2+0.5,"Typical reviewed|system",8.5,FAINT,700)
for j,c in enumerate(["Image + caption","Direct label","Accuracy at home","None tested"]):
    x0 = AX0+j*(AXW+AXG); rect(x0,y0,AXW,h,"none",LINE,1,8,"4,3"); text(x0+AXW/2,y0+h/2+0.6,c,8.5,FAINT,400,"middle")
rect(PR0,y0,PRW,h,"none",LINE,1,8,"4,3"); text(PR0+1.0,y0+h/2+0.6,"Our review: [N] studies, 37-field form. Abstention reported in [k] of [N].",8.5,FAINT)
# bottom band 86.2-96.7
rect(2.5,86.2,51.0,10.5,"#FFFFFF",LINE,1.2,10)
text(3.6,90.4,"Print the row beside the number:",15,INK,700)
text(3.6,94.2,"evidence kind, decision form, claim form, transfer kind.",11.5,INK,600)
text(55.0,89.0,"Limits",9.5,INK,700)
for i,s in enumerate(["MMD-Agent 0.615 is above LAYA 0.6020","Test set scored once (n = 9,999), closed","Image track: two outside sources only","Second human check of review: not yet done","Ranking fix: registered, not yet run"]):
    text(55.0,90.9+i*1.35,"• "+s,7.8,INK)
for k,lab in enumerate(["Live demo","Paper + code"]):
    qx = 83.5+k*7.2; rect(qx,86.4,5.2,6.9,"#FFFFFF",INK,1.5,2); text(qx+2.6,90.4,"QR",11,GREY,700,"middle"); text(qx+2.6,95.6,lab,8,INK,600,"middle")
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+"".join(out)+"</svg>"
open("wireframe_v3_template02_48x36.svg","w").write(svg); print("ok")
