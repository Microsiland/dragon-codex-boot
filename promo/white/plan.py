import json
from pathlib import Path
shots=[];cues=[]
def shot(name,start,end,en,zh,desc,events,src=None):
 actions=[]
 for at,kind,gain,action in events:
  anchor={'whoosh':.18,'sweep':.34,'click':.01,'toggle':.04}.get(kind,0)
  i=name+'-'+str(len(actions))
  actions.append(dict(id=i,at=round(at-start,3),action=action,soundRequired=True))
  cues.append(dict(at=round(at-anchor,3),actionId=i,kind=kind,file='assets/sfx/'+kind+'.wav',gain=gain,role='sfx',syncOffset=anchor,onBeat=True,beatDivision=2))
 shots.append(dict(id=name,start=start,end=end,type='detail' if src else ('end' if end==30 else 'title'),headlineEn=en,headline=zh,description=desc,descriptionAt=0,plainExplanation=desc,actions=actions,claim=bool(src),source=['file:inputs/'+src] if src else [],component='film.py' if src else None))
shot('type',0,2,'Dragon Codex Boot','Dragon Codex Boot','逐拍揭示产品名',[(1.5,'whoosh',.82,'品牌组合')])
shot('press',2,4.5,'Start','轻触启动','随原片的两次轻触放大图标',[(2.75,'click',2.78,'轻触按钮'),(4.25,'click-alt',2.9,'轻触图标')],'launch.mp4')
shot('wing',4.5,10.5,'Reveal','龙娘登场','原片展开至聊天界面出现',[(4.5,'sweep',1.12,'画面亮起'),(9.5,'whoosh',.85,'镜头随转身拉开')],'launch.mp4')
shot('handoff',10.5,18,'Same window','原位接续','播放结束，Codex 出现在同一位置。',[(11,'whoosh',1.09,'聊天面板转入'),(16,'success',.57,'窗口接续')],'portal/corners.txt')
shot('stay',18,20,'Stay','她还在。','从启动动画切换到半透明水印。',[(18,'sweep',.97,'画面切入黑场')])
shot('opacity',20,22.5,'Opacity','18% 不透明度','聊天区的半透明龙娘。',[(20,'whoosh',1.25,'龙娘水印显现')],'mark.png')
shot('input',22.5,26.5,'Click through','照常选择文字','在水印上拖动，仍能选中聊天文字。',[(22.5,'whoosh',1.23,'推入聊天界面'),(24,'click',3.0,'按下鼠标'),(25,'click-alt',2.8,'结束选择')],'mark.png')
shot('end',26.5,30,'Dragon Codex Boot','每次启动，都有她。','片名和收束句',[(26.5,'sweep',.95,'浅色片尾'),(28,'resolve',.55,'片尾文案定格')])
plan=dict(demo=False,product='Dragon Codex Boot',style='hybrid',width=1920,height=1080,fps=48,duration=30,audioRequired=True,sfxRequired=True,typography=dict(mode='bilingual',zhFont='Microsoft YaHei',enFont='Segoe UI',zhStyle='sans-serif'),audio=dict(music=dict(file='assets/music.wav',gain=.63),ducking=dict(enabled=True),beatGrid=dict(bpm=120,offset=0),cues=cues),shots=shots)
def write(p,v):Path(p).write_text(json.dumps(v,ensure_ascii=False,indent=2),encoding='utf8')
write('plan.json',plan)
write('evidence/audio-selection.json',dict(music=dict(method='code-original',script='score.py',duration=30,bpm=120,offset=0,sections=[0,2,4.5,10.5,18,20,22.5,26.5,28],output='assets/music.wav'),sfx=[dict(method='bundled-original',asset=k,source='assets/sfx/SOURCE.md',reason='No local product samples. Pixabay soft whoosh unavailable. Chose the matching set of synthesized cues for reproducibility.') for k in sorted(set(c['kind'] for c in cues))]))
write('evidence/component-usage.json',[dict(shotId=x['id'],featureEntry='DragonCodexBoot.cs / LivePanel' if x['start']<18 else 'Mark.cs / Main',components=x['source'],styleEntries='inputs/portal and inputs/mark.png',stateDriver='film.py time in seconds',adapters='A noninteractive demo conversation replaces the private Codex desktop window. Playback is rendered offline from the local launcher assets, not a live application.',reuseMode='Original asset and geometry with demonstration renderer',exceptions='The Windows overlay is a separate native window and the real desktop is private. Window interactions simulated with fixture data.',status='installed locally') for x in shots if x['claim']])

