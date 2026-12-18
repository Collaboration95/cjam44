const run=(...args)=>require('child_process').execFileSync('magick',args,{maxBuffer:1e7})
const src=run('_sheets/stations-v2.png','-depth','8','rgba:-')
let files=require('../manifest.json').slice(20,36)
for(let i=0;i<16;i++){
 const row=i>>2,col=i%4,out=Buffer.alloc(196*188*4)
 for(let y=2;y<186;y++)for(let x=2;x<194;x++){
 let work=(col===1||col===2)&&y>=(row===2?97:80)&&y<139&&x>=24&&x<=(col===2?114:111)
 if(row===2&&col===2&&y>=89&&y<97&&x>=77&&x<=114){let p=4*(1254*(914-Math.floor((185.5-y)*244/172))+647+Math.floor((x-1.5)*273/192));work=src[p]>190&&src[p+1]>145&&src[p+2]<90}
 let X=[20,334,647][work?col:0]+Math.floor((x-1.5)*273/192)
 let Y=[287,601,915,1228][row]-1-Math.floor((185.5-y)*244/172)
 if(y>=139&&!(row===1&&y>=151&&y<173&&x>=28&&x<167))Y=286-Math.floor((185.5-y)*244/172)
 let k=4*(1254*Y+X)
 if(col===3){
 let u=x-88,v=y-2
 if(v>=0&&v<46&&Math.abs(u)<=Math.min(18,12+v,46-v+2)){
 let j=4*(1254*([26,339,653,966][row]+Math.floor(v*1.41))+1110+Math.round(u*1.4))
 if(src[j]>145&&(src[j+1]<90||src[j+2]>150))k=j
 }
 }
 let [r,g,b]=src.subarray(k,k+3)
 if(r>80&&b>80&&b>r*.65&&g<Math.min(r,b)*.53)continue
 if(b>r*.65&&b>g+12&&r>g+12&&g<65)r=b=g
 out.set([r,g,b,255],4*(196*y+x))
 }
 require('child_process').execFileSync('magick',['-size','196x188','-depth','8','rgba:-','PNG32:'+files[i].file],{input:out})
}
