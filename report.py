from radar import ROOT, VN, config, save
import json,statistics,datetime as dt,re
from collections import defaultdict

def velocity(points,hours):
    t,v=points[-1]
    # Use only a nearby baseline, never interpolate a missing day.
    choices=[(abs(t-a-hours*3600),a,b) for a,b in points[:-1] if .8*hours*3600<=t-a<=1.2*hours*3600]
    if not choices:return None
    _,start,old=min(choices)
    return [v-old,round((t-start)/3600,2)]

def scripts():
    data={}
    corpus=ROOT.parent/'phim AI/research/corpus_1000/roblox_scripts_1000.jsonl'
    if corpus.exists():
        with corpus.open(encoding='utf-8-sig') as f:
            for l in f:
                r=json.loads(l)
                data[r['video_id']]=r['full_text']
    for p in (ROOT.parent/'research/kai_kb_top').glob('compare_*.json'):
        r=json.loads(p.read_text('utf-8-sig'))
        data[r['video_id']]=r['full_text']
    return data

TOPICS={
'Tóc rối':r'\bhair\b|haircut|braids?|tangled|tóc|bím',
'Ký ức':r'memor(y|ies)|forget|remember|ký ức|quên|trí nhớ',
'Gia đình':r'\b(dad|mom|father|mother|brother|sister|grandma|grandpa|bố|mẹ|ông bà|chị gái|anh trai|gia đình)\b',
'Thi đấu':r'competition|contest|tournament|cuộc thi|thi đấu|người thắng|giải nhất',
'Trường học':r'school|classroom|teacher|học sinh|thầy giáo|cô giáo|lớp học',
'Thời gian':r'countdown|time travel|clock|timer|đồng hồ|đếm ngược|thời gian',
'Bản sao':r'clone|identical|doppelg|bản sao|giống hệt',
'Bức tường':r'\bwall\b|bức tường',
'Tái sinh':r'reborn|reincarnat|past life|đầu thai|tái sinh|kiếp trước',
'Tiền thưởng':r'bounty|million dollars|triệu đô|tiền thưởng',
'Máy bay':r'airplane|paper plane|máy bay',
'Bí ẩn':r'mystery|mysterious|secret|monster|bí mật|bí ẩn|quái vật'}
def rows(db):
    cfg=config();subs=scripts();a=[];groups=defaultdict(list)
    for i,v in db['videos'].items():
        h=v['h']
        if h not in cfg:continue
        t,n=v['points'][-1];age=(t-v['pub'])/3600
        if age<0:continue
        script=subs.get(i,'')
        title=v['title']
        words=title+' '+v['desc']+' '+script
        tags=[k for k,p in TOPICS.items() if re.search(p,words,re.I)]
        a.append(dict(i=i,h=h,name=db['channels'][h]['name'],lang=cfg[h],title=title,desc=v['desc'],pub=v['pub'],sec=v['sec'],views=n,age=round(age,3),avg=round(n/age) if age>=1 else None,likes=v['likes'],comments=v['comments'],at=t,tags=tags,script=script,delta=[velocity(v['points'],k) for k in (1,24,72)],history=v['points'][-60:]))
        if 48<=age<=720:groups[h].append((i,n))
    for r in a:
        peers=[n for i,n in groups[r['h']] if i!=r['i']]
        med=statistics.median(peers) if len(peers)>=5 else None
        r.update(med=med,peers=len(peers),ratio=round(r['views']/med,3) if med and r['age']>=48 else None)
    return a

def build(db):
    a=rows(db)
    if not a:raise ValueError('No data')
    data=dict(now=db['now'],errors=db['errors'],rows=a)
    payload=json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')
    html=(ROOT/'template.html').read_text('utf-8-sig').replace('/*DATA*/',payload)
    save(ROOT/'RobloxRadar.html',html)
    print(len(a),'videos,',sum(bool(r['script']) for r in a),'transcripts')
