import subprocess as sp,json
def mag(*args,data=None):
 return sp.check_output(['magick',*args],input=data)
rows=[]
def sheet(src,xs,ys,names):
 src='_sheets/'+src+'.png'
 w,h=map(int,mag('identify','-format','%w %h',src).split())
 xs=[round(x*w/480) for x in xs]+[w]
 ys=[round(y*w/480) for y in ys]+[h]
 it=iter(names.split())
 for t,b in zip(ys,ys[1:]):
  for l,r in zip(xs,xs[1:]):
   name=next(it)
   size=f'{r-l}x{b-t}'
   raw=bytearray(mag(src,'-crop',size+f'+{l}+{t}','+repage','-depth','8','rgba:-'))
   for i in range(0,len(raw),4):
    red,g,blue=raw[i:i+3]
    spill=min(red,blue)-g
    if spill>95:
     raw[i:i+4]=bytes(4)
    elif spill>18:
     raw[i]=max(0,red-spill)
     raw[i+2]=max(0,blue-spill)
   group=name.split('-')[0] if name.startswith(('tinsel','paint','conveyor','icon')) else 'item'
   scale={'tinsel':'166x166','paint':'192x','conveyor':'128x60!','icon':'40x40','item':'60x52'}[group]
   if group=='tinsel': scale='x166'
   mag('-size',size,'-depth','8','rgba:-','-trim','+repage','-sample',scale,'-bordercolor','none','-border','1','-trim','+repage',name+'.png',data=raw)
   a,d=map(int,mag('identify','-format','%w %h',name+'.png').split())
   print(name,a,d)
   rows.append(dict(name=name,file=name+'.png',w=a,h=d,anchor='bottom-center',group=group,frame=sum(x['group']==group for x in rows) if group not in ('icon','item') else 0))
sheet('tinsel',[0,162,305],[0],'tinsel-happy tinsel-worried tinsel-cheer')
sheet('paint',[0,240],[0,240],'paint-idle paint-work-1 paint-work-2 paint-blocked')
sheet('parts',[0,127,238,351],[0,125,239],'conveyor-1 conveyor-2 raw-log train-wood train-painted gift gift-tagged wrapped-log icon-build icon-paint icon-wrap icon-tag')
for item in rows:
 peers=[x for x in rows if x['group']==item['group']] if item['group']!='item' else [item]
 for key in ('w','h'):
  item[key]=max(x[key] for x in peers)
for item in rows:
 if item['group']=='tinsel': item['w']=196
 item['w']+=4
 item['h']+=4
 f=item['file']
 mag(f,'-background','none','-gravity','South','-extent',f"{item['w']-4}x{item['h']-4}{dict(zip(['tinsel-happy','tinsel-worried','tinsel-cheer'],[-2,2,8])).get(item['name'],0):+d}+0",'-bordercolor','none','-border','2','PNG32:'+f)
open('manifest.json','w').write(json.dumps(rows,indent=2)+'\n')
args=[]
for i,p in enumerate(rows):
 x=i%4*230
 y=i//4*208
 args+=['-fill','#bcbcbc' if (i+i//4)%2 else '#d0d0d0','-draw',f'rectangle {x},{y} {x+229},{y+207}',p['file'],'-geometry',f"+{x+(230-p['w'])//2}+{y+(178-p['h'])//2}",'-composite','-fill','#202020','-gravity','North','-annotate',f"{x+115-460:+d}+{y+179}",p['file'],'-gravity','NorthWest']
mag('-size','920x1040','xc:#bbb','-font','/System/Library/Fonts/Supplemental/Arial.ttf','-pointsize','15',*args,'_contact-sheet.png')
