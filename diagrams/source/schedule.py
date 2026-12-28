from PIL import Image,ImageDraw,ImageFont
from datetime import date,timedelta
from pathlib import Path
import os
if __name__=='__main__' and Path(__file__).parent.name=='source':os.chdir(Path(__file__).resolve().parents[1]/'png')
data=[
('A','需求與範圍','',2),('B','架構與介面','A',2),('C','網域與部署設定','A',2),('D','首頁與報名入口','B',4),('E','活動歸檔與晚會頁','B',5),('X','草擬兩張排程圖','',3),('Y','第 5 週作業一、二與影片','X',5),('F','整合與裝置測試','CDEY',3),('G','修正與驗收','F',3),('H','第一版部署','G',1),('W','國際魔術晚會','H',1),('I','英文入口與媒體版面','W',3),('J','報導上線、維護規劃','I',4),('K','Markdown 開發及上線','J',12),('L','核對發布結果','K',2),('M','第 10 週作業三、四','L',7),('N','展示準備與課堂討論','M',16),('O','幹部頁需求與改版','N',10),('P','文件核對與結案','O',11)]
es={};ef={};ls={};lf={}
for k,n,b,v in data:
 es[k]=max([ef[x] for x in b] or [0]);ef[k]=es[k]+v
for k,n,b,v in data[::-1]:
 lf[k]=min([ls[x] for x,_,pred,_ in data if k in pred]+[8 if k=='Y' else 82]);ls[k]=lf[k]-v
assert ef['P']==82 and ef['K']==36 and ef['M']==45 and ef['O']==71
def dt(i):return (date(2026,10,1)+timedelta(days=i)).strftime('%-m/%-d')
ink='#18263F';gray='#465972';red='#AB252F';teal='#006D67';blue='#285598';line='#BFCBD5'
def start(title,sub):
 global im,d
 im=Image.new('RGBA',(2400,1350));d=ImageDraw.Draw(im)
 t(120,92,'附錄   ／   作業二    ·    115-1 課堂規劃      10/1 至 12/21',33,red,1)
 t(120,194,title,68,ink,1);t(120,292,sub,38,gray)
def t(x,y,s,z=31,c=ink,b=0,a='lm'):
 f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-'+('Bold' if b else 'Regular')+'.ttc',z,index=3)
 d.text((x,y),str(s),font=f,fill=c,anchor=a)
def end(file,num,cap):
 t(120,1270,cap,28,gray);t(2270,1270,num,30,gray,0,'rm');im.save(file+'.png',optimize=True)
start('甘特圖｜晚會前交付第一版，分兩週完成十張圖','第 5 週完成兩張排程圖，第 10 週完成使用案例圖、類別圖、三張循序圖與三張活動圖。')
for x,s in [(121,'工作'),(622,'日期')]:t(x,375,s,32,ink,1)
def xx(i):return 860+17.2*i
for i,label in [(0,'10/1'),(8,'10/9'),(16,'10/17'),(24,'10/25'),(35,'11/5'),(45,'11/15'),(60,'11/30'),(70,'12/10'),(81,'12/21')]:
 t(xx(i),375,label,27,red,1,'mm');d.line((xx(i),405,xx(i),1210),line,2)
md=['|工作|日期|前置|O|M|P|天數|ES|EF|LS|LF|浮時|','|'+'---|'*12];rows=[]
for i,(k,n,b,v) in enumerate(data):
 y=427+i*42;dates=dt(es[k])+('–'+dt(ef[k]-1) if v>1 else '');c=blue if k in 'XYM' else red if i<=10 else teal
 t(123,y,k,30,c,1);t(180,y,n,30);t(622,y,dates,28);d.rounded_rectangle((xx(es[k]),y-12,xx(ef[k])-1,y+12),5,fill=c)
 tri=dict(A=(1,2,3),B=(1,2,3),C=(1,1.5,5),D=(2,3.5,8),E=(3,4.5,9),F=(1,3,5),G=(1,2.5,7),H=(0.5,1,1.5)).get(k,('–',)*3)
 row=[k+' '+n,dates,b or '–',*tri,v,es[k],ef[k],ls[k],lf[k],ls[k]-es[k]];rows.append(row);md.append('|'+'|'.join(map(str,row))+'|')
end('gantt',15,'10/18 英文入口、10/21 媒體報導、11/5 Markdown、12/10 幹部頁。展示日為 A 班 11/30、B 班 12/1。')
start('PERT／CPM｜第一版要徑為 16 天','紅色為晚會前的要徑。藍色為平行工作，綠色為晚會後按課程與版本日期安排的固定時段。')
def arrow(pts,c):
 d.line(pts,fill=c,width=5);x,y=pts[-1];d.polygon([(x,y),(x-18,y-10),(x-18,y+10)],fill=c)
def node(x,y,s,c,w=240):
 d.rounded_rectangle((x,y-43,x+w,y+43),13,outline=c,width=4);t(x+w/2,y,s,30,c,1,'mm')
for i,s in enumerate(['A 需求 2','B 架構 2','E 晚會頁 5','F 整合 3','G 驗收 3','H 部署 1','W 晚會 1']):
 x=120+315*i;node(x,585,s,red)
 if i:arrow([(x-75,585),(x,585)],red)
for x,y,s in [(750,406,'C 部署設定 2'),(750,718,'D 報名 4'),(120,845,'X 草擬 3'),(435,845,'Y 作業一、二 5')]:node(x,y,s,blue)
for pts in [[(360,585),(385,585),(385,406),(750,406)],[(990,406),(1024,406),(1024,560),(1065,560)],[(675,585),(709,585),(709,718),(750,718)],[(990,718),(1024,718),(1024,609),(1065,609)],[(360,845),(435,845)],[(675,845),(1044,845),(1044,620),(1065,620)]]:arrow(pts,blue)
t(1170,738,'C 可延 5 天，D 可延 1 天。',36,blue,1);t(1170,813,'X、Y 需在 10/8 當天或之前完成，沒有可用浮時。',34,ink)
t(120,959,'W 結束後，依序安排以下八個時段（單位為日曆天）',35,teal,1)
for i,s in enumerate(['I 版面 3','J 需求 4','K 開發 12','L 核對 2','M 作業 7','N 展示 16','O 改版 10','P 結案 11']):
 x=120+i*273;node(x,1068,s,teal,222)
 if i:arrow([(x-51,1068),(x,1068)],teal)
t(120,1170,'10/18 英文入口　　10/21 媒體報導　　11/5 Markdown 內容管理　　12/10 雙語幹部頁　　12/21 結案',33,ink)
end('pert',16,'起點為 A 與 X。晚會版要徑為 A、B、E、F、G、H。固定期限另行約束，排程未做單人資源平衡。')
start('三點估時與浮時｜全期 82 個日曆天','10/1 起算為 0。期望工期 TE = (O + 4M + P) / 6，O、M、P 分別為樂觀、最可能及悲觀天數。')
for i,row in enumerate([['工作','日期','前置','O','M','P','天數','ES','EF','LS','LF','浮時']]+rows):
 y=369+i*43;d.line((120,y+22,2270,y+22),line,1)
 for j,(x,v) in enumerate(zip([120,635,963,1120,1250,1380,1510,1650,1790,1930,2070,2210],row)):t(x,y,v,29,red if i==0 else ink,int(not i), 'lm' if j<2 else 'mm')
end('estimates',17,'「–」表示未採三點估時。ES、EF 為最早起訖，LS、LF 為最晚起訖。浮時 = LS − ES。課程與改版日期為規劃值。')
if Path(__file__).parent.name!='source':Path('table.md').write_text('\n'.join(md))
