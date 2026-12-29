import json, pathlib, argparse, datetime, os, tempfile
ROOT=pathlib.Path(__file__).resolve().parents[1]; DATA=ROOT/'data'
def load(name): return json.loads((DATA/name).read_text())
def save(name,obj):
    with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8',dir=DATA,delete=False) as f:
        json.dump(obj,f,ensure_ascii=False,indent=2); f.write('\n'); p=f.name
    os.replace(p,DATA/name)
def query(ip=None,upcoming=False):
    today=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).date().isoformat()
    return sorted([e for e in load('events.json') if (not ip or ip in e['ip']) and (not upcoming or (e.get('end_date') or e.get('start_date') or '9999')>=today and e.get('status')!='cancelled')],key=lambda e:e.get('start_date') or '9999')
def update(path):
    incoming=json.loads(pathlib.Path(path).read_text()); assert isinstance(incoming,list)
    events={e['id']:e for e in load('events.json')}; changes=[]
    for patch in incoming:
        assert isinstance(patch,dict) and isinstance(patch.get('id'),str) and patch['id']
        old=events.get(patch['id'],{}); new={**old,**patch}
        for key in ('title','ip','type','city','official_url'): assert new.get(key),key
        assert new['official_url'].startswith('https://')
        for key in ('start_date','end_date'):
            if new.get(key): datetime.date.fromisoformat(new[key])
        if new!=old: changes.append({'id':new['id'],'before':old or None,'after':new}); events[new['id']]=new
    if changes:
        save('events.json',list(events.values())); save('latest_updates.json',changes)
    print(json.dumps(changes,ensure_ascii=False,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--ip'); p.add_argument('--upcoming',action='store_true'); p.add_argument('--update'); a=p.parse_args()
    if a.update: update(a.update)
    else: print(json.dumps(query(a.ip,a.upcoming),ensure_ascii=False,indent=2))
