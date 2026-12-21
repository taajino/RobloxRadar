import sys, os, re, json, statistics, time, datetime as dt
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
from urllib.error import HTTPError
from concurrent.futures import ThreadPoolExecutor

ROOT=Path(__file__).resolve().parent
DB=ROOT/'history.json'
VN=dt.timezone(dt.timedelta(hours=7))
def load():
    return json.loads(DB.read_text('utf8')) if DB.exists() else {'videos':{},'channels':{},'errors':[]}

def save(path,txt):
    tmp=path.with_suffix('.tmp')
    tmp.write_text(txt,encoding='utf8')
    tmp.replace(path)

def api(method,**params):
    params['key']=os.environ['YOUTUBE_API_KEY']
    for n in range(3):
        try:
            with urlopen('https://www.googleapis.com/youtube/v3/'+method+'?'+urlencode(params),timeout=20) as f:
                return json.load(f)
        except HTTPError as e:
            if e.code<500 or n==2: raise RuntimeError('HTTP '+str(e.code)) from None
        except OSError:
            if n==2: raise RuntimeError('Network error') from None
        time.sleep(1+n)

def duration(s):
    m=re.fullmatch(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',s)
    return sum(int(a or 0)*b for a,b in zip(m.groups(),[3600,60,1])) if m else 0

def config():
    out={}
    for line in (ROOT/'channels.txt').read_text('utf-8-sig').splitlines():
        line=line.split('#')[0].strip()
        if not line:continue
        lang,h=line.split()
        if lang not in ('EN','VI'):raise ValueError(line)
        out[h.lstrip('@')]=lang
    return out

def fetch(h):
    c=api('channels',part='contentDetails,snippet,statistics',forHandle=h)['items'][0]
    ids=[]
    token=''
    for _ in range(2 if h in ('Gneef','KBcomeback','GeloStories98') else 1):
        page=api('playlistItems',part='contentDetails',playlistId=c['contentDetails']['relatedPlaylists']['uploads'],pageToken=token,maxResults=50)
        ids.extend(v['contentDetails']['videoId'] for v in page['items'])
        token=page.get('nextPageToken')
        if not token:break
    return dict(name=c['snippet']['title'],subs=int(c['statistics'].get('subscriberCount',0)),id=c['id']),ids

def update(db):
    cfg=config()
    errors=[]
    ids={}
    def read(h):
        try:return h,fetch(h)
        except Exception as e:return h,str(e) if isinstance(e,RuntimeError) else type(e).__name__
    with ThreadPoolExecutor(4) as pool:
        for h,item in pool.map(read,cfg):
            if isinstance(item,str):
                errors.append(h+' '+item);continue
            channel,items=item
            db['channels'][h]=channel
            ids.update(dict.fromkeys(items,h))
    now=int(time.time())
    videos=db['videos']
    for i,v in videos.items():
        if v['h'] in cfg and now-v['pub']<7*86400:ids.setdefault(i,v['h'])
    keys=list(ids)
    updated=0
    for pos in range(0,len(keys),50):
        batch=keys[pos:pos+50]
        try:items=api('videos',part='snippet,contentDetails,statistics',id=','.join(batch))['items']
        except RuntimeError as e:errors.append('Batch '+str(pos//50+1)+' '+str(e));continue
        for rec in items:
            i=rec['id'];s=rec['snippet'];st=rec['statistics']
            sec=duration(rec['contentDetails']['duration'])
            if not 20<=sec<=180 or s['liveBroadcastContent']!='none' or 'viewCount' not in st:continue
            pub=int(dt.datetime.fromisoformat(s['publishedAt'].replace('Z','+00:00')).timestamp())
            points=videos.get(i,{}).get('points',[])
            if points and points[-1][0]==now:points.pop()
            points.append([now,int(st['viewCount'])])
            videos[i]=dict(h=ids[i],pub=pub,title=s['title'],sec=sec,points=points,likes=st.get('likeCount'),comments=st.get('commentCount'),desc=s.get('description','')[:380])
            updated+=1
    if not updated:
        print('No new data. Previous snapshot kept.',errors);return False
    db.update(now=now,errors=errors)
    save(DB,json.dumps(db,ensure_ascii=False))
    print('Updated',updated,'videos.',errors)
    return True

if __name__=='__main__':
    db=load()
    if '--offline' not in sys.argv:
        if not os.getenv('YOUTUBE_API_KEY'):sys.exit('Missing YOUTUBE_API_KEY. Open RobloxRadar.html for saved data.')
        if not update(db):sys.exit(1)
    if (ROOT/'report.py').exists():
        from report import build
        build(db)
