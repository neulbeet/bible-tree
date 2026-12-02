# 사용법: 저장소 맨 위 폴더에서  python3 src/build.py
# src/template.html + sprites.json + quests.json → index.html, sw.js 를 만들어요.
import json,hashlib,os
here=os.path.dirname(os.path.abspath(__file__)); root=os.path.dirname(here)
D=json.load(open(os.path.join(here,'sprites.json'),encoding='utf-8'))
Q=json.load(open(os.path.join(here,'quests.json'),encoding='utf-8'))
t=open(os.path.join(here,'template.html'),encoding='utf-8').read()
t=t.replace('/*DATA*/',json.dumps(D,ensure_ascii=False,separators=(',',':'))).replace('/*QUESTS*/',json.dumps(Q,ensure_ascii=False,separators=(',',':')))
open(os.path.join(root,'index.html'),'w',encoding='utf-8').write(t)
ver=hashlib.md5(t.encode()).hexdigest()[:8]
sw=open(os.path.join(root,'sw.js'),encoding='utf-8').read()
import re
sw=re.sub(r"const C='olitree-[0-9a-f]+';",f"const C='olitree-{ver}';",sw,count=1)
open(os.path.join(root,'sw.js'),'w',encoding='utf-8').write(sw)
print('index.html 만들기 완료',len(t),'bytes / 캐시 버전',ver)
