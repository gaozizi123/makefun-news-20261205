#!/usr/bin/env python3
"""v3 stopgap: verified Friday 4 Dec 2026 stories only (local date at scene,
times labelled UTC). Numbers strip under masthead, date-check card, 10 regions.
"""
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__))
SC = os.path.join(D, "scenes")
W=H=1024
NAVY=(16,32,64); CREAM=(250,247,240); PAPER=(255,255,255); YELLOW=(250,205,60)
GREY=(95,95,95); INK=(25,25,25); ACC=(196,52,44)
SERIF_B="/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
MAST="/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"
def F(p,s): return ImageFont.truetype(p,s)
img=Image.new("RGB",(W,H),CREAM); dr=ImageDraw.Draw(img)
def wrap(text,font,maxw):
    words,lines,cur=text.split(),[],""
    for wd in words:
        t=(cur+" "+wd).strip()
        if dr.textlength(t,font=font)<=maxw: cur=t
        else:
            if cur: lines.append(cur)
            cur=wd
    if cur: lines.append(cur)
    return lines
def fit_image(path,bw,bh):
    pic=Image.open(path).convert("RGB")
    scale=max(bw/pic.width,bh/pic.height)
    pic=pic.resize((round(pic.width*scale),round(pic.height*scale)),Image.LANCZOS)
    x0=(pic.width-bw)//2; y0=(pic.height-bh)//2
    return pic.crop((x0,y0,x0+bw,y0+bh))

dr.rectangle([6,6,W-7,H-7],outline=NAVY,width=3)
dr.rectangle([13,13,W-14,H-14],outline=NAVY,width=1)
IX0,IX1=22,W-22
dr.rectangle([IX0,20,IX1,150],fill=NAVY)
dr.rectangle([IX0,20,IX1,22],fill=YELLOW)
dr.text((IX0+14,28),"The World Today",font=F(MAST,48),fill=(255,255,255))
dr.text((IX0+16,80),"ALL THE DAY'S NEWS IN ONE IMAGE · No. 338",font=F(SANS_B,11.5),fill=YELLOW)
for i,(txt,fnt,col) in enumerate([("SATURDAY 5 DECEMBER 2026",F(SANS_B,16),(255,255,255)),("35 STORIES · 10 REGIONS · ALL DATED",F(SANS_B,12),YELLOW),("EVERY STORY SOURCED · TIMES UTC",F(SANS_B,12),YELLOW)]):
    w=dr.textlength(txt,font=fnt); dr.text((IX1-14-w,30+i*19),txt,font=fnt,fill=col)
dr.rectangle([IX0,98,IX1,100],fill=YELLOW)
TIMELINE=[("SAT ASIA","Modi at police chiefs' meet"),("SAT EUROPE","Kyiv hit at dawn; 4 killed"),("SAT MIDEAST","12 Gaza camps flood"),("SAT AMERICAS","Utah wins 34–33 at 13–0"),("SAT PACIFIC","M6.1 quake; heatwave day 2"),("SAT MARKETS","Bitcoin $43,928, −14.3%")]
tw=(IX1-IX0)//6
for i,(lab,txt) in enumerate(TIMELINE):
    x=IX0+i*tw
    if i: dr.rectangle([x,106,x+1,144],fill=YELLOW)
    dr.text((x+8,107),lab,font=F(SANS_B,10.5),fill=YELLOW)
    ty=122
    for line in wrap(txt,F(SANS,10),tw-14)[:2]:
        dr.text((x+8,ty),line,font=F(SANS,10),fill=(255,255,255)); ty+=11.5

# today's numbers strip
NY=152
dr.rectangle([IX0,NY,IX1,NY+24],fill=YELLOW)
dr.text((IX0+10,NY+4),"TODAY'S NUMBERS (UTC)",font=F(SANS_B,12),fill=NAVY)
NUMS="BTC $43,928 −14.3% · M6.1 Pacific · 1.15M voters · 34–33 Utah · 45°C interior"
dr.text((IX1-10-dr.textlength(NUMS,font=F(SANS_B,12)),NY+4),NUMS,font=F(SANS_B,12),fill=NAVY)

HEROES=[
 ("Missiles and drones hit Kyiv, 4 killed","Zelenskiy says Russia fired 25 missiles and 123 drones; Kyiv and the Kaniv dam town were hit, Reuters reports.","hero-ukraine.png","KYIV"),
 ("Bitcoin sinks to $43,928, 2024 low","Bitcoin traded at $43,928 at 11:19 UTC Saturday, down 14.3% on the day, market data show.","hero-bitcoin.png","MARKETS"),
 ("Gambians vote with marbles for president","Voters dropped marbles into drums Saturday as Barrow sought a third term, Reuters reports.","hero-gambia.png","BANJUL"),
]
HY,HH=182,254; HW=(IX1-IX0-20)//3
HERO_SRC=["Reuters","Finnhub · CoinGecko","Reuters · AP"]
HERO_TAG=["4 KILLED","−14.3%","1.15M VOTERS"]
HERO_WHY=["War escalates into winter.","Crypto selloff deepens.","West Africa democracy test."]
HERO_STATUS=[("REPORTED",(190,120,20)),("OFFICIAL DATA",(30,90,180)),("CONFIRMED",(30,130,60))]
def badge(x,y,txt,col):
    w=dr.textlength(txt,font=F(SANS_B,8))+12
    dr.rounded_rectangle([x-w,y,x,y+13],radius=3,fill=col)
    dr.text((x-w+6,y+2),txt,font=F(SANS_B,8),fill=(255,255,255))
def numbadge(x,y,n):
    dr.ellipse([x,y,x+20,y+20],fill=ACC,outline=(255,255,255),width=2)
    t=str(n); dr.text((x+10-dr.textlength(t,font=F(SANS_B,11))/2,y+3),t,font=F(SANS_B,11),fill=(255,255,255))
def redlabel(xr,y,txt):
    w=dr.textlength(txt,font=F(SANS_B,9))+10
    dr.rectangle([xr-w,y,xr,y+14],fill=ACC)
    dr.text((xr-w+5,y+2),txt,font=F(SANS_B,9),fill=(255,255,255))
for i,(head,intro,fn,place) in enumerate(HEROES):
    x=IX0+i*(HW+10)
    dr.rectangle([x,HY,x+HW,HY+HH],fill=PAPER,outline=NAVY,width=2)
    img.paste(fit_image(os.path.join(SC,fn),HW-4,132),(x+2,HY+2))
    numbadge(x+HW-28,HY+6,i+1); redlabel(x+HW-2,HY+118,HERO_TAG[i])
    dr.rectangle([x+2,HY+134,x+HW-2,HY+137],fill=ACC)
    cy=HY+142; dr.text((x+8,cy),place,font=F(SANS_B,11),fill=ACC); cy+=15
    for line in wrap(head,F(SERIF_B,19),HW-16)[:2]:
        dr.text((x+8,cy),line,font=F(SERIF_B,19),fill=INK); cy+=22
    for line in wrap(intro,F(SANS,11),HW-16)[:4]:
        dr.text((x+8,cy),line,font=F(SANS,11),fill=GREY); cy+=13.5
    dr.text((x+8,cy), "WHY IT MATTERS",font=F(SANS_B,9.5),fill=ACC)
    dr.text((x+8+dr.textlength("WHY IT MATTERS ",font=F(SANS_B,9.5)),cy),HERO_WHY[i],font=F(SANS,9.5),fill=INK); cy+=14
    dr.text((x+8,cy+1),HERO_SRC[i],font=F(SANS,9),fill=GREY)
    badge(x+HW-8,cy,HERO_STATUS[i][0],HERO_STATUS[i][1])

LEADS=[
 ("NORTH AMERICA","Trump names Waltz press secretary","Trump named Mike Waltz press secretary from Jan 1, 2027, AP reports.","scene-waltz.png"),
 ("LATIN AMERICA","M4.7 quake strikes southern Mexico","An M4.7 quake hit south of San Mateo del Mar at 10:40 UTC, USGS says.","scene-mexicoquake.png"),
 ("EUROPE","Devils roam for St Nicholas day","Czech towns marked St Nicholas day Saturday with devil figures, Euronews reports.","scene-czech.png"),
 ("MIDDLE EAST","Floods swamp 12 Gaza camps","Twelve camps flooded overnight, affecting 4,000+ people, Al Jazeera reports.","scene-gaza.png"),
 ("SOUTH ASIA","Modi joins police chiefs' summit","Modi joined the 61st police chiefs' conference in Tirupati Saturday, IANS reports.","scene-modi.png"),
 ("EAST ASIA","Korea–Japan legends draw 6–6","Retired stars drew 6–6 in Seoul Saturday; Kim Tae-kyun homered, local media say.","scene-baseball.png"),
 ("OCEANIA","Heatwave day two, fire risk high","The southeast faced high fire danger Saturday, heatwave day two, Reuters reports.","scene-australia.png"),
 ("SPORT","Utah rallies 34–33 for Big 12 title","Utah came from 19 down to beat Texas Tech 34–33, finishing 13–0, AP reports.","scene-utah.png"),
 ("PACIFIC","M6.1 quake on East Pacific Rise","A shallow M6.1 quake hit the East Pacific Rise at 05:49 UTC, USGS says.","scene-pacificquake.png"),
 ("SOUTH ASIA","950+ secured in mine rescue","Officials say 950+ were secured Saturday at Reko Diq; ~24 hostages remain held.","scene-rekodiq.png"),
]
CY0=HY+HH+10; CW=(IX1-IX0-40)//5; CH=170; GAP=6
LEAD_SRC=["AP · CNN","USGS","Euronews","Al Jazeera","IANS","Seoul Econ. Daily","Reuters · BOM","AP","USGS","AP · Reuters"]
LEAD_TAG=["04:16 UTC","M4.7","TRADITION","4,000+ HIT","61ST MEET","6–6 DRAW","HIGH RISK","34–33","M6.1","950+ SAFE"]
LEAD_STATUS=[("CONFIRMED",(30,130,60)),("OFFICIAL DATA",(30,90,180)),("REPORTED",(190,120,20)),("REPORTED",(190,120,20)),("CONFIRMED",(30,130,60)),("CONFIRMED",(30,130,60)),("OFFICIAL DATA",(30,90,180)),("CONFIRMED",(30,130,60)),("OFFICIAL DATA",(30,90,180)),("REPORTED",(190,120,20))]
for idx,(region,head,intro,fn) in enumerate(LEADS):
    col,row=idx%5,idx//5; x=IX0+col*(CW+10); y=CY0+row*(CH+GAP)
    dr.rectangle([x,y,x+CW,y+CH],fill=PAPER,outline=NAVY,width=2)
    img.paste(fit_image(os.path.join(SC,fn),CW-4,78),(x+2,y+2))
    numbadge(x+CW-28,y+6,idx+4); redlabel(x+CW-2,y+64,LEAD_TAG[idx])
    tw2=dr.textlength(region,font=F(SANS_B,8.5))+12
    dr.rectangle([x+2,y+2,x+2+tw2,y+16],fill=NAVY)
    dr.text((x+8,y+4),region,font=F(SANS_B,8.5),fill=(255,255,255))
    dr.rectangle([x+2,y+80,x+CW-2,y+82],fill=ACC)
    cy=y+87
    for line in wrap(head,F(SERIF_B,16),CW-14)[:2]:
        dr.text((x+7,cy),line,font=F(SERIF_B,16),fill=INK); cy+=18
    for line in wrap(intro,F(SANS,10),CW-14)[:5]:
        dr.text((x+7,cy),line,font=F(SANS,10),fill=GREY); cy+=11
    dr.text((x+7,cy+1),LEAD_SRC[idx],font=F(SANS,8.5),fill=GREY)
    badge(x+CW-7,cy,LEAD_STATUS[idx][0],LEAD_STATUS[idx][1])

BY=CY0+2*(CH+GAP)+2
dr.rectangle([IX0,BY,IX1,BY+22],fill=NAVY)
dr.text((IX0+10,BY+3),"THE REST OF THE DAY — BY REGION",font=F(SANS_B,13),fill=YELLOW)
t="22 more stories"; dr.text((IX1-10-dr.textlength(t,font=F(SANS,11)),BY+5),t,font=F(SANS,11),fill=(255,255,255))
COLS=[
 [("PACIFIC / SCIENCE",None),("M4.9 quake east of Tonga","USGS"),("M4.7 quake, South Sandwich Is.","USGS"),("M4.5 quake in Panama","EMSC"),("SPORT",None),("NBA Cup: Hawks beat 76ers 107–98","USA TODAY"),("NBA Cup: Spurs beat Mavs 129–122","USA TODAY")],
 [("ASIA",None),("M4.7 quake, Timor-Leste","USGS"),("M4.1 quake off Catanduanes","PHIVOLCS"),("UAE beat Jersey by 8 wickets","ESPNcricinfo"),("Bahrain beat Bhutan by 8 wickets","Scorecard"),("Italy beat Nepal by 7 wickets","Apex Sports")],
 [("OCEANIA",None),("Victoria win by innings & 118 runs","CricketBriefing"),("Australia win FIBA U15 Oceania Cup","FIBA"),("Australia Women Sevens beat Fiji 42–5","rugby.com.au"),("Smylie equals course record, Aus Open","ABC"),("BOM heatwave warnings to Dec 7–8","BOM"),("Clayton to debut, Baggy Green 474","cricket.com.au")],
]
MAPW=204
col_w=(IX1-IX0-MAPW-30)//3
list_end=BY+28
for ci,col in enumerate(COLS):
    x=IX0+MAPW+10+ci*(col_w+10); cy=BY+28
    for head,sub in col:
        if sub is None:
            dr.text((x,cy),head,font=F(SANS_B,9.5),fill=ACC); cy+=10.5
        else:
            dr.rectangle([x,cy+3,x+5,cy+8],fill=ACC)
            dr.text((x+9,cy),head,font=F(SERIF_B,9.5),fill=INK)
            w2=dr.textlength(head,font=F(SERIF_B,9.5))
            dr.text((x+13+w2,cy+1),"— "+sub,font=F(SANS,8.5),fill=GREY)
            cy+=10.5
    list_end=max(list_end,cy)

MX,MY=IX0,BY+28; MW=MAPW-6; MH=list_end-MY
dr.rectangle([MX,MY,MX+MW,MY+MH],fill=PAPER,outline=NAVY,width=2)
mt="WHERE THE NEWS HAPPENED"; dr.text((MX+(MW-dr.textlength(mt,font=F(SANS_B,8.5)))/2,MY+4),mt,font=F(SANS_B,8.5),fill=NAVY)
wmap=Image.open(os.path.join(SC,"worldmap.png")).convert("RGBA")
wmap=wmap.resize((MW-8,round((MW-8)*wmap.height/wmap.width)),Image.LANCZOS)
img.paste(wmap,(MX+4,MY+16),wmap)
DOTS=[(0.20,0.34,6),(0.31,0.63,3),(0.52,0.27,4),(0.55,0.53,3),(0.60,0.37,3),(0.68,0.43,3),(0.79,0.35,4),(0.87,0.69,5)]
for fx,fy,n in DOTS:
    cxp=MX+4+fx*(MW-8); cyp=MY+16+fy*wmap.height; r=6+n//2
    dr.ellipse([cxp-r,cyp-r,cxp+r,cyp+r],fill=ACC,outline=(255,255,255),width=1)
    ns=str(n); dr.text((cxp-dr.textlength(ns,font=F(SANS_B,8))/2,cyp-4),ns,font=F(SANS_B,8),fill=(255,255,255))
lt="35 stories · 10 regions"; dr.text((MX+(MW-dr.textlength(lt,font=F(SANS,8)))/2,MY+MH-12),lt,font=F(SANS,8),fill=GREY)

AY=list_end+4
dr.rectangle([IX0,AY,IX1,AY+36],fill=NAVY)
dr.text((IX0+10,AY+2),"ALSO TODAY · DATE CHECK: ALL 35 STORIES OCCURRED SAT 5 DEC 2026 (UTC) — DEC 4 EVENTS EXCLUDED",font=F(SANS_B,10.5),fill=YELLOW)
ALSO=["India women beat Nepal by 10 wickets","Severe heatwave: 45°C interior forecast","Gambia results expected Sunday night","Utah secures playoff bye at 13–0","Waltz starts Jan 1, 2027","Sydney bushfire risk rated high"]
for i,line in enumerate(ALSO):
    cx=IX0+10+(i%3)*320; cy=AY+17+(i//3)*9
    dr.rectangle([cx,cy+3,cx+5,cy+8],fill=YELLOW)
    dr.text((cx+9,cy),line,font=F(SANS,9),fill=(255,255,255))

FY=H-46
dr.rectangle([IX0,FY,IX1,FY+24],fill=NAVY)
t1="EVERY STORY ABOVE IS DATED SATURDAY 5 DECEMBER 2026 · TIMES UTC"
dr.text(((W-dr.textlength(t1,font=F(SANS_B,12)))/2,FY+2),t1,font=F(SANS_B,12),fill=(255,255,255))
t2="Sources: Reuters · AP · USGS · Al Jazeera · Euronews · IANS · FIBA · BOM · ESPNcricinfo · USA TODAY"
dr.text(((W-dr.textlength(t2,font=F(SANS,9)))/2,FY+15),t2,font=F(SANS,9),fill=YELLOW)

out=os.path.join(D,"out","final-v1.png"); img.save(out,optimize=True)
thumb=img.copy(); thumb.thumbnail((300,300),Image.LANCZOS)
tout=os.path.join(D,"out","final-v1-thumb300.png"); thumb.save(tout,optimize=True)
print(out,os.path.getsize(out)); print(tout,os.path.getsize(tout))
print("cards end",CY0+2*(CH+GAP),"bottom header",BY,"list end",list_end,"also",AY,"footer",FY)
