import json,urllib.request,collections,datetime,email.utils,xml.etree.ElementTree as ET
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'MyCyberExperience/1.0'}),timeout=30).read()
try: data=json.load(open('data.json'))
except Exception: data={'news':[],'sectors':[],'victims':0}
news=[]
for name,url in [('The Hacker News','https://feeds.feedburner.com/TheHackersNews'),('BleepingComputer','https://www.bleepingcomputer.com/feed/')]:
    try:
        for i in ET.fromstring(get(url)).iter('item'):
            d=email.utils.parsedate_to_datetime(i.findtext('pubDate'))
            news.append((d,{'source':name,'title':i.findtext('title'),'url':i.findtext('link'),'date':d.strftime('%Y-%m-%d')}))
    except Exception as e: print(name,e)
if news: data['news']=[n for _,n in sorted(news,key=lambda x:x[0],reverse=True)[:10]]
try:
    v=json.loads(get('https://api.ransomware.live/v2/recentvictims'))
    c=collections.Counter(x['activity'] for x in v if x.get('activity') not in (None,'','Not Found'))
    if c: data.update(sectors=c.most_common(8),victims=len(v))
except Exception as e: print('ransomware',e)
data['updated']=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
json.dump(data,open('data.json','w'))
