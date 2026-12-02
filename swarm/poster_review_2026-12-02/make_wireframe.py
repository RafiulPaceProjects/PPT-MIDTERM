# Builds a to-scale wireframe of the team poster layout (48 x 36 in assumed).
# All geometry is given in percent of board width (W) and height (H).
# Output: wireframe_48x36.svg (1 in = 20 px). Text is placeholder labels, not final copy.
W_IN, H_IN, PX = 48, 36, 20
W, H = W_IN*PX, H_IN*PX
def X(p): return p/100*W
def Y(p): return p/100*H
BG, INK, GREY, PANEL, LINE = "#FAFAF7", "#1A1A1A", "#595959", "#EEF1F4", "#BFBFBF"
BLUE, BLUE_DK, ACC, ACC_T, FAINT = "#0072B2", "#005A8C", "#D55E00", "#F9E7D9", "#767676"
out = []
def rect(x,y,w,h,fill,stroke="none",sw=0,r=6):
    out.append(f'<rect x="{X(x):.1f}" y="{Y(y):.1f}" width="{X(w):.1f}" height="{Y(h):.1f}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def text(x,y,s,size,fill=INK,weight=400,anchor="start"):
    if "|" in s:
        parts=s.split("|"); step=size*1.25/H*100
        for i,p in enumerate(parts): text(x,y+(i-(len(parts)-1)/2)*step,p,size,fill,weight,anchor)
        return
    out.append(f'<text x="{X(x):.1f}" y="{Y(y):.1f}" font-family="Inter, Arial, sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>')
# board
out.append(f'<rect width="{W}" height="{H}" fill="{BG}"/>')
# Z1 title band 3.3-12.5
text(2.5,7.6,"Multimodal Misinformation Detection: What Does Each Kind of Evidence Tell Us?",19,INK,700)
text(2.5,10.9,"Authors [40 pt]  ·  Pace University, Seidenberg  ·  CS 668 Team 3 [32 pt]",13,GREY)
rect(92.0,4.0,5.5,7.8,"none",LINE,1.5,4); text(94.75,8.6,"logo",11,GREY,400,"middle")
# Z2 headline 13.9-30.6
rect(2.5,13.9,95,16.7,BLUE_DK,r=10)
text(50,20.6,"A misinformation score is only as strong",36,"#FFFFFF",600,"middle")
text(50,27.4,"as the axis it does not report.",36,"#FFFFFF",600,"middle")
# body 32.8-84.0
by, bh = 32.8, 51.2
# left bar 2.5-20.5
rect(2.5,by,18,bh,PANEL,r=10)
text(3.6,by+3.6,"Silent presenter [40 pt]",12,INK,700)
for i,s in enumerate(["Review: corpus + 37-field form","Four axes, one row per system","Text track setup (1 line)","Image track setup (1 line)","LAYA setup (1 line)","Novel part: count abstention","[bullets 26 pt]"]):
    text(3.6,by+8+i*4.2,"• "+s,11,INK if i<6 else GREY)
# centre 22.2-77.8
cx, cw = 22.2, 55.6
text(cx+cw/2,by+3.2,"Three detectors, three different ways to fail.  [54 pt]",19,INK,700,"middle")
text(cx+cw/2,by+6.3,"Row = detector. Column = an axis a claim can leave out. Marked cell = where it broke. [28 pt]",11,GREY,400,"middle")
gx, gy = cx, by+8.6
lab = 9.0; colw = (cw-lab)/4
hdr = 6.0; rowh = 9.4; lith = 5.6
cols = ["Evidence kind","Decision form","Claim form","Transfer kind"]
for j,c in enumerate(cols):
    text(gx+lab+colw*j+colw/2,gy+3.4,c,13,INK,700,"middle")
    text(gx+lab+colw*j+colw/2,gy+5.3,["What may it look at?","How does it decide?","What does it claim?","How far from home?"][j],9.5,GREY,400,"middle")
rows = [("Text","SVM + DistilBERT",["The article's|words","Score, then|cut at 0.5","Accuracy at home,|read abroad","New source;|short claims (LIAR)"],2,"Confidence did not travel"),
        ("Image","CLIP+DINOv2",["Pixels only","Score, then|threshold","Ranking (AUC)","Held-out generator;|outside source"],3,"Best image size reverses"),
        ("Combined","LAYA",["Image + caption,|plus retrieved text","Typed questions;|may say 'uncertain'","Macro-F1; risk|on decided items","New source,|same task"],0,"Signal on 1 of 3|benchmarks")]
for i,(r,sub,cells,acc,tag) in enumerate(rows):
    y0 = gy+hdr+i*rowh
    text(gx+0.6,y0+rowh/2,r,14,INK,700); text(gx+0.6,y0+rowh/2+2.6,sub,9.5,GREY)
    for j,c in enumerate(cells):
        x0 = gx+lab+colw*j
        if j==acc:
            rect(x0+0.3,y0+0.5,colw-0.6,rowh-1.0,ACC_T,ACC,3.5,8)
            text(x0+colw/2,y0+rowh/2-1.6,c,9,INK,400,"middle")
            text(x0+colw/2,y0+rowh/2+2.6,"▲ "+tag,8.5,INK,700,"middle")
        else:
            rect(x0+0.3,y0+0.5,colw-0.6,rowh-1.0,"#FFFFFF",LINE,1,8)
            text(x0+colw/2,y0+rowh/2+0.8,c,9,INK,400,"middle")
y0 = gy+hdr+3*rowh
text(gx+0.6,y0+lith/2+0.8,"Typical|reviewed system",9.5,FAINT,700)
for j,c in enumerate(["Image + caption","Direct label","Accuracy at home","None tested"]):
    x0 = gx+lab+colw*j
    rect(x0+0.3,y0+0.5,colw-0.6,lith-1.0,"none",LINE,1,8); text(x0+colw/2,y0+lith/2+0.8,c,9.5,FAINT,400,"middle")
text(cx+cw/2,by+bh+0.9,"Accent (vermillion border + light tint + ▲ label) is used only for the three failure cells.  [24 pt]",9.5,GREY,400,"middle")
# right bar 79.5-97.5
rx = 79.5
ph = (bh-2*2.2)/3
for k,(h,f) in enumerate([("Text: 99.5% home, 51.0% LIAR","dot plot vs majority line"),("Image: best size inside, worst outside","slope chart 32 px to 224 px"),("LAYA: count the 'uncertain'","three big numbers")]):
    y0 = by+k*(ph+2.2)
    rect(rx,y0,18,ph,PANEL,r=10)
    text(rx+1.0,y0+3.2,h,9.5,INK,700)
    rect(rx+1.0,y0+5.0,16,ph-9.5,"#FFFFFF",LINE,1,6); text(rx+9,y0+5.0+(ph-9.5)/2+0.8,f,10,GREY,400,"middle")
    text(rx+1.0,y0+ph-1.6,"row tag: evidence · decision · claim · transfer",8,GREY)
# bottom band 86.2-96.7
rect(2.5,86.2,45,10.5,"none",LINE,1.5,10)
text(3.6,90.6,"Print the row beside the number:",16,INK,700)
text(3.6,94.4,"evidence kind, decision form, claim form, transfer kind.",12.5,INK,600)
text(50.5,89.6,"Limits [24 pt, one line each]",11,INK,700)
for i,s in enumerate(["MMD-Agent 0.615 is above LAYA 0.6020","Test set scored once (n = 9,999), closed","Second human check of review: not yet done","Ranking fix registered, not yet run"]):
    text(50.5,91.9+i*1.45,"• "+s,9.5,INK)
for k,lbl in enumerate(["Demo","Code + paper"]):
    qx = 83.0+k*7.5
    rect(qx,86.6,5.2,6.9,"#FFFFFF",INK,1.5,2); text(qx+2.6,90.6,"QR",12,GREY,700,"middle"); text(qx+2.6,96.0,lbl,9.5,INK,600,"middle")
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+"".join(out)+"</svg>"
open("wireframe_48x36.svg","w").write(svg)
print("ok", W, H)
