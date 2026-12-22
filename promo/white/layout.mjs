import {chromium} from 'playwright'
import fs from 'node:fs'
const browser=await chromium.launch({headless:true})
const page=await browser.newPage({viewport:{width:1920,height:1080}})
fs.mkdirSync('plates',{recursive:true})
let p=await page.evaluate(()=>{
 const data={}
 function canvas(w,h){
 let c=document.createElement('canvas');c.width=w;c.height=h;return c.getContext('2d')}
 function save(n,c){data[n]=c.canvas.toDataURL().split(',')[1]}
 const violet=['#9885ff','#dcc3ff','#8dacff','#bdf6fb','#9994ff']
 const jet=['#08080c','#191923','#3b374e','#181823','#131419']
 function gradient(c,w,h,cs){
 if(!Array.isArray(cs))return cs
 let g=c.createLinearGradient(0,h*.17,w,h*.84);cs.forEach((v,i)=>g.addColorStop(i/(cs.length-1),v));return g}
 function label(name,str,size,weight,clr,spacing=0,face='Segoe UI'){
 const c=canvas(1,1)
 function setup(){c.font=weight+' '+size+'px "'+face+'"';c.letterSpacing=spacing+'px';c.textBaseline='alphabetic';c.textAlign='left'}
 setup();const m=c.measureText(str),base=Math.ceil(m.actualBoundingBoxAscent)+12
 c.canvas.width=Math.ceil(m.width)+32;c.canvas.height=base+Math.ceil(m.actualBoundingBoxDescent)+12
 setup();c.fillStyle=gradient(c,c.canvas.width,c.canvas.height,clr);c.fillText(str,16,base);save(name,c)}
 label('dragon','Dragon',420,700,jet,-23)
 label('codex','Codex',435,700,['#c3ccff','#fbfdff','#d2bbff','#97c8fc','#e9faff'],-24)
 label('boot','Boot',456,700,['#221844','#544c99','#6963d3','#9f65ca'],-24)
 label('brand','Dragon Codex Boot',165,700,jet,-8)
 label('under','每次启动，都有她。',66,600,'#4c4959',1,'Microsoft YaHei')
 label('stay','而她，',170,700,'#f9f9fc',-6,'Microsoft YaHei')
 label('stay2','留了下来。',170,700,violet,-6,'Microsoft YaHei')
 label('same','动画结束，窗口原位接续。',68,700,jet,-3,'Microsoft YaHei')
 label('percent','18%',284,700,violet,-17)
 label('op','不透明度',64,700,'#f9f8ff',6,'Microsoft YaHei')
 label('choose','照常选中每个字。',62,700,'#20202a',-2,'Microsoft YaHei')
 label('demo','界面示意',22,400,'#686879',.6,'Microsoft YaHei')
 let e=canvas(600,480)
 for(let side=0;side<2;side++){
 e.save();if(side){e.translate(600,0);e.scale(-1,1)}
 for(let i=0;i<3;i++){
 e.save();e.translate(297,428-i*35);e.rotate(-.09+i*.27);e.scale(1-i*.13,1-i*.03)
 let g=e.createLinearGradient(-204,-260,-42,-24)
 ;['#cbc9ff','#6861cf','#ddd6ff','#8bd4ff','#6f64d1','#50319c','#baa4fa'].forEach((v,k)=>g.addColorStop(k/6,v))
 e.beginPath();e.moveTo(0,0);e.bezierCurveTo(-20,-178,-189,-196,-241,-305);e.bezierCurveTo(-272,-95,-56,-144,0,0);e.fillStyle=g;e.fill()
 e.beginPath();e.moveTo(0,0);e.bezierCurveTo(-70,-134,-222,-166,-241,-305);e.bezierCurveTo(-278,-95,-56,-144,0,0);e.fillStyle='rgba(38,23,101,.35)';e.fill()
 e.restore()}e.restore()}
 save('wings',e)
 const c=canvas(2560,1440);c.scale(2,2)
 function box(x,y,w,h,r,fill,stroke){c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=fill;c.fill();if(stroke){c.strokeStyle=stroke;c.lineWidth=.8;c.stroke()}}
 function text(s,x,y,size=14,col='#222227',wt=400){c.fillStyle=col;c.font=wt+' '+size+'px "Segoe UI","Microsoft YaHei"';c.textAlign='left';c.textBaseline='middle';c.fillText(s,x,y)}
 function path(s,x,y,col='#646470',w=1.35){c.save();c.translate(x,y);c.lineCap='round';c.lineJoin='round';c.lineWidth=w;c.strokeStyle=col;c.stroke(new Path2D(s));c.restore()}
 const subtle='#61616f', ink='#19191e'
 box(0,0,1280,720,0,'#f6f6f8')
 box(258,36,1022,684,12,'#ffffff','#e4e4e8')
 path('M1 1H14V12H1Z M6 1V12 M37 2L33 7L37 12 M71 2L75 7L71 12',15,11)
 text('文件     编辑     视图     帮助',117,18,13,'#474750')
 path('M0 6H10 M42 1H52V11H42Z M88 1L98 11 M98 1L88 11',1162,12,ink,1)
 text('Codex',16,59,19,ink,600);path('M0 0L4 4L8 0',81,58)
 path('M0 3V13H11V9 M4 9L5 6L12 -1L14 1L7 8Z',18,99);text('新聊天',41,107)
 text('项目',16,160,13,subtle,500)
 ;['Focus','Playground','Sketchbook'].forEach((n,i)=>{let y=194+i*35;path('M0 0L5 0L7 3H14V11H0Z',18,y-6);text(n,42,y)})
 text('最近',16,319,13,subtle,500)
 box(9,339,232,32,8,'#e6e6eb');text('设计一个专注计时器',18,355)
 text('让圆环平滑呼吸',18,391,14,'#4e4e57');text('绘制渐变背景',18,427,14,'#4e4e57')
 text('设置',41,696,14,'#54545d');path('M-6 -2H6L4 5H-4Z M0 -6V-2',23,695)
 text('设计一个专注计时器',279,60,14,ink,600)
 path('M0 0H13V11H0Z M8 0V11',1244,54)
 box(1020,36,1,684,0,'#e4e4e8');text('摘要',1041,60,14,ink,600)
 text('文件',1041,105,14,subtle);text('+',1244,105,22,subtle)
 ;['Timer.tsx','Timer.css'].forEach((n,i)=>{path('M0 0H7L11 4V13H0Z M7 0V4H11',1043,133+34*i);text(n,1065,140+i*34,14,'#484854')})
 box(700,125,296,49,23,'#f1f1f4')
 text('做一个安静的计时器，用光来提示时间。',718,150,14)
 text('专注计时器',288,228,18,subtle,600)
 text('我把倒计时放在圆环中央，只保留一个开始按钮。',288,291,16)
 text('按下开始，圆环会随着呼吸的节奏慢慢亮起。',288,332,16)
 text('剩下最后一分钟时，光晕会从淡紫色过渡到暖橙色。',288,373,16)
 text('计时结束后，轻点圆环就可以再来一次。',288,414,16)
 path('M3 3H13V13H3Z M0 10V0H10',289,448,subtle)
 path('M6 0V6H0 M6 6Q-2 -1 -6 5Q-10 14 0 15',328,447,subtle)
 box(275,606,728,102,22,'#ffffff','#cfcfd7');text('描述下一步想法',289,630,15,'#72727e');text('+',288,681,25)
 text('默认权限',328,682,13,'#565664');text('本地',865,682,13,'#565664');box(958,665,31,31,16,'#212125');path('M0 6V-6 M-5 -1L0 -6L5 -1',973,681,'#ffffff',1.7)
 save('ui',c)
 box(286,360,355,25,2,'#acd1ff');text('剩下最后一分钟时，光晕会从淡紫色过渡到暖橙色。',288,373,16,'#112d54')
 save('selected',c)
 return data})
for(let [n,data] of Object.entries(p))fs.writeFileSync('plates/'+n+'.png',Buffer.from(data,'base64'))
await browser.close()


