"""Símbolos e ilustraciones vectoriales originales."""
import math
from markupsafe import Markup

def icon(name):
    paths={
        'menu':'M3 6h18M3 12h18M3 18h18','right':'M3 12h17m-7-7 7 7-7 7',
        'outside':'M6 18 18 6M7 6h11v11','downright':'M5 5l13 13M6 18h12V6',
        'down':'M12 3v17M5 13l7 7 7-7','left':'M21 12H4m7-7-7 7 7 7',
        'reset':'M4 10a8 8 0 1 1 .6 6M4 4v6h6','play':'M7 4v16l13-8Z',
        'close':'M5 5l14 14M5 19 19 5','save':'M12 3v12M6 10l6 6 6-6M4 17v4h16v-4',
        'github':'M12 .9C5.8.9.9 5.9.9 12.1c0 4.9 3.2 9.1 7.6 10.6.6.1.8-.2.8-.6v-2.2c-3.1.7-3.7-1.3-3.7-1.3-.5-1.3-1.2-1.6-1.2-1.6-1-.7.1-.7.1-.7 1.1.1 1.7 1.1 1.7 1.1 1 1.8 2.6 1.3 3.2 1 .1-.7.4-1.2.7-1.5-2.5-.3-5.1-1.2-5.1-5.5 0-1.2.4-2.2 1.1-3.1-.1-.3-.5-1.4.1-3 0 0 .9-.3 3.1 1.2a10.6 10.6 0 0 1 5.6 0c2.1-1.5 3.1-1.2 3.1-1.2.6 1.6.2 2.7.1 3 .7.9 1.1 1.9 1.1 3.1 0 4.3-2.6 5.2-5.1 5.5.4.4.8 1.1.8 2.2v3c0 .4.2.7.8.6a11.2 11.2 0 0 0 7.5-10.6C23.1 5.9 18.2.9 12 .9Z'
    }
    paint='fill="currentColor"' if name in ('github','play') else 'fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"'
    return Markup(f'<svg class="icon" aria-hidden="true" viewBox="0 0 24 24" {paint}><path d="{paths[name]}"/></svg>')

def glyph(uid):
    k=int(uid)
    p=[(round(41+(29+3*math.sin(2*i))*math.cos(i*.57)),round(28+20*math.sin(i*.57))) for i in range(11)]
    d=''
    if k==1:
        p += [(20,19),(39,13),(56,40),(60,11),(21,39),(71,18),(46,51)]
    if k==2:
        p=[(8,35),(25,8),(38,28),(51,12),(73,35),(48,48)]
        d='<path d="M8 35 25 8 38 28 51 12 73 35 48 48 8 35 38 28 48 48M38 28 73 35M25 8 51 12" fill="#ccdcff"/>'
    if k==3:
        p=[];d='<path stroke-width="3" d="M6 9H61M6 17H39M6 25H25M6 33H12"/><path stroke="#cf4918" stroke-width="3" d="M31 42H74M39 50H54"/>'
    if k==4:
        p=[(16,37),(20,26),(35,40),(30,17),(52,20)]
        d='<path d="M8 2V51H78M8 51 72 2" stroke="#7e8daa"/><path d="M30 17l10 10m12-7 4 5" stroke="#c24118"/>'
    if k==5:
        p=[(40,5),(40,15),(40,41),(40,51)]
        d='<path d="M40 5V15C9 18 9 38 40 41V51M40 15C71 18 71 38 40 41"/>'
    if k==6:
        p=[];d='<path d="M2 48 31 8 47 30 58 16 79 48" fill="#d7e4ff"/><path stroke="#c84117" d="M33 48 47 30 61 48"/>'
    if k==7:
        p=[];d='<path d="M5 44 Q25 46 43 26T76 14M5 11Q23 8 43 26T76 47" stroke-width="2.5"/><path d="M6 31Q37 46 76 25" stroke="#cc4314"/>'
    if k==8:
        p=[];d='<path d="M18 3H53L65 15V52H18Z M53 3V15H65 M26 23H56M26 30H56M26 37H42M26 44H36"/><path stroke="#cc4314" stroke-width="3" d="m46 41 6 5 15-19"/>'
    dots=''.join(f'<circle cx="{x}" cy="{y}" r="2.65" fill="#1f4bdb" stroke="none"/>' for x,y in p)
    return Markup(f'<svg class="glyph" viewBox="0 0 82 56" fill="none" stroke="#204cd4" stroke-width="1.6" aria-hidden="true">{d}{dots}</svg>')

def miniature(slug):
    """Viñetas de la galería. Las cifras se calculan en el simulador correspondiente."""
    import random
    from math import sin,cos,pi
    rng=random.Random(2027)
    blue="#2149d7"
    red="#c3451a"
    out=[]
    def path(P,c=blue,width=2.3,fill="none"):
        s=" ".join(f"{x:.2f},{y:.2f}" for x,y in P)
        out.append(f'<polyline points="{s}" fill="{fill}" stroke="{c}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"/>')
    def dot(x,y,r=3.7,c=blue):
        out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{c}" stroke="#f1f4fb" stroke-width="1.25"/>')
    def label(x,y,txt,c="#14274b",size=13):
        out.append(f'<text x="{x}" y="{y}" font-family="DM,sans-serif" font-size="{size}" font-weight="600" text-anchor="middle" fill="{c}">{txt}</text>')
    if slug=="agenda":
        for i,slots in enumerate([["AB","AC","BC",""],["A","B","C","ABC"]]):
            x=74+i*148
            color=red if i else blue
            for j,slot in enumerate(slots):
                for k,name in enumerate("ABC"):
                    u=x-45+30*j
                    y=22+k*14
                    path([(u-10,y),(u+10,y)],color if name in slot else "#cdd6e8",6)
            pts=[(x-48,154),(x,78),(x+48,154)]
            path(pts+pts[:1],color,2.5,"#ffe1ce" if i else "none")
            for X,Y in pts: dot(X,Y,5,color)
    if slug=="promedios":
        for i in range(6):
            x=27+53*(i//3)
            path([(x,43+18*i),(x+38,43+18*i)],blue,3)
            if i<3:
                for dx in (0,53):
                    path([(176+dx,43+18*i),(214+dx,43+18*i)],red,3)
        for dx in (0,149):
            path([(22+dx,166),(46+dx,146),(70+dx,166),(76+dx,166),(100+dx,146),(124+dx,166)],blue,2.6)
        label(74,23,"A")
        label(221,23,"B")
    if slug=="densidad":
        p=[(80+54*cos(i*pi/4),88+54*sin(i*pi/4)) for i in range(8)]
        path(p+p[:1],blue,2.6)
        for x,y in p:
            path([(x,y),(80,88)],"#aebcdb",1.5)
            dot(x,y,5,blue)
        dot(80,88,6,red)
        path([(168,30),(168,150),(290,150)],"#879abb",1.6)
        path([(213,32),(213,104),(281,104),(281,32),(213,32)],blue,1.2,"#c6d6ff")
        path([(168,150),(288,30)],red,2.5)
        path([(168,94),(288,94)],blue,2.7)
    if slug=="discos":
        for x,y,r,c in [(110,108,45,blue),(195,108,54,"#126c60"),(160,39,37,red)]:
            out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-width="1.7"/>')
            dot(x,y,4,c)
    if slug=="pasillos":
        P=[(66+89*(i%3),44+92*(i//3)) for i in range(6)]
        path([P[i] for i in [0,1,2,5,4,3]],blue,3)
        path([P[1],P[4]],red,3.4)
        for i,(x,y) in enumerate(P):
            dot(x,y,5)
            label(x,y+(-12 if i<3 else 23),"ABCDEF"[i])
    if slug=="zigzag":
        for y,a,b,c in [(51,0,2,red),(89,1,1,blue),(127,0,1,blue)]:
            path([(63+92*a,y),(63+92*b,y)],c,4)
            for i in (a,b):dot(63+i*92,y,5,c)
        for x,v in [(63,"X"),(109,"→"),(155,"U"),(201,"←"),(247,"Y")]:
            label(x,23,v)
    if slug=="bifiltracion":
        for i in range(4):
            for j in range(2):
                x,y=62+62*i,58+67*j
                path([(x-23,y-21),(x+23,y-21),(x+23,y+21),(x-23,y+21),(x-23,y-21)],
                     "#aebfe0",1.4,"#d9e4ff" if i==2 else "#fafbff")
                label(x,y+5,str(int(i==2)),blue,17)
        path([(38,155),(186,155),(186,28),(271,28)],red,2.5)
    if slug=="cuadrado":
        a,b,c,d=P=[(94,29),(216,29),(216,151),(94,151)]
        path([a,b,c,a],blue,2,"#bbd0ff")
        path([c,d,a,c],blue,2,"#fcdfd1")
        path([a,c],red,2.6)
        for i,(x,y) in enumerate(P):
            dot(x,y,5)
            label(x+(16 if i in (1,2) else -16),y+5,"ABCD"[i])
    if slug in ("aristas","equilatero"):
        P=[(155+71*cos(i*2*pi/3-pi/2),94+71*sin(i*2*pi/3-pi/2)) for i in range(3)]
        if slug=="equilatero":
            P=[(155+(x-155)*.664,90+(y-94)*.664) for x,y in P]
            for x,y in P:
                out.append(f'<circle cx="{x}" cy="{y}" r="42" fill="{blue}" fill-opacity=".12" stroke="{blue}" stroke-width="1.4"/>')
        path(P+[P[0]],blue,2)
        for i,(x,y) in enumerate(P):
            dot(x,y,4.2,c=red)
            if slug=="aristas":
                label(x+(0,26,-23)[i],y+(-10,13,13)[i],["Ana","Beto","Celia"][i])
    if slug in ("seis","siete"):
        for a in ([155] if slug=="seis" else [81,229]):
            r=78 if slug=="seis" else 57
            P=[(a+r*cos(i*pi/3),90+r*sin(i*pi/3)) for i in range(6)]
            path(P+[P[0]])
            for x,y in P:dot(x,y,5)
            if a==229:dot(a,90,6,red)
    if slug=="pivotes":
        for j,col in enumerate(((0,1,0,1),(0,0,1,1))):
            for i,x in enumerate(col):
                y=27+36*i
                out.append(f'<rect x="{90+76*j}" y="{y}" width="56" height="31" rx="3" fill="{red if i==3 else blue if x else "#c9d8f9"}"/>')
                label(118+76*j,y+22,str(x),"white" if x else "#172f66",17)
        label(156,97,"+",size=19)
    if slug=="borrar":
        path([(87,23),(87,149),(216,149)],"#7688b4",1.5)
        path([(87,149),(207,29)],"#46629b",1.6)
        for k in (2,5,8):
            label(87+k*12,166,k,size=10)
            label(74,153-k*12,k,size=10)
        out.append('<path d="M111 53H147V89H111Z M111 53L147 89" stroke="#b0481f" stroke-dasharray="4 3" fill="none"/>')
        dot(111,53,5);dot(147,89,5,red)
        label(118,37,"(2, 8)",blue);label(188,93,"(t, t)",red)
    if slug=="esquinas":
        for x,y,c in [(94,29,blue),(155,90,red)]:
            out.append(f'<rect x="{x}" y="{y}" width="61" height="61" stroke="{c}" stroke-width="1.65" fill="{c}" fill-opacity=".16"/>')
        dot(155,90,4.5,"#152949")
    if slug=="alturas":
        path([(31,32),(31,134),(283,134)],"#788fbc",1.4)
        for i in range(7):label(31+41*i,153,str(i),size=11)
        for x,c in [(31,blue),(113,red)]:
            path([(x,134),(x+82,52),(x+164,134)],c,2.4,c+"1a")
        dot(154,93,4,"#162d61")
        label(154,78,"(3, 1)",size=12)
    if slug=="trayectorias":
        path([(41,28),(41,145),(268,145)],"#788fbc",1.4)
        path([(41,120),(259,30)],blue,2.6)
        path([(41,30),(259,120)],red,2.6)
        for i in range(3):
            label(41+109*i,161,("0","0.5","1")[i],size=10);label(27,124-45*i,i+2,size=10)
        dot(150,75,4,"#102449")
        for x,y in [(41,120),(259,30),(41,30),(259,120)]:dot(x,y,4,red if x==41 and y==30 or x==259 and y==120 else blue)
        label(278,149,"u")
    if slug=="observacion":
        for i in range(126):
            a=rng.uniform(0,2*pi);r=math.sqrt(rng.uniform(35**2,70**2))
            dot(155+r*cos(a),89+r*sin(a),2.6)
        dot(155,89,5,red)
    if slug=="rips":
        P=[(48,106),(70,56),(110,33),(127,74),(181,48),(136,135),(191,118),(244,133),(251,70),(98,129)]
        for i,j,k in [(0,1,9),(1,2,3),(1,3,9),(2,3,4),(3,9,5),(5,6,9),(7,6,8)]:
            path([P[i],P[j],P[k],P[i]],blue,1.45,"#bfd0ff")
        path([P[4],P[8]],blue,1.5)
        for p in P:dot(*p,4.8)
    if slug=="cech":
        P=[(155,56),(119,118),(191,118)]
        for x,y in P:out.append(f'<circle cx="{x}" cy="{y}" r="38" fill="#2149d7" fill-opacity=".12" stroke="{blue}" stroke-width="1.3"/>')
        path(P+[P[0]],red,1.8)
        for p in P:dot(*p,4.7)
    if slug=="reduccion":
        for i in range(8):
            for j in range(12):
                c=blue if j>i and j-i in (2,4) else "#d3dff5"
                if j-i==2 and i in (2,4,6):c=red
                out.append(f'<rect x="{65+j*15}" y="{30+i*15}" width="12" height="12" fill="{c}"/>')
    if slug=="hexagono":
        P=[(155+74*cos(i*pi/3),90+74*sin(i*pi/3)) for i in range(6)]
        path(P+[P[0]])
        for p in P:dot(*p,5)
        path([(81,90),(192,90)],red,1.5)
        dot(192,90,6,red)
    if slug=="estabilidad":
        path([(63,27),(63,145),(248,145)],"#8da2cd",1.5)
        path([(63,145),(236,27)],"#8da2cd",1.5)
        for x,y,dx,dy in [(87,60,19,15),(134,33,30,9),(119,89,9,8),(88,115,8,7)]:
            path([(x,y),(x+dx,y+dy)],"#166250",1.6)
            dot(x,y,5);dot(x+dx,y+dy,5,red)
    if slug=="costo":
        for i in range(5):
            for j,c in enumerate((blue,red)):
                h=int(13*(i+1)**1.4*(1-j*.35))
                out.append(f'<rect x="{58+41*i+15*j}" y="{151-h}" width="11" height="{h}" fill="{c}"/>')
    if slug=="reeb":
        for i in range(18):
            a=i*pi/9
            path([(155+(61+29*cos(j*pi/28))*cos(a),90+(.55*(61+29*cos(j*pi/28))*sin(a))+27*sin(j*pi/28)) for j in range(57)],blue,1.2)
        for y in (56,124):
            path([(155+29*cos(j*pi/28),y+26*sin(j*pi/28)) for j in range(57)],red,2.5)
    if slug=="cubico":
        for i in range(7):
            for j in range(7):
                c=blue if max(abs(3-i),abs(3-j))==2 else "#cfdbfa"
                if i==j==3:c=red
                out.append(f'<rect x="{88+19*i}" y="{24+19*j}" width="17" height="17" fill="{c}"/>')
    if slug=="mapper":
        P=[(41,90),(84,90),(126,46),(183,39),(126,125),(174,139),(213,99),(264,77)]
        path([P[i] for i in (0,1,2,3,6,7)],"#8297c0",2.6)
        path([P[i] for i in (1,4,5,6)],"#8297c0",2.6)
        for i,p in enumerate(P):dot(*p,[7,14,10,8,9,12,10,8][i],red if i in (4,2) else blue)
    if slug=="panoramas":
        path([(45,140),(130,31),(173,86),(202,48),(265,140)],blue,2.5,"#dbe5ff")
        path([(121,140),(173,86),(222,140)],red,2.5,"#ffded1")
        path([(143,140),(176,109),(205,140)],blue,2)
    if slug=="redes":
        for k in range(2):
            P=[(89+132*k+50*cos(i*pi/3),90+50*sin(i*pi/3)) for i in range(6)]
            if not k:
                path([P[i] for i in [5,0,1,5]],blue,2,"#d7e1ff")
                path([P[i] for i in [2,3,4,2]],blue,2,"#d7e1ff")
            else:
                path(P+[P[0]],red,2.5)
            for p in P:dot(*p,4.5,red if k else blue)
    if slug=="retardos":
        path([(38+i*1.2,90+31*sin(i*.14)) for i in range(92)])
        for i in range(24):dot(222+48*sin(i*pi/12),90+48*cos(i*pi/12),3.4,red)
    if slug=="vineyards":
        path([(52,42),(261,140)],blue,3.2)
        path([(52,140),(261,42)],red,3.2)
        for x,y in ((52,42),(261,140),(52,140),(261,42),(156,91)):dot(x,y,5.5)
    if slug in ("cabeceras", "temperatura"):
        from regionales import regionales
        datos=regionales()[slug]
        if slug=="cabeceras":
            for _,_,lon,lat,n,_ in datos:
                dot(155+(lon+111.6)*21,90-(lat-29.5)*24,2.8,red if n>100000 else blue)
        else:
            v=[t[1] for t in datos[-48:]]
            path([(25+i*5.5,90-(x-25)*4.7) for i,x in enumerate(v)],blue,2)
            for i in (6,9):dot(25+i*5.5,90-(v[i]-25)*4.7,4.4,red)
    if slug=="golfo":
        import csv
        from pathlib import Path
        with (Path(__file__).resolve().parent.parent/"docs/datos/golfo.csv").open(encoding="utf-8") as f:
            for row in csv.DictReader(f):
                x=155+32*cos(28.5*pi/180)*(float(row["longitude"])+112)
                y=90-32*(float(row["latitude"])-28.5)
                mag=float(row["mag"])
                dot(x,y,2.3+(mag-4.5)*.9,red if mag>=5.5 else blue)
    return Markup('<svg viewBox="0 0 310 180" aria-hidden="true">'+''.join(out)+'</svg>')
